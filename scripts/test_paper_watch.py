"""Tests for paper_watch.py. No internet: every answer is made up here.

Run from anywhere:  python3 scripts/test_paper_watch.py

Almost every test runs the whole script, with made-up databases, notes and
settings, and looks at the issue it writes.
"""
import contextlib
import datetime as dt
import http.client
import io
import json
import re
import sys
import tempfile
import tomllib
import unittest
import urllib.error
import urllib.parse
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

import paper_watch as pw

NOW = dt.datetime(2027, 1, 1, 5, 37, tzinfo=dt.timezone.utc)
SETTINGS = {"look_back_days": 60, "max_papers": 25, "max_per_topic": 6,
            "skip_sources": ["Zenodo"], "topic": [
                {"name": "Load forecasting", "section": "2.4.5",
                 "a": ["foundation model"], "b": ["load forecasting", "smart meter"]},
                {"name": "LLM agents", "section": "4.3",
                 "a": ["LLM", "large language model"], "b": ["EnergyPlus"], "never": ["ship"]}]}


def work(title, doi=None, arxiv=None, venue="Applied Energy", licence=None, abstract=None,
         author="Ada Example", number=1, date="2026-12-05"):
    """One OpenAlex record. "arxiv" is an id or a whole web address."""
    index = {}
    for n, word in enumerate((abstract or "").split()):
        index.setdefault(word, []).append(n)
    places = [{"source": {"display_name": venue}, "license": licence, "landing_page_url": None}]
    if arxiv:
        places.append({"source": {"display_name": "arXiv (Cornell University)"}, "license": None,
                       "landing_page_url": arxiv if "//" in arxiv else f"http://arxiv.org/abs/{arxiv}"})
    return {"id": f"https://openalex.org/W{number}", "doi": doi and f"https://doi.org/{doi}",
            "title": title, "publication_date": date, "language": "en",
            "primary_location": places[0], "locations": places,
            "authorships": [{"author": {"display_name": author}}],
            "abstract_inverted_index": index or None}


def openalex(*works, count=None):
    return json.dumps({"meta": {"count": len(works) if count is None else count},
                       "results": works}).encode()


def arxiv(*entries, count=None):
    """An arXiv answer; entries are (id, title, abstract, author)."""
    items = "".join(
        f"<entry><id>http://arxiv.org/abs/{number}v1</id><published>2026-12-03T00:00:00Z</published>"
        f"<title>{title}</title><summary>{abstract}</summary><author><name>{author}</name></author>"
        "</entry>" for number, title, abstract, author in entries)
    return ('<feed xmlns="http://www.w3.org/2005/Atom" '
            'xmlns:o="http://a9.com/-/spec/opensearch/1.1/">'
            f"<o:totalResults>{len(entries) if count is None else count}</o:totalResults>"
            f"{items}</feed>").encode()


def as_toml(settings):
    def lines(table):
        return "".join(f"{key} = {json.dumps(value)}\n" for key, value in table.items() if key != "topic")
    return lines(settings) + "".join("[[topic]]\n" + lines(topic) for topic in settings["topic"])


def parameters(request):
    return dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(request.full_url).query))


def run(from_openalex=openalex(), from_arxiv=arxiv(), bib="", notes="", earlier=(), settings=SETTINGS):
    """One run of the script: .title and .body of the issue, .printed text, .requests.

    An answer is one for every request, a list with one for each request, or a
    function of the request's parameters. settings=None takes the real file."""
    answers = {"api.openalex.org": from_openalex, "export.arxiv.org": from_arxiv}
    requests, printed = [], io.StringIO()

    def urlopen(request, timeout):
        requests.append(request)
        answer = answers[urllib.parse.urlsplit(request.full_url).hostname]
        if isinstance(answer, list):
            answer = answer.pop(0)
        if callable(answer):
            answer = answer(parameters(request))
        if isinstance(answer, Exception):
            raise answer
        return io.BytesIO(answer)

    with tempfile.TemporaryDirectory() as folder:
        folder = Path(folder)
        for name, text in {"notes.bib": bib, "notes.md": notes, "earlier.json": json.dumps(earlier),
                           "settings.toml": as_toml(settings or SETTINGS)}.items():
            (folder / name).write_text(text, encoding="utf-8")
        clock = mock.Mock(wraps=dt, timezone=dt.timezone, datetime=mock.Mock(now=lambda zone: NOW))
        with mock.patch.multiple(pw, BIB=folder / "notes.bib", REFS_TO_ADD=folder / "notes.md", dt=clock,
                                 SETTINGS=folder / "settings.toml" if settings else pw.SETTINGS), \
                mock.patch.object(pw.urllib.request, "urlopen", urlopen), \
                mock.patch.object(pw.time, "sleep"), \
                mock.patch.object(sys, "argv", ["paper_watch.py", "--earlier", str(folder / "earlier.json"),
                                                "--out", str(folder / "out")]), \
                contextlib.redirect_stdout(printed), contextlib.redirect_stderr(printed):
            pw.main()
        title, body = ((folder / "out" / name).read_text(encoding="utf-8")
                       for name in ("title.txt", "body.md"))
    return SimpleNamespace(title=title.strip(), body=body, printed=printed.getvalue(), requests=requests)


LOAD = "A foundation model for load forecasting in cities"
ABSTRACT = "Demand is uncertain. We test a foundation model on load forecasting. It works."


class Repeats(unittest.TestCase):
    def test_new_paper_is_listed_once_for_all_topics_and_databases(self):
        both = "A foundation model and an LLM for load forecasting with EnergyPlus"
        for topic in SETTINGS["topic"]:   # it does fit both topics
            self.assertTrue(pw.match(topic, {"title": both, "abstract": ""}))
        got = run(openalex(work(both, "10.1234/abc", arxiv="2612.00001")),
                  arxiv(("2612.00001", both, ABSTRACT, "Ada Example")))
        self.assertEqual(len(got.requests), 4)
        self.assertEqual(got.title, "New papers, January 2027 (1)")
        self.assertEqual(got.body.count("- [ ] "), 1)
        self.assertIn("](https://doi.org/10.1234/abc)", got.body)

    def test_papers_in_the_bibliography_are_left_out(self):
        bib = ("% comment\n@article{a2026x,\n  title = {{A} Foundation Model for {L}oad"
               " Forecasting in Cities},\n  author = {Example, Ada and Other, B.},\n"
               "  year = {2026}\n}\n"
               "@misc{b2026y,\n  title = {Something else},\n  author = {Else, S.},\n"
               "  eprint = {2612.00002},\n  archivePrefix = {arXiv}\n}\n"
               "@article{c2026z,\n  title = {Third},\n  doi = {10.1016/J.ABC.2026.1}\n}\n")
        by_title = work(LOAD, "10.1234/other")
        by_arxiv = work("Foundation model for smart meters", "10.1234/new", arxiv="2612.00002")
        by_doi = work("Foundation model for a smart meter fleet", "10.1016/j.abc.2026.1")
        for one in (by_title, by_arxiv, by_doi):
            self.assertIn("(1)", run(openalex(one)).title)
            self.assertIn("(0)", run(openalex(one), bib=bib).title)

    def test_latex_accents_and_double_surnames_in_the_bibliography(self):
        """The second title is a little longer, so the first author decides."""
        for in_bib, in_openalex in {
                r"L{\'e}d{\'e}e, Quentin": "Quentin Lédée", r"V{\aa}ger{\"o}, Oskar": "Oskar Vågerö",
                r"Gr{\o}nborg, Morten": "Morten Grønborg", r"{\v{C}}ern{\'y}, J.": "Jan Černý",
                r"Wei\ss, Eva": "Eva Weiß", "Van Hentenryck, Pascal": "Pascal Van Hentenryck",
                "de Leeuw, Arie-Willem": "Arie-Willem de Leeuw"}.items():
            with self.subTest(in_bib):
                bib = f"@misc{{x,\n  title = {{{LOAD}}},\n  author = {{{in_bib} and Other, B.}}\n}}\n"
                one = openalex(work(LOAD + " and towns", "10.1234/a", author=in_openalex))
                self.assertIn("(0)", run(one, bib=bib).title)
        bib = "@misc{x,\n  title = {{\\'E}tude: a foundation model for smart meters in Z{\\\"u}rich},\n}\n"
        one = openalex(work("Étude: A foundation model for smart meters in Zürich", "10.1234/a"))
        self.assertIn("(0)", run(one, bib=bib).title)

    def test_papers_in_refs_to_add_are_left_out(self):
        notes = (f"- **Ref:** Example (2026). {LOAD}. *Energy*.\n"
                 "| x | `10.1016/S0378-7788(00)00114-6` | <https://doi.org/10.5555/k.1>. |"
                 " arXiv:2612.00003 | `10.48550/arXiv.2612.00004` |")
        for one in (work(LOAD, "10.1234/a"),
                    work("Foundation model, smart meter", "10.1016/s0378-7788(00)00114-6"),
                    work("Foundation model, smart meter", "10.5555/k.1"),
                    work("Foundation model, smart meter", None, arxiv="2612.00003"),
                    work("Foundation model, smart meter", "10.1234/b", arxiv="2612.00004")):
            self.assertIn("(1)", run(openalex(one)).title)
            self.assertIn("(0)", run(openalex(one), notes=notes).title)

    def test_words_in_a_sentence_of_refs_to_add_hide_no_paper(self):
        notes = ("Still missing (2026): a foundation model for load forecasting in cities.\n"
                 "- Example (2026). Foundation model for load forecasting in cities and towns: a review. *X*.\n")
        self.assertIn("(1)", run(openalex(work(LOAD, "10.1234/a")), notes=notes).title)

    def test_papers_on_an_earlier_list_are_left_out(self):
        papers = openalex(work(LOAD, "10.1002/(SICI)1-->2#3@x;2-X", arxiv="2612.00001"))
        first = run(papers)
        self.assertIn("(1)", first.title)
        earlier = [{"body": first.body.replace("- [ ]", "- [x]")}, {"body": None}]
        self.assertIn("(0)", run(papers, earlier=earlier).title)
        # The journal version, months later, under a slightly longer title.
        later = openalex(work(LOAD + " and towns", "10.1234/journal"))
        self.assertIn("(0)", run(later, earlier=earlier).title)
        # Nothing in the hidden comment can end it early or be seen as a link.
        comment = pw.SEEN_RE.search(first.body).group(1)
        self.assertNotRegex(comment, r"[<>#@]|--")

    def test_preprint_and_journal_version_become_one(self):
        cases = {
            "same title": (work(LOAD, "10.1234/j"), ("2612.00001", LOAD.upper(), ABSTRACT, "A. Example")),
            "new title": (work(LOAD + " and towns", "10.1234/j"), ("2612.00001", LOAD, ABSTRACT, "A. Example")),
            "arXiv id": (work("Load forecasting: a foundation model", "10.1234/j", arxiv="2612.00001"),
                         ("2612.00001", LOAD, ABSTRACT, "B. Other")),
            "arXiv DOI as address": (work("Load forecasting: a foundation model", "10.1234/j",
                                          arxiv="https://doi.org/10.48550/arxiv.2612.00001"),
                                     ("2612.00001", LOAD, ABSTRACT, "B. Other"))}
        for name, (journal, preprint) in cases.items():
            with self.subTest(name):
                got = run(openalex(journal), arxiv(preprint))
                self.assertIn("(1)", got.title)
                self.assertIn("](https://doi.org/10.1234/j)", got.body)
                self.assertIn("Applied Energy", got.body)
                self.assertIn("([arXiv](https://arxiv.org/abs/2612.00001))", got.body)
                self.assertIn("We test a foundation model on load forecasting\\.", got.body)

    def test_arxiv_paper_known_only_to_openalex(self):
        """arXiv's own DOI is an arXiv id: for the link and for repeats."""
        paper = openalex(work(LOAD, "10.48550/arxiv.2612.00009", arxiv="2612.00009", venue="arXiv",
                              abstract=ABSTRACT))
        body = run(paper).body
        self.assertIn("](https://arxiv.org/abs/2612.00009)", body)
        self.assertIn("We test a foundation model", body)
        for field in ("  eprint = {2612.00009}\n", "  doi = {10.48550/arXiv.2612.00009}\n",
                      "  note = {Published version of arXiv:2612.00009 version 2},\n"):
            bib = "@misc{x,\n  title = {Old title},\n" + field + "}\n"
            self.assertIn("(0)", run(paper, bib=bib).title)
        body = run(openalex(work(LOAD, "10.31223/x5", venue="EarthArXiv", abstract=ABSTRACT))).body
        self.assertNotIn("We test a foundation model", body)

    def test_different_papers_stay_apart(self):
        got = run(openalex(work(LOAD, "10.1234/a"),
                           work("Foundation model for smart meters", "10.1234/b", number=2)))
        self.assertIn("(2)", got.title)


class Failures(unittest.TestCase):
    def test_one_database_fails(self):
        got = run(openalex(work(LOAD, "10.1234/a")), pw.SearchError("HTTP 503"))
        self.assertEqual(got.title, "New papers, January 2027 (1, incomplete)")
        self.assertIn("**Search incomplete:** arXiv gave HTTP 503", got.body)

    def test_one_database_fails_and_the_other_finds_nothing(self):
        got = run(from_arxiv=pw.SearchError("HTTP 503"))
        self.assertEqual(got.title, "New papers, January 2027 (0, incomplete)")
        self.assertIn("in the part of the search that worked", got.body)

    def test_both_fail(self):
        got = run(pw.SearchError("HTTP 500"), pw.SearchError("HTTP 503"))
        self.assertEqual(got.title, "New papers, January 2027 (search failed)")
        self.assertNotIn("Nothing new was found", got.body)
        self.assertIn("does not mean that there are no new papers", got.body)

    def test_answers_that_only_look_fine(self):
        for name, answers in {
                "not JSON": {"from_openalex": b"<html>busy</html>"},
                "other JSON": {"from_openalex": b'{"error": "x"}'},
                "timed out": {"from_openalex": b'{"meta": {"count": 0, "timed_out": true}, "results": []}'},
                "missing papers": {"from_openalex": openalex(count=40)},
                "not XML": {"from_arxiv": b"Rate exceeded."},
                "missing entries": {"from_arxiv": arxiv(count=7)},
                "error as an entry": {"from_arxiv": arxiv(("x", "Error", "bad", "arXiv")).replace(
                    b"/abs/xv1", b"/api/errors#bad")}}.items():
            with self.subTest(name):
                got = run(**answers)
                self.assertIn("(0, incomplete)", got.title)
                # Asked twice, then this database is left alone; the other had both topics.
                self.assertEqual(len(got.requests), 4)

    def test_an_incomplete_page_is_asked_for_again(self):
        paper = ("2612.00001", LOAD, ABSTRACT, "Ada Example")
        agent = ("2612.00002", "An LLM writes EnergyPlus files", "Text.", "Ben Example")
        got = run(from_arxiv=[arxiv(count=1), arxiv(paper), arxiv(agent)])
        self.assertEqual(got.title, "New papers, January 2027 (2)")
        got = run([openalex(count=1), openalex(work(LOAD, "10.1234/a")), openalex()])
        self.assertEqual(got.title, "New papers, January 2027 (1)")

    def test_of_too_many_results_the_newest_are_read(self):
        """A made-up OpenAlex with 500 results, which sorts them when asked to."""
        works = [work("Another subject", number=n, date="2026-11-10") for n in range(499)]
        works.append(work(LOAD, "10.1234/new", number=499, date="2026-12-31"))

        def answer(asked):
            newest = asked.get("sort") == "publication_date:desc"
            found = sorted(works, key=lambda w: w["publication_date"], reverse=True) if newest else works
            start = (int(asked["page"]) - 1) * int(asked["per_page"])
            return openalex(*found[start:start + int(asked["per_page"])], count=500)
        got = run(answer)
        self.assertEqual(got.title, "New papers, January 2027 (1, incomplete)")
        self.assertIn("500 results, only the newest 300 were read", got.body)
        self.assertIn("too wide", got.body)

    def answer(self, *results):
        waits = []
        with mock.patch.object(pw.time, "sleep", waits.append), \
                mock.patch.object(pw.urllib.request, "urlopen", side_effect=results):
            try:
                return pw.fetch("arXiv", "https://example.org/"), waits
            except pw.SearchError as error:
                return str(error), waits

    @staticmethod
    def error(code, wait=None):
        headers = {"Retry-After": wait} if wait else {}
        return urllib.error.HTTPError("https://example.org/", code, "no", headers, io.BytesIO())

    def test_fetch_retries_a_busy_server_and_waits(self):
        got, waits = self.answer(self.error(503), http.client.IncompleteRead(b""), io.BytesIO(b"ok"))
        self.assertEqual(got, b"ok")
        self.assertEqual(waits, [10, 30, 10, 120, 10])
        self.assertEqual(self.answer(self.error(429, "90"), io.BytesIO(b"ok"))[1], [10, 90, 10])

    def test_fetch_gives_up(self):
        self.assertEqual(self.answer(*[self.error(503)] * 4)[0], "HTTP 503")
        self.assertIn("no answer in time", self.answer(*[TimeoutError()] * 4)[0])
        self.assertEqual(self.answer(self.error(404)), ("HTTP 404", [10]))
        got, waits = self.answer(self.error(429, "18000"))
        self.assertIn("daily limit", got)
        self.assertEqual(waits, [10])


class DangerousText(unittest.TestCase):
    BAD = ("LLM for EnergyPlus @octocat #123 GH-45 BartonChenTW/FM4UES#6 &#64;admin ](https://evil.example) "
           "<img src=x onerror=alert(1)> &lt;script&gt; <!-- --> `code` **bold** $x$ "
           "https://github.com/a/b/issues/7 a/b/pull/8 www.evil.example 0123abcdef :tada: \u202e\u200b\x07"
           "\n\n# Heading\n- [x] done\n::set-output name=a::b $(whoami)")

    def dangerous(self):
        return openalex(work(self.BAD, "10.1234/a", author="@evil #9", venue="<b>@venue</b> #8",
                             licence="cc-by", abstract=self.BAD))

    def test_title_abstract_author_and_venue(self):
        body = pw.SEEN_RE.sub("", run(self.dangerous()).body)
        self.assertEqual(body.count("- [ ] "), 1)
        self.assertEqual(body.count("](https://doi.org/10.1234/a)"), 1)
        for name, pattern in {
                "mention": r"@(?!&#8203;)", "issue": r"(?<!&)#\d", "GH-": r"(?i)GH\\?-\d",
                "html": r"<(?!!-- paper)", "address": r"https?:(?=//(?!doi\.org|arxiv\.org|openalex\.org))",
                "www": r"www\\?\.", "commit": r"\b[0-9a-f]{7,40}\b(?!\))", "emoji": r":tada:",
                "code": r"(?<!\\)`(?!scripts/paper_watch\.toml`|\.)", "path": r"/(issues|pull)", "math": r"\$|&#36;(?!&#8203;)|(?<!&#8203;)&#36;",
                "link": r"(?<!\\)\]\((?!https://(doi\.org|arxiv\.org|openalex\.org))",
                "control": "[\u202e\u200b\x07]"}.items():
            with self.subTest(name):
                self.assertNotRegex(body, pattern)
        title = body[body.index("**[") + 3:body.index("](https://doi.org/")]
        self.assertNotRegex(title, r"(?<!\\)[\[\]()*_`]")
        # Its line breaks are gone, so it cannot start a heading, list or command.
        self.assertNotRegex(body, r"(?m)^\s*(# Heading|- \[x\]|::)")

    def test_an_address_never_comes_from_the_record(self):
        body = run(openalex(work(LOAD, "10.1234/x) [y](https://evil.example)\"<b>"))).body
        self.assertNotIn("https://evil.example", pw.SEEN_RE.sub("", body))
        self.assertIn("](https://doi.org/10.1234/x%29)", body)

    def test_nothing_from_outside_is_printed(self):
        """What the script really prints: numbers and its own words, nothing else."""
        broken = b"\n::error::" + self.BAD.encode()
        for name, answers in {"dangerous record": (self.dangerous(), arxiv()),
                              "dangerous non-answer": (broken, broken)}.items():
            with self.subTest(name):
                printed = re.sub(r"Written to .*", "Written to", run(*answers).printed)
                self.assertRegex(printed, r"\AKnown: \d+ identifiers and titles, \d+ earlier lists\n"
                                          r"OpenAlex: \d of 2 searches complete, \d+ results\n"
                                          r"arXiv: \d of 2 searches complete, \d+ results\n"
                                          r"\d+ new papers fit a topic\n"
                                          r"\d+ on the list; \d+ problems\. Written to\n\Z")

    def test_very_long_texts_stay_under_the_limit_of_github(self):
        for sign in ("$", "é", "字", "x "):
            with self.subTest(sign):
                works = [work(f"Foundation model {n}a {n}b {n}c {n}d smart meter " + sign * 1000,
                              f"10.1234/{n}" + "y" * 1000, author=sign * 1000 + str(n), number=n,
                              venue=sign * 1000, licence="cc-by", abstract=ABSTRACT + sign * 1000)
                         for n in range(30)]
                got = run(openalex(*works), settings=dict(SETTINGS, max_per_topic=30))
                self.assertLess(len(got.body), 65536)
                listed = got.body.count("- [ ] ")
                self.assertGreater(listed, 5)
                self.assertEqual(got.title, f"New papers, January 2027 ({listed})")
                self.assertIn(f"{30 - listed} more matches were left out.", got.body)
                # The memory is whole, and holds the papers shown, not the others.
                again = run(openalex(*works), settings=dict(SETTINGS, max_per_topic=30),
                            earlier=[{"body": got.body}])
                self.assertIn(f"{30 - listed} new papers fit a topic", again.printed)

    def test_ordinary_text_stays_readable(self):
        self.assertEqual(pw.md("CO<sub>2</sub> &amp; heat"), "CO2 &#38; heat")
        self.assertEqual(pw.md("Zürich: 5 %\nless"), "Zürich: 5 % less")


class TheList(unittest.TestCase):
    def test_empty_month(self):
        got = run()
        self.assertEqual(got.title, "New papers, January 2027 (0)")
        self.assertIn("Nothing new was found between 2 November 2026 and 1 January 2027.", got.body)
        self.assertNotIn("incomplete", got.title + got.body)
        self.assertNotIn("- [ ]", got.body)

    def test_sorted_by_chapter_and_best_first(self):
        weak = work("A foundation model", "10.1234/weak", abstract="Smart meter data.", number=2)
        agent = work("LLM agents write EnergyPlus files", "10.1234/agent", number=3)
        body = run(openalex(agent, weak, work(LOAD, "10.1234/strong"))).body
        places = [body.index(text) for text in
                  ("## Chapter 2", "10.1234/strong", "10.1234/weak", "## Chapter 4", "10.1234/agent")]
        self.assertEqual(places, sorted(places))
        self.assertIn("Matched §2.4.5, Load forecasting: foundation model, load forecasting", body)

    def test_long_list_is_cut_and_says_so(self):
        # Titles that share too few words to be taken for one paper.
        works = [work(f"Foundation model {n}a {n}b {n}c {n}d smart meter", f"10.1234/{n}", number=n)
                 for n in range(40)]
        got = run(openalex(*works), settings=dict(SETTINGS, max_per_topic=30))
        self.assertIn("(25)", got.title)
        self.assertIn("15 more matches were left out.", got.body)
        self.assertIn("(6)", run(openalex(*works)).title)

    def test_papers_that_do_not_fit(self):
        for name, one in {
                "one list only": work("A foundation model", "10.1234/a", abstract="For images."),
                "not in the title": work("A study", "10.1234/a", abstract=ABSTRACT),
                "excluded word": work("LLM for EnergyPlus on a ship", "10.1234/a"),
                "skipped place": work(LOAD, "10.1234/a", venue="Zenodo (CERN)")}.items():
            with self.subTest(name):
                self.assertIn("(0)", run(openalex(one)).title)

    def test_without_an_abstract_the_title_must_name_the_method(self):
        self.assertIn("(1)", run(openalex(work("A foundation model", "10.1234/a"))).title)
        self.assertIn("(0)", run(openalex(work("Load forecasting handbook", "10.1234/a"))).title)
        # With the real settings, where every topic gets the same answer.
        for title in ("HVAC systems handbook", "Energy hub handbook", "Handbook of the integrated energy system",
                      "Power flow handbook", "Demand response handbook", "Building design handbook"):
            with self.subTest(title):
                self.assertIn("(0)", run(openalex(work(title, "10.1234/a")), settings=None).title)

    def test_excluded_words_are_part_of_the_openalex_search(self):
        """OpenAlex can search some abstracts that it does not pass on."""
        asked = [parameters(request) for request in run().requests]
        self.assertEqual([p["search.title_and_abstract"] for p in asked[:2]],
                         ['("foundation model") AND ("load forecasting" OR "smart meter")',
                          '("LLM" OR "large language model") AND ("EnergyPlus") NOT ("ship")'])

    def test_abstract_is_quoted_only_with_an_open_licence(self):
        for licence, quoted in (("cc-by", True), ("cc-by-nc-nd", False), (None, False)):
            body = run(openalex(work(LOAD, "10.1234/a", licence=licence, abstract=ABSTRACT))).body
            self.assertEqual("We test a foundation model" in body, quoted)

    def test_words(self):
        topic = {"a": ["pretraining", "pre-training"], "b": ["load"]}
        paper = {"title": "Pretraining for load", "abstract": ""}
        self.assertEqual(pw.match(topic, paper)[1], ["pretraining", "load"])
        for text in ("Time-Series Foundation Models", "time series foundation model:"):
            self.assertTrue(pw.has("time series foundation model", text))
        self.assertFalse(pw.has("LLM", "LLMx"))
        self.assertFalse(pw.has("ship", "relationship"))


class TheRealSettings(unittest.TestCase):
    def test_requests_carry_no_personal_data(self):
        """Everything that leaves the computer in a run with the real settings."""
        requests = run(settings=None).requests
        topics = tomllib.loads(pw.SETTINGS.read_text(encoding="utf-8"))["topic"]
        self.assertEqual(len(requests), 2 * len(topics))
        for request in requests:
            self.assertEqual(request.headers, {
                "User-agent": "FM4UES-paper-watch (+https://github.com/BartonChenTW/FM4UES)"})
            self.assertIsNone(request.data)
            self.assertRegex(request.full_url, r"\Ahttps://(api\.openalex\.org/works|export\.arxiv\.org/api/query)\?")
            self.assertLessEqual(set(parameters(request)), {
                "search.title_and_abstract", "filter", "select", "sort", "per_page", "page",
                "search_query", "sortBy", "sortOrder", "start", "max_results"})
            self.assertNotRegex(urllib.parse.unquote(request.full_url), r"(?i)@|mailto|api_key|barton")

    def test_settings_file(self):
        settings = tomllib.loads(pw.SETTINGS.read_text(encoding="utf-8"))
        self.assertEqual(len({topic["name"] for topic in settings["topic"]}), len(settings["topic"]))
        for topic in settings["topic"]:
            with self.subTest(topic["name"]):
                self.assertLessEqual(set(topic), {"name", "section", "a", "b", "c", "never"})
                for words in pw.word_lists(topic) + [topic.get("never", [])]:
                    self.assertIsInstance(words, list)
                    self.assertTrue(all(re.fullmatch(r"[\w -]+", word) for word in words))
                self.assertTrue(topic["a"] and topic["b"])
                self.assertTrue(list(pw.ROOT.glob(f"chapter-{topic['section'][0]}-*/index.md")))


if __name__ == "__main__":
    unittest.main()
