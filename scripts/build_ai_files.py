"""Generate machine-readable copies of the published notes, for use with AI tools.

Run from anywhere:  python3 scripts/build_ai_files.py [--check]

Writes four files. All of them are generated: edit the Markdown pages, not these.

  llms.txt                   An index of every published page, following the
                             llms.txt convention (https://llmstxt.org/).
  ai-index.md                The same index as a site page (ai-index.html), for
                             AI tools whose browsing opens web pages but not
                             plain-text files. The copy-paste prompt points here.
  llms-full.txt              Every published page in reading order, as clean
                             Markdown, each starting with "# Title" and "Source: <URL>".
  data/fm4ues_chunks.jsonl   One JSON object per section (split at ## and ###),
                             for retrieval (RAG). Fields: id, page, section, url, text.

--check writes nothing and exits 1 if any of the files is out of date.

Standard library only. .github/workflows/build-ai-files.yml reruns this on
pull requests and commits the result to the PR branch when it changed.

Cleaning: front matter is dropped (its `title` is kept), Liquid tags and
kramdown attribute lists ({: .fs-9 }, {:toc}) are removed, HTML tags are
stripped to their text, and relative links are made absolute so that a page
or chunk still works when read on its own. Appendices D and E are built by
Liquid loops over _data/models.yml and _data/institutes.yml; those loops are
rendered here as Markdown tables rather than dropped.
"""
import json
import math
import re
import sys
from pathlib import Path
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://bartonchentw.github.io/FM4UES/"
REPO = "https://github.com/BartonChenTW/FM4UES"
RAW = "https://raw.githubusercontent.com/BartonChenTW/FM4UES/main/"

OUT_INDEX = ROOT / "llms.txt"
OUT_HTML_INDEX = ROOT / "ai-index.md"   # built by Jekyll into ai-index.html
OUT_FULL = ROOT / "llms-full.txt"
OUT_CHUNKS = ROOT / "data" / "fm4ues_chunks.jsonl"

# Published content: the home page, every chapter folder, the appendices and
# the references page. Drafts and internal files at the root are not matched
# by these patterns; EXCLUDE is a second guard in case a pattern widens.
PUBLISHED = ["index.md", "chapter-*/*.md", "appendices/*.md", "references/*.md"]
EXCLUDE = {
    "TODO.md", "log.md", "outline.md", "refs-to-add.md", "notes-concept-paper.md",
    "diagram-ideas.md", "CONTRIBUTING.md", "README.md", "ai-index.md",
}
# Root pages listed under llms.txt's "Optional" section (secondary material).
OPTIONAL = {"references/README.md"}

CHUNK_WORDS = 600     # split sections longer than this, on paragraph boundaries
MIN_CHUNK_WORDS = 15  # drop chunks shorter than this

FENCE_RE = re.compile(r"^\s*(```|~~~)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
FOOTNOTE_DEF_RE = re.compile(r"^\[\^([^\]]+)\]:\s?(.*)$")
FOOTNOTE_REF_RE = re.compile(r"\[\^([^\]]+)\](?!:)")
HTML_TAG_RE = re.compile(r"</?[a-zA-Z][a-zA-Z0-9-]*(\s[^>]*)?/?>")


def words(text):
    return len(text.split())


# --------------------------------------------------------------------------
# Reading the site's own config, front matter and data files
# --------------------------------------------------------------------------

def unquote(value):
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] == '"':
        return json.loads(value)
    if len(value) >= 2 and value[0] == value[-1] == "'":
        return value[1:-1].replace("''", "'")
    return value


def read_config():
    """Top-level scalar keys of _config.yml, including folded (>-) blocks."""
    config, block_key, block = {}, None, []
    for line in (ROOT / "_config.yml").read_text(encoding="utf-8").splitlines():
        if block_key:
            if line.startswith("  ") and line.strip():
                block.append(line.strip())
                continue
            config[block_key] = " ".join(block)
            block_key, block = None, []
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*?)\s*$", line)
        if not m:
            continue
        key, value = m.groups()
        if value in (">", ">-", "|", "|-"):
            block_key = key
        elif value and not value.startswith("#"):
            config[key] = unquote(value)
    if block_key:
        config[block_key] = " ".join(block)
    return config


def split_front_matter(text):
    fm = {}
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            for line in text[3:end].splitlines():
                m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*?)\s*$", line)
                if m:
                    fm[m.group(1)] = unquote(m.group(2))
            text = text[end + 4:].lstrip("\n")
    return fm, text


def parse_flow_map(text):
    """A one-line YAML flow mapping: {key: "value", key: "value"}."""
    out = {}
    for m in re.finditer(r'(\w+):\s*("(?:[^"\\]|\\.)*"|[^,}]*)', text.strip()[1:-1]):
        out[m.group(1)] = unquote(m.group(2))
    return out


def load_data_list(name):
    """Read _data/<name>.yml: a list of mappings, as written in this repo.

    Supports only the subset of YAML the two data files use (scalars, a
    nested list of strings or one-line flow mappings). Anything else raises,
    so a format change fails the build loudly instead of being misread.
    """
    path = ROOT / "_data" / f"{name}.yml"
    items, current, list_key = [], None, None
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if m := re.match(r"^- (\w+):\s*(.*)$", line):
            current = {}
            items.append(current)
        elif current is not None and (m := re.match(r"^  (\w+):\s*(.*)$", line)):
            pass
        elif current is not None and list_key and (m := re.match(r"^    - (.*)$", line)):
            value = m.group(1).strip()
            current[list_key].append(parse_flow_map(value) if value.startswith("{") else unquote(value))
            continue
        else:
            raise ValueError(f"{path.name}:{n}: unsupported YAML for this script: {line!r}")
        key, value = m.groups()
        if value.strip():
            current[key] = int(value) if value.strip().isdigit() else unquote(value)
            list_key = None
        else:
            current[key] = []
            list_key = key
    return items


# --------------------------------------------------------------------------
# Pages
# --------------------------------------------------------------------------

class Page:
    def __init__(self, path):
        self.path = path.relative_to(ROOT).as_posix()
        self.fm, self.body = split_front_matter(path.read_text(encoding="utf-8"))
        self.title = self.fm.get("title") or self.path
        self.url = page_url(self.path)
        self.slug = self.path[:-3]
        self.children = []

    @property
    def order(self):
        try:
            return (int(self.fm.get("nav_order", 999)), self.path)
        except ValueError:
            return (999, self.path)


def page_url(path):
    if path == "index.md":
        return SITE
    if path.endswith("/index.md"):
        return SITE + path[: -len("index.md")]
    return SITE + path[:-3] + ".html"


def collect_pages():
    paths = set()
    for pattern in PUBLISHED:
        paths.update(ROOT.glob(pattern))
    pages = [Page(p) for p in paths if p.relative_to(ROOT).as_posix() not in EXCLUDE]
    by_title = {p.title: p for p in pages}
    roots = []
    for p in pages:
        parent = by_title.get(p.fm.get("parent", ""))
        (parent.children if parent else roots).append(p)
    ordered = []

    def walk(page, root):
        page.root = root
        ordered.append(page)
        for child in sorted(page.children, key=lambda c: c.order):
            walk(child, root)

    roots.sort(key=lambda r: r.order)
    for r in roots:
        walk(r, r)
    return roots, ordered


# --------------------------------------------------------------------------
# Liquid: the few constructs the pages use
# --------------------------------------------------------------------------

def md_cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ").strip()


def section_label(page_path, titles):
    """'chapter-1-background/1-3-x.html' -> '§1.3', from the page's title."""
    title = titles.get(page_path.split("#")[0], page_path)
    m = re.match(r"^(\d+(?:\.\d+)*)\s", title)
    return f"§{m.group(1)}" if m else title


def render_models(names):
    models = load_data_list("models")
    out = []
    for family in names["families"]:
        out += [f"## {family}", "", "| Model | Developer | What it is | Links |", "| :--- | :--- | :--- | :--- |"]
        for m in models:
            if m.get("family") != family:
                continue
            name = f"**{m['name']}**"
            if m.get("full_name") and m["full_name"] != m["name"]:
                name += f" ({m['full_name']})"
            dev = m.get("developer", "") + (f", {m['year']}" if m.get("year") else "")
            links = " · ".join(f"[{label}]({m[key]})" for key, label in (("url", "Model"), ("paper", "Paper")) if m.get(key))
            out.append(f"| {md_cell(name)} | {md_cell(dev)} | {md_cell(m.get('description', ''))} | {links} |")
        out.append("")
    return "\n".join(out)


def render_institutes(names, titles):
    institutes = load_data_list("institutes")
    out = []
    for sector, heading in zip(names["sectors"], names["headings"]):
        out += [f"## {heading}", "", "| Institution | Country | Papers | Cited work |", "| :--- | :--- | :--- | :--- |"]
        for i in institutes:
            if i.get("sector") != sector:
                continue
            papers = i.get("papers", [])
            cited = " · ".join(f"{p['label']} ({section_label(p['page'], titles)})" for p in papers)
            out.append(f"| **{md_cell(i['name'])}** | {md_cell(i.get('countries', ''))} | {len(papers)} | {md_cell(cited)} |")
        out.append("")
    return "\n".join(out)


def render_liquid(page, config, titles):
    text = page.body
    lists = {}  # {% assign x = "a|b" | split: "|" %}
    for m in re.finditer(r'\{%-?\s*assign\s+(\w+)\s*=\s*"([^"]*)"\s*\|\s*split:\s*"([^"]*)"\s*-?%\}', text):
        lists[m.group(1)] = m.group(2).split(m.group(3))
    data = {}  # {% assign x = site.data.y | where: "k", "v" %}
    for m in re.finditer(r'\{%-?\s*assign\s+(\w+)\s*=\s*site\.data\.(\w+)\s*\|\s*where:\s*"(\w+)",\s*"([^"]*)"\s*-?%\}', text):
        data[m.group(1)] = [d for d in load_data_list(m.group(2)) if d.get(m.group(3)) == m.group(4)]

    # The data-driven tables: replace the whole outer {% for %} block.
    loop = re.compile(r"^\{% for \w+ in \w+ %\}\n.*?^\{% endfor %\}$", re.S | re.M)
    if loop.search(text):
        if "site.data.models" in text:
            text = loop.sub(lambda _: render_models(lists), text, count=1)
        elif "site.data.institutes" in text:
            text = loop.sub(lambda _: render_institutes(lists, titles), text, count=1)

    def output(m):
        expr = m.group(1).strip()
        if mm := re.fullmatch(r"site\.([\w]+)", expr):
            return str(config.get(mm.group(1), ""))
        if mm := re.fullmatch(r"(site\.data\.)?(\w+)\s*\|\s*size", expr):
            if mm.group(1):
                return str(len(load_data_list(mm.group(2))))
            if mm.group(2) in data:
                return str(len(data[mm.group(2)]))
        return ""

    text = re.sub(r"\{\{-?(.*?)-?\}\}", output, text, flags=re.S)
    text = re.sub(r"\{%-?.*?-?%\}", "", text, flags=re.S)
    return text


# --------------------------------------------------------------------------
# Cleaning Markdown and computing heading anchors
# --------------------------------------------------------------------------

def gfm_anchor(raw, seen):
    """The id kramdown's GFM parser (GitHub Pages' default) gives a heading."""
    base = re.sub(r"[^\w\- \t]", "", raw.lower()).replace(" ", "-").replace("\t", "-")
    count = seen.get(base, -1) + 1
    seen[base] = count
    return f"{base}-{count}" if count else base


def absolutize_links(line, base_url):
    def fix(href):
        if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:|^//", href):
            return href
        path, _, frag = href.partition("#")
        if path.endswith(".md"):
            path = path[:-3] + ".html"
        url = urljoin(base_url, path) if path else base_url
        if url.endswith("/index.html"):
            url = url[: -len("index.html")]
        return url + (f"#{frag}" if frag else "")

    line = re.sub(r'<a\s[^>]*?href="([^"]+)"[^>]*>(.*?)</a>', lambda m: f"[{m.group(2)}]({m.group(1)})", line)
    return re.sub(r"\]\(([^)\s]+)\)", lambda m: f"]({fix(m.group(1))})", line)


def plain(text):
    """Markdown inline text -> plain text (for headings and descriptions)."""
    text = FOOTNOTE_REF_RE.sub("", text)
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"(\*\*|__|\*|`)", "", text)
    return re.sub(r"\s+", " ", text).strip()


def clean(page, config, titles):
    """Return (lines, headings): clean Markdown lines, and for each heading
    line index a (level, plain text, anchor) tuple."""
    text = render_liquid(page, config, titles)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    # Decorative markup (aria-hidden="true": icons, card previews, arrows)
    # carries no content, so it is dropped rather than flattened to text.
    text = re.sub(r'<(div|span|svg)\b[^>]*\baria-hidden="true"[^>]*>.*?</\1>', "", text, flags=re.S)
    src = text.split("\n")
    out, headings, seen, fence, fence_lang = [], {}, {}, None, ""
    for i, line in enumerate(src):
        if m := FENCE_RE.match(line):
            if fence is None:
                fence, fence_lang = m.group(1), line.strip()[3:].strip()
            elif line.strip().startswith(fence):
                fence = None
            out.append(line)
            continue
        if fence is not None:
            if fence_lang == "mermaid":
                line = re.sub(r"<br\s*/?>", "; ", line)
            out.append(line)
            continue
        if re.match(r"^\s*\{:.*\}\s*$", line):           # block IAL, {:toc}
            continue
        if re.match(r"^\s*(1\.|\*|-)\s+TOC\s*$", line):  # TOC placeholder
            continue
        if re.match(r"^\[(← |Back to |Next: )", line):    # prev/next footer
            continue
        if m := HEADING_RE.match(line):
            # Explicit ids: "## Title {#id}" or an IAL "{: #id}" on the next line.
            explicit = re.search(r"\{:?\s*#([\w-]+)[^}]*\}\s*$", m.group(2))
            raw = re.sub(r"\{:?\s*[#.][^}]*\}", "", m.group(2)).strip()
            anchor = gfm_anchor(raw, seen)
            nxt = src[i + 1] if i + 1 < len(src) else ""
            if explicit:
                anchor = explicit.group(1)
            elif mm := re.match(r"^\s*\{:.*?#([\w-]+).*\}\s*$", nxt):
                anchor = mm.group(1)
            line = f"{m.group(1)} {raw}"
            headings[len(out)] = (len(m.group(1)), plain(raw), anchor)
        line = re.sub(r"\{:[^}]*\}", "", line)            # inline IAL
        had_html = HTML_TAG_RE.search(line)
        line = absolutize_links(line, page.url)
        line = re.sub(r"<br\s*/?>", " ", line)
        line = HTML_TAG_RE.sub("", line)
        if had_html:
            # Text left from an indented HTML block must not turn into an
            # indented (code) block in Markdown.
            line = line.lstrip()
        out.append(line.rstrip())

    # Collapse blank runs, drop trailing rules and blanks, and remap headings.
    lines, remap = [], {}
    for idx, line in enumerate(out):
        if not line.strip() and (not lines or not lines[-1].strip()):
            continue
        remap[idx] = len(lines)
        lines.append(line)
    while lines and lines[-1].strip() in ("", "---"):
        lines.pop()
    headings = {remap[k]: v for k, v in headings.items() if k in remap and remap[k] < len(lines)}
    return lines, headings


def sentences(text, minimum=8):
    """The first sentence(s) of text, extended until at least `minimum` words."""
    text = re.sub(r"^\*\*[^*]{1,40}[.:]\*\*\s*", "", text)  # run-in label, e.g. **Scope.**
    text = plain(text)
    out = ""
    start = 0
    for m in re.finditer(r"[.!?][\"”')\]]*(\s+|$)", text):
        before = text[: m.start()].split()[-1].lower() if text[: m.start()].split() else ""
        if before in ("e.g", "i.e", "al", "vs", "cf", "etc", "approx") or re.search(r"(^|[^a-z])\d$", before):
            continue
        out = text[: m.end()].strip()
        start = m.end()
        if words(out) >= minimum:
            return out
    return text if start < len(text) else out


def lead_paragraph(page):
    """The page's lede: the paragraph styled {: .fs-6 ... } in the source."""
    m = re.search(r"\n\n((?:[^\n]+\n)+?)\{:\s*\.fs-6[^}]*\}", "\n\n" + page.body)
    if not m or "{%" in m.group(1) or "{{" in m.group(1):
        return ""
    return sentences(m.group(1).replace("\n", " "))


def first_sentence(lines):
    """The first sentence of the first prose paragraph (not a heading, table,
    list, quote, code block or footnote)."""
    for block in blocks_of(lines):
        s = block[0].strip()
        if (s.startswith(("#", "|", "---", ">", "- ", "* ", "```", "~~~"))
                or re.match(r"^\d+\.\s", s) or FOOTNOTE_DEF_RE.match(s)):
            continue
        text = " ".join(l.strip() for l in block)
        if words(plain(text)) < 8:  # a label or a caption, not a summary
            continue
        return sentences(text)
    return ""


def covers_from_tables(lines, urls):
    """Descriptions from contents tables: | ... | [Page](url) | Covers |."""
    found = {}
    for line in lines:
        if not line.lstrip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 2:
            continue
        for cell in cells[:-1]:
            if m := re.search(r"\[[^\]]+\]\(([^)\s#]+)", cell):
                if m.group(1) in urls and m.group(1) not in found and plain(cells[-1]):
                    found[m.group(1)] = plain(cells[-1])
                break
    return found


# --------------------------------------------------------------------------
# Outputs
# --------------------------------------------------------------------------

def blocks_of(lines):
    """Split lines into paragraph blocks at blank lines outside code fences."""
    blocks, cur, in_fence = [], [], False
    for line in lines:
        if FENCE_RE.match(line):
            in_fence = not in_fence
        if not line.strip() and not in_fence:
            if cur:
                blocks.append(cur)
                cur = []
            continue
        cur.append(line)
    if cur:
        blocks.append(cur)
    out = []
    for b in blocks:  # very long tables split into row groups, header repeated
        is_table = len(b) > 2 and all(l.lstrip().startswith("|") for l in b)
        if is_table and words("\n".join(b)) > CHUNK_WORDS:
            head, rows, group = b[:2], b[2:], []
            for row in rows:
                if group and words("\n".join(group + [row])) > CHUNK_WORDS * 0.75:
                    out.append(head + group)
                    group = []
                group.append(row)
            if group:
                out.append(head + group)
        else:
            out.append(b)
    return out


def split_parts(blocks):
    total = sum(words("\n".join(b)) for b in blocks)
    if total <= CHUNK_WORDS:
        return [blocks]
    target = total / math.ceil(total / CHUNK_WORDS)
    parts, cur, cur_words = [], [], 0
    for b in blocks:
        w = words("\n".join(b))
        if cur and cur_words + w / 2 > target:
            parts.append(cur)
            cur, cur_words = [], 0
        cur.append(b)
        cur_words += w
    if cur:
        parts.append(cur)
    return parts


def chunks_for(page, lines, headings):
    footnotes = {}
    body = []
    for idx, line in enumerate(lines):
        if m := FOOTNOTE_DEF_RE.match(line):
            footnotes[m.group(1)] = m.group(2)
        else:
            body.append((idx, line))

    # Sections at ## and ###; text before the first one is the page intro.
    sections, h2 = [], None
    current = {"section": page.title, "anchor": "", "heading": None, "lines": []}
    for idx, line in body:
        h = headings.get(idx)
        if h and h[0] in (2, 3):
            sections.append(current)
            if h[0] == 2:
                h2 = h[1]
            name = h[1] if h[0] == 2 or not h2 else f"{h2} > {h[1]}"
            current = {"section": name, "anchor": h[2], "heading": line, "lines": [line]}
        else:
            current["lines"].append(line)
    sections.append(current)

    chunks, used = [], set()
    for s in sections:
        parts = split_parts(blocks_of(s["lines"]))
        for k, part in enumerate(parts, 1):
            text = "\n\n".join("\n".join(b) for b in part).strip()
            if k > 1 and s["heading"]:
                text = f"{s['heading']} (continued)\n\n{text}"
            if words(text) < MIN_CHUNK_WORDS:
                continue
            refs = list(dict.fromkeys(FOOTNOTE_REF_RE.findall(text)))
            notes = [f"[^{r}]: {footnotes[r]}" for r in refs if r in footnotes]
            if notes:
                text += "\n\nFootnotes:\n" + "\n".join(notes)
            cid = page.slug + (f"#{s['anchor']}" if s["anchor"] else "") + (f"/{k}" if len(parts) > 1 else "")
            n = 2
            base = cid
            while cid in used:
                cid, n = f"{base}~{n}", n + 1
            used.add(cid)
            chunks.append({
                "id": cid,
                "page": page.title,
                "section": s["section"],
                "url": page.url + (f"#{s['anchor']}" if s["anchor"] else ""),
                "text": text,
            })
    return chunks


def build():
    config = read_config()
    roots, pages = collect_pages()
    titles = {p.url[len(SITE):] or "index.html": p.title for p in pages}
    titles.update({p.path[:-3] + ".html": p.title for p in pages})
    site_title = config.get("title", "Foundation Models for Urban Energy Systems")
    version = f"Version {config.get('notes_version', '?')} ({config.get('notes_version_date', '?')})"

    full, chunks, total_words = [], [], 0
    entries, cleaned = {}, {}
    for page in pages:
        lines, headings = clean(page, config, titles)
        # The page's own H1 is replaced by the uniform "# Title" header.
        first = next((i for i, l in enumerate(lines) if l.strip()), None)
        if first is not None and headings.get(first, (0,))[0] == 1:
            del lines[first]
            headings = {(k - 1 if k > first else k): v for k, v in headings.items() if k != first}
        text = "\n".join(lines).strip()
        total_words += words(text)
        full.append(f"# {page.title}\n\nSource: {page.url}\n\n{text}\n")
        chunks += chunks_for(page, lines, headings)
        cleaned[page.path] = lines

    # One-line descriptions for llms.txt, best source first: front matter,
    # the "Covers" column of the parent's (or the home page's) contents
    # table, the page's lede, its first sentence, then its child pages.
    urls = {p.url for p in pages}
    by_title = {p.title: p for p in pages}
    home = next(p for p in pages if p.path == "index.md")
    for page in pages:
        parent = by_title.get(page.fm.get("parent", ""), home)
        desc = (page.fm.get("description")
                or covers_from_tables(cleaned[parent.path], urls).get(page.url)
                or lead_paragraph(page)
                or first_sentence(cleaned[page.path]))
        if not desc and page.children:
            desc = "Contains " + "; ".join(c.title for c in sorted(page.children, key=lambda c: c.order)) + "."
        entries[page.path] = desc

    header = (
        f"# {site_title}: full text\n\n"
        f"> {config.get('description', '')} {version}.\n\n"
        f"Every published page of {SITE} in reading order, as clean Markdown. "
        f"Generated from the repository ({REPO}) by scripts/build_ai_files.py; "
        f"licensed CC BY 4.0 (see {REPO}/blob/main/LICENSE). "
        f"Each page starts with \"# Title\" and \"Source: <URL>\": cite that URL.\n"
    )
    full_text = header + "\n" + "\n---\n\n".join(full)

    index = [
        f"# {site_title}",
        "",
        f"> {config.get('description', '')} Written for readers who know urban energy systems "
        f"well and machine learning less well, or the reverse. Every claim cites a checkable "
        f"source, but the notes are not peer-reviewed. {version}.",
        "",
        "Each link below is one page of the published notes, in reading order. Open only the "
        "pages a question needs, and cite their URLs. The same text is available as one file "
        f"([llms-full.txt]({SITE}llms-full.txt)) and as section-level chunks for retrieval "
        f"([fm4ues_chunks.jsonl]({RAW}data/fm4ues_chunks.jsonl)). Licensed CC BY 4.0.",
    ]
    optional = []
    for root in roots:
        members = [p for p in pages if p.root is root]
        items = [f"- [{p.title}]({p.url}): {entries[p.path]}".rstrip(": ") for p in members]
        if root.path in OPTIONAL:
            optional += items
        else:
            index += ["", f"## {root.title}", ""] + items
    optional += [
        f"- [Full text]({SITE}llms-full.txt): every page above in one Markdown file",
        f"- [Section chunks]({RAW}data/fm4ues_chunks.jsonl): JSON Lines, one section per line (id, page, section, url, text)",
        f"- [Source repository]({REPO}): Markdown sources, issues and pull requests",
    ]
    index += ["", "## Optional", ""] + optional
    index_text = "\n".join(index) + "\n"
    chunks_text = "".join(json.dumps(c, ensure_ascii=False) + "\n" for c in chunks)

    # The same index as a site page. Some assistants' browsing tools open
    # HTML pages but fail on plain-text files such as llms.txt. {% raw %}
    # keeps Liquid from touching the text; the page is kept out of the
    # sidebar and the site search.
    html_index = (
        "---\n"
        "# Generated by scripts/build_ai_files.py from the published pages. Do not edit.\n"
        "title: AI index\n"
        "nav_exclude: true\n"
        "search_exclude: true\n"
        "---\n"
        "{% raw %}\n"
        + "\n".join(index[:3])
        + "\n\nThis page is the web-page copy of "
        f"[llms.txt]({SITE}llms.txt), for AI tools that open web pages but not plain-text files.\n\n"
        + "\n".join(index[4:])
        + "\n{% endraw %}\n"
    )

    outputs = {OUT_INDEX: index_text, OUT_HTML_INDEX: html_index, OUT_FULL: full_text, OUT_CHUNKS: chunks_text}
    stats = {"pages": len(pages), "chunks": len(chunks), "words": total_words}
    return outputs, stats


def main():
    check = "--check" in sys.argv[1:]
    outputs, stats = build()
    stale = []
    for path, content in outputs.items():
        current = path.read_text(encoding="utf-8") if path.exists() else None
        if current != content:
            stale.append(path.relative_to(ROOT).as_posix())
            if not check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8", newline="\n")
    print(f"{stats['pages']} pages, {stats['chunks']} chunks, {stats['words']:,} words")
    for path, content in outputs.items():
        print(f"  {path.relative_to(ROOT).as_posix()}: {len(content.encode('utf-8')):,} bytes")
    if check:
        if stale:
            print("Out of date: " + ", ".join(stale) + ". Run: python3 scripts/build_ai_files.py")
            sys.exit(1)
        print("All up to date.")
    else:
        print("Updated: " + ", ".join(stale) if stale else "No changes.")


if __name__ == "__main__":
    main()
