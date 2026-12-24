"""Search open databases for new papers on the topics of the notes.

Run from anywhere:  python3 scripts/paper_watch.py [--days N] [--earlier FILE]
                                                   [--out DIR]

Writes the text of one GitHub issue: DIR/title.txt and DIR/body.md (default:
paper-watch-out/). It posts nothing and changes no other file.
.github/workflows/paper-watch.yml runs it once a month and opens the issue.

  --days N         how many days to look back (default: look_back_days)
  --earlier FILE   earlier lists, as JSON from
                   `gh issue list --label paper-watch --state all --json body`

The topics and search words are in scripts/paper_watch.toml.

Databases: OpenAlex and arXiv, both without a key. Their terms, read on
24 December 2026:
  - OpenAlex (help.openalex.org/api/authentication/): without a key, $0.10 of
    use a day per network, about 100 searches; one long search per second.
    Data are CC0.
  - arXiv (info.arxiv.org/help/api/tou.html): one request every three seconds,
    one connection. Descriptive metadata, including abstracts, are CC0.
Requests carry a generic client name and this repository's address, and no
personal data.

Titles, names and abstracts come from outside. They are only ever written to
body.md, through md(), which makes them plain text for GitHub. They are never
printed: a line starting with "::" in a workflow's log is a command.

Standard library only (Python 3.11 or later, for tomllib).
"""
import argparse
import datetime as dt
import http.client
import json
import re
import sys
import time
import tomllib
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from html import unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SETTINGS = Path(__file__).with_suffix(".toml")
BIB = ROOT / "references" / "fm-for-ues.bib"
REFS_TO_ADD = ROOT / "refs-to-add.md"

CLIENT = "FM4UES-paper-watch (+https://github.com/BartonChenTW/FM4UES)"
PAUSE = {"OpenAlex": 2, "arXiv": 10}  # seconds before every request
RETRY_WAITS = [30, 120, 300]          # after a timeout, HTTP 429 or 5xx
MAX_WAIT = 600                        # a longer Retry-After counts as failed
PAGE_SIZE = 100
MAX_PAGES = 3
MAX_BODY = 60000                      # GitHub's limit is 65536 characters

OPENALEX_TYPES = "article|preprint|review|conference-paper|book-chapter"
# Abstracts are quoted from arXiv (CC0), and from journals only where the
# paper itself has one of these licences.
OPEN_LICENCES = {"cc-by", "cc-by-sa", "cc-by-nc", "cc-by-nc-sa", "public-domain", "cc0"}


# ---------------------------------------------------------------- plain text

ZWSP = "&#8203;"   # an invisible space: stops GitHub from making links


def clean(text):
    """Text from a database as one line without markup or control characters."""
    text = unescape(str(text or ""))
    text = re.sub(r"</?(?:i|b|em|strong|sub|sup|scp|p|span|title|(?:jats|mml):[\w-]+)\b[^<>]*>",
                  "", text, flags=re.I)
    text = re.sub(r"\s+", " ", text)
    return "".join(c for c in text if unicodedata.category(c)[0] != "C").strip()


def md(text, limit=400):
    """Outside text, made harmless for a GitHub issue."""
    text = clean(text)
    if len(text) > limit:
        text = text[:limit].rsplit(" ", 1)[0] + " […]"
    out = []
    for c in text:
        if c in "&<>$":
            out.append(f"&#{ord(c)};")
        elif c in "\\`*_{}[]()#+-.!|~=\"'^":
            out.append("\\" + c)
        else:
            out.append(c)
    text = "".join(out)
    # GitHub links @name, #123, GH-123, web addresses, owner/repo/issues/1 and
    # commit numbers even when they are escaped, and reads $x$ as a formula. So
    # an invisible space goes inside each of them (on both sides of a $).
    # Checked on 24 December 2026 with GitHub's own renderer
    # (api.github.com/markdown).
    for sign in ("@", "\\#", "/", "&#36;"):
        text = text.replace(sign, sign + ZWSP)
    text = text.replace("&#36;", ZWSP + "&#36;")
    text = re.sub(r"(?i)\b(gh\\-)(?=\d)", r"\1" + ZWSP, text)
    text = re.sub(r"(?i)\b(www)(?=\\\.)", r"\1" + ZWSP, text)
    text = re.sub(r"\b([0-9a-f]{4})(?=[0-9a-f]{3,36}\b)", r"\1" + ZWSP, text)
    return re.sub(r":(?=[\w\\+-]+:)", ":" + ZWSP, text)


def norm_title(text):
    """Lower-case words of a title, without accents, LaTeX or punctuation."""
    text = re.sub(r"\\[a-zA-Z]+\s*|[{}\\]", "", clean(text))
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c)).lower()
    return " ".join(re.findall(r"[^\W_]+", text))


def norm_doi(text):
    m = re.search(r"10\.\d{4,9}/\S+", urllib.parse.unquote(str(text or "")))
    return m.group(0).lower().rstrip(".,;") if m else ""


def norm_arxiv(text):
    m = re.search(r"(?<![\d.])(\d{4}\.\d{4,5}|[a-z-]+(?:\.[A-Z]{2})?/\d{7})(?:v\d+)?(?!\d)",
                  str(text or ""))
    return m.group(1) if m else ""


def identifiers(doi, arxiv):
    """(DOI, arXiv id); arXiv's own DOIs, 10.48550/arXiv.…, count as an id."""
    doi, arxiv = norm_doi(doi), norm_arxiv(arxiv)
    if doi.startswith("10.48550/arxiv."):
        return "", arxiv or norm_arxiv(doi.removeprefix("10.48550/arxiv."))
    return doi, arxiv


def on_arxiv(venue):
    return venue.lower().startswith("arxiv")   # not EarthArXiv


def surname(author):
    author = clean(author)
    last = author.split(",")[0] if "," in author else author.split(" ")[-1]
    return norm_title(last)


def iso(date):
    return date.strftime("%Y-%m-%d")


def day(date):
    return f"{date.day} {date:%B %Y}"


# ------------------------------------------------------------- the databases

class SearchError(Exception):
    pass


def fetch(database, url):
    """One slow, polite request; retried when the server is busy."""
    request = urllib.request.Request(url, headers={"User-Agent": CLIENT})
    for wait in RETRY_WAITS + [None]:
        time.sleep(PAUSE[database])
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                return response.read()
        except urllib.error.HTTPError as error:
            reason = f"HTTP {error.code}"
            if error.code != 429 and error.code < 500:
                raise SearchError(reason)
            asked = error.headers.get("Retry-After") or ""
            if asked.isdigit():
                if int(asked) > MAX_WAIT:
                    raise SearchError(reason + ", its free daily limit for this network is used up"
                                      if error.code == 429 else reason)
                wait = wait and max(wait, int(asked))
        except (OSError, http.client.HTTPException):   # URLError is an OSError
            reason = "no connection or no answer in time"
        if wait is None:
            raise SearchError(reason)
        time.sleep(wait)


def word_lists(topic):
    return [topic[key] for key in ("a", "b", "c") if topic.get(key)]


def any_of(words, prefix=""):
    return "(" + " OR ".join(f'{prefix}"{word}"' for word in words) + ")"


def search_openalex(topic, since, until):
    query = " AND ".join(any_of(words) for words in word_lists(topic))
    for page in range(1, MAX_PAGES + 1):
        raw = fetch("OpenAlex", "https://api.openalex.org/works?" + urllib.parse.urlencode({
            "search.title_and_abstract": query,
            "filter": f"from_publication_date:{iso(since)},"
                      f"to_publication_date:{iso(until + dt.timedelta(days=180))},"
                      f"type:{OPENALEX_TYPES},is_retracted:false",
            "select": "id,doi,title,publication_date,language,primary_location,"
                      "locations,authorships,abstract_inverted_index",
            "per_page": PAGE_SIZE, "page": page}))
        try:
            data = json.loads(raw)
            total = data["meta"]["count"]
            papers = [read_openalex(work) for work in data["results"]]
        except (ValueError, KeyError, TypeError, AttributeError) as error:
            raise SearchError(f"an answer in an unexpected form, {type(error).__name__}")
        if data["meta"].get("timed_out"):
            raise SearchError("only part of the results in time")
        yield from papers
        if page * PAGE_SIZE >= total:
            return
    raise SearchError(f"{total} results, only the first {MAX_PAGES * PAGE_SIZE} were read: "
                      "the search words are too wide")


def read_openalex(work):
    main = work["primary_location"] or {}
    venue = (main.get("source") or {}).get("display_name") or main.get("raw_source_name") or ""
    arxiv = ""
    for place in work["locations"] or []:
        if on_arxiv((place.get("source") or {}).get("display_name") or ""):
            arxiv = arxiv or place.get("landing_page_url") or ""
    doi, arxiv = identifiers(work["doi"], arxiv)
    positions = {n: word for word, places in (work["abstract_inverted_index"] or {}).items()
                 for n in places}
    return {
        "title": clean(work["title"]), "doi": doi, "arxiv": arxiv,
        "openalex": re.sub(r"\D", "", work["id"]), "language": work["language"] or "en",
        "authors": [clean((a.get("author") or {}).get("display_name") or a.get("raw_author_name"))
                    for a in work["authorships"] or []],
        "date": work["publication_date"] or "", "venue": clean(venue),
        "abstract": clean(" ".join(positions[n] for n in sorted(positions))),
        "quotable": on_arxiv(venue) or main.get("license") in OPEN_LICENCES}


ATOM = {"a": "http://www.w3.org/2005/Atom", "x": "http://arxiv.org/schemas/atom",
        "o": "http://a9.com/-/spec/opensearch/1.1/"}


def search_arxiv(topic, since, until):
    query = " AND ".join(any_of(words, "all:") for words in word_lists(topic))
    query += f" AND submittedDate:[{since:%Y%m%d}0000 TO {until:%Y%m%d}2359]"
    for page in range(MAX_PAGES):
        raw = fetch("arXiv", "https://export.arxiv.org/api/query?" + urllib.parse.urlencode({
            "search_query": query, "sortBy": "submittedDate", "sortOrder": "descending",
            "start": page * PAGE_SIZE, "max_results": PAGE_SIZE}))
        try:
            feed = ET.fromstring(raw)
            total = int(feed.findtext("o:totalResults", None, ATOM))
            papers = [read_arxiv(entry) for entry in feed.findall("a:entry", ATOM)]
        except (ET.ParseError, ValueError, TypeError) as error:
            raise SearchError(f"an answer in an unexpected form, {type(error).__name__}")
        # arXiv reports some errors, and now and then a hiccup, as a normal page.
        if len(papers) < min(total - page * PAGE_SIZE, PAGE_SIZE) or \
                any(not paper["arxiv"] for paper in papers):
            raise SearchError("an incomplete answer")
        yield from papers
        if (page + 1) * PAGE_SIZE >= total:
            return
    raise SearchError(f"{total} results, only the first {MAX_PAGES * PAGE_SIZE} were read: "
                      "the search words are too wide")


def read_arxiv(entry):
    def text(tag):
        return clean(entry.findtext(tag, "", ATOM))
    doi, arxiv = identifiers(text("x:doi"), text("a:id").partition("/abs/")[2])
    return {
        "title": text("a:title"), "doi": doi, "arxiv": arxiv, "openalex": "", "language": "en",
        "authors": [clean(name.text) for name in entry.findall("a:author/a:name", ATOM)],
        "date": text("a:published")[:10], "venue": "arXiv",
        "abstract": text("a:summary"), "quotable": True}


DATABASES = {"OpenAlex": search_openalex, "arXiv": search_arxiv}


# ------------------------------------------------------------------ matching

def has(word, text):
    parts = [re.escape(part) for part in re.split(r"[\s-]+", word.strip())]
    return re.search(r"(?<!\w)" + r"[\s\-‐-–]*".join(parts) + r"(?:s|es)?(?!\w)", text, re.I)


def match(topic, paper):
    """(score, matched words), or None if the paper does not fit the topic."""
    title, whole = paper["title"], paper["title"] + " . " + paper["abstract"]
    score, found, in_title = 0, [], False
    for words in word_lists(topic):
        hits = [word for word in words if has(word, whole)]
        title_hits = [word for word in hits if has(word, title)]
        # Some publishers let OpenAlex search an abstract but not pass it on.
        # Then the title must carry the match, and OpenAlex vouches for the rest.
        if not hits and paper["abstract"]:
            return None
        in_title = in_title or bool(title_hits)
        found += title_hits + [word for word in hits if word not in title_hits]
        score += 3 * bool(title_hits) + bool(hits) + 0.25 * min(len(hits), 4)
    if not in_title or any(has(word, whole) for word in topic.get("never", [])):
        return None
    # "pre-training" and "pretraining" are one word here.
    found = {re.sub(r"[\s-]", "", word.lower()): word for word in reversed(found)}
    return score / len(word_lists(topic)), list(reversed(found.values()))


# ------------------------------------------------------------------- repeats

def keys(paper):
    """What a paper is recognised by."""
    title = norm_title(paper["title"])
    first = surname(paper["authors"][0]) if paper["authors"] else ""
    return {kind + value for kind, value in
            (("doi:", paper["doi"]), ("arxiv:", paper["arxiv"]), ("title:", title),
             ("work:", f"{first}|{title}" if first else "")) if value}


def same(one, two):
    """Same identifier or title, or same first author and nearly the same title."""
    if one & two:
        return True
    works = [[key[5:].split("|") for key in side if key.startswith("work:")]
             for side in (one, two)]
    for name_1, title_1 in works[0]:
        for name_2, title_2 in works[1]:
            a, b = set(title_1.split()), set(title_2.split())
            if name_1 == name_2 and len(a & b) >= 0.8 * len(a | b):
                return True
    return False


def merge(papers):
    """One entry per paper: preprint and journal version become one."""
    merged = []
    for paper in papers:
        paper = dict(paper, keys=keys(paper))
        for other in [m for m in merged if same(m["keys"], paper["keys"])]:
            merged.remove(other)
            paper = join(other, paper)
        merged.append(paper)
    return merged


def join(one, two):
    def published(paper):
        return bool(paper["doi"]) and not on_arxiv(paper["venue"])
    first, second = (two, one) if published(two) and not published(one) else (one, two)
    both = dict(first, keys=one["keys"] | two["keys"])
    for field in ("doi", "arxiv", "openalex", "authors", "venue", "date"):
        both[field] = first[field] or second[field]
    # Prefer an abstract that may be quoted.
    source = max((first, second), key=lambda p: (bool(p["abstract"]) and p["quotable"],
                                                 bool(p["abstract"])))
    both["abstract"], both["quotable"] = source["abstract"], source["quotable"]
    return both


def bib_papers(text):
    for entry in re.split(r"(?m)^@", text)[1:]:
        fields = {name.lower(): value.strip(' \n{}",') for name, value in
                  re.findall(r"(?ms)^\s*(\w+)\s*=\s*(.*?)(?=^\s*\w+\s*=|^\}|\Z)", entry)}
        in_text = re.search(r"(?i)arxiv(?:\.org/abs/|:\s*)(\S+)", entry)
        doi, arxiv = identifiers(fields.get("doi"),
                                 fields.get("eprint") or (in_text and in_text.group(1)))
        author = re.split(r"\s+and\s+", fields.get("author", ""))[0]
        yield {"title": fields.get("title", ""), "doi": doi,
               "arxiv": arxiv, "authors": [author] if author else []}


def keys_in_notes(text):
    """Identifiers in a Markdown file such as refs-to-add.md."""
    found = {"doi:" + norm_doi(m) for m in re.findall(r"10\.\d{4,9}/[^\s<>`|]+", text)}
    found |= {"doi:" + key[4:].rstrip(")]*") for key in found}
    return found | {"arxiv:" + m for m in re.findall(r"(?<![\d.])\d{4}\.\d{4,5}(?!\d)", text)}


SEEN_RE = re.compile(r"<!-- paper-watch seen: (\S*) -->")


def seen_comment(papers):
    """Invisible in the issue; read back by the next runs.

    Everything but letters, digits and /.:; is percent-encoded, so nothing in
    it can end the comment."""
    every = sorted(set().union(*(paper["keys"] for paper in papers)))
    return "<!-- paper-watch seen: " + \
        ";".join(urllib.parse.quote(key, safe="/.:").replace("-", "%2D") for key in every) + " -->"


def keys_in_issues(issues):
    return {urllib.parse.unquote(key) for issue in issues
            for listed in SEEN_RE.findall(issue["body"] or "") for key in listed.split(";") if key}


# ------------------------------------------------------------------ the list

def collect(settings, since, until, known, notes_text):
    """(papers that fit and are new, problems, numbers for the log)"""
    fitting, problems, log = [], [], []
    skip = [name.lower() for name in settings.get("skip_sources", [])]
    for database, search in DATABASES.items():
        done, read = 0, 0
        for topic in settings["topic"]:
            try:
                for paper in search(topic, since, until):
                    read += 1
                    fit = match(topic, paper)
                    if fit and paper["language"] == "en" and \
                            not any(name in paper["venue"].lower() for name in skip):
                        fitting.append(dict(paper, fits=[(fit[0], topic["section"], topic["name"], fit[1])]))
                done += 1
            except SearchError as error:
                problems.append((database, topic["name"], str(error)))
                if "too wide" not in str(error):
                    break   # do not press a server that is in trouble
        log.append(f"{database}: {done} of {len(settings['topic'])} searches complete, {read} results")
    fits = {}
    for paper in fitting:
        for key in keys(paper):
            fits.setdefault(key, []).extend(paper["fits"])
    papers = []
    for paper in merge(fitting):
        if same(paper["keys"], known) or \
                (len(norm_title(paper["title"])) > 25 and norm_title(paper["title"]) in notes_text):
            continue
        paper["score"], paper["section"], paper["topic"], paper["words"] = max(
            (fit for key in paper["keys"] for fit in fits.get(key, [])), key=lambda fit: fit[0])
        papers.append(paper)
    log.append(f"{len(papers)} new papers fit a topic")
    return papers, problems, log


def choose(papers, settings):
    """The best papers, at most max_papers and max_per_topic."""
    chosen, per_topic = [], {}
    for paper in sorted(papers, key=lambda p: (p["score"], p["date"]), reverse=True):
        count = per_topic.get(paper["topic"], 0)
        if len(chosen) < settings["max_papers"] and count < settings["max_per_topic"]:
            per_topic[paper["topic"]] = count + 1
            chosen.append(paper)
    return chosen


def quote(paper):
    """One or two sentences of the abstract, unchanged: those with most matches."""
    if not (paper["quotable"] and paper["abstract"]):
        return ""
    text = re.sub(r"^abstract\W*\s", "", paper["abstract"], flags=re.I)
    parts = re.split(r"(?<=[.!?])(?<!e\.g\.)(?<!i\.e\.)(?<!et al\.)(?<!vs\.)\s+(?=[A-Z])", text)
    best = max(range(len(parts)), key=lambda n: (
        sum(bool(has(word, parts[n])) for word in paper["words"])
        + 1.5 * bool(re.search(r"\b(we|this (paper|study|work|article))\b", parts[n], re.I)), -n))
    text = parts[best]
    if len(text) < 160 and best + 1 < len(parts) and len(text + parts[best + 1]) < 400:
        text += " " + parts[best + 1]
    return text


def chapter_title(number):
    for path in ROOT.glob(f"chapter-{number}-*/index.md"):
        found = re.search(r"(?m)^title:\s*(.+)$", path.read_text(encoding="utf-8"))
        if found:
            return found.group(1).strip("\"' ")
    return f"Chapter {number}"


def render_paper(paper, with_quote=True):
    if paper["doi"]:
        url = "https://doi.org/" + urllib.parse.quote(paper["doi"], safe="/.:;-")
    elif paper["arxiv"]:
        url = "https://arxiv.org/abs/" + paper["arxiv"]
    else:
        url = "https://openalex.org/W" + paper["openalex"]
    authors = ", ".join(md(name, 60) for name in paper["authors"][:3]) or "Authors not given"
    if len(paper["authors"]) > 3:
        authors += " et al."
    where = f"*{md(paper['venue'], 120)}*" if paper["venue"] else "place of publication not given"
    if paper["doi"] and paper["arxiv"]:
        where += f" ([arXiv](https://arxiv.org/abs/{paper['arxiv']}))"
    lines = [f"- [ ] **[{md(paper['title'], 300)}]({url})**",
             f"  {authors} ({paper['date'][:4] or 'no year'}), {where}",
             f"  Matched §{paper['section']}, {paper['topic']}: {', '.join(paper['words'])}"
             + ("" if paper["abstract"] else " (abstract not public)")]
    text = quote(paper) if with_quote else ""
    if text:
        lines.append(f"  > {md(text, 450)}")
    return "\n".join(lines) + "\n"


def render(chosen, total, problems, since, today):
    """(title, body) of the issue."""
    failed = sorted({database for database, _, _ in problems})
    number = str(len(chosen))
    if len(failed) == len(DATABASES) and not chosen:
        number = "search failed"
    elif failed:
        number += ", incomplete"
    title = f"New papers, {today:%B %Y} ({number})"

    lines = [f"**Search incomplete:** {database} gave {reason} (topic “{topic}”). "
             "Papers may be missing.\n" for database, topic, reason in problems]
    period = f"between {day(since)} and {day(today)}"
    if chosen:
        lines.append(f"Papers published {period} that are not yet in the bibliography. "
                     "Tick the ones worth adding; this list changes nothing by itself.\n")
        if total > len(chosen):
            lines.append(f"{total - len(chosen)} more matches were left out. "
                         "They can come up again while they are recent.\n")
    elif len(failed) == len(DATABASES):
        lines.append("No list this time, because the search failed. "
                     "This does not mean that there are no new papers.\n")
    else:
        lines.append(f"Nothing new was found {period}"
                     + (" in the part of the search that worked" if failed else "") + ".\n")

    def body(with_quotes):
        parts = list(lines)
        for number in sorted({paper["section"].split(".")[0] for paper in chosen}):
            parts.append(f"## {chapter_title(number)}\n")
            parts += [render_paper(paper, with_quotes) for paper in chosen
                      if paper["section"].split(".")[0] == number]
        parts.append("---\nData from [OpenAlex](https://openalex.org) (CC0) and "
                     "[arXiv](https://arxiv.org). Thank you to arXiv for use of its open access "
                     "interoperability. Abstracts are quoted only where their licence allows it. "
                     "Change the search words in `scripts/paper_watch.toml`.\n")
        if chosen:
            parts.append(seen_comment(chosen))
        return "\n".join(parts) + "\n"

    text = body(True)
    return title, text if len(text) <= MAX_BODY else body(False)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--days", type=int)
    parser.add_argument("--earlier", type=Path)
    parser.add_argument("--out", type=Path, default=Path("paper-watch-out"))
    args = parser.parse_args()

    settings = tomllib.loads(SETTINGS.read_text(encoding="utf-8"))
    days = args.days if args.days is not None else settings["look_back_days"]
    if not 1 <= days <= 365:
        sys.exit("--days must be between 1 and 365")
    today = dt.datetime.now(dt.timezone.utc).date()
    since = today - dt.timedelta(days=days)

    notes = REFS_TO_ADD.read_text(encoding="utf-8")
    known = keys_in_notes(notes)
    for paper in bib_papers(BIB.read_text(encoding="utf-8")):
        known |= keys(paper)
    earlier = json.loads(args.earlier.read_text(encoding="utf-8")) if args.earlier else []
    known |= keys_in_issues(earlier)
    print(f"Known: {len(known)} identifiers and titles, {len(earlier)} earlier lists")

    papers, problems, log = collect(settings, since, today, known, norm_title(notes))
    chosen = choose(papers, settings)
    title, body = render(chosen, len(papers), problems, since, today)
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "title.txt").write_text(title + "\n", encoding="utf-8", newline="\n")
    (args.out / "body.md").write_text(body, encoding="utf-8", newline="\n")
    print("\n".join(log))
    print(f"{len(chosen)} on the list; {len(problems)} problems. Written to {args.out}")


if __name__ == "__main__":
    main()
