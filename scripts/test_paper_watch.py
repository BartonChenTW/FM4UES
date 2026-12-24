"""Tests for paper_watch.py. No internet: every answer is made up here.

Run from anywhere:  python3 scripts/test_paper_watch.py
"""
import datetime as dt
import http.client
import io
import json
import re
import tomllib
import unittest
import urllib.error
import urllib.parse
from unittest import mock

import paper_watch as pw

TODAY = dt.date(2027, 1, 1)
SINCE = dt.date(2026, 11, 2)
SETTINGS = {"max_papers": 25, "max_per_topic": 6, "skip_sources": ["Zenodo"], "topic": [
    {"name": "Load forecasting", "section": "2.4.5",
     "a": ["foundation model"], "b": ["load forecasting", "smart meter"]},
    {"name": "LLM agents", "section": "4.3",
     "a": ["LLM", "large language model"], "b": ["EnergyPlus"], "never": ["ship"]}]}


def work(title, doi=None, arxiv=None, venue="Applied Energy", licence=None, abstract=None,
         author="Ada Example", number=1, date="2026-12-05"):
    """One OpenAlex record."""
    index = {}
    for n, word in enumerate((abstract or "").split()):
        index.setdefault(word, []).append(n)
    places = [{"source": {"display_name": venue}, "license": licence, "landing_page_url": None}]
    if arxiv:
        places.append({"source": {"display_name": "arXiv (Cornell University)"}, "license": None,
                       "landing_page_url": f"http://arxiv.org/abs/{arxiv}"})
    return {"id": f"https://openalex.org/W{number}", "doi": doi and f"https://doi.org/{doi}",
            "title": title, "publication_date": date, "language": "en",
            "primary_location": places[0], "locations": places,
            "authorships": [{"author": {"display_name": author}}],
            "abstract_inverted_index": index or None}


def openalex(*works):
    return json.dumps({"meta": {"count": len(works)}, "results": works}).encode()


def arxiv(*entries):
    """An arXiv answer; entries are (id, title, abstract, author)."""
    items = "".join(
        f"<entry><id>http://arxiv.org/abs/{number}v1</id><published>2026-12-03T00:00:00Z</published>"
        f"<title>{title}</title><summary>{abstract}</summary><author><name>{author}</name></author>"
        "</entry>" for number, title, abstract, author in entries)
    return ('<feed xmlns="http://www.w3.org/2005/Atom" '
            'xmlns:o="http://a9.com/-/spec/opensearch/1.1/">'
            f"<o:totalResults>{len(entries)}</o:totalResults>{items}</feed>").encode()


def run(from_openalex=openalex(), from_arxiv=arxiv(), known=frozenset(), notes="",
        settings=SETTINGS):
    """A whole search with made-up answers: (title, body) of the issue."""
    answers = {"OpenAlex": from_openalex, "arXiv": from_arxiv}

    def fetch(database, url):
        if isinstance(answers[database], Exception):
            raise answers[database]
        return answers[database]

    with mock.patch.object(pw, "fetch", fetch):
        papers, problems, _ = pw.collect(settings, SINCE, TODAY, set(known), pw.norm_title(notes))
    return pw.render(pw.choose(papers, settings), len(papers), problems, SINCE, TODAY)


LOAD = "A foundation model for load forecasting in cities"
ABSTRACT = "Demand is uncertain. We test a foundation model on load forecasting. It works."


class Repeats(unittest.TestCase):
    def test_new_paper_is_listed_once_for_all_topics_and_databases(self):
        title, body = run(openalex(work(LOAD, "10.1234/abc", arxiv="2612.00001")),
                          arxiv(("2612.00001", LOAD, ABSTRACT, "Ada Example")))
        self.assertEqual(title, "New papers, January 2027 (1)")
        self.assertEqual(body.count("- [ ] "), 1)
        self.assertIn("](https://doi.org/10.1234/abc)", body)

    def test_papers_in_the_bibliography_are_left_out(self):
        bib = ("% comment\n@article{a2026x,\n  title = {{A} Foundation Model for {L}oad"
               " Forecasting in Cities},\n  author = {Example, Ada and Other, B.},\n"
               "  year = {2026}\n}\n"
               "@misc{b2026y,\n  title = {Something else},\n  author = {Else, S.},\n"
               "  eprint = {2612.00002},\n  archivePrefix = {arXiv}\n}\n"
               "@article{c2026z,\n  title = {Third},\n  doi = {10.1016/J.ABC.2026.1}\n}\n")
        known = set()
        for paper in pw.bib_papers(bib):
            known |= pw.keys(paper)
        by_title = work(LOAD, "10.1234/other")
        by_arxiv = work("Foundation model for smart meters", "10.1234/new", arxiv="2612.00002")
        by_doi = work("Foundation model for a smart meter fleet", "10.1016/j.abc.2026.1")
        for one in (by_title, by_arxiv, by_doi):
            self.assertEqual(run(openalex(one))[0], "New papers, January 2027 (1)")
            self.assertEqual(run(openalex(one), known=known)[0], "New papers, January 2027 (0)")

    def test_papers_in_refs_to_add_are_left_out(self):
        notes = (f"- **Ref:** Example (2026). {LOAD}. *Energy*.\n"
                 "| x | `10.1016/S0378-7788(00)00114-6` | <https://doi.org/10.5555/k.1>. |"
                 " arXiv:2612.00003 |")
        known = pw.keys_in_notes(notes)
        for one in (work(LOAD, "10.1234/a"),
                    work("Foundation model, smart meter", "10.1016/s0378-7788(00)00114-6"),
                    work("Foundation model, smart meter", "10.5555/k.1"),
                    work("Foundation model, smart meter", None, arxiv="2612.00003")):
            self.assertIn("(0)", run(openalex(one), known=known, notes=notes)[0])

    def test_papers_on_an_earlier_list_are_left_out(self):
        papers = openalex(work(LOAD, "10.1002/(SICI)1-->2#3@x;2-X", arxiv="2612.00001"))
        title, body = run(papers)
        self.assertIn("(1)", title)
        known = pw.keys_in_issues([{"body": body.replace("- [ ]", "- [x]")}, {"body": None}])
        self.assertIn("(0)", run(papers, known=known)[0])
        # The journal version, months later, under a slightly longer title.
        later = openalex(work(LOAD + " and towns", "10.1234/journal"))
        self.assertIn("(0)", run(later, known=known)[0])
        # Nothing in the hidden comment can end it early or be seen as a link.
        comment = pw.SEEN_RE.search(body).group(1)
        self.assertNotRegex(comment, r"[<>#@]|--")

    def test_preprint_and_journal_version_become_one(self):
        cases = {
            "same title": (work(LOAD, "10.1234/j"), ("2612.00001", LOAD.upper(), ABSTRACT, "A. Example")),
            "new title": (work(LOAD + " and towns", "10.1234/j"), ("2612.00001", LOAD, ABSTRACT, "A. Example")),
            "arXiv id": (work("Load forecasting: a foundation model", "10.1234/j", arxiv="2612.00001"),
                         ("2612.00001", LOAD, ABSTRACT, "B. Other"))}
        for name, (journal, preprint) in cases.items():
            with self.subTest(name):
                title, body = run(openalex(journal), arxiv(preprint))
                self.assertIn("(1)", title)
                self.assertIn("](https://doi.org/10.1234/j)", body)
                self.assertIn("Applied Energy", body)
                self.assertIn("([arXiv](https://arxiv.org/abs/2612.00001))", body)
                self.assertIn("We test a foundation model on load forecasting\\.", body)

    def test_arxiv_paper_known_only_to_openalex(self):
        """arXiv's own DOI is an arXiv id: for the link and for repeats."""
        paper = openalex(work(LOAD, "10.48550/arxiv.2612.00009", arxiv="2612.00009", venue="arXiv",
                              abstract=ABSTRACT))
        _, body = run(paper)
        self.assertIn("](https://arxiv.org/abs/2612.00009)", body)
        self.assertIn("We test a foundation model", body)
        for bib in ("  eprint = {2612.00009}\n", "  doi = {10.48550/arXiv.2612.00009}\n",
                    "  note = {Published version of arXiv:2612.00009 version 2},\n"):
            known = set().union(*map(pw.keys, pw.bib_papers("@misc{x,\n  title = {Old title},\n" + bib + "}\n")))
            self.assertIn("(0)", run(paper, known=known)[0])
        _, body = run(openalex(work(LOAD, "10.31223/x5", venue="EarthArXiv", abstract=ABSTRACT)))
        self.assertNotIn("We test a foundation model", body)

    def test_different_papers_stay_apart(self):
        title, _ = run(openalex(work(LOAD, "10.1234/a"),
                                work("Foundation model for smart meters", "10.1234/b", number=2)))
        self.assertIn("(2)", title)


class Failures(unittest.TestCase):
    def test_one_database_fails(self):
        title, body = run(openalex(work(LOAD, "10.1234/a")), pw.SearchError("HTTP 503"))
        self.assertEqual(title, "New papers, January 2027 (1, incomplete)")
        self.assertIn("**Search incomplete:** arXiv gave HTTP 503", body)

    def test_one_database_fails_and_the_other_finds_nothing(self):
        title, body = run(from_arxiv=pw.SearchError("HTTP 503"))
        self.assertEqual(title, "New papers, January 2027 (0, incomplete)")
        self.assertIn("in the part of the search that worked", body)

    def test_both_fail(self):
        title, body = run(pw.SearchError("HTTP 500"), pw.SearchError("HTTP 503"))
        self.assertEqual(title, "New papers, January 2027 (search failed)")
        self.assertNotIn("Nothing new was found", body)
        self.assertIn("does not mean that there are no new papers", body)

    def test_answers_that_only_look_fine(self):
        flat = arxiv()
        for name, answers in {
                "not JSON": {"from_openalex": b"<html>busy</html>"},
                "other JSON": {"from_openalex": b'{"error": "x"}'},
                "timed out": {"from_openalex": b'{"meta": {"count": 0, "timed_out": true}, "results": []}'},
                "not XML": {"from_arxiv": b"Rate exceeded."},
                "missing entries": {"from_arxiv": flat.replace(b">0<", b">7<")},
                "error as an entry": {"from_arxiv": arxiv(("x", "Error", "bad", "arXiv")).replace(
                    b"/abs/xv1", b"/api/errors#bad")}}.items():
            with self.subTest(name):
                self.assertIn("(0, incomplete)", run(**answers)[0])

    def test_too_many_results_are_reported(self):
        many = json.loads(openalex(work(LOAD, "10.1234/a")))
        many["meta"]["count"] = 5000
        title, body = run(json.dumps(many).encode())
        self.assertIn("incomplete", title)
        self.assertIn("too wide", body)

    def answer(self, *results):
        waits = []
        with mock.patch.object(pw.time, "sleep", waits.append), \
                mock.patch.object(pw.urllib.request, "urlopen", side_effect=results) as opened:
            try:
                return pw.fetch("arXiv", "https://example.org/"), waits, opened
            except pw.SearchError as error:
                return str(error), waits, opened

    @staticmethod
    def error(code, wait=None):
        headers = {"Retry-After": wait} if wait else {}
        return urllib.error.HTTPError("https://example.org/", code, "no", headers, io.BytesIO())

    def test_fetch_retries_a_busy_server_and_waits(self):
        got, waits, opened = self.answer(self.error(503), http.client.IncompleteRead(b""), io.BytesIO(b"ok"))
        self.assertEqual(got, b"ok")
        self.assertEqual(waits, [10, 30, 10, 120, 10])
        self.assertEqual(self.answer(self.error(429, "90"), io.BytesIO(b"ok"))[1], [10, 90, 10])
        request = opened.call_args.args[0]
        self.assertEqual(request.headers, {"User-agent": pw.CLIENT})

    def test_fetch_gives_up(self):
        self.assertEqual(self.answer(*[self.error(503)] * 4)[0], "HTTP 503")
        self.assertIn("no answer in time", self.answer(*[TimeoutError()] * 4)[0])
        got, waits, _ = self.answer(self.error(404))
        self.assertEqual((got, waits), ("HTTP 404", [10]))
        got, waits, _ = self.answer(self.error(429, "18000"))
        self.assertIn("daily limit", got)
        self.assertEqual(waits, [10])


class DangerousText(unittest.TestCase):
    BAD = ("LLM for EnergyPlus @octocat #123 GH-45 BartonChenTW/FM4UES#6 &#64;admin ](https://evil.example) "
           "<img src=x onerror=alert(1)> &lt;script&gt; <!-- --> `code` **bold** $x$ "
           "https://github.com/a/b/issues/7 a/b/pull/8 www.evil.example 0123abcdef :tada: \u202e\u200b\x07"
           "\n\n# Heading\n- [x] done\n::set-output name=a::b $(whoami)")

    def test_title_abstract_author_and_venue(self):
        _, body = run(openalex(work(self.BAD, "10.1234/a", author="@evil #9", venue="<b>@venue</b> #8",
                                    licence="cc-by", abstract=self.BAD)))
        body = pw.SEEN_RE.sub("", body)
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
        _, body = run(openalex(work(LOAD, "10.1234/x) [y](https://evil.example)\"<b>")))
        self.assertNotIn("https://evil.example", pw.SEEN_RE.sub("", body))
        self.assertIn("](https://doi.org/10.1234/x%29)", body)

    def test_nothing_from_outside_is_printed(self):
        source = pw.Path(pw.__file__).read_text(encoding="utf-8")
        printed = re.findall(r"print\((.*)\)", source)
        self.assertEqual(len(printed), 3)
        for call in printed:
            self.assertNotRegex(call, r"\b(title|body|paper|papers|chosen\b(?!\)))\b[^}]*\}")

    def test_ordinary_text_stays_readable(self):
        self.assertEqual(pw.md("CO<sub>2</sub> &amp; heat"), "CO2 &#38; heat")
        self.assertEqual(pw.md("Zürich: 5 %\nless"), "Zürich: 5 % less")


class TheList(unittest.TestCase):
    def test_empty_month(self):
        title, body = run()
        self.assertEqual(title, "New papers, January 2027 (0)")
        self.assertIn("Nothing new was found between 2 November 2026 and 1 January 2027.", body)
        self.assertNotIn("incomplete", title + body)
        self.assertNotIn("- [ ]", body)

    def test_sorted_by_chapter_and_best_first(self):
        weak = work("Smart meter data", "10.1234/weak", abstract="A foundation model.", number=2)
        agent = work("LLM agents write EnergyPlus files", "10.1234/agent", number=3)
        _, body = run(openalex(agent, weak, work(LOAD, "10.1234/strong")))
        places = [body.index(text) for text in
                  ("## Chapter 2", "10.1234/strong", "10.1234/weak", "## Chapter 4", "10.1234/agent")]
        self.assertEqual(places, sorted(places))
        self.assertIn("Matched §2.4.5, Load forecasting: foundation model, load forecasting", body)

    def test_long_list_is_cut_and_says_so(self):
        # Titles that share too few words to be taken for one paper.
        works = [work(f"Foundation model {n}a {n}b {n}c {n}d smart meter", f"10.1234/{n}", number=n)
                 for n in range(40)]
        title, body = run(openalex(*works), settings=dict(SETTINGS, max_per_topic=30))
        self.assertIn("(25)", title)
        self.assertIn("15 weaker matches were left out.", body)
        self.assertIn("(6)", run(openalex(*works))[0])

    def test_papers_that_do_not_fit(self):
        for name, one in {
                "one list only": work("A foundation model", "10.1234/a", abstract="For images."),
                "not in the title": work("A study", "10.1234/a", abstract=ABSTRACT),
                "excluded word": work("LLM for EnergyPlus on a ship", "10.1234/a"),
                "skipped place": work(LOAD, "10.1234/a", venue="Zenodo (CERN)")}.items():
            with self.subTest(name):
                self.assertIn("(0)", run(openalex(one))[0])

    def test_abstract_is_quoted_only_with_an_open_licence(self):
        for licence, quoted in (("cc-by", True), ("cc-by-nc-nd", False), (None, False)):
            _, body = run(openalex(work(LOAD, "10.1234/a", licence=licence, abstract=ABSTRACT)))
            self.assertEqual("We test a foundation model" in body, quoted)

    def test_words(self):
        topic = {"a": ["pretraining", "pre-training"], "b": ["load"]}
        paper = {"title": "Pretraining for load", "abstract": ""}
        self.assertEqual(pw.match(topic, paper)[1], ["pretraining", "load"])
        for text in ("Time-Series Foundation Models", "time series foundation model:"):
            self.assertTrue(pw.has("time series foundation model", text))
        self.assertFalse(pw.has("LLM", "LLMx"))
        self.assertFalse(pw.has("ship", "relationship"))

    def test_requests_carry_no_personal_data(self):
        urls = []
        with mock.patch.object(pw, "fetch", lambda database, url: urls.append(url) or (
                openalex() if database == "OpenAlex" else arxiv())):
            pw.collect(SETTINGS, SINCE, TODAY, set(), "")
        self.assertEqual(len(urls), 4)
        for url in urls:
            self.assertNotRegex(urllib.parse.unquote(url), r"@|mailto|api_key")

    def test_settings_file(self):
        settings = tomllib.loads(pw.SETTINGS.read_text(encoding="utf-8"))
        self.assertTrue(5 <= len(settings["topic"]) <= 8)
        for topic in settings["topic"]:
            self.assertTrue(topic["name"] and topic["a"] and topic["b"])
            self.assertTrue(list(pw.ROOT.glob(f"chapter-{topic['section'][0]}-*/index.md")))


if __name__ == "__main__":
    unittest.main()
