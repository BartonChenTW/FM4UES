# Change Log

Key changes to the knowledge base, oldest first (new entries go at the bottom). Private file — excluded from the Jekyll site via `_config.yml`.

Record structural changes, content merges, renamed or moved pages, and decisions. Small typo fixes don't need an entry.

---

## Before 2026-09-11

- `2a3938b` Published the v1.1 textbook as a Jekyll site (just-the-docs theme): Parts I–VII plus Appendices A–C.

## 2026-09-11

- Added private planning files, excluded from the site: `TODO.md` (task list), `outline.md` (proposed new textbook structure, for review), `log.md` (this file).
- `_config.yml`: added an `exclude:` list (`TODO.md`, `outline.md`, `log.md`, `Gemfile`, `Gemfile.lock`, `vendor/`).
- Added `add/FM_for_UES.md` and `add/reference.md`: working notes and references from an earlier conversation, to be merged into the textbook.
- Recorded the repo aim in `TODO.md`: a living knowledge base for UES people to learn about FMs; long-term goal to build an FM for UES.
- Added `LICENSE` (CC BY 4.0 for the written content).
- `_config.yml`: enabled `jekyll-redirect-from` (ready for use once the outline restructure renames pages); excluded `add/` from the build so the working notes and personal-communication references aren't reachable on the published site before merging.
- Added `CONTRIBUTING.md` and `.github/ISSUE_TEMPLATE/` (error report, reference suggestion, section proposal) to support outside contributions.
- Added `references/fm-for-ues.bib`: starter BibTeX bibliography (~16 entries) for Zotero import, seeded from confirmed-metadata entries in `add/reference.md` §1–4 and `11-references.md`. Citation keys follow `firstauthorYEARshortname`, matching the planned footnote-citation convention. Added `references/README.md` explaining import and how to contribute entries; excluded the `.bib` itself from the site build but kept the README as a page.
- Claude's setup suggestions from the prior session (LICENSE, redirects, CONTRIBUTING, `add/` exclusion, references folder) are now implemented; marked done in `TODO.md`. Still open: references workflow decision (hand-written footnotes vs. `jekyll-scholar` via GitHub Actions), and the outline restructure itself (blocked on Barton's review of `outline.md`).
- Added `_includes/page-status.html`: renders a "Status / Last reviewed" badge from page front matter. Added `status: draft` + `last_reviewed: 2026-09-10` (the v1.1 publish date) and the include call to all 14 chapter/appendix pages (skipped `index.md`, which already has a version/date label).
- Added `.github/workflows/link-check.yml` (lychee, on push/PR to main + weekly) and `.github/lychee.toml`. Internal `chapter-name.html` cross-links are excluded (Jekyll-rendered paths, not real files against raw `.md` source).
- **Found while setting up the link checker:** `add/reference.md` links to `inbox.md` (~20 times) and once to `FM_for_UES.md`, but `inbox.md` doesn't exist in the repo. Logged in `TODO.md`; not fixed yet since it's tied to the still-open `add/` merge decision.

## 2026-09-11 (restructure)

**Full restructure into six Parts, one page per section**, implementing `outline.md` with the amendments agreed in `TODO.md`: split the outline's draft Part 4 into Part 4 (neutral survey of directions) / Part 5 (case study: multi-carrier energy hub FM) / Part 6 (outlook), broadened Part 4 with four new stub directions, and added ML-basics content to Part 2.

**New file layout** (just-the-docs nesting via `parent:` / `has_children:` / `grand_parent:`):

- `part-1-background/` (index + 6 sections, 1.1–1.6) — was `01-the-domain.md` plus new intro material.
- `part-2-fm-foundations/` (index + 12 sections, 2.1–2.8 with 2.4 having 5 sub-children 2.4.1–2.4.5) — was `02-fm-fundamentals.md`, `03-basic-elements.md`, `04-fm-landscape.md`, plus new ML-basics sections 2.6–2.8.
- `part-3-sim-opt/` (index + 8 sections, 3.1–3.8) — was `01-the-domain.md` §2–4, plus new material (3.2 building-simulation data, 3.3 energy-hub formalism, 3.4/3.5 dispatch and design framing, 3.7 schemas) drawn from `add/reference.md` §4–7.
- `part-4-directions/` (index + 13 sections, 4.1–4.10 with 4.9 having 3 sub-children 4.9.1–4.9.3) — was `05-screening.md`, `06/07/08-methods-tierN.md`, `09-building-it.md`, plus four new stub sections (4.1–4.4) and `add/FM_for_UES.md` §3–4 (screening/candidate sub-fields).
- `part-5-case-study/` (index + 8 sections, 5.1–5.8) — entirely new pages built from `add/FM_for_UES.md` §5, §6, §8.2–8.4, §9, §10 (roadmap, representation problem, concrete representation, token schema, physics loss, module decomposition, risks).
- `part-6-outlook/` (index + 2 sections, 6.1–6.2) — was `10-open-gaps.md`, plus a new "how to contribute" page.
- `appendices/` (index + A, B) — was `appendix-a-glossary.md`, `appendix-b-checklist.md`, internal links renumbered throughout.

**Deleted** (fully migrated, verified via a link/content audit before removal): `01-the-domain.md` through `10-open-gaps.md`, `11-references.md` (folded into per-page footnotes + `references/fm-for-ues.bib`; see decision below), `appendix-a-glossary.md`, `appendix-b-checklist.md`, the former Appendix C (moved to private notes, see below), and the entire `add/` directory (`add/FM_for_UES.md`, `add/reference.md`).

**Planning notes separated**: the former Appendix C (an applied example) and `add/FM_for_UES.md` §7 (paper-planning notes) were taken out of the published pages, because project-specific planning isn't public-textbook material.

**Dropped entirely**: `add/reference.md` §8 "Project resources & personal communication" (NEST facility entry and personal-communication citation) and §9 "Notes on using this list in a manuscript" (meta-content about citation practice, judged not worth carrying into the public book — the substance, e.g. arXiv-vs-venue-of-record citation practice, is already reflected in how footnotes were written).

**11-references.md decision**: folded entirely into per-page footnotes plus `references/fm-for-ues.bib`, then deleted, rather than kept as a slimmed "further reading" page. Rationale: with every claim now footnoted at point of use, a separate reference-pointers page would only duplicate the `.bib` (already the machine-readable source of truth) without adding reader value. Added `redirect_from: /11-references.html` on `references/README.md` as the closest surviving destination.

**References**: extended `references/fm-for-ues.bib` from ~16 to ~22 entries, adding confirmed-metadata entries from `add/reference.md` §5–6 (Geidl & Andersson energy-hub papers ×3, MATPOWER, PyPSA, PGLib-OPF, CESAR-P). Entries marked `[to confirm]` in the original source notes (e.g. TimeGPT, Granite TSPulse/FlowState, several `[to confirm]` author/institution fields) were not added, per the no-fabrication rule. Converted all inline claims across every new page to Markdown footnotes keyed to match `.bib` entries, per `CONTRIBUTING.md`'s convention; verified programmatically that every footnote key used in the text has a corresponding `[^key]:` definition, and that `.bib`/footnote key names agree (one mismatch found and fixed: `cesarp2022` → `orehounig2022cesarp`).

**Redirects**: added `redirect_from:` front matter for all 13 old public URLs (`01-the-domain.html` through `10-open-gaps.html`, `11-references.html`, `appendix-a-glossary.html`, `appendix-b-checklist.html`) pointing to wherever the bulk of that page's content landed. The former Appendix C page has no redirect, since its content is now private (a redirect would point to a 404 on the built site).

**Diagrams**: enabled Mermaid via `mermaid: { version: "11.4.1" }` in `_config.yml`. Added diagrams to every Part landing page (1–6 minus 6, appendices — landing pages without a natural "flow" to show were left as lists), the Tier 1→2→3 progression page (§4.9), the roadmap Phase 0→5 flow (§5.1), and the token-schema temporal hierarchy (§5.5) — the two sections flagged in an earlier review as most needing a picture. Per-section illustration for the remaining ~45 pages is logged as open in `TODO.md`.

**`_config.yml`**: removed `add/` from `exclude:` (directory deleted); added the planning-notes file to `exclude:`; added the `mermaid:` block.

**`index.md`** and **`README.md`**: rewritten tables of contents/structure tables to match the six-Part layout; version label bumped to "2.0" to mark the structural break from v1.1.

**`CONTRIBUTING.md`**: updated the glossary link and the front-matter guidance paragraph to describe the new `parent:`/`has_children:`/`status`/`last_reviewed` pattern.

**`.github/lychee.toml`**: broadened the internal-link exclusion regex from a bare-filename pattern (`^[a-zA-Z0-9_-]+\.html(#.*)?$`) to also match relative paths with slashes (`^(?:\.\./)*[a-zA-Z0-9_/-]+\.html(#[^\s)]*)?$`), since cross-Part links now routinely look like `../part-4-directions/4-9-1-methods-tier1.html`.

**Verification performed before considering the restructure complete**: (1) a script-based check that every internal `.html` link in every new page resolves to an actual `.md` file at the linked relative path — zero broken links; (2) a check that every `parent:` front-matter value matches an existing page's `title:` exactly — zero mismatches; (3) a check for duplicate page titles and duplicate `nav_order` values within the same parent group — zero collisions; (4) a check that every footnote key used in text has a matching `[^key]:` definition — zero missing; (5) manual cross-check of the outline's source-mapping table against the new file layout to confirm every old section landed somewhere.

## 2026-09-11 (rename: Part → Chapter)

Renamed the top-level structure from "Part" to "Chapter" at Barton's request: directories `part-1-background/` … `part-6-outlook/` → `chapter-1-background/` … `chapter-6-outlook/`; every `title:`/`parent:`/`grand_parent:` front-matter value and every in-text "Part N" reference (breadcrumbs, cross-links, prose) updated to "Chapter N" across all 55 site pages, `index.md`, `README.md`, `CONTRIBUTING.md`, and `TODO.md`. `_config.yml` and `.github/lychee.toml` comments updated to match.

The planning-notes file's own internal "Part 1"/"Part 2" section labels were deliberately left alone — those are that private document's own structure, unrelated to the book's chapters. `log.md` and `outline.md` entries from before today were left as a historical record rather than rewritten.

Verified before committing: no remaining `part-N-`/`Part N` references outside the two intentionally-untouched files; every `parent:`/`grand_parent:` value matches its target index page's `title:` exactly; no broken internal `.html` links (re-ran the same link-resolution check used after the original restructure).

## 2026-09-11 (attribution + leftover "Part" wording)

Added author/founder attribution at Barton's request, framed as an open, community-editable textbook rather than sole-authored: a credit line on `index.md` ("Started by Barton Chen — open for anyone to contribute", linking to the how-to-contribute page), a paragraph on `README.md`, and an opening-line credit on `CONTRIBUTING.md`. `LICENSE` already said "Barton Chen and contributors" — no change needed there.

While in these files, fixed leftover "Part" wording the previous rename pass missed (its regex only matched `Part <number>`, not bare/plural/lowercase uses): the `## In this part` heading on all six chapter `index.md` files, "this part surveys"/"this part is a case study" in the Chapter 4/5 landing pages, "the operational core of this part" in §4.9's landing page, the Contents table header on `index.md`, and "nested by Part"/"the Part's title" in `README.md`/`CONTRIBUTING.md`. Re-ran the case-insensitive sweep afterward — clean (remaining "part"/"parts" hits are all ordinary English, e.g. "part-load", "network of parts").

**AI-assistance disclosure added**, same three files: `index.md` (a small-print line under the founder credit), `README.md` (a short paragraph), `CONTRIBUTING.md` (a note after the founder-credit paragraph, plus a line that the sourcing standard applies equally to human- and AI-drafted contributions). Names both models actually used in this session, Claude Opus 5 and Claude Sonnet 5 (Anthropic) — the session switched from Opus to Sonnet partway via `/model sonnet`.

## 2026-09-11 (branch protection docs + site link)

Barton turned on branch protection for `main` (require PR before merging, require the `lychee` link-check status check, block force-push/deletion, no bypass even for the owner) via the GitHub UI — I don't have `gh` CLI access in this environment, so this was applied by Barton directly, not by me.

Updated docs to match the new workflow:
- `CONTRIBUTING.md`: new "How changes get in" section explaining the fork → branch → PR flow and that the link-check must pass; added a "Read the book" link at the top.
- `README.md`: added a prominent site link at the top and in the founder-attribution paragraph ("Contributions go through a pull request"); replaced the old placeholder ("once GitHub Pages is enabled... `https://<your-username>.github.io/...`") with the real live URL now that Pages is confirmed working; removed a redundant second copy of the site link; fixed the "Building locally" closing line, which still described Pages as not-yet-enabled.

Site URL used throughout: `https://bartonchentw.github.io/FM-for-Urban-Energy-Systems/` — superseded later the same day when the repo was renamed to `FM4UES`; the current URL is `https://bartonchentw.github.io/FM4UES/`.

## 2026-09-12 (diagram critique + a quick correctness fix)

Barton flagged that the six chapter-landing Mermaid diagrams (added 2026-09-11) aren't very helpful. Added `diagram-ideas.md` (private, excluded from the build): a page-by-page critique — every one of the six is a flowchart of the table of contents (section-number boxes, "comes after" arrows), which duplicates the sidebar nav and the "In this chapter" table rather than showing anything the reader couldn't already see. Proposes concrete replacements per chapter (e.g. Chapter 4's landing diagram → the actual screening funnel/2×2 instead of a TOC; Chapter 5's → promote the bipartite-graph worked example already in §5.4). Flags §5.5's temporal-hierarchy diagram and §5.1's roadmap as the two that already work, as a model for what "good" looks like here.

While reviewing, found and fixed a real bug independent of the redesign question: `chapter-4-directions/index.md`'s diagram used wrong section numbers (`4.9 Screening`, `4.10 Candidate sub-fields`, `4.11 Methods`, `4.12 Building it`) — the actual numbering (confirmed against the page's own "In this chapter" table, right below the diagram) is §4.5–4.7 (screening), §4.8 (candidate sub-fields), §4.9/4.9.1–3 (methods/tiers), §4.10 (building it). Corrected.

Added a TODO item pointing at `diagram-ideas.md`, and excluded that file from the site build.

## 2026-09-13 (light/dark mode toggle)

Barton asked to enable light/dark mode. just-the-docs already ships both color schemes (`assets/css/just-the-docs-light.css`/`-dark.css`, `color_scheme: light|dark` in `_config.yml`) and a `jtd.setTheme(name)` runtime function, but no user-facing toggle button, no click handler, and no persistence across page loads.

Researched the theme's actual mechanism directly rather than assuming (this session had already gotten one Sass convention wrong earlier by assuming instead of checking): fetched the theme's own `assets/js/just-the-docs.js` source and confirmed `jtd.setTheme`/`jtd.getTheme` work by reading/rewriting the `href` of the page's first `[rel="stylesheet"]` link — there's no `data-theme` attribute or CSS custom-property switch involved. Also confirmed, by fetching `_includes/components/sidebar.html` and `components/footer.html` directly, that `nav_footer_custom.html` (the documented include point for this kind of control) renders **twice** on every page — once in the desktop sidebar, once in a `d-md-none` mobile-only footer copy present in the DOM even on desktop. Using `id="..."` there would have caused duplicate-ID bugs; built the toggle with classes and DOM-scoped `querySelector` instead, and guarded the click-listener registration with a `window` flag so the listener (whose script tag also renders twice) doesn't attach twice and double-toggle on click.

Added:
- `_includes/nav_footer_custom.html`: the toggle button (sun/moon SVG icons, inline, no external asset) plus its script — reads/writes `localStorage.theme`, calls `jtd.setTheme`, syncs both DOM copies of the button.
- `_includes/head_custom.html`: a new script block (added before the existing external-links-in-new-tab script already there) that re-applies a saved `localStorage.theme` preference by rewriting the stylesheet `href`, as early as this include runs, so a returning visitor's preference applies before paint rather than flashing the site's default light scheme first. Not perfectly flicker-free without forking the theme's own `head.html` (this include runs after the theme's stylesheet `<link>` tags, confirmed by fetching `head.html`) -- judged not worth it for this.

`_config.yml`'s `color_scheme: light` is unchanged and correct to leave as-is: it sets the build-time default for a first-time visitor; dark is a client-side, opt-in preference on top of that.

**Not verified in this environment** -- no Ruby/Jekyll/browser here, so this could not be built and clicked. What was verified: Liquid/JS bracket balance in both new files, and that the full existing site (footnotes, bib, lychee link check) still passes untouched. The real test is the next Pages build plus Barton clicking the button.

## 2026-09-13 (new §2.9: UES-FM evaluation criteria)

Barton shared a draft (originally from ChatGPT) proposing seven evaluation dimensions for judging UES-specific foundation-model claims — generality, transferability, task generality, physical consistency, data efficiency, uncertainty awareness, computational benefit — plus a benchmark table and a proposed alternative FM definition, and asked whether/where it fits.

Assessment: the seven-dimension framework fills a real gap (§2.1 defines what an FM *is* generically; nothing previously said how to judge whether a *UES* FM proposal is good specifically), but the draft as supplied couldn't go in directly:
- Two of its five references ([2], [4]) were cited with no author list, which this book's own sourcing standard treats as unverified.
- It restated the §2.1 definition and proposed a second, competing "working definition" — redundant with, and in tension with, the one already in the book.
- It assumed a direct line to "the case study in Chapter 5" that didn't exist yet.

Verified all five references before using any of them (Crossref API for the four DOI-based ones, arXiv/search for the specific claims attributed to each):
- Reference [2] ("Foundation models for the electric power grid", Joule 8(12):3245-3258) is exactly the paper already in this book's bib as `hamann2024foundation` -- reused that key rather than adding a duplicate.
- [1] Bommasani et al. 2021 -- already cited in this book (§1.3, §2.1).
- [3] Karniadakis et al. 2021, "Physics-informed machine learning", *Nature Reviews Physics* 3(6):422-440 -- real, confirmed via Crossref.
- [4] Ma, Jiang, Hu & Chen (2025), "A review of physics-informed machine learning for building energy modeling", *Applied Energy* 381:125169 -- real, confirmed via Crossref; also independently verified the specific "physics-informed inputs/loss functions/architectural design/ensemble models" fourfold taxonomy is genuinely this paper's own categorisation (not [3]'s), via a direct search of its abstract, and attributed it correctly to [4] alone rather than to both papers jointly as the draft implied.
- [5] Xu, Hu, Atamturktur, Chen & Wang (2025), "Systematic review on uncertainty quantification in machine learning-based building energy modeling", *Renewable and Sustainable Energy Reviews* 218:115817 -- real, confirmed via Crossref; the "aleatoric and epistemic uncertainty" claim and the "three primary sources: building operations, simulation tools, ML model" detail both independently confirmed via search of the paper's actual findings.

Added, on branch `docs/ues-fm-evaluation-criteria`:
- `chapter-2-fm-foundations/2-9-ues-fm-evaluation-criteria.md`: the seven dimensions, trimmed from the original draft -- no restated FM definition (already in §2.1), no duplicate surrogate/FM contrast (already in §2.8, cross-referenced instead), framed as sharpening the existing definition rather than replacing it. Cross-links out to where this book already touches each dimension (§5.6 physics loss, §3.2 data scarcity, §2.8/§3.4/§3.5 amortisation, Chapter 6 G4 benchmarks gap).
- `chapter-5-case-study/5-8-risks.md` §5.8.3: a new sub-section applying the seven dimensions honestly to this book's own case study -- a table stating plainly which dimensions are demonstrated (none), designed-for-but-undemonstrated (generality, task generality), concretely addressed as a design target (physical consistency, computational benefit), or genuinely unaddressed (data efficiency, uncertainty awareness). This is the "bridge to Chapter 5" the original draft claimed but didn't yet have, since Chapter 5 didn't reference the framework before this change.
- 3 new `.bib` entries (`karniadakis2021piml`, `ma2025piml_bem`, `xu2025uq_bem`); reused `hamann2024foundation` and `bommasani2021opportunities` rather than duplicating.
- Updated `chapter-2-fm-foundations/index.md` (TOC table + diagram) and `2-8-surrogates-vs-fms.md`'s footer nav link for the new §2.9.

Dropped from the original draft: the restated Bommasani definition, the proposed second "working definition" blockquote, and the generic benchmark table (replaced with one specific to this book's actual case study rather than a hypothetical generic one).

Verified locally: footnote ref/def integrity clean site-wide, 77 bib entries (74 -> 77), no duplicate keys, brace-balanced. 0 link-check errors, 127 OK.

## 2026-09-13 (switched log.md to append-at-bottom, oldest-first)

Barton asked why merge conflicts kept recurring across the several parallel branches in flight. Root cause: `log.md` was newest-first, so every branch inserted its new entry at the same "top of file" location. Two branches doing that from the same starting version is a guaranteed textual conflict — Git cannot tell which entry should come first — even though the entries never actually overlap in content. It was not caused by starting a new task before the previous branch merged; it was this file's ordering colliding with working on several branches at once.

Reordered to oldest-first, with new entries appended at the bottom. Two branches appending at the end of a file merge cleanly far more often, since Git only conflicts where both sides touch the same lines, and an append touches only the tail. Updated the file's own intro line to state the convention, so future entries (mine or a contributor's) go to the right place.

Pure reordering — no entry content removed or altered, verified by diffing old and new content sorted, and by word count.

Note on this branch's own history: the first attempt at this reordering was cut from a `main` that predated the §2.9 entry, so once §2.9 merged the branch conflicted across the whole file (one side had rewritten every line's position, the other had inserted a new section at the top). Rather than resolve that hunk-by-hunk, the branch was reset onto current `main` and the reordering redone against the nine-section content — same end state, no conflict.


## 2026-09-13 (Chapter 4 landing: screening 2×2)

Replaced the Chapter 4 landing-page Mermaid diagram. It was a table-of-contents flowchart (section boxes and "comes after" arrows), which duplicates the sidebar nav and the "In this chapter" table on the same page. `diagram-ideas.md` already named this page as the first replacement: the chapter's actual argument is a *screening decision*, which is a 2×2, not a reading-order flowchart.

The new diagram is a Mermaid `quadrantChart` with axes "public-data availability" × "basic-element clarity", placing the five sub-fields already assessed in §4.5 / §4.8:

- Load FM and Grid FM in the mature quadrant (clean basic element + public or physically-simulated data).
- UBEM in the "element exists; generate the data" quadrant (simulator-grounded, privately generable).
- Weather / microclimate in the "data exists; fusion missing" quadrant (HLS / Sentinel / ERA5 abundant, not yet fused with load or grid).
- Multi-carrier hub in the immature quadrant (no clean basic element, essentially no public data) — the reason it is the Chapter 5 case study.

No new claims; a short caption under the chart points at §4.5–4.8 and at the T1–T9 task screen in §4.6/§4.7. `last_reviewed` on the landing page bumped to 2026-09-13.

Uses `quadrantChart`, which needs Mermaid 11 (already pinned as `11.4.1` in `_config.yml`). If GitHub Pages fails to render it, fall back to a labelled 2×2 flowchart — noted in TODO.md.

## 2026-09-13 (fix: Chapter 4 quadrantChart syntax error)

Barton reported a large "Syntax error in text — mermaid version 11.4.1" box on the Chapter 4 landing page, in place of the screening 2×2 added by PR #19.

I had reviewed that PR and said the diagram would render, on the strength of having confirmed `quadrantChart` shipped in Mermaid v10.2.0 (so the repo's 11.4.1 pin covers it). That was the wrong check: the version was never the problem, and I asserted it would render without ever running the block through a parser.

**Root cause: two unquoted semicolons.** In the quadrant grammar (`quadrant.jison`), `";"` returns a `SEMI` token and `eol` is defined as `NEWLINE | SEMI | EOF` — a semicolon terminates a statement. So `quadrant-2 Element exists; generate the data` parsed as `quadrant-2 Element exists`, then failed trying to read `generate the data` as a fresh statement. Same for `quadrant-4 Data exists; fusion missing`.

Verified empirically rather than by inference this time — installed Mermaid 11.4.1 locally and parsed the exact block plus isolated single-character variants:

| Case | Result |
| :--- | :--- |
| Exact block from `main` | FAIL — `Parse error on line 6: ...s; generate the data` |
| Semicolon in a quadrant label, isolated | FAIL — same error |
| Colon in `title`, isolated | PASS (lexer rule `<title>(?!\n\|;\|#)*[^\n]*` does not exclude `:`) |
| Slash in a point name, isolated | PASS (`/` is in the grammar's `PUNCTUATION` class) |
| Fix A — semicolons replaced with dashes | PASS |
| Fix B — quadrant labels wrapped in double quotes | PASS |

So the title colon and the `Weather / microclimate` slash were both innocent; only the semicolons broke it.

Applied **Fix B** (quoting) rather than Fix A (rewording), to preserve the PR author's exact wording. Re-extracted the block from the file on disk after the edit and re-parsed it: PASS.

Also scanned every other Mermaid block in the book for the same bug class — no other block contains a semicolon, and `quadrantChart` is the only non-`flowchart` diagram in use, so this is contained to this one page.

Updated the `TODO.md` note that had said to fall back to a `flowchart` if Pages failed to render the quadrant chart; that advice was based on the wrong diagnosis and is now corrected.

## 2026-09-13 (four energy-domain FM references)

Applied Barton's 14-point editing guideline: add four references, each **tied to a specific claim in the main text** rather than parked in the bibliography. Placement was chosen by topic (Barton's call) rather than by the chapter numbers the guideline listed, so each citation sits where the book already makes the relevant argument.

| Reference | Placed in | Claim it supports |
| :--- | :--- | :--- |
| Arjunan et al. 2026, *EnergyFM* (e-Energy '26) | §2.4.2, new subsection | Domain-specific energy FMs already exist on the demand side; their basic element is a single-carrier meter series, which is exactly what the multi-carrier layer lacks |
| Park et al. 2025, *Energy and Buildings* 348:116446 | §2.9, dimensions 2 and 6 | Zero-shot transfer can fall short off-distribution while fine-tuning recovers much of it — so transferability is measured, not assumed; also that probabilistic forecasting is achievable with FMs |
| Bose et al. 2024, arXiv:2411.14421 | §2.6, scaling laws | Dataset heterogeneity and architecture outweighed parameter count — reframes the planning question as sampling design, not model budget |
| Lin et al. 2024, arXiv:2411.08888 | §6.1, G4 — Benchmarks | Building-scale TSFM benchmarks exist but score only single-modality metered data, so a UES benchmark cannot be assembled by pointing generic FM benchmarks at energy data |

**Fixed a fabricated author field.** The pre-existing `energyfm2026` entry credited the institutions (`{Empa and IBM Research and IISc Bangalore}`) as the author — a placeholder, not real metadata. Crossref gives the actual authors: Arjunan, Srivastava, Kumar, Jati, Ekambaram, Dayama, pages 556–568. Entry corrected and rekeyed to `arjunan2026energyfm` to match the `firstauthorYEARshortname` convention; the old key was uncited anywhere, so nothing dangled. It is now cited for the first time.

**Date discrepancy recorded rather than smoothed over.** Barton's guideline dates Park et al. to 2026; Crossref returns 2025 (online-first, in a 2026-dated issue). The `.bib` entry uses 2025 with a `note` field stating both, so the next person doesn't silently "correct" it in either direction.

Added the guideline's item 13 to `CONTRIBUTING.md`'s references workflow as a standing rule: a reference must be attached to a statement making explicit (1) what the work demonstrated, (2) what limitation remains, (3) how that limitation bears on urban energy systems. The second and third are the ones usually skipped, and are what make a citation load-bearing rather than decorative.

All four references verified against Crossref/arXiv before use. Checked after editing: footnote ref/def integrity on all four edited pages, bib key uniqueness, brace balance (596/596), and DOI/arXiv identifiers matching between `.bib` and footnotes.
## 2026-09-13 (optimisation-learning citations, from a rejected contribution)

Gemini proposed a new §3.6 "Integrating FMs into Dispatch Optimisation". **Not merged**, for three reasons:

1. **Slot collision.** It claimed `nav_order: 6` in Chapter 3, already held by §3.6 The Tool Landscape, which §3.5 and §3.7 both link by filename in their footer nav.
2. **Duplication.** Its three paradigms (end-to-end surrogate / warm-start / differentiable layers) are §4.9.3's existing three families, but without the recommendation, the Big-M MILP pattern, or the retrofit deployment-risk corollary. It also asserted dispatch is a *real-time* bottleneck, which contradicts §3.8 — single runs are affordable, loops are not.
3. **Two bad citations out of six.** Verified every reference: Raissi, Kotary, Amos & Kolter, and Donti et al. all check out exactly. The other two did not.

| Cited as | Reality |
| :--- | :--- |
| Baker (2019), "Learning to Optimize: Accelerating OPF via Data-driven Initialization", *PESGM 2019* | Title and venue invented. Real paper: Baker, "Learning Warm-Start Points for AC Optimal Power Flow", **IEEE MLSP 2019**, `10.1109/mlsp.2019.8918690` — right author, right year, right topic |
| Chatzos et al. (2020), arXiv:2006.11893 | **That ID is "The societal impact of ion beam therapy"** — an unrelated physics paper. Dropped entirely; the real Chatzos work exists but its identifier was not established |

Neither reference list entry carried a DOI, which is where both defects hid. Worth noting the Baker failure mode: plausible title, correct author, true underlying claim — it passes a skim.

**What was harvested.** §4.9.3 recommended warm-starting as the default with *no citation for warm-starting*, and Family 2's "no feasibility guarantees" claim was likewise uncited. Added, each tied to a claim per the CONTRIBUTING rule:

- `kotary2021survey` → Family 2, for the general fast-but-unconstrained trade across combinatorial domains.
- `baker2019warmstart` → Family 3, for the established continuous-AC-OPF warm-start result — **plus what it does not settle**: it warm-starts a continuous problem, while hub design binds on discrete technology/commitment decisions, where a bad predicted binary can send branch-and-bound down a worse tree. Flagged as a tractable open experiment, linked to D4 in §5.7.
- `amos2017optnet` + `donti2017taskbased` → a new "fourth option" paragraph on differentiable optimisation layers, with two caveats the source draft omitted: the formulations are **convex** (so G9's integer decisions remain open) and each forward pass contains a solve (partly giving back the amortisation speedup that motivates surrogates at all).

Contributor guidance this suggests: footnotes not `(Author, Year)` parentheticals, a resolvable DOI/arXiv ID on every reference, and check `nav_order` against the chapter before claiming a slot.

## 2026-09-13 (UES scope reviews in §1.1)

Barton supplied five review papers to ground §1.1's definition of what an urban energy system contains. **All five verified exactly against Crossref** — titles, authors, journals, volumes and pages all matched as supplied, a clean sweep (worth noting against the previous contribution, where two of six citations were defective).

§1.1 previously ran to about twenty lines: a scales table, the multi-carrier definition, and the energy-hub abstraction. It said nothing about distributed resources, autonomy, climate exposure, or the control layer — and a repo-wide search confirmed *none* of "decentralis", "microgrid", "resilien", "smart city" or "sector coupling" appeared anywhere in the book. So this was a genuine gap in the opening definition, not duplication.

Added a new subsection, **"What the boundary contains beyond the hub"**, with four claims rather than a transcription of the source paragraphs:

| Reference | Claim it carries |
| :--- | :--- |
| `sola2020multidomain` | Demand, generation and networks are modelled jointly because isolating them loses the interactions that make the system urban |
| `bishop2024multidomaindata` | The data spans building stock, transport and geography; assembling it is a recognised obstacle, not a preliminary |
| `weinand2020decentralized` | DERs and microgrids give districts varying degrees of energy autonomy — the supply side is no longer just a transmission connection |
| `nik2021climateresilient` | The local climate is a resilience question under extreme events, not merely a weather input |
| `martins2021smartcitytools` | Multi-carrier balancing depends on metering, DSM and automated control |

Per the CONTRIBUTING rule, the subsection closes by stating what each widening **costs**, rather than leaving the references as scope decoration: multi-domain scope means a corpus spanning sources never collected together (§3.2, §3.7); decentralisation means configuration varies between instances, so transfer must cross system designs and not only time (§2.9 dim. 2); climate exposure puts the boundary conditions themselves under uncertainty (§2.9 dim. 6). The closing line ties the breadth back to why the grid bus works as a basic element and a UES equivalent does not (§2.3).

Two date discrepancies recorded rather than silently picked, same as the earlier Park case:

- **Nik et al.** — published online 2020, print issue 2021 (vol. 8, no. 3). Cited as 2021, `note` field records both.
- **Bishop et al.** — supplied as 2023; Crossref gives published-print 2024. Cited as 2024, `note` field records both.

Deliberately did *not* import the "smart city" framing as a section theme — the book otherwise avoids that vocabulary — but kept the Martins reference for the control/DSM layer it actually supports.

`lychee.toml`: excluded the OUP DOI prefix (`10.1093`). `academic.oup.com` returns 403 to automated checkers, the same bot-blocking already handled for Wiley, Science, MDPI, OSTI and ACM; the Nik et al. DOI was verified against Crossref before excluding.

## 2026-09-13 (§2.2 D3/D5 citations, from a mostly-rejected rewrite)

Mistral proposed a full rewrite of §2.2 plus a contribution guideline. **The rewrite was largely rejected; two of its findings were acted on, and its guideline was adopted.**

**The premise was false.** It reported that §2.2 was "truncated (marked with [...])" and "fragmented". A repo-wide search finds no `[...]` anywhere in the book, and §2.2 is 84 lines / ~900 words with 12 working footnotes. The truncation was in its own web scrape of the rendered page, not in the source.

What the rewrite would have cost, had it been merged wholesale:

- **D1** — replaced the four abstract candidates (one timestep / one (configuration, boundary conditions, trajectory) triple / one whole model instance / one modelling decision) with four scale tiers (building / hub / grid segment / district). Shallower, and the scale tiers duplicate the table already in §1.1. The existing four are about *what kind of object* an example is, which is precisely the question §2.3 then adjudicates with a criterion.
- **D2** — dropped four **cited** bullets (GridFM float tokenisation, UniStruct medical codes, Earth-coupling aliasing, Moirai multi-resolution) in favour of an uncited "four dimensions" table. Net loss of four citations.
- **D3/D4** — added plausible but entirely uncited tables, partly duplicating §2.7, which already covers transformers, GNNs and neural operators with primary sources.
- Also: American spelling throughout against the repo's British convention, and the submission itself ended mid-sentence at "Self-supervised".

**Two findings were real, and are what this commit acts on:**

1. **D5 was one sentence** — correctly identified as the thinnest subsection. It is now four sentences with two primary sources. Deliberately *not* a restatement of §4.10.3's six-metric protocol or §2.9 dimension 4: D5's job is the principle (low average error and physical validity are different properties), with the protocol and the criterion cross-linked rather than copied.
2. **D3's "state-space model" was an unreferenced passing mention**, and §2.7 — which D3 points at for detail — does not cover state-space models at all. That cross-reference silently under-delivered on one of the five families D3 names. Now cited, with the 8760-hour seasonal-storage motivation and an explicit statement of what it does *not* solve (multi-carrier coupling is a separate decision from sequence length).

| Reference | Placement | Claim |
| :--- | :--- | :--- |
| `gu2022s4` | D3 | Linear-time sequence processing via a recurrent state rather than pairwise attention |
| `gu2023mamba` | D3 | Selective state spaces make that state input-dependent, recovering much of attention's modelling power |
| `fioretto2020acopf` | D5 | Learned AC-OPF proxies report constraint violations alongside error, and train against the Lagrangian dual so violations are penalised not merely measured |
| `donti2021dc3` | D5 | Completion-and-correction enforces equality constraints by construction and corrects remaining inequality violations through the network |

Both D5 sources are single-carrier power flow with a fixed constraint set, so the text says plainly that they relocate the evaluation burden rather than remove it — a multi-carrier hub adds conversion, storage continuity and discrete on/off decisions, some of them combinatorial.

**One citation honestly incomplete.** Mamba's arXiv comments field is empty, so the venue could not be confirmed from metadata. Cited as a preprint, with a `note` field recording that the venue is unconfirmed, rather than asserting COLM 2024 from memory.

**Guideline adopted.** Mistral's contribution guideline was the strongest part of the submission — better than what `CONTRIBUTING.md` had. Added in condensed form: every identifier must resolve before being cited (with both of this repo's actual fabrication incidents named as the reason), `[citation needed — could not verify]` as an acceptable output, primary sources over surveys, one citation per claim, one kind of change per PR, and a rejected-list in the PR description as a welcome habit.

## 2026-09-14 (merge "what an energy-system model does" into §3.1)

Barton had drafted a "What does an energy-system model actually do?" section on the Chapter 3 **landing page** (uncommitted working-tree change). Reviewed it, and moved it into [§3.1](chapter-3-sim-opt/3-1-taxonomy-of-tasks.md) instead of keeping it on the landing page. Three reasons:

1. **Landing-page uniformity.** Every other chapter landing is one-line intro + diagram + "In this chapter" table, with no body prose. The draft added ~55 lines, making Chapter 3 structurally unlike Chapters 1, 2, 4, 5, 6.
2. **Duplication with Chapter 1.** Checked each claim against Chapter 1. The component list, the building→district→urban scale ladder, and the energy-hub paragraph all restate [§1.1](chapter-1-background/1-1-what-is-ues.md) (which is richer — it has the scale table with typical extents, the coupling matrix, and the four "beyond the hub" items with five review citations). The "learned models are cheaper over loops" point restates [§1.2](chapter-1-background/1-2-fms-in-one-page.md) consequence 2 and [§1.5](chapter-1-background/1-4-why-now-and-how-to-use.md#why-now). These were cut and replaced with a one-sentence back-link to §1.1.
3. **It was doing §3.1's assigned job.** [§1.6](chapter-1-background/1-4-why-now-and-how-to-use.md#scope-and-how-to-use) job #1 assigns "what actually gets modelled… what mathematical object each task is" to Chapter 3. §3.1 previously opened cold on "Each row is a distinct *task*…" with no statement of what a task *is* — the draft's input→output framing is exactly that missing preamble.

**Kept** (genuinely new, not anywhere else in the book): the `system description + external conditions → model → outcomes` mapping; the simulation-vs-optimisation distinction; the "why this framing matters for FMs" argument. Grepped the whole book for the sim/opt distinction — it appears only in §3.4's opening line and §3.5's "structurally different from dispatch", both of which assume the reader already has it. Nothing introduced it, in a chapter titled "Simulation and Optimisation in UES".

**Numbering left alone.** Considered a new §3.1 pushing the others down. Rejected: §3.1 is cross-referenced by number from §3.2, §3.4, §3.6, §4.6, and the T1–T9 task IDs are cited as "T1 in §3.1" across chapters, plus TODO.md and outline.md. Renumbering touches all of that for no reader benefit.

**Two Mermaid diagrams dropped**, and one bug avoided. The draft added a second diagram above the existing TOC flowchart, contradicting [diagram-ideas.md](diagram-ideas.md)'s rule (don't add a diagram the nav + table already conveys) and TODO.md, which lists the Chapter 3 landing flowchart as still-to-be-*replaced*, not added to. The draft diagram also used `C{Simulation\nOR\nOptimisation}`, which renders the literal characters `\n` in Mermaid 11 — traced through an actual 11.4.1 install rather than inferred, since this log records that inferring Mermaid behaviour already produced one wrong call here (the quadrantChart semicolons). Flowchart nodes route `labelHelper` → `createText` → `markdownToHTML`, which converts only real newlines (`/\n */g`); the `replace(/\n|\n/g, "<br />")` that would have handled it lives in `createLabel`, which no flowchart shape calls in v11. Matches the independently reported v11 regression. Correct form is `C{"Simulation<br/>OR<br/>Optimisation"}` if the diagram is ever wanted. Not verified in a browser: jsdom cannot complete a Mermaid render (`getBBox`), so this rests on source-path tracing plus the external report.

**References.** Two new citations, both verified against Crossref: `crawley2008simulation` (Building and Environment 43(4):661–673, DOI 10.1016/j.buildenv.2006.10.027) and `conejo2010decision` (Springer US, ISOR&MS 153, DOI 10.1007/978-1-4419-7421-1). Added to `references/fm-for-ues.bib` (93 → 95 entries; `conejo2010decision` is the file's first `@book`) and written as hyperlinked footnotes in house style — the draft's versions were plain text with `&` in the author lists, against the convention in 120 of the book's 124 footnote definitions. The draft also redefined `ferrando2020ubem` and `geidl2007opf`, already defined in §1.1/§3.1/§3.3; those duplicates are gone with the landing-page revert.

`last_reviewed` on §3.1 bumped to 2026-09-14. Chapter 3 landing page left untouched (the draft was never committed).

## 2026-09-16 (fill in §2.4.3, clean-energy forecasting FMs)

§2.4.3 was a stub: one sentence on multi-modal fusion and patch tokenisation, one citation, nothing else — despite being labelled "(Mature)" and sitting between two substantive siblings. Considered deleting it as irrelevant. Rejected: renewable generation forecasting is the one energy sub-domain besides the grid where domain-pretrained FMs demonstrably work, and [§2.4](chapter-2-fm-foundations/2-4-existing-fms-relevant-to-energy.md) promises the reader a survey "organised by family". Removing it would leave the promise unmet and drop the clearest worked example of [§2.3.1](chapter-2-fm-foundations/2-3-choosing-a-basic-element.md)'s criterion succeeding.

**An error found in the one citation that was there.** `ferdaus2025cleanenergy` was recorded as *Renewable Energy*. Crossref gives *Renewable and Sustainable Energy Reviews* — a different journal. The review has since been published (vol. 226, art. 116452, DOI `10.1016/j.rser.2025.116452`); the arXiv record carries no `journal_ref`, so the venue could not have come from there. Corrected, DOI added, author list expanded from `and others` to all five. Like the fabricated `energyfm2026` author field caught on 2026-09-13, this one surfaced by running an *existing* entry past Crossref rather than while adding a new one — worth doing periodically across the whole `.bib`, not only at insertion time.

**Four primary sources added**, each verified by fetching the arXiv record and matching the title before citing:

| Key | What it demonstrates |
| :--- | :--- |
| `fan2025windfm` | WindFM — 8.1M params, WIND Toolkit (~150B timesteps, 126k sites), SOTA zero-shot, holds on another continent, weights public |
| `huang2026tyanwp` | Tyan-WP — same corpus, static site embedding + power–meteorology fusion, U.S. → U.K. transfer |
| `mishra2025spirit` | SPIRIT — solar cold start, ~70% over prior zero-shot SOTA where the conventional route needs 5+ years of site data |
| `longarini2026coldstart` | 440 PV sites; general covariate-aware TSFMs on *synthetic* histories beat baselines 1.7–2×, insensitive to the generator |

Surveys were kept for the landscape claim only, per CONTRIBUTING; the specific results are all primary.

**The argument the section now carries**, rather than a list of models. Renewable forecasting matured early because a generation site passes all four requirements of §2.3.1 with no convention to argue about — the positive case that §2.3.2's building analysis is the negative of. Three limits then keep it from being read as encouragement for a UES FM: (1) WindFM and Tyan-WP both sit on the same public WIND Toolkit corpus, and the multi-carrier case has neither an agreed element nor a corpus; (2) these models forecast an *exogenous, weather-driven input* — a boundary condition upstream of the hub, not the system, so nothing about conversion, storage state, topology or discrete decisions ([§3.3](chapter-3-sim-opt/3-3-energy-hub-formalism.md)); (3) single-carrier, single-task, short-horizon, which is narrower than the multi-task transfer that separates an FM from a surrogate ([§2.8](chapter-2-fm-foundations/2-1-what-defines-an-fm.md#surrogates-vs-fms)).

The `longarini2026coldstart` finding is the one flagged as most useful here: accuracy tracked *the availability of plausible temporal context*, not the fidelity of whatever generated it — which bears on how much a UES corpus would have to be real versus merely plausible.

**Scope held deliberately.** No claim that a hub FM follows from any of this; §2.4.3 ends by routing the reader to [§4.1](chapter-4-directions/4-1-off-the-shelf-fms.md) (use the forecast off the shelf) and explicitly says that is not a step toward a UES foundation model. Bibliography 93 → 97 entries. `last_reviewed` bumped to 2026-09-16.

**Not verified in a browser.** Footnote rendering and the two new anchor links checked by grep against the target headings, not by a Jekyll build.

## 2026-09-17 (extend §2.8 with the surrogate → FM migration path)

Barton asked whether Kleinebrahm et al.'s *Joule* paper on European grid defection belonged in the surrogate section, and — the better half of the question — how a reader moves from a surrogate to an FM. [§2.8](chapter-2-fm-foundations/2-1-what-defines-an-fm.md#surrogates-vs-fms) said what the *difference* is (the four-row table) but never what to *do* about it. The only route it offered was one clause: "making the same class of model transferable across systems rather than rebuilt for each one" — the destination, not the path.

**New subsection: a four-step path, ordered by when each constraint bites.**

| Step | What changes | Routes to |
| :--- | :--- | :--- |
| 0 | Check the basic element — it can veto everything downstream | §2.3.1, §2.3.2 |
| 1 | Widen training from one system to a population (mostly corpus work) | §2.5, §2.4 |
| 2 | Make the transfer claim and test it on held-out *systems* | §2.9 |
| 3 | Broaden from one task to several | §2.1 |

Step 0 is first on purpose: §2.3.2's negative result for buildings means a surrogate on a failing element cannot be scaled into an FM, so the cheapest check gates the expensive ones. Step 1 is framed as corpus construction rather than modelling, consistent with §2.5 treating the missing corpus as the binding constraint.

**Named the middle ground.** Steps 1–3 are separable, and a model taking only some is not a failed FM. Added *transferable surrogate* (Steps 1–2, not 3) as an honest label, with §2.4.3's renewable models as the worked instance — ~126k sites, genuinely zero-shot, but single-carrier and single-task. This gives the book a word for the category most real work lands in, instead of forcing a binary.

**The Kleinebrahm citation, and what it is *not* used for.** Cited for one claim: work at continental building-stock scale is population-level in the sense Step 1 requires. Deliberately **not** cited as a surrogate, because the method could not be verified — the paper is paywalled and the abstract is absent from Crossref, OpenAlex, Semantic Scholar and Europe PMC. An earlier draft of this passage asserted the study "is not released as a model anyone else can apply" and that "Steps 2 and 3 are simply not attempted"; both were claims about a method the writer had not read, and were cut. The replacement argues the general point instead — *the distinction is the deliverable, not the scale* — which needs no unverifiable detail about this particular paper. Only the title, authors, venue and pagination are asserted, all from Crossref.

**A wrong cross-reference fixed in passing.** §2.8 pointed at [§3.4](chapter-3-sim-opt/3-3-energy-hub-formalism.md#dispatch) for "the break-even arithmetic". §3.4 itself says the arithmetic is developed in §3.5, and [§3.5](chapter-3-sim-opt/3-3-energy-hub-formalism.md#design-and-sizing) is where the `N_train × t_sim < Σ(N_evaluations × t_sim)` inequality actually appears. Repointed.

§2.8 had no footnotes before this; the definitions block is placed in house position, above the closing nav rule. Bibliography 99 → 100. `last_reviewed` bumped to 2026-09-17. All 14 links in the section verified to resolve, both anchors checked against the target headings. Not rendered in a browser.

## 2026-09-17 (repo review: fix 12 dead deep links, source §2.3's zoning claim, spelling drift)

A full-repo content review turned up one real bug, one unsourced load-bearing claim, and minor drift. Fixed those three here; the larger findings are recorded at the bottom for later.

**Twelve dead deep links, invisible to CI.** Every `#gN` link into [§6.1](chapter-6-outlook/6-1-open-gaps.md) was broken: Kramdown derives `g9--representing-a-decision-space-alongside-a-state-space` from `### G9 — …`, so a bare `#g9` never resolved and readers landed at the top of the page instead of the gap. Six links to `#g9`, three to `#g4`, two to `#g6`, one to `#g7`. Fixed by adding explicit IDs (`{#g1}` … `{#g9}`) to the nine headings, which is robust to later rewording — repointing the twelve inbound links instead would have re-broken on the next heading edit.

`lychee` could not have caught these: `.github/lychee.toml` excludes internal `.html` cross-links, because they don't exist as files against the raw Markdown. **A real check needs to run against the built site.** Wrote a standalone anchor checker (Kramdown slug rules + explicit `{#id}` support) and verified it by injecting a deliberate break and confirming it caught it — 70 anchor links across the repo, 0 broken after the fix. Worth wiring into CI; not done here.

**§2.3's zoning claim now has a source.** [§2.3](chapter-2-fm-foundations/2-3-choosing-a-basic-element.md) is the page the home page tells readers to read first, and it carried zero citations across 1,422 words. Most of it is original argument that needs none, but §2.3.2(b) asserts that zoning is a modelling convention rather than a property of the building, qualified as "a reason this field already knows" and "a debate they have lived" — naming a literature without pointing at it.

Added Shin & Haberl's systematic review (*Energy and Buildings* 203:109429, DOI `10.1016/j.enbuild.2019.109429`, verified via Crossref). It is a better fit than expected: the abstract reviews "previous **definitions** of HVAC thermal zoning" — competing definitions are exactly the ambiguity §2.3.1 requires an element not to have — and concludes future research is still needed to produce a well-documented zoning method. That second half independently supports §2.3.3's R3 claim ("blocked by an unsolved problem belonging to the building simulation community rather than the ML one") and [G8](chapter-6-outlook/6-1-open-gaps.md), which made the same claim uncited. Cited in all three places. Bibliography 100 → 101.

**Spelling drift**, four instances, all in body prose rather than citation titles: `tokenization` → `tokenisation` (§5.2, §5.8), `artifact` → `artefact` (§5.8, §6.1). Everything else flagged by the sweep was inside a citation title, where the original spelling is correct and was left alone.

### Findings not acted on

- **[§2.5](chapter-2-fm-foundations/2-4-existing-fms-relevant-to-energy.md#what-does-not-exist-yet) is the weakest load-bearing page in the book.** 176 words, six negative existence claims, no citations and no dates — and Chapters 4, 5 and 6 all rest on it. Negative claims age silently and cannot be checked without a stated method. §1.3 does this properly (Scopus terms + date + citation); §2.5 has no equivalent. Both core claims were spot-checked against arXiv on 2026-09-17 and still hold — no FM for multi-carrier operation or energy hubs — so the premise is sound and only the support is missing. Needs a search-methodology line and a nearest-miss citation per bullet.
- **The glossary is one-sided.** 28 terms, roughly 23 ML-side to 5 UES-side, in a book whose stated audience is someone who knows UES well and ML less well *or vice versa*. Missing, with body usage counts: UBEM (21 — the most-used acronym in the book), OPF (16), MILP (14), LP (9), ESDL (8), CIM (6), GNN (6), LLM (5), CHP (4), DH (4), MINLP (3). DINO, SAM and ViT are all defined; UBEM is not.
- **Chapter 4 stubs §4.1–4.4 remain uncited.** One directly fillable: "Systematic Evaluation of TabPFN-TS for Zero-Shot Probabilistic Heat Load Forecasting in District Heating Networks" (arXiv, 2026-08-20) is an off-the-shelf FM applied zero-shot to a UES carrier task — precisely §4.1's subject, covering district heating, which the book discusses but has no FM evidence for. TabPFN-TS is already threaded through §2.4.1 and §2.4.4.
- **Not checked:** whether any *positive* claim has gone stale (§2.4.1's model roster is the likeliest casualty), and anything needing a Jekyll build.

## 2026-09-19 (source §2.5's six negative claims)

First item off last week's "findings not acted on" backlog. [§2.5](chapter-2-fm-foundations/2-4-existing-fms-relevant-to-energy.md#what-does-not-exist-yet) asserted six "no FM exists for X" claims — 176 words, zero citations, zero dates — while Chapters 4, 5 and 6 all build on it being true. A negative claim with no stated search method can't be checked or age-verified; [§1.3](chapter-1-background/1-3-fm-landscape-by-domain.md) already does this correctly (dated Scopus search + citation), so the fix is the same pattern applied here.

**Method.** A dated arXiv title/abstract search per claim, run 19 September 2026 — first attempt silently returned zero hits on every query including a known-good control (`"foundation model" AND "power grid"`, which should and does return 16 results); traced to `export.arxiv.org` 301-redirecting plain `curl` to an empty body. Fixed with `-L` before trusting any result.

Two of the six claims turned up a genuine nearest-miss paper, both new to the bibliography:

- **Multi-carrier operation.** The search returns exactly one paper: TabPFN-TS (an existing general time-series FM) evaluated zero-shot on district-heating load forecasting.[^spoek2026tabpfndh] This is the same paper flagged last week as the direct fill for [§4.1](chapter-4-directions/4-1-off-the-shelf-fms.md)'s stub — cited here for what it is *not*: single-carrier, forecasting-only, no conversion/storage/dispatch. The nearest miss confirms the gap.
- **Representation/interchange format.** Beyond [§3.7](chapter-3-sim-opt/3-4-tools-and-standards.md#schemas-and-standards)'s existing ESDL/CIM treatment, added a June 2026 paper from *within* the multi-energy-systems research community itself — motivated by discussions at ECOS 2025, concluding that standardised case-study description "remains fragmented".[^vallee2026standardizing] Independent confirmation from outside ML that the same gap is felt domain-side.

Two claims were cross-referenced to material the book already has rather than re-cited: the design/planning claim now points at the single-system surrogates in [§4.9.3](chapter-4-directions/4-7-3-methods-tier3.md) (`perera2019mlsurrogate`, `prina2024energyplan` — neither claims cross-system transfer), and the benchmark claim points at [G4](chapter-6-outlook/6-1-open-gaps.md#g4)'s existing `lin2024tsfmbuilding` citation rather than re-running that search.

The basic-element claim needed no citation, only a pointer — [§2.3.2](chapter-2-fm-foundations/2-3-choosing-a-basic-element.md#232-basic-elements-for-buildings)/[§2.3.3](chapter-2-fm-foundations/2-3-choosing-a-basic-element.md#233-representation-strategies-and-testable-predictions) already argue it at length. The decision-space claim is the cleanest of the six: zero results, no near miss to report, cross-referenced to [G9](chapter-6-outlook/6-1-open-gaps.md#g9).

Both new sources verified against arXiv metadata before use (title, full author list, date). Bibliography 101 → 103. `last_reviewed` bumped to 2026-09-19.

[G9](chapter-6-outlook/6-1-open-gaps.md#g9) itself, which §2.5 cross-references, remains uncited on its own page — out of scope for this pass, one section at a time per CONTRIBUTING; flagged, not fixed.

**Not rendered in a browser.** Footnote ref/def integrity and all nine cross-reference targets checked by grep against the file tree and existing anchor precedent elsewhere in the book, not by a Jekyll build. lychee clean (0 errors) — binary re-downloaded this session since the temp path from last week's session no longer existed.

## 2026-09-19 (progress Chapter 4's four stub sections)

Second item off the backlog, following §2.5's sourcing pass earlier the same day. Ran a dated arXiv search per section (all title/abstract, 19 September 2026), each independent of the others.

**§4.1 gets a genuine worked example, with real numbers.** A published evaluation runs TabPFN-TS and Chronos-2 zero-shot on district-heating heat-load forecasting.[^spoek2026tabpfndh] Reported: hourly 24h-ahead forecasting with a 12-week rolling context and ambient temperature as the only covariate is a parsimonious high-performing configuration (longer context does not help); TabPFN-TS reaches CVRMSE 13.06% against Chronos-2's 12.48% but is better calibrated; and — the part most relevant to this book's own concerns — the configuration was validated on a **second, different network**, i.e. transferability actually tested rather than assumed, exactly what [§2.9](chapter-2-fm-foundations/2-8-ues-fm-evaluation-criteria.md) dimension 2 asks for. Flagged the one caveat worth carrying forward: TabPFN-TS pretrains on synthetic data, which side-steps leakage but leaves open whether its prior captures district-heating dynamics specifically.

**§4.2 stays a stub, but a checked one.** The search (ResStock/ComStock + foundation model/pretrained; separately "building stock" + foundation model) returns exactly one relevant result and confirms no stock-level FM has been published. That one result — `bose2024rnnstofm`, already cited elsewhere in this book for its scaling-laws argument — is reused here for a different claim: it isolates dataset heterogeneity as mattering more than parameter count on ComStock-derived data, which bears directly on what a stock-level pretraining corpus would need to contain, even though it is not itself a stock-level model.

**§4.3 gets one category addressed, not the general problem.** A September 2026 platform (BuildOcc) grounds LLM occupant-behaviour agents in the American Time Use Survey rather than a generic default schedule.[^jung2026buildocc] Framed carefully in the text: this replaces *one* of G7's named assumption categories (occupancy schedules) with a checkable one, leaves U-values/discretisation/technology-defaults untouched, and — the point worth stating plainly — grounding an assumption in real population statistics is not the same as verifying it is the right assumption for *this* building. Sharpens G7 one level down rather than resolving it.

**§4.4 finds a closer adjacent-domain precedent than expected, plus an in-domain contrast.** A generative-design framework (graph-learning generator + performance estimator) is validated on **IEEE power-system test cases specifically**, not a generic mechanical benchmark[^wu2022generativeresilience] — closer to this book's subject than "adjacent engineering domain" usually implies, though it optimises for resilience under disruption rather than cost/feasibility, and single-carrier topology is not multi-carrier device selection. Paired with an in-domain example (SolarGAN, synthetic solar-irradiance scenarios for BIPV design)[^zhang2023solargan] that clarifies a distinction worth having explicitly: generating an uncertain *input* to a design process is not the same as generating the *design* itself — the same "agent supplies inputs, tool runs unchanged" line §4.3 already draws for LLM agents, now drawn for generative models too, and used to place both new citations at opposite ends of one spectrum relative to [G9](chapter-6-outlook/6-1-open-gaps.md#g9).

**One near-miss on fabrication, caught before it shipped.** Drafted the Wu & Wang citation with an ASME-typical page/article-number pattern before checking it — the number turned out to match Crossref's actual `article-number` field (031705) once verified, but it was written down before that check, not after. Re-verified from the full Crossref record before leaving it in. The process was wrong even though the guess was right; flagging it here rather than treating a correct guess as equivalent to a checked fact.

**A repeat of the first-search-returns-nothing bug**, same root cause as §2.5's: `export.arxiv.org` 301-redirects plain `curl` to an empty body. Caught immediately this time (a control query was run first) rather than after drafting content on top of false negatives.

New: `jung2026buildocc`, `wu2022generativeresilience`, `zhang2023solargan`. Reused without duplication: `spoek2026tabpfndh` and `bose2024rnnstofm`, both added earlier the same day for §2.5/already in the bibliography respectively. Bibliography 103 → 106.

`lychee.toml`: added an ASME DOI-prefix exclusion (`10.1115`) — `asmedigitalcollection.asme.org` 403s automated checkers same as the six publishers already excluded; the redirect target itself confirms the article (volume/issue/article-number all match). DOI independently verified against Crossref before excluding, not just via the redirect.

`TODO.md`'s stub-sections item updated with a progress note rather than closed — none of the four sections has this book's own benchmark run, which is what "done" would actually require.

Verified: footnote ref/def integrity on all four pages, bib key uniqueness, brace balance (808/808), all cross-reference targets checked to exist (one initial check gave a false "MISSING" for files just confirmed present by direct read — a shell-loop artifact in the verification script itself, not a real error; re-run with a simpler loop and all resolved), lychee clean (0 errors) across all four pages after the ASME exclusion. Not rendered in a browser. lychee binary re-downloaded again this session (the previous session's temp directory no longer exists, as expected for scratch storage).

## 2026-09-23 (PRs #36 and #37 merged: review follow-ups, stub-citations branch)

Recorded here after the fact; neither PR added its own entry, to avoid a `log.md` conflict between the two branches.

**[#36](https://github.com/BartonChenTW/FM4UES/pull/36), review follow-ups.** Two dead `#gN` anchors created by the explicit-ID fix of 2026-09-17 (an explicit `{#g9}` replaces the auto-generated ID, so two links using the long form broke). Doc drift: §2.9 missing from README/index; the homepage's publication-count statistic now names its Scopus source and links to §1.3; §6.2's stub wording; a published page linking to the unbuilt `log.md`. Every footnote name now matches a `.bib` key. Mermaid diagrams follow the reader's light/dark theme (`_includes/mermaid_config.js`). New CI, `site-check.yml`, builds the site with the github-pages gem and checks every internal link and `#anchor` in the built HTML. Nothing checked these before, because `link-check.yml` must exclude internal links. It also fixed a literal `<script>` inside a JS comment, which made lychee's tokenizer skip every link after the sidebar and would have made the new check pass vacuously. Added [`refs-to-add.md`](refs-to-add.md). The new check passed on its first run; one external link (otexts.com, 403 to bots) needed a `lychee.toml` exclusion.

**[#37](https://github.com/BartonChenTW/FM4UES/pull/37), stub citations.** The 2026-09-19 work below (§2.5's six negative claims; §4.1–4.4), merged after updating the branch with #36. Both checks passed.

Branch cleanup the same day: `fix/review-followups`, `docs/2-5-source-negative-claims` and `docs/3-1-what-a-model-computes` deleted. The last had the same change as `f32ba65` on `main` (patch-equivalent, verified line by line), just under a different commit ID.

## 2026-09-24 (source §2.8, §2.3 and §4.10)

The three weakest pages by uncited literature claims per word: §2.8 (1 citation in 1,243 words), §2.3 (1 in 1,272, and the book's "read only one page" page), §4.10 (2 in 947). Chapter 5 (the case-study proposal), §4.5–4.7 (the book's own screening framework) and §6.2 (contributor guidance) also scored low but are not expected to cite heavily, so they were skipped.

**§2.8.** The heading "Why the existing multi-energy surrogate literature is not FM work" characterised that literature without citing it. Now: `ledee2025messurrogate` for the landscape (its related-work review), `aghaeipour2021interactive` as a typical single-system case, and `perera2019mlsurrogate` (reused) as the nearest exception. Its transfer learning adapts a surrogate to new conditions, which is not one model across system configurations. No dedicated review of multi-energy surrogates was found. "Operating cost" became "cost and other objectives" to match Perera's actual objectives (NPV, grid integration).

**§2.3.** Cited the basic element as it exists in current models. Grid buses: `donon2020gns` (bus-level graph solver, robust to topology change on IEEE 9–118-bus cases) and `hamann2024foundation` (reused, labelled as a proposal). Patches: `das2024timesfm` and `nie2023patchtst`, both reused. Cells: `hollmann2025tabpfnv2`, reused. Attribute-list metamodels: `westermann2019surrogate`. The decision-space claim links to §2.5's dated search instead of re-citing.

**§2.4.4, found in passing.** The per-cell design was credited to TabPFN v1; it is v2's. v1's abstract describes samples as a set-valued input, and the Nature paper's architecture text describes the per-cell design. Fixed, and v1 kept for what it did.

**§4.10.** Latin hypercube (`mckay1979lhs`), Sobol sequences (`sobol1967distribution`), deep imbalanced regression for the rare-regime advice (`yang2021dir`), exact MILP encoding of a ReLU network (`fischetti2018milp`), and physics-informed learning under limited data (`karniadakis2021piml`, reused). `lychee.toml` now excludes Taylor & Francis (`10.1080`), which returns 403 to every scripted client.

**Not cited, on purpose.** §4.10's callout that FMs under-represent extremes and so degrade on high-impact events. The closest evidence (Olivetti & Messori 2024, *GMD*) *qualifies* it: data-driven weather models "can also compete" on extremes in most regions, varying by region, event and lead time. Left for the maintainer to judge rather than cited as support. Also unsourced still: §4.10's speedup-before/after-correction pattern, the NRMSE/CV(RMSE) note, and the cross-scale caution.

Method: every new reference's metadata from Crossref (arXiv for `yang2021dir`); every claim written from the abstract (OpenAlex, Semantic Scholar, arXiv, Springer), plus full text where it mattered and was reachable: TabPFN v2 (Nature, open access). Lédée et al. is CC-BY but blocked to scripted access, so it is cited for its abstract only. Bibliography 108 → 116; footnote names 116, all matching. lychee 0 errors on every changed page. Not rendered in a browser.

## 2026-09-29 (new §3.9: building retrofit and whole-life carbon; task T10)

**Why.** Building materials and LCA (embodied carbon) were raised as a possible new section. The book already argued about retrofit — §2.3's decision layer, [G9](chapter-6-outlook/6-1-open-gaps.md#g9), §4.9.3's retrofit corollary, §4.2's "retrofit policy" — but had no page on how retrofit is actually analysed, and embodied carbon appeared only as a field in §5.5's device token and the "LCA" cell of T9. Framed as retrofit analysis with whole-life carbon inside it, rather than a standalone materials/LCA section, so it grounds the existing decision-space argument instead of opening a separate topic. No new chapter: chapters are organised by kind of material, not by sub-domain.

**New page.** [`chapter-3-sim-opt/3-9-retrofit-and-whole-life-carbon.md`](chapter-3-sim-opt/3-5-retrofit-and-whole-life-carbon.md): the task (discrete measure search with T1 in the loop), how it composes with T1/T5/T8/T9, instance-specific constraints; whole-life carbon via EN 15978 modules, with B6 (operational energy) as the seam between this book and LCA; data shapes (LCI databases, national datasets, EPDs, the missing paired corpus); why it matters for FMs. Added as §3.9 so nothing is renumbered.

**Taxonomy.** Added **T10 Retrofit analysis & planning** to §3.1 ("The nine tasks" → "The ten tasks"), plus notes for T9 and T10. Added rather than widening T9: retrofit has its own structure (discrete measure selection), while T9 is post-processing. Updated T1–T9 → T1–T10 in §4.6 and the Chapter 4 landing page.

**Screening.** §4.5: new sub-field row "Retrofit / whole-life carbon" (basic element not yet defined — must carry a decision space) and a sentence in the assessment. §4.6: T10 row, verdict "Promising, representation-blocked". §4.7: paragraph on T10 as the task where the task screen and the representation screen disagree most. §4.8: candidate 5, listed last because it needs both G8 and G9. Chapter 4 landing: point added to the quadrant chart (label checked against the Mermaid 11.4.1 quadrant grammar — `MINUS` is allowed after the first token) and one sentence.

**Cross-links to §3.9** from §2.3 (decision layer), G9 in §6.1, the §4.9.3 retrofit corollary, and §4.2. Chapter 3 landing (diagram, table, "Ten tasks"), §3.8's next-link, README and `index.md` contents tables. Glossary: embodied emissions, EPD, LCA, LCI database, retrofit measure, whole-life carbon.

**References (bib 116 → 124).** `ma2012retrofit`, `asadi2012retrofit`, `wang2018cesar`, `rock2020embodied`, `galimshina2021renovation`, `wernet2016ecoinvent` (all Crossref-verified: title, full author list, venue, volume, pages), `en15978` (EN 15978:2026, via the CEN-CENELEC announcement; SIS confirms it replaces EN 15978:2011), `kbob2026oekobilanz` (Swiss LCA data platform, version 9.0 of 14 July 2026). Claims written from abstracts (OpenAlex / Semantic Scholar) for Röck, Galimshina and CESAR; from abstract summaries via search for Ma, Asadi and ecoinvent (publisher pages blocked scripted access); from the landing pages for EN 15978 and KBOB. **Considered and dropped:** Ibn-Mohammed et al. 2013 (*Energy and Buildings* 66) — same claim as Röck 2020, which is the stronger source (one citation per claim). ISO 14040/14044 not cited: iso.org serves a bot challenge that lychee would fail on, and EN 15978 is the building-level standard anyway.

Verified: footnote ref/def integrity on every page, all footnote names match `.bib` keys, no duplicate keys, braces balanced (966/966), every internal `.html` link and `#anchor` resolves to an existing page/heading; lychee v0.24.2 (musl build — the gnu build needs a newer glibc than this machine has) 0 errors across §3.1, §3.9, Chapter 4 and the glossary. Not built with Jekyll (no Ruby on this machine) and not rendered in a browser — `site-check.yml` will do the build on the PR.

## 2026-09-29 (new §3.10: social dimensions; task T11; §4.3 simulated people)

**Why.** Social aspects of UES and buildings were raised as a possible addition, split into four kinds: (1) people as model inputs, (2) social outcomes, (3) social properties of the FM itself, (4) social science without AI. The maintainer chose (1) and (2). Before this, occupant behaviour was covered (§3.1 T1 note, §4.3 BuildOcc) and "equity, comfort" appeared once, undeveloped, in T9.

**New page.** [`chapter-3-sim-opt/3-10-social-dimensions.md`](chapter-3-sim-opt/3-6-social-dimensions.md): the two roles (inputs vs the population outcomes fall on), anchored on Krumm et al.'s finding that social aspects enter energy models mainly exogenously and only ABMs represent actor heterogeneity; occupant behaviour (brief, cross-linked); technology adoption via ABMs (Austin PV; AgentHomeID's owner types and income quartiles, which is the stock-level form of §3.9's retrofit question); energy poverty and energy justice, with the point that distributional outcomes depend on a normative equity principle; data shapes (surveys, registers, observed adoption, meter data as a social signal, text); why it screens like T8.

**Taxonomy.** Added **T11 Behaviour & adoption modelling** to §3.1 ("ten" → "eleven"); T9 note extended to equity outcomes. Added as its own task because adoption models have a distinct structure (calibrated stochastic simulation of decision rules) and, uniquely among the tasks, no physics simulator for ground truth.

**Screening.** §4.5 row "Behaviour, adoption and social outcomes" and an assessment sentence; §4.6 T11 row, verdict "Weak as an FM target — LLMs as bounded tools instead"; §4.7 paragraph separating T11's S1 failure from T8's and naming validity, not scale, as the open problem; Chapter 4 landing: quadrant point and sentence, T1–T10 → T1–T11. No §4.8 candidate: the screen does not support a new pretrained model here.

**§4.3 extended** with "Beyond occupancy: simulated respondents, adopters and policy agents": silicon samples (Argyle et al.) against their failure modes (Bisbee et al.: averages right, variance and coefficients wrong, prompt- and time-sensitive), then two energy preprints that keep the LLM bounded — LLM-assisted rubrics inside a calibrated PV-adoption ABM, and an LLM policy agent scored on energy-burden metrics whose decoupled validate-and-project design gave 0 grid violations vs 55 under direct control. Tied to G7 and to §4.9.3's retrofit corollary. Stub note updated; one "still to add" bullet.

**Cross-links / other.** §3.9 → §3.10 (adoption rate of measures); §4.8's metadata-conditioned load FM → §3.10 data shapes; Chapter 3 landing (diagram, table, "Eleven tasks"), §3.9 next-link, README, `index.md`. Glossary: agent-based model, energy burden, energy justice, energy poverty, silicon sample.

**References (bib 124 → 135).** `krumm2022social`, `rai2015abm`, `bouzarovski2015energypoverty`, `jenkins2016energyjustice`, `vagero2023justice`, `beckel2014household`, `argyle2023silicon`, `bisbee2024synthetic` (Crossref-verified, full author lists), `ganal2026agenthomeid`, `faiud2026llmabm`, `jadhav2026eqgrid` (arXiv API-verified). `doma2023occupant` reused. Claims written from abstracts: OpenAlex (Bouzarovski, Argyle, Bisbee), Semantic Scholar (Jenkins, Krumm, Vågerö), RePEc/EconPapers (Beckel), arXiv (the three preprints); Rai & Robinson from a search summary of its abstract only (flagged in TODO). **Considered and dropped:** Rai & Henry 2016 (*Nature Climate Change*, ABMs of consumer energy choices) — a perspective making the same point as Rai & Robinson's primary result. **Dated search** (arXiv, 2026-09-29), reported in §3.10: "foundation model" × {energy poverty, energy justice, energy equity} → 0; LLM × {energy poverty, energy justice, energy burden} → 2, 1 relevant (EqGrid); LLM × agent-based × adoption × energy → 1 (Faiud et al.); "foundation model" × occupant behaviour → 0 (not reported on the page).

Verified: footnote integrity on every page, all footnote names match `.bib` keys, no duplicate keys, braces balanced (1058/1058), every internal link and anchor resolves; lychee 0 errors across Chapters 3–4, glossary, README and `index.md`. Not built with Jekyll and not rendered in a browser — `site-check.yml` covers the build on the PR.

## 2026-09-29 (new §4.11: a future ecosystem of UES FMs)

**Why.** Picked up the key TODO item: Chapter 4 surveyed directions one at a time and never said how they fit together; the coupling idea lived only in Chapter 5 (Phase 5 hub ↔ grid, D5 flexibility envelope), §4.8's grid-load bridge, and the private planning notes (planned section "Coupling to adjacent FMs" and an "FM ecosystem" figure).

**New page** [`chapter-4-directions/4-11-ecosystem.md`](chapter-4-directions/4-9-ecosystem.md), placed last in Chapter 4 as its synthesis (after §4.10, so nothing is renumbered). Argument: basic elements differ by layer (§2.3, §2.4), so expect several FMs connected at interfaces rather than one. Contents: component table by layer with element and status ("the ends exist and the middle does not"); a Mermaid diagram of components and what flows between them; three interface types (physical quantities, shared learned representations, language/tool calls) with their trade-offs, anchored on co-simulation as today's practice; the concrete UES interfaces and what stands behind each; three shapes (one multimodal FM — conditional on a shared element, Aurora as the precedent that shows why; a federation coupled by physical quantities — the near-term default; an orchestrating agent — ChemGraph as precedent, G7 as the obstacle), with the book's reading that they are complementary; ecosystem-level needs (interface schema, uncertainty across interfaces, chain-level evaluation, constraint authority, shared data engines). Labelled as the book's own synthesis.

**Dated search** (arXiv, 2026-09-29), reported on the page: "foundation model" × ecosystem × {energy, grid} → 11 results, none on coupling energy-system FMs; "foundation model(s)" × {coupling, interoperab*, composable} × {power system, energy system} → 1, unrelated; "multiple foundation models" × {energy, grid} → 1, unrelated (not reported).

**Wiring.** Chapter 4 landing (table row; pointer sentence), §4.10 next-link, §4.8 grid-load bridge → §4.11, §5.1 Phase 5 → §4.11, README and `index.md` contents, glossary "Co-simulation".

**References (bib 135 → 136).** New: `pham2025chemgraph` (arXiv API; claim from abstract). Reused: `alfalouji2023cosimulation`, and `bodnar2025aurora` (already in the bib for §1.3/§2.2; re-checked on Crossref, claim written from its OpenAlex abstract — a duplicate entry was added by mistake and caught by the key-uniqueness check). **Considered and dropped:** HuggingGPT (Shen et al. 2023, arXiv:2303.17580) as the general "LLM as controller of specialist models" precedent — ChemGraph makes the same point in a physical-science setting with simulators in the loop, which is closer to UES (one citation per claim). No new open gap added: whether the interface problem deserves its own G10 is left to the maintainer (TODO).

Verification as for §3.9/§3.10: footnote integrity, bib keys, braces, internal links and anchors, lychee on changed pages. Mermaid diagram not rendered.

## 2026-10-01 (Granite-GFM and Prithvi-SWIN-L citations, §1.3 and §2.4.5)

**Why.** Closes `refs-to-add.md` item D. The Granite-GFM sentence (land surface temperature, 30 m, hourly, Swin backbone on Prithvi-SWIN-L) was cited to `szwarcman2024prithvieo2`, the Prithvi-EO-2.0 paper. That paper does not describe the Granite model: Prithvi-EO-2.0 is a ViT released in December 2024, and the Granite LST model (v1, May 2024) builds on Prithvi-SWIN-L. §2.4.5 also said that Prithvi-EO-2.0 "underlies" Granite-GFM, which was wrong.

**Changes.** §1.3: the Granite-GFM table row and sentence now cite `bhamjee2024granitelst`, and Prithvi-SWIN-L cites `jakubik2023prithvi`. The `szwarcman2024prithvieo2` footnote is no longer used there and was removed. §2.4.5: the sentence was split. Prithvi-EO-2.0 keeps `szwarcman2024prithvieo2`, and Granite-GFM is now attributed to Prithvi-SWIN-L with the same two citations as §1.3.

**References (bib 136 → 137).** New: `bhamjee2024granitelst`, the IBM Hugging Face model card (authors, release date and licence taken from the card). No paper was found for the 30 m, hourly model itself, so the model card is the primary source, following the precedent of EnergyBench in §3.2. The card names `jakubik2023prithvi` as the paper for its Prithvi-SWIN-L base model. **Considered and dropped:** Bhamjee et al., IGARSS 2024 ("Detection and characterization of urban heat islands with machine learning"). It covers a different model (1 km, 2 m air temperature, Johannesburg). Kreismann (2025, arXiv:2509.16617) applies the model rather than describing it.

Verified: footnote ref/def integrity on both pages, bib key unique.

## 2026-10-01 (glossary hover definitions; "Multimodality")

**Why.** The §1.4 bullet "Multimodality is becoming the default" used the term without defining it, and the glossary had no entry. Three options were weighed: a plain link to the glossary, kramdown abbreviations (`*[term]: …`, which give only the browser's own title tooltip, don't show on touch devices, and repeat the definition on each page), or a glossary link with a hover box. The hover box was chosen. The definition is written once, in the glossary, and the link still works without the box.

**Changes.**
- Glossary: new row **Multimodality**, linked to Cross-attention, §1.3 and §1.4.
- §1.4: "Multimodality" now links to `a-glossary.html#multimodality`.
- `_includes/footnote-tooltip.html`: the footnote hover box also works for glossary links. On pages with such a link it fetches the glossary once and shows the matching row's definition. Relative links in the definition are made absolute.
- Glossary anchors: every bold term now carries a kramdown span attribute, `**Term**{: #term}`, which renders as `<strong id="term">`. The id is the term in lower case, with every run of other characters turned into `-`. All 41 are unique. The first version made the ids in the script instead, and lychee failed on the PR with "Cannot find fragment", because it checks the built HTML without running JavaScript. Ids in the source fix that and need no script on the glossary page. CSS highlights the row whose term is the `:target`.
- `handleShow` now uses `currentTarget`, and the active-reference highlight works for links as well as `<sup>`.
- `CONTRIBUTING.md`: the anchor rule, with an example.

Not tested in a browser: there is no JavaScript runtime on this machine, so the script was only reviewed by reading. Check on the deployed site: hover "Multimodality" in §1.4, and open `a-glossary.html#multimodality` directly.

## 2026-10-01 (version history and per-page history links; version 2.1)

**Why.** Barton asked how readers can trace changes to the site's content: book versions, or a revision date on each page. Both are now done, since they answer different questions.

**Per page.** `_includes/page-status.html` now ends with a **Page history** link to the GitHub commit list for that page's source file, built from `page.path` and new `gh_edit_repository` / `gh_edit_branch` settings in `_config.yml`.
- It is automatic, so it can't go stale. The usual way to print a "last modified" date is the `jekyll-last-modified-at` plugin, which the standard GitHub Pages build doesn't allow. Using it would mean moving deployment to an Actions workflow.
- `last_reviewed` stays as it was, set by hand, because it records that someone checked the content, which git can't.
- The badge now renders even on a page with no `status` or `last_reviewed`, since the history link is always there.
- Also turned on just-the-docs' built-in "Edit this page on GitHub" footer link (`gh_edit_link`), which suits a community-edited book.

**Book versions.** New public page `appendices/c-version-history.md` (Appendix C). It gives the numbering rule (major = restructure; minor = new sections, substantial rewrites or site features; corrections are not numbered) and an entry for each version: 2.1 (this release), 2.0 and 1.1.
- 2.1 summarises the private log since 11 September: §2.9, §3.9, §3.10 and §4.11 new; §2.4.3, §2.8, §3.1 and §4.1–4.4 extended; references 54 → 137; site features.
- Version line bumped to 2.1 in `index.md` (now linking to Appendix C) and `README.md`. Appendix C added to the Appendices landing page, the home contents table, the README structure table, and Appendix B's next-link.
- `CONTRIBUTING.md`: new "Versions and releases" section with the release steps.

**Tags and releases.** No tags existed before this.
- `v1.1` → `2a3938b`, the first Jekyll site, 2026-09-10.
- `v2.0` → `3126662`, the last merge on 2026-09-11, so the restructure plus that day's rename and attribution fixes, as the book stood when "Version 2.0 — 11 September 2026" was its label.
- `v2.1` goes on this PR's merge commit, once it merges.
- Appendix C links to the Releases list rather than to each tag, so the PR's link check doesn't fail on `v2.1` before it exists.

## 2026-10-01 (book version in the sidebar)

**Released.** Tagged `v2.1` on the PR #42 merge commit (`50f83cd`) and published its GitHub Release, with notes from Appendix C. The repo now has releases v1.1, v2.0 and v2.1.

**Why.** Barton asked to see the book's version at the top left of the site.

**Changes.**
- `_includes/title.html` overrides the theme's sidebar title to add "Version 2.1" under it, styled in `_sass/custom/custom.scss` (small, 70% opacity, so it works in both colour schemes).
- The version now has one source, `book_version` and `book_version_date` in `_config.yml`. Both the sidebar and the home page label read it.
- `README.md` still states the version as literal text, because GitHub shows that file without Jekyll.
- The release steps in `CONTRIBUTING.md` were updated to match.

## 2026-10-01 (section links show the page title on hover)

**Why.** Barton asked that a link like "§3.4" show the section's title when the pointer is over it.

**Changes** in `_includes/footnote-tooltip.html`. It reuses the footnote and glossary hover box, so all three look and behave the same.
- At build time, Liquid writes every page's URL and front-matter `title` into a JSON block (`fm-page-titles`). No fetch is needed when the page loads.
- Links inside `#main-content` that point to another page of the book show that page's title, e.g. "3.4 Operation / Dispatch Optimisation".
- **Skipped:**
  - links whose text already contains the title (e.g. "Choosing a Basic Element", or the Previous/Next footers)
  - in-page anchors, such as the table of contents
  - footnote markers
  - glossary-term links, which show the definition instead
- The JSON block and the script contain no literal HTML tags, per the lychee warning in `nav_footer_custom.html`. The title text is escaped before it goes into the box.

Not run in a browser: there is no JavaScript runtime here. After deploy, hover "§3.4" in §3.1 and check the JSON block on any page.

## 2026-10-01 (model index and model hover cards; Appendix D)

**Why.** Barton asked that the models named across the book (e.g. "Chronos-2, TimesFM 2.5, Moirai 2.0, TabPFN-TS" in §4.1) show more on hover: full name, developer, a description, and links to the model and its source. The approach follows the glossary hover.

**Changes.**
- **`_data/models.yml`** is the single source, with 39 named models in four families:
  - general time series: 20
  - energy: 6
  - weather and geospatial: 8
  - vision and multimodal: 5

  Every entry has its source URLs and notes.
- **Appendix D — Model Index** (`appendices/d-model-index.md`) renders the data file as one table per family, with an anchor on each model's row.
- **Hover script** (`_includes/footnote-tooltip.html`): a link to a row (`d-model-index.html#chronos-2`) shows a card with name, full name, developer and year, description, and Model and Paper links.
  - The card data is written into a JSON block at build time, trimmed to the fields the card shows, so nothing is fetched.
  - The card is built with DOM calls, so the script holds no literal HTML tags (lychee note).
  - Section-title hovers skip model links.
- **Links in the text:** the first mention of each model on each page links to its row, 101 links over 24 pages.
  - Inserted by a script that skips headings, code and Mermaid blocks, footnote definitions, existing links, the glossary and the version history.
  - Longer names match first, so "Chronos-2" is never read as "Chronos".
  - §2.4.6 (PR #46) is not linked yet, because it is on another branch.
- Wiring: Appendices landing, home contents, README structure table, Appendix C next-link, and `CONTRIBUTING.md` (how to link a model and add an entry).

**How the data was checked.** Two research agents checked the models in parallel against arXiv, Crossref, GitHub and Hugging Face. Developers come from paper affiliations or official pages, and every URL was fetched. Descriptions were then edited for plain language.

**Open issues found while checking** (not fixed here):
- Chronos-2's model card calls it encoder-only, while §1.4 lists it among families that "converged on decoder-only architectures".
- `jakubik2023prithvi`, cited for Prithvi-SWIN-L in §1.3 and §2.4.5 (as IBM's model card does), describes the ViT-based Prithvi-100M and mentions Swin only as future work.
- TimesFM 2.5, TimeGPT-2 and NV-Tesseract (since renamed Kumo-TS) have no paper. Their entries link to the release pages, and the book cites none of them.
- In §1.4, "IBM Granite" most likely means the TTM weights, which are published as granite-timeseries-ttm.

## 2026-10-01 (diagrams: Enlarge and Open in new tab)

**Why.** Barton found the §4.11 ecosystem diagram interesting but too small to read. Mermaid scales every diagram to the width of the text column, so large ones end up with tiny labels.

**Change.** New `_includes/diagram-zoom.html`, included from `head_custom.html`, applies to every Mermaid diagram on the site.
- **Enlarge** (or a click on the diagram) opens a full-window overlay at the drawing's natural size, or 90% of the window width if that is larger. It scrolls both ways, and closes with Escape, the × button or a click on the backdrop. Its background matches the page's light or dark mode.
- **Open in new tab** saves the current drawing as a standalone SVG, which the browser can zoom freely.
- The controls attach through a MutationObserver once the drawing appears, so they also survive the dark-mode re-render.
- The copy keeps the original SVG id, because Mermaid's embedded styles are scoped to it.
- The script has no literal HTML tags, per the lychee note.

Not run in a browser. After deploy, try both buttons on §4.11, and on the Chapter 4 quadrant chart.

## 2026-10-01 (new §2.4.6: load and smart-meter forecasting FMs)

**Why.** Barton pointed out how much work there is on demand forecasting with foundation models, especially from smart-meter data, and asked for a section on it. A check of the book found the topic scattered over six pages with no survey:
- EnergyFM sat under the grid models in §2.4.2.
- §2.4.3 covers generation only.
- §4.5 rated "Load / smart-meter FM" mature without naming any models.

**New page** [`chapter-2-fm-foundations/2-4-6-load-forecasting-fms.md`](chapter-2-fm-foundations/2-4-5-load-forecasting-fms.md), placed after §2.4.5 so nothing is renumbered. Its argument: both routes (load-pretrained models and general TSFMs used zero-shot) use the patch element of §2.3.2(d), which describes the output and not the building. That predicts the pattern the literature shows: zero-shot models do well on aggregated load and unreliably for a single building.
- **Load-pretrained models:** BuildingsBench, EnergyFM, PowerPM, and a natural-gas demand FM.
- **General TSFMs tested on load:** a table of ten evaluations sorted by aggregation level.
- **Reading the evidence:** aggregated load close to solved, with national load mixed; single buildings not solved; covariates the open question.
- **Limits:** forecasts consumption, not the building; mostly electricity; evaluations hard to compare.

**Dated search** (arXiv, 2026-10-01), reported on the page:
- abstracts with "foundation model" × {load forecasting, smart meter, demand forecasting} → 28
- titles with "load forecasting" × abstracts with {foundation model, zero-shot, pretrained} → 15
- "foundation model" × {heat, heating, district heating, gas, cooling} demand → 6
- OpenAlex relevance searches for journal versions.

**Wiring.**
- §2.4 landing list and Chapter 2 contents table; §2.4.5 next-link and §2.5 previous-link.
- §2.4.2: EnergyFM keeps its paragraph, which argues the grid/demand/hub gap, plus a pointer to §2.4.6.
- §4.5: the "Mature" verdict now links to §2.4.6.
- §4.1: the "no equivalent published number for electricity" bullet now points to §2.4.6.
- §3.1: new T3 note, one of the four tasks without one.

**References (bib 137 → 148).**
- New:
  - Crossref-verified journal and proceedings versions: `tu2024powerpm` (NeurIPS 2024), `obermeier2026fets` (*Energy and AI*), `meyer2025household` (*IEEE Access*), `liao2025timegpt` (*Applied Energy*), `park2025buildingtsfm` (*Energy and Buildings*), `mulayim2026bem` (*Data-Centric Engineering*).
  - arXiv API: `zhou2024gasfm`, `hertel2026gridlevels`, `kaas2026lvpeak`, `cheong2026exogenous` (AAAI'26 workshop), `bose2024comstock` (NeurIPS'24 workshop).
- Reused: `emami2023buildingsbench`, `arjunan2026energyfm`, `spoek2026tabpfndh`.
- Claims written from abstracts (Liao from its OpenAlex abstract).
- **Considered and dropped:**
  - Dai et al. 2026 "foundational thermal model": building thermal dynamics, not load.
  - Simeone 2026 consumer-hardware benchmark: one more zero-shot benchmark, no new finding.
  - Saravanan et al. BuildSys 2024 and Lin et al. 2024: zero-shot STLF comparisons that the table's studies already cover.
  - Zhao et al. 2026 review (*JMPCE*): a review, where the primary studies serve better.
  - Sartipi 2025: smart-meter imputation, not forecasting.

Verified: footnote ref/def integrity on every page, all footnote keys in the bib, no duplicate keys, braces balanced (1174/1174), internal page links on the new page resolve. The §2.4.2 heading anchor and the build are left to `site-check.yml`.

## 2026-10-01 (§3.1 retitled)

§3.1 "Taxonomy of Modelling Tasks" is renamed. Barton asked for an alternative to "Taxonomy", and the page does more than classify: it says what a model computes, then gives each task's mathematical structure, which Chapter 4 relies on when it screens the tasks.
- Sidebar title: **3.1 Modelling Tasks**.
- Page heading: **3.1 Modelling Tasks and Their Mathematical Structure**, following the short/long pattern of §3.10.
- The file name and URL (`3-1-taxonomy-of-tasks`) are kept, so existing links and bookmarks still work.
- Updated the visible wording in the Chapter 3 landing table and diagram, §3.2's previous-link, §4.6 and the Chapter 4 landing page ("task taxonomy T1–T11" → "modelling tasks T1–T11"), and the README and home contents.
- In §3.1's own text, "the taxonomy below" became "the eleven tasks below".
- Other uses of "taxonomy" in the book (the UBEM scale taxonomy in §1.1, the co-simulation "taxonomic review", the PIML taxonomy in §2.9, §4.10's "a taxonomy with consequences") refer to other works or the general idea, and are unchanged.

## 2026-10-01 (spell out internal labels outside their home section)

**Why.** Barton found "R4 in §2.3.3" in §4.2 and "the assumption categories G7 names" in §4.3 hard to follow: each is a label defined on another page.
- **R labels:** R1–R4 now appear only in §2.3.3, where its table defines them. Elsewhere the text says what each one is:
  - §4.2 (R4, twice): the building as an element of a stock
  - §4.9.2 (R3, twice): the building as a network of connected parts
  - §6.1 (R3): already spelled out; the redundant "(R3)" is dropped
  - §2.4.4 and §4.9.1 (R1): the attribute list, one row per building
- **G7 in §4.3:** later mentions now say "the verification question" or "gap G7 (verification of agent-built models)". "The categories G7 names" was also inaccurate, because the list of assumptions is §4.3's own, not §6.1's.
- The gap labels G1–G9 are used on many other pages and are left as they are. Each first mention on a page links to §6.1.

## 2026-10-01 (§4.9 marked as the book's proposed development path)

**Why.** Barton asked that §4.9 say it is only a proposed path to a foundation model for multi-carrier (multi-vector) energy systems, and stand apart from the rest of Chapter 4. The chapter's own subtitle calls it "a broad, neutral survey… not one specific programme", while §4.9 is exactly that: a programme of three tiers, each with a build plan.

**Changes.**
- §4.9 renamed **"4.9 A Proposed Development Path"** in the sidebar, with the page heading "4.9 A Proposed Development Path: Methods by Problem Class". The URL is unchanged.
- The subtitle now states the goal. A new `.important` callout, "A proposal, not a survey", gives:
  - what the three tiers are
  - what each one provides
  - that the route has not been built or tested as a whole
  - how it relates to Chapter 5
- Each tier page (§4.9.1–4.9.3) opens with a one-line note placing it in the proposed path. Their `parent:` front matter follows the new title.
- Updated how other pages describe §4.9: the Chapter 4 landing table and its "Chapter 4 vs Chapter 5" note (which now names §4.9 as the one marked exception), §4.8's next-link, the home page (two places), §1.6, and the README.

## 2026-10-01 (§4.8: "Already committed" heading corrected)

The §4.8 heading "Already committed and well-justified" was not accurate. The metadata-conditioned load FM has drawn interest but has not been started. The heading is now "Most promising near-term, limited by data licensing", and the entry ends by naming the limitation: licences on meter data paired with building and household attributes restrict pooling it into a training corpus. It also links to §3.2 on why measured data rarely comes paired with attributes. No page linked to the old heading anchor.

## 2026-10-01 (§4.11: empty layer cell filled)

In the §4.11 table "The components, by layer", the renewable-generation row left the Layer cell empty, meaning "same as above". It read as missing, so it now says "Boundary conditions". The same fix went into the §3.9 life-cycle table, where the B6/B7 row's Stage cell is now "B — use".

The Status column of the §4.11 table now uses the theme's coloured labels on a four-step scale:
- **Mature** (green): working models exist and are in use
- **Emerging** (blue): first domain models exist
- **Early** (yellow): only partial or single-case attempts
- **None yet** (red): nothing built

Each label keeps its qualifier, and a small legend sits under the table. The word inside each pill carries the meaning, so the table still reads without colour.

## 2026-10-01 (§2.7: new "Multimodal models" subsection)

**Why.** Barton asked whether the book explains multimodality with an example anywhere. It didn't. The idea appeared in about ten places, each in a line or two:
- the glossary, §1.3, §1.4
- cross-attention in §2.7 and §2.3.3
- §2.4.3, §4.8, §5.1, §5.7, §4.11

None of them explained what a modality is, how models combine several, or worked an example.

**New subsection** in §2.7, before "The common thread":
- what a modality is in UES terms: time series, attributes, fields, graphs, text
- one encoder per modality
- three ways to combine them: a shared space (CLIP), cross-attention, and one token stream (Janus)
- a worked example: forecasting one building's next-day load from meter history, register attributes and the weather forecast, with what each modality contributes
- three practical difficulties: different rates, missing modalities, and paired data
- pointers to every place the book uses the idea

**Wiring.** The §2.7 intro sentence and its Chapter 2 contents row, the glossary "Multimodality" entry (now pointing to §2.7 for the worked example), and §1.4's multimodality bullet.

**References (bib +1).** New: `radford2021clip` (arXiv API, plus the PMLR proceedings page for venue and pages). Reused: `wu2024janus`, with its claim from the arXiv abstract. The worked example is illustrative, not a cited result.

## 2026-10-02 (problems found by the model-index check, fixed or flagged)

Barton asked for the problems that came up while compiling Appendix D to be fixed, or at least flagged in the text.
- **§1.4, "converged on decoder-only architectures".** This was wrong.
  - The Chronos-2 paper (§3.2) says "Chronos-2 is an encoder-only transformer".
  - TimeGPT's paper describes "an encoder-decoder structure".
  - TTM is "based on the light-weight TSMixer architecture", an MLP-mixer.
  - TiRex is recurrent.

  The bullet now reads "Time series has matured" and states each model's architecture with a citation: TimesFM and Moirai 2.0 decoder-only, Chronos-2 encoder-only, TimeGPT encoder-decoder, TTM MLP-mixer, TiRex recurrent. The Chapter 1 contents row was changed to match.
- **§1.4, models with no citation.** TimesFM 2.5, TimeGPT-2 and NV-Tesseract have no paper. Each now cites its release page, and the footnote says no paper exists:
  - TimesFM 2.5: Hugging Face model card
  - TimeGPT-2: Nixtla announcement
  - NV-Tesseract: NVIDIA Technical Blog, 6 May 2025

  NV-Tesseract is flagged as "since renamed Kumo-TS". "IBM Granite" became "IBM's TTM (released under IBM's Granite name)". New bib entries: `google2025timesfm25`, `nixtla2025timegpt2`, `nvidia2025nvtesseract`. The two blog pages were fetched to confirm their titles and dates.
- **Prithvi-SWIN-L (§1.3, §2.4.5).** No paper describes it. The `jakubik2023prithvi` citation, taken from IBM's model card, covers the ViT Prithvi and mentions Swin only as future work.
  - Both sentences now cite only the model card (`bhamjee2024granitelst`) and call Prithvi-SWIN-L "a Swin Transformer version of the Prithvi model".
  - §2.4.5 adds a sentence saying so outright.
  - `jakubik2023prithvi` still supports the separate claims about Prithvi itself.
- The matching notes in `_data/models.yml` were updated.

## 2026-10-02 (§4.1: "Why this belongs before any bespoke build" rewritten)

Barton found the paragraph hard to read. It leaned on another section's terms without explaining them: "this", "Tier 1", "build path", "the cheapest available option", "warranted". It also packed two points into two long sentences. The heading is now "Why try existing models before building your own". The text says plainly:
- why a zero-shot test comes first
- where the book's proposed path (§4.9.1, Step 2) puts that test
- why it is only a starting point for a hub model, but often the whole job for load forecasting

No page linked to the old heading anchor.

## 2026-10-02 (version 2.2)

Release of version 2.2, covering PRs #43, #45, #46 and #49 since v2.1: §2.4.6, the multimodal subsection of §2.7, Appendix D, the revisions and corrections listed in Appendix C, and the site features. The entry is at the top of Appendix C. `book_version` / `book_version_date` in `_config.yml` and the README Status line now read 2.2, 2 October 2026. `v2.2` is tagged on this PR's merge commit, with a GitHub Release carrying the same notes.

## 2026-10-02 (every glossary term and model linked; linking scripts; TODO refreshed)

**Released v2.2** (tag on the #50 merge commit, GitHub Release with the Appendix C notes).

**Why.** Barton asked that every glossary term and model in the book have its hyperlink.

**Model index.** Eight entries added (39 → 47), each checked against arXiv, Crossref, PMLR or the official page:
- PatchTST
- BuildingsBench (its pretrained models)
- LG-HGNN
- CLIP
- a new "Language" family for the models named in the §1.3 table: GPT-5 (system card), Gemini (arXiv technical report), Claude (Anthropic announcement, 14 March 2023) and Llama (arXiv)

Left out: "DLinear-class" (a generic baseline type), XGBoost (a library), AgentHomeID (an agent-based simulation) and ChemGraph (an agent framework). 13 model links added. Every model in the index is now linked from at least one page, 128 page–model links in all.

**Glossary.** 235 links added: the first mention of each term on every page.
- Plural and lowercase forms count. Abbreviations (ABM, LCA, MILP, EPD, DAE, TSFM, PFN, ROM) match exactly, and "reduced-order model" counts as ROM.
- DINO, SAM, ViT and TTM are left to their model cards.
- "Cell" is linked only in §2.3 and §2.4.4, where it means a table cell.
- Not linked:
  - "foundation model" or "transformer" inside a longer name (e.g. "time-series foundation model", "Swin Transformer")
  - "Stanford Center for Research on Foundation Models"
  - quoted search strings
  - the three electrical-transformer mentions (§4.5, §5.2, §5.4)
- The glossary's "Patch" definition now covers image patches as well as timesteps, since the book uses both senses.
- Every term except the four model-card ones is now linked from at least one page.

**Scripts.** `scripts/link_glossary.py` and `scripts/link_models.py` (excluded from the site build) do the linking. Each links the first mention on every page and skips what is already linked, so re-running only adds what is missing; both report 0 on a second run. `CONTRIBUTING.md` says when to run them.

**TODO.** The review of 2026-10-02 is added under Next:
- the three weakest Chapter 4 sections (§4.9.1, §4.6–4.7, §4.10.3–4.10.4)
- smaller items
- a browser check of the new site features

The Mermaid-pin item is marked done (the diagrams render on the deployed site), and the references-workflow question is marked decided (hand-written footnotes keyed to the bib).

## 2026-10-02 (renamed to Working Notes; version 2.3)

**Why.** Barton felt the project isn't official enough to be called a book. It is closer to notes taken while learning the field. Options weighed:
- "study notes": undersells the sourced chapters
- "notebook": means a Jupyter notebook to ML readers
- "knowledge base" or "note space": vague
- "living review": implies a systematic-review method
- "primer": still authoritative

Chosen: **Working Notes**.

**Changes.**
- **Framing:** the README title ("Foundation Models for Urban Energy Systems — Working Notes"), the site description and footer, the home-page tagline, the sidebar label ("Working notes · Version 2.3"), `CONTRIBUTING.md`, `references/README.md`, and the issue template.
- **Honesty line:** the home page and README now say these are notes from a learning process: sourced and open to correction, but not peer-reviewed. §1.6 is retitled "Scope of These Notes and How to Use Them" and opens with "What these notes are", which says where the notes argue for something of their own (§4.9, §4.11, Chapter 5).
- **Wording inside the text:** 117 lines in 48 files. "This book" became "these notes", with verb agreement only where "book" was the subject: "these notes are/have/propose", but "nothing in these notes suggests". Possessives became "these notes'". Pronouns were fixed by hand ("how to use them", "for their own corpus", "the notes exactly as they stood").
- **Left as they were:** `log.md`, the historical TODO lines, the Appendix C entries for 1.1 and 2.0 (which record what those versions were called), and `refs-to-add.md` mentions of external textbooks.
- **Settings:** `book_version` / `book_version_date` renamed to `notes_version` / `notes_version_date` in `_config.yml`, `index.md`, `title.html` and `CONTRIBUTING.md`.
- **Version 2.3:** an Appendix C entry, plus `_config.yml` and the README set to 2.3.

Section numbers and URLs are unchanged. The only headings that changed are §1.6's title and "Relationship to the rest of these notes" in §4.2 and §4.4, and no page linked to those anchors.

## 2026-10-03 (Chapter 4: the three weakest sections improved; v2.3 released)

**Released v2.3** (tag on the #52 merge commit, GitHub Release with the Appendix C notes).

**Why.** These were the top three sections from the 2026-10-02 review. Barton asked for them to be fixed.

**§4.6–4.7, the task screen.**
- §4.6 now spells out what S1–S5 ask and what ✔/◐/✘ mean, and says the verdicts are these notes' own assessment.
- T3 is split into aggregated load ("Largely solved") and single building ("Open"), matching §2.4.6. S4 for T3 is now marked "accuracy, not speed".
- §4.7 is grouped by verdict and explains every row; it had skipped T2, T3, T6, T7 and T9.
  - T6 cites the Fourier Neural Operator paper.
  - T7 cites Wang & Hong (2020): reinforcement learning for building control is still mostly research-stage, 11% of studies in real buildings, and generalisation is one of three main barriers.
  - T2 and T9 fail on the bottleneck.
- Uncited judgements replaced with what the table shows:
  - "by some distance" and "enormous transfer value" became "the only task that passes all five criteria without qualification"
  - "the metamodel literature is large" now cites Westermann & Evins (57 studies)
  - "never treated as a question at all" was narrowed
  - "a common and costly error" became "easily conflated"
- §4.1's pointer to a T3 discussion in §4.7 that didn't exist now gives the actual verdict and links §2.4.6.

**§4.9.1, Tier 1.**
- The block copied word for word from §3.4 became a two-sentence summary with a link.
- Model facts corrected:
  - Chronos-2 is one 120M-parameter model, not "five sizes from 9M to 710M" (paper §5).
  - Multi-patch-size projection is credited to the original Moirai, and Moirai 2.0 dropped it.
  - Step 2 now ranks Chronos-2 and TabPFN-TS first for this covariate-heavy problem, and treats TimesFM 2.5 and Moirai 2.0 (which ignores covariates) as univariate references.
  - Lag-Llama is "a decoder-only model built on the LLaMA architecture" and univariate, instead of "architecturally identical to LLMs… easiest to fine-tune".
- Baselines are cited: DLinear (Zeng et al., AAAI 2023), LightGBM (NeurIPS 2017), XGBoost (KDD 2016), all verified via Crossref or the proceedings page. DLinear is described from its abstract.
- Uncited sweeping claims narrowed to what can be checked: "none of the general models in §2.4.1 has a mechanism…" replaces "nothing in the TSFM literature…". The covariate "open question" now cites Mulayim 2026 and Cheong 2026.
- Also:
  - The Earth-system aliasing analogy is removed.
  - The timescale table is labelled indicative.
  - "Autoregressive rollout" and "projection step" are explained in words.
  - The reviewer framing is dropped, and so is "roughly a week of work".
  - The previous-link title is fixed.

**§4.10.**
- A note at the top says that §4.10.1–4.10.3 summarise the literature and §4.10.4 is these notes' own rough guide.
- Uncited paraphrases replaced:
  - The rare-regime warning is now a plain statement backed by the deep-imbalanced-regression citation already there.
  - "Most common weakness in this literature" is removed.
  - The speedup pattern now cites Wen 2026 with its numbers: 190× before correction, over 10× after.
  - The "caution from adjacent domains" became direct advice.
- The units error is fixed: kW versus MWh (power versus energy) became kilowatts versus megawatts.
- Building-energy accuracy measures now cite Ruiz & Bandera (2017) on the ASHRAE Guideline 14, IPMVP and FEMP calibration guidelines. CV(RMSE) is named only as the measure §4.1's example uses.
- §4.10.4 drops "CHF 30k/year" and the reviewer framing, and states its scale in words.
- The "Publication format" subsection (paper strategy) moved to the private planning notes, with its text preserved. The §4.10.4 heading and anchor are kept, since §5.3 links to it.

**References (bib 152 → 157).** `wang2020rlcontrol`, `zeng2023dlinear`, `ke2017lightgbm`, `chen2016xgboost`, `ruiz2017calibration`.

**Links.** The linking scripts added 7 glossary links and 1 model link (LLaMA) in the new text.

Verified: footnote integrity on every page, all keys in the bib, no duplicates, braces balanced.

## 2026-10-20 (version 3.0: restructure into 42 pages; §2.7 Multimodal models)

**Why.** Barton felt there were too many subsections. A review found 55 section pages averaging about 600 words, 17 of them under 400 words, and several short adjacent pages on one topic. He also asked for multimodal models to become a section of their own with more content, as a potentially important approach.

**Merges (55 → 42 section pages):**
- 1.3 + 1.4 → §1.3
- 1.5 + 1.6 → §1.4 (new file `1-4-why-now-and-how-to-use.md`)
- 2.1 + 2.8 → §2.1
- 2.4 landing + 2.5 → §2.4
- 2.4.3 + 2.4.5 → §2.4.3
- 3.3 + 3.4 + 3.5 + 3.8 → §3.3
- 3.6 + 3.7 → §3.4 (new file `3-4-tools-and-standards.md`)
- 4.5 + 4.6 → §4.5
- 4.7 + 4.8 → §4.6
- 5.4 + 5.5 → §5.3
- 5.3 + 5.6 + 5.7 → §5.4 (new file `5-4-data-modules-and-tasks.md`)

Renumbered: 2.4.6 → 2.4.5, 2.6 → 2.5, 2.7 → 2.6, 2.9 → 2.8, 3.9 → 3.5, 3.10 → 3.6, 4.9(.x) → 4.7(.x), 4.10 → 4.8, 4.11 → 4.9, 5.8 → 5.5.

**Method.** A script did the mechanical work:
- Merging: each merged page keeps the old pages' content as sections with explicit anchors (`{: #dispatch}` etc.). Headings were demoted one level, footnotes deduplicated, and repeated glossary or model links after the first on a page unlinked.
- Renumbering: numbered headings follow their page (4.10.x → 4.8.x, 5.8.x → 5.5.x; 5.4.x and 5.5.x → 5.3.1–5.3.8).
- Redirects: every removed or renamed URL gets a `redirect_from` on its new page, and existing redirects were kept.
- Links and references: every Markdown link in the repo was rewritten from an old-file → (new file, part anchor) map plus an (old file, old heading id) → new id map. Every "§x.y" reference was rewritten from an old → new number map, applied in one pass so nothing is mapped twice, ranges included. `log.md`, `outline.md` and the historical Appendix C entries keep their wording, with only paths updated.
- Navigation: Previous/Next footers were regenerated for all 48 chapter pages in reading order.

Done by hand: the chapter landing tables and Mermaid diagrams, the README and home-page descriptions, and the multimodal page.

**New §2.7 "Multimodal Models"** (`2-7-multimodal-models.md`), built from the old §2.7 subsection and extended:
- why it matters for UES: the patch element carries nothing about the building
- modality vs multivariate
- how modalities are combined
- the worked example
- what has been tried, under three headings:
  - attributes: TFT, TabPFN-TS, Tyan-WP, UniCA, BuildingsBench's minimal metadata, SysCaps, a heating-load benchmark
  - images and fields: CrossViViT, SolCloudLLM, Baguan-solar, SKIPP'D, Aurora, Aardvark, HeatPrompt
  - text: LLMTime, Time-LLM, ChatTime, Time-MMD, Context is Key, plus the critical results of Tan et al., Zhang et al., Sridhar et al. and MUSE-Bench, and energy cases (building load, NSW prices with news, TRACE-EPF, CM-LLM)
- the notes' reading of the evidence
- why it is hard: rates and timing, missing modalities, paired data, misalignment
- a dated search: no multimodal FM for buildings, districts, grids or hubs; 4 hits, of which only Baguan-solar is a forecasting model

Research was done by an agent and verified against arXiv, Crossref and OpenAlex. Claims are written from abstracts, except where marked as coming from the body (BuildingsBench's inputs, Time-MMD's energy domain, the clean-energy review's fusion section). SysCaps is also now cited in §4.6 as the closest precedent for the metadata-conditioned load model. §2.4.3's multi-modal-fusion sentence now says it rests on the review's fusion section.

**References (bib 157 → 183).** 26 new: `lim2021tft`, `emami2025syscaps`, `neubauer2026heatingtl`, `han2025unica`, `boussif2023crossvivit`, `nie2023skippd`, `chen2026solcloudllm`, `ma2026baguansolar`, `allen2025aardvark`, `thota2026heatprompt`, `gruver2023llmtime`, `jin2024timellm`, `wang2025chattime`, `liu2024timemmd`, `williams2025cik`, `tan2024lmuseful`, `zhang2025whenmultimodal`, `sridhar2026textsensitivity`, `chen2026musebench`, `xue2023lmload`, `bi2025nswepnews`, `yi2026traceepf`, `zhou2026cmllm`, `chang2025timeimm`, `wu2024missingmodality`, `chen2026horai`.

**Weakly verified, noted for follow-up** (see TODO):
- The ICLR venues of Time-LLM and SysCaps and TMLR for the missing-modality survey come from arXiv comments only.
- Aardvark's first author is Vaughan on arXiv and Allen in *Nature*; the published name is used.
- Not yet checked: whether the clean-energy review's journal version keeps its fusion section.

**Also:** the glossary linker's electrical-transformer exceptions now match on line content instead of (file, line), since lines moved. Version 3.0 is recorded in Appendix C, `_config.yml` and the README.

Verified: a local check found every internal link and anchor resolving (apart from two code examples in CONTRIBUTING); footnote integrity on every page; all keys in the bib; no duplicates; braces balanced. Not built locally: `site-check.yml` covers the build and anchors.

## 2026-10-20 (GoatCounter page-view counting)

Barton asked for a page-view counter using his GoatCounter site (fm4ues.goatcounter.com).
- `_includes/goatcounter.html`, included from `head_custom.html`, loads GoatCounter's `count.js` on the built site only (`jekyll.environment == "production"`), so local previews aren't counted.
- Each page's status line (`page-status.html`) has a hidden "N views" item, filled from GoatCounter's public counter endpoint. That endpoint currently answers 403, "Need to enable the 'allow using the visitor counter' setting". Until that setting is on in GoatCounter, or if the request fails, the item stays hidden.
- Site code `goatcounter: "fm4ues"` in `_config.yml`.
- A README line says views are counted with GoatCounter, which uses no cookies.
- No literal HTML tags in the script, per the lychee note.

## 2026-10-20 (version 3.1: grid FMs updated; §3.7 Flexible loads; T12; G10)

**Why.** Barton asked for an investigation of FM and ML work on energy-system operational simulation, especially EV charging and data-centre flexibility, and agreed the proposed placement: update §2.4.2, add a new §3.7, add task T12 and gap G10.

**Findings** (dated arXiv searches, 2026-10-20, reported on §3.7):
- Grid FMs moved to released pretrained models in 2026.
- EV charging and data centres have no domain FM.
- Data-centre flexibility is a fast-growing field (117 results), mostly optimisation and control.
- No learned model of aggregate EV flexibility was found (0 results).

**Changes.**
- **§2.4.2:** new subsection "The first released pretrained models (2026)" covering GridSFM, GENCO, LUMINA, heterogeneous graph FMs and GridFM distillation, plus a real-data caution from the Uruguay dispatch study. H1 is now "(First Released Models, Moving Fast)". The §4.5 sub-field table and the §4.9 Grid row follow; the status label stays Emerging, now with "first released pretrained models (2026)".
- **New §3.7 Flexible Loads:**
  - what flexibility is, and the value study (PJM vs Korea)
  - data centres: measured flexibility (130 kW cluster, job power elasticity, flexibility prices, inference as ramp management), the grid-integration review, and learned models and tools (load-forecasting ensemble, CarbonX, OpenG2G)
  - EV charging: hierarchical probabilistic forecasting, EV-STLLM, Chronos-2 zero-shot on charging stations; control with HetGPS and LLM-enhanced multi-agent RL
  - the notes' reading
  - a dated search
- **§3.1:** T12 Flexibility assessment, as a table row and a note, and "eleven" became "twelve".
- **§3.3:** a pointer to flexible loads in the dispatch section.
- **§2.4.5:** an EV-charging row in the evaluations table.
- **§4.5:** a T12 row ("Open"). "Eleven" became "twelve", and the self-reference "criteria of §4.5" left over from the merge is fixed.
- **§4.6:** a T12 reading citing WhatIf-Bench (48–85% skill on repeated interventions, −7% to 50% on new ones), and candidate direction 6, "Flexibility model".
- **§6.1:** G10 "Learned flexibility", added at the end and not yet ranked. "Nine gaps" became "ten" in the Chapter 6 landing, §6.2, the home page and the README.
- **Glossary:** Flexibility and Demand response. The linker links "flexibility" only on the pages that use it in this sense.
- **Model index:** GridSFM (Microsoft, from the repository owner), GENCO (IBM Research, Hydro-Québec, ETH Zürich) and LUMINA (Argonne, with Emory and Sogang), with affiliations from the papers' author blocks.
- Chapter 3 landing (table and diagram), README and home page.
- Version 3.1 recorded in Appendix C, `_config.yml` and the README.

**References (bib 183 → 204).** 21 new, all checked with the arXiv API, claims written from abstracts. Published versions were found via OpenAlex and checked on Crossref: EV-STLLM (*Expert Systems with Applications* 313), CarbonX (e-Energy '26) and the Uruguay ORPD study (ICPRS 2025). The rest are preprints. Khanal et al. is noted as submitted to *Nature Energy*.

Verified: footnote integrity on every page, all keys in the bib, no duplicates, braces balanced, and every internal link and anchor resolving (local check). Navigation was regenerated for all 49 chapter pages.

## 2026-10-20 (version 3.2: Chapter 4 stubs developed; cleanup batch; §2.8 dimension 8)

**Why.** Barton asked for three of the suggested next steps at once: the cleanup batch of smaller review items, the four Chapter 4 stubs (§4.1–4.4), and the smaller content follow-ups from the to-do list.

**Chapter 4 stubs.** Each page's "What would still need to be added here" list was worked through from a dated search on 2026-10-20 (arXiv API and OpenAlex, with Crossref for metadata; abstracts from OSTI, RePEc or Semantic Scholar where publishers block scripted access). Sources whose abstracts could not be read were not cited and are listed in TODO.md.
- **§4.1:** "Which covariates each model accepts", a table for Chronos-2, TabPFN-TS, TimesFM 2.5 and 3.0, Moirai 2.0, TiRex and TiRex-2, and Toto 1.0 and 2.0, read from papers and official documentation, with practical consequences and two evaluations of how well covariates are used. The worked example now follows Spoek et al. v2 (6 Oct 2026): CVRMSE 13.07%, Chronos-2 lower CRPS on both networks, both beat the trained baselines, and the main benchmark assumes perfect weather forecasts. "Better calibrated" and the critical-difference sentence were removed; neither is in the v2 abstract.
- **§4.2:** BuildingsBench's residential results (London, Edinburgh, Paris; it does not beat persistence on residential buildings) replace "no equivalent exists". New sections on residential and European data (RESCAST-100K, GenTL, EUBUCCO, AutoBEM), on three ways of combining stock and building models (hierarchical calibration, pretraining with a coverage check, the stock as a generator of building inputs), and a four-requirement comparison labelled as the notes' own analysis.
- **§4.3:** the 19 Sept "nothing found" claim was wrong because that search was arXiv-only. New sections on envelope and HVAC tools (NECB agent comparison, EnergyPlus-MCP, OpenStudio-MCP, EPlus-LLM, LLM priors for calibration, district and urban examples), a table of studies measuring the gap between agent-built and expert models, a nine-point verification checklist labelled as the notes' own proposal, and energy-specific silicon-sample tests. Nothing was found for thermal zoning or heat-pump willingness to pay.
- **§4.4:** the re-run search still finds no generative model of hub configurations. New sections on feasibility of generated designs (constraint-guided feeder diffusion 13.7% → 96.8%, staged generation, projected diffusion, negative data) and on representing the decision space (MILP bipartite graphs, problems as data points, diffusion over binary decisions), plus the renovation-scenario VAE as the one in-domain decision generator.
- **Elsewhere:** §2.4.1's uncited TabPFN-TS static-metadata remark replaced with what its documentation says, and TimesFM 3.0 and TiRex-2 noted. G7 in §6.1 now cites the agent-reliability framework. §6.2's "filling a stub" wording updated.

**Cleanup batch.** §4.9 demand row ("Mature for aggregated load", links §2.4.5) and a §2.7 link from Shape 1; §4.6 defines CESAR-P and cites EnergyBench and the grid-FM perspective; §4.7.3's repeated sentence removed and Lédée et al. cited; §4.5 note on how the sub-field table relates to the task screen; §3.3 cited throughout, with the runtime table marked as the notes' own estimates.

**Follow-ups.** §2.8 dimension 8, social and risk properties, with "seven" → "eight" in §2.8, the Chapter 2 landing and §5.5 (new row). §3.5 "What learned models have been tried" with a dated search. §4.9 co-simulation templates (FMI, HELICS, mosaik, ONNX2FMU) and a worked example of error along a chain. G10 ranked between G4 and G5, keeping its label.

**Other.** Glossary: covariate, CV(RMSE) (and the linker terms). Model index: TimesFM 3.0, TiRex-2 (developer left empty: affiliations not checked). Bib: `jung2026buildocc` and `faiud2026llmabm` updated to their published versions, `spoek2026tabpfndh` retitled to v2, and two duplicate pairs merged (`bose2024comstock` → `bose2024rnnstofm`, `park2025buildingtsfm` → `park2025probforecasting`). NeuralBES (arXiv 2610.10459) deliberately not cited: withdrawn.

**References (bib 204 → 286).** 34 for the cleanup and follow-ups, 50 for the stubs and §2.4.1, minus the two merged duplicates.

Verified: footnote integrity on every page, all keys in the bib, no duplicates, braces balanced, every internal link and anchor resolving (local check, negative-tested). Glossary and model linkers re-run. Version 3.2 recorded in Appendix C, `_config.yml` and the README.

## 2026-10-21 (version 3.3: data that cannot leave its owner; G11)

**Why.** Barton asked whether federated learning and data privacy are covered. They were, in one sentence each, so a subsection was agreed: "Data that cannot leave its owner" in §4.8.1, with glossary entries and a gap G11 if no privacy test of an energy FM exists.

**Search.** Dated searches on 2026-10-21 (arXiv API #1–#21 and Q5-1–Q5-11, OpenAlex, Crossref; EU and Swiss legal texts from EUR-Lex, Fedlex and the EDPB; dataset licences from the licensors' own pages). Research notes: `FM4UES-work/research/privacy.md`. 25 core sources; withdrawn papers (CoSense-LLM, arXiv 2503.13558) not cited.

**Changes.**
- **§4.8.1:** new subsection. Four routes (federated learning, differential privacy, generator-made synthetic data, simulator data) in a table with their accuracy costs; federated pretraining and adaptation of TSFMs; why a trained model is not anonymous by default (EDPB Opinion 28/2024) and the attacks that work on smaller load models; licences of the open corpora (all CC BY 4.0; BDG2 cited via its Zenodo v1.0 record because its GitHub licence text changed); EU and Swiss law, including the Swiss research-access route since 1 Jan 2026; and the notes' own reading of what this means. The stale "Sections 4.10.1–4.10.3" note is fixed to 4.8.1–4.8.3.
- **§2.8:** Nihalchandani et al. corrected (matched or beat local training, simulated federation); Delgado Fernández et al. now with the 20–40% federation cost and ε = 4.2 (MAPE 8.4% → 10.6%); the memorisation sentence now says attacks work on smaller load models and points to G11.
- **§4.6:** heading "limited by data licensing" → "limited by access to data"; the licence sentence replaced (open corpora are CC BY; utility data is restricted by data-protection law; IDEAL has 255 homes).
- **§5.5:** qualifier that fine-tuning or validating on real data brings privacy back. **§3.6:** model-side property inference (Aly et al. 2026).
- **§6.1:** G11 Privacy audit of energy foundation models, ranked with G4 and G10. "Ten gaps" → "eleven" in the Chapter 6 landing, §6.2, the home page and the README.
- **Glossary:** federated learning, differential privacy, membership inference (and linker terms).

**References (bib 286 → 314).** 28 new: 15 papers and preprints, 8 legal and official texts, 5 dataset records.

Verified: footnote integrity on every page, all keys in the bib, no duplicates, braces balanced, every internal link and anchor resolving (local check). Glossary and model linkers re-run. Version 3.3 recorded in Appendix C, `_config.yml` and the README.

## 2026-10-29 (RTE and EnerGNN)

**Why.** Barton asked whether EnerGNN and the French TSO RTE were covered. Neither was (only `donon2020gns` in §2.3, without naming RTE).

**Sources, read in full.** Donon et al. 2026 (arXiv 2604.03087, full-scale tertiary voltage control), Martinez et al. 2026 (arXiv 2603.23401, substation reconfiguration), Donon et al. 2024 (EPSR 234, 110658, PSCC 2024, H2MG and H2MGNODE), the EnerGNN slides to the LF Energy TAC (14 April 2026), the EnerGNN repository and docs, the LF Energy project page (Sandbox), and the D-GITT RTE7000 dataset card on Hugging Face.

**Changes.**
- **§2.4.2:** new section "Trained on a real national grid: RTE and EnerGNN": H2MG representation and its transfer result on case60nordic, the full-scale French voltage-control result (38.8 → 26.6 violations per forecast, against a simple baseline; 3.5% non-convergence; three months of training data although the abstract says one year), substation switching (10.2% vs MILP 15.2%), contingency screening (slides only). Framed as real-grid evidence, not an FM: per-task training, no released weights, no cross-grid test. RTE7000 added under Related tooling (topology only, no injections).
- **§2.3:** one sentence after `donon2020gns` pointing to the device-level element in §2.4.2.
- **§4.7.2:** "Devices with more than two ports": the H2MG hyper-edge as the form a CHP unit needs; not yet tried on a multi-carrier network.
- **Not changed:** Appendix D (EnerGNN is a library, not a pretrained model) and Appendix E (no RTE paper builds, adapts or evaluates a foundation model, so RTE and Liège do not meet its criterion).

**References (bib 315 → 321).** `energnn2026`, `donon2024h2mgnode`, `donon2026tvc`, `martinez2026osr`, `donon2026energnnlfe`, `rte2025rte7000`.

## 2026-10-29 (LUMINA and related work)

**Why.** Barton asked who made LUMINA and to make sure related information is in the repo. LUMINA was cited only as a one-line bullet from the arXiv preprint.

**Sources, read in full.** LUMINA (arXiv 2603.04300v2; venue from OpenReview: ICLR 2026 Workshop FM4Science, poster), Lupo Pasini et al. (arXiv 2605.23194v2, author block), OPFData (arXiv 2406.07234). GitHub searched for a LUMINA code release: none found.

**Changes.**
- **§2.4.2:** LUMINA bullet rewritten with the team (Argonne, with Emory and Sogang), what it tests and its results (multi-topology pretraining transfers better; heterogeneous over homogeneous GNNs; fine-tuning 48.8% / 83.6% fewer steps on case118 / case500; augmented-Lagrangian loss 3–80× fewer violations on unseen grids; errors at high load and high-degree buses) and limits (≤500-bus adaptation, no feasibility guarantee, narrow FM definition, no code link). Heterogeneous-GFM bullet now names Oak Ridge and the two shared Argonne authors. OPFData added under Related tooling.
- **Appendix D:** LUMINA description and notes (venue, all authors checked, no code link).
- **Bib:** `li2026lumina` changed to `@inproceedings` (workshop); `lovett2024opfdata` added (321 → 322).
- **Appendix E:** unchanged; Argonne, Emory and Sogang were already listed for LUMINA, and Oak Ridge and Argonne for Lupo Pasini et al.

## 2026-10-29 (DynaGridFM)

**Why.** Barton asked whether DynaGridFM is in the repo and to add it. It was not.

**Sources.** GE Vernova news article, 19 October 2026 (the only public source; no paper, data, architecture or results yet).

**Changes.**
- **§2.4.2:** short dated paragraph "Announced, not yet published: DynaGridFM" before the Uruguay caution: GE Vernova Advanced Research lead, with GE Vernova Grid Software, PNNL and Georgia Tech; ARPA-E Vision OPEN 2024, US$3.43M, two years; multi-task, multi-interval look-ahead for AC/DC grids with many inverter-based resources, with recommendations checked by GPU grid optimisers.
- **Bib:** `gevernova2026dynagridfm` added (322 → 323).
- **Appendix D and E:** unchanged until a paper appears.

## 2026-10-29 (s4casting)

**Why.** Barton asked whether Alliander's s4casting is in the repo and to add it. It was not.

**Sources.** GitHub repository alliander-opensource/s4casting (README, docs/DATA_SOURCES.md, docs/EVALUATION.md, docs/WEIGHTS_RELEASE.md) and the model card model_cards/transformer-lianderpower-v1/MODEL_CARD.md. No paper; docs/CITATION.md returns 404. Hugging Face searched for s4casting, Alliander and LianderPower: no model found.

**Changes.**
- **§2.4.5:** paragraph under "Models pretrained on load data": Alliander (Dutch DSO Liander's parent), MPL-2.0 toolkit of S4/Mamba-style SSMs and transformers for medium-voltage load up to two days ahead; first model a 29M-parameter transformer trained on LianderPower (1,459 locations, 2013–2024, weather covariates), Gaussian-mixture output per 15-minute step; one operator's locations, validation scores only, weights documented but not yet on the Hub; planned move into LF Energy OpenSTEF.
- **Appendix D:** `s4casting` entry (family Energy, developer Alliander).
- **Appendix E:** Alliander added (Company, Netherlands), from the model card's named developer; publication count 140 → 141.
- **Bib:** `alliander2026s4casting` added (323 → 324).

## 2026-10-30 (PriceFM and PriceFM+)

**Why.** Barton asked whether PriceFM+ is in the repo and to add it. Neither PriceFM nor PriceFM+ was; the repo had no electricity-price section.

**Sources.** PriceFM paper (arXiv 2508.04875v3, read in full: author block, Tables II and III). PriceFM+ has no paper ("Manuscript in preparation" in the README citation); details from the GitHub README (v2 news 26 Oct 2026), the project page source (Project_page/index.html, contributor affiliations) and Project_page/data/results.csv (273 test days, 40 regions; Realistic/TSO/Oracle cases; feature-case mapping from src/PriceFM_Plus/_training.py and data.py).

**Changes.**
- **§2.4.5:** new section "Electricity prices": PriceFM (38 regions, 2022–2025, transmission-topology mask, non-crossing quantile head; −12.3% quantile loss vs best graph baseline; −14.7% vs Chronos-2 leave-one-region-out) and PriceFM+ (40 regions, cross-border flows, looped cross-attention; realistic case 6.71 vs 7.29 €/MWh for Chronos-2, MLP 7.44); link to §2.4.2 on the network prior.
- **Appendix D:** `pricefm` entry covering both versions.
- **Appendix E:** PriceFM institutions from the paper (Delft, AIT, Oxford, TUM, Rimac Technology, Squirrel AI); PriceFM+ contributors' institutions from the project page (adds London Business School, Wrocław University of Science and Technology, DTU, Imperial, Institute of Science Tokyo, University of Porto, INESC TEC). Six new institutions (195 → 201); publications 141 → 143; UK count 12 → 13. Entries re-sorted by paper count.
- **Bib:** `yu2025pricefm`, `yu2026pricefmplus` (324 → 326).

## 2026-10-30 (Timestral)

**Why.** Barton asked whether Mistral's Timestral is in the repo and to add it. It was not.

**Sources.** Mistral blog post "Introducing Timestral" (15 Oct 2026, read in full), Timestral-209M model card and LICENSE on Hugging Face, GitHub repository. No technical report yet.

**Changes.**
- **§2.4.1:** Timestral added to the current-generation list; new bullet (four sizes 5M–209M, open weights; patch transformer with time and variate attention; covariate roles with one-way flow from covariates to targets; synthetic-only pretraining then mixed real/synthetic post-training, context up to 32,768; Mistral-reported first place on GIFT-Eval, TIME and fev-bench by small margins; 113 ms CPU inference; no report, undisclosed real data, licence revenue clause); covariate paragraph notes it accepts past-only and known-future covariates, categorical included.
- **§4.1:** row in the covariate table (past-only yes, known-future yes, categorical yes, static not stated, several targets yes).
- **Appendix D:** `timestral` entry (General time series, Mistral AI).
- **Appendix E:** Mistral AI added (Company, France) from the named developer; 201 → 202 institutions, 143 → 144 publications.
- **Bib:** `mistral2026timestral` (326 → 327).

## 2026-10-31 (GitHub link in the sidebar)

**Why.** Barton asked for a link to the GitHub repository at the bottom of the sidebar.

**Change.** `_includes/nav_footer_custom.html`: a "Source on GitHub" link with the GitHub mark, under the dark-mode button, using `site.gh_edit_repository` from `_config.yml`. It also appears in the mobile footer, where the theme renders the same include.

## 2026-11-02 (Preprint sweep: published versions and venues)

**Why.** Barton asked me to find something useful to do for 30 minutes. Picked the open TODO items that can be checked mechanically: re-check preprints for published versions (v3.1 follow-up), confirm venues taken from arXiv comments (§2.7 follow-up), TiRex-2 affiliations (v3.2 follow-up).

**Method.** All 96 bib entries citing arXiv with no journal, booktitle or DOI were checked against the arXiv API (journal_ref, DOI), Semantic Scholar (venue, DOI) and a Crossref title search for 2025–2026 entries. Every DOI was confirmed in Crossref (title, first authors, volume and pages); venues without a DOI were confirmed on OpenReview or PMLR. Semantic Scholar and DBLP rate-limited parts of the run, so the sweep may have missed a few.

**Updated (bib and every footnote that cites them), with DOI:** `chen2023fengwu` (Commun. Earth Environ. 6, 518, 2025, under a new title), `spoek2026tabpfndh` (Energy and AI 26, 100942; matches preprint v2, so §4.1's figures stand and its note now says "published version"), `szwarcman2024prithvieo2` (IEEE TGRS 64, 2026), `liu2026scalingopf` (IEEE PESGM 2026), `wu2024janus` (CVPR 2025), `thota2026buildingage` (IEEE SusTech 2026), `he2025powergrow` (KDD 2026), `johansson2025tsmia` (IEEE SaTML 2026), `jadhav2026eqgrid` (NLP4PI 2026 workshop), `pham2025chemgraph` (Commun. Chem. 9, 33, 2026), `donon2026tvc` (EPSR 262, 113605), `martinez2026osr` (EPSR 262, 113609).

**Updated, venue without DOI:** `cohen2025toto` (NeurIPS 2025), `hoo2025tabpfnts` (TMLR), `regenwetter2023ndgm` (TMLR 2024), `sridhar2026textsensitivity` and `vallee2026standardizing` (venue added to footnotes), `dwivedi2024unistruct`, `amos2017optnet`, `donti2017taskbased` (bib type only; footnotes already gave the venue).

**Venue checks.** Time-LLM (ICLR 2024) and SysCaps (ICLR 2025) confirmed. `wu2024missingmodality` is TMLR **2026**, not 2024: bib year and footnote corrected (key unchanged).

**Text.** "(preprint)" labels removed for Regenwetter et al. (§4.4) and Johansson et al. (§4.8); §4.1's Spoek note now refers to the published version.

**Appendix D.** TiRex-2 developer filled in (NXAI, JKU Linz) from the paper's author block.

**Not changed.** LoRA (ICLR 2022) and ViT (ICLR 2021): venues are well known but could not be confirmed from here (OpenReview pages blocked scripted access), so left as they were.

## 2026-11-02 (Optimisation learning in §4.7.3)

- §4.7.3, Family 2: added Van Hentenryck (2025), *Optimization learning* (`vanhentenryck2025optlearning`), as the answer to "no feasibility guarantees": repair layers make every output feasible, dual proxies give a valid lower bound. Figures quoted from §5.4 of the paper (economic dispatch, self-supervised E2ELR: gaps under 0.5%, under an hour of training, about 25,000 instances per second on one GPU). Added the caveat that repair layers are problem-specific.
- Not an FM paper, so not added to Appendix E.

## 2026-11-02 (EV2Gym in §3.7)

- §3.7, EV charging, Control: added EV2Gym (`orfanoudakis2025ev2gym`, IEEE T-ITS 2025), an open-source V2G smart-charging simulator with RL, optimisation and heuristic baselines, as the EV counterpart of OpenG2G. A simulator, not an FM, so not in Appendix D or E.

## 2026-11-03 (MOMENT is an encoder, not GPT-style)

- §2.4.1: the bullet called MOMENT and Timer "both GPT-style". MOMENT is a T5-style transformer encoder pretrained by masked patch reconstruction (paper §3.2); only Timer is a GPT-style decoder trained by next-token prediction. The same bullet credited both with classification; Timer's paper says classification is not yet covered by its generative formulation. Rewrote the bullet to describe each model separately. Appendix D entries were already correct.

## 2026-11-16 (s4casting model card removed upstream)

- The weekly link check (and PR #67's) failed on §2.4.5's s4casting model-card link: Alliander removed `model_cards/transformer-lianderpower-v1/` on 9 November 2026 (commit `59be67c`, "added template model card and addressed open-source weights comments"), replacing it with a template. The card is now meant to be published only on Hugging Face, where no model was found on 16 November.
- Footnote and `_data/models.yml` source now link to the last commit with the card (`86dedc1`). §2.4.5's sentences about the card are in the past tense and say when it was removed; the figures quoted from it are unchanged.

## 2026-11-16 (§2.7.1 Fusion strategies)

**Why.** §2.7 covered fusion in one paragraph (shared space, cross-attention, one token stream), but §4.6 proposes "cross-attend X with Y" three times and §5.1/§5.4 say "fuse the encoders" without saying how. Barton chose a new child page over expanding §2.7 (already ~160 lines) or putting it in §5.4 (general material tied to one case study).

**New page.** `chapter-2-fm-foundations/2-7-1-fusion-strategies.md`, child of §2.7 (which now has `has_children: true`, like §2.4). Sections: fusion vs alignment; early/intermediate/late fusion; mechanisms (concatenation, gating, FiLM, cross-attention, bottleneck, one stream); fusing into a pretrained model (from scratch / frozen FM + adapter / joint pretraining); different rates and missing modalities; three checks that a fusion does anything (beat the best single-modality model, shuffle the second modality, report by availability); a table matching patterns to UES pairings, labelled as these notes' starting choices with only the solar rows backed by published energy results.

**New references (8), each checked on arXiv and, where a DOI exists, Crossref:** `baltrusaitis2019mmlsurvey` (TPAMI 41(2)), `nagrani2021mbt` (NeurIPS 2021), `arevalo2017gmu` (arXiv), `perez2018film` (AAAI 32(1)), `tsai2019mult` (ACL 2019), `jaegle2021perceiver` (ICML 2021), `shukla2021mtan` (ICLR 2021), `neverova2016moddrop` (TPAMI 38(8)). Claims from the paper body rather than the abstract, read on ar5iv: the survey's early/late fusion trade-offs (§VI-A), TFT's static covariate encoders (§4), MBT's mid-fusion result and "fusion layer may need to be tuned" limitation, ModDrop's robustness to missing channels. Reused from §2.7: TFT, SysCaps, UniCA, HORAI, missing-modality survey, Tan et al., Sridhar et al., TRACE, SolCloudLLM, Baguan-solar.

**Links added.** §2.7 (pointer after the three fusion bullets; footer Next), §2.8 (footer Previous), Chapter 2 index table, README structure row, §4.6 (metadata-conditioned load FM and grid-load bridge), §5.1 Phase 2, §5.4 (paragraph after the encoder table).

**`scripts/link_glossary.py`.** Added `multimodal` to the words that block linking `transformer`, so "Multimodal Transformer" (MulT, a model name) is not linked to the glossary's transformer entry, as was already done for "Temporal Fusion Transformer".

**Considered and not done.**
- A glossary term "Multimodal fusion": the linker's `multimodal` → Multimodality rule would win the tie at the same position, so it would need linker changes; left for later.
- Appendix D entries for TFT, MulT, Perceiver: they are architectures rather than pretrained models, like most of §2.6's examples.
- No version bump in Appendix C; left to the next release.

## 2026-11-16 (SolCloudLLM wording; Van Hentenryck published version)

- §2.7, SolCloudLLM bullet: the text said a simple physical method "often beat the deep models" in few-shot settings. The paper's abstract says SolCloudLLM itself was best in nearly all few-shot settings, and that it was the *other* deep-learning baselines that degraded and were often outperformed by the physical method. Reworded to match. Found while writing §2.7.1.
- §4.7.3 and `vanhentenryck2025optlearning`: *Optimization learning* is published as "Trustworthy optimization learning: a brief overview", *Mathematical Optimization for Machine Learning* (De Gruyter, 2025), pp. 121–136. Matched on author, year and abstract (identical to the arXiv abstract except the added word "trustworthy"). The chapter's full text was not readable, so the figures in §4.7.3 (gaps under 0.5%, under an hour, about 25,000 instances per second) are still from the preprint, and the footnote says so. Bib entry changed from `@misc` to `@incollection`, arXiv ID kept.

## 2026-11-18 (Playground link)

**Why.** Barton asked to add a link to the companion playground (`https://bartonchentw.github.io/FM4UES-playground/`) in the repo and on the web page.

**Changes.**
- `_config.yml` & `_includes/nav_footer_custom.html`: added `playground_url` and an "FM4UES Playground" link with a play-circle icon under the dark-mode button (above "Source on GitHub"), so it appears in the desktop sidebar and mobile footer on every page.
- `index.md`: added a pointer to the playground under "How to use this document".
- `README.md`: added a "Hands-on playground" link right under the "Read online" link.
- `.github/lychee.toml`: excluded `https://bartonchentw.github.io/FM4UES-playground/` alongside `/FM4UES/` after verifying it responds 200 OK, avoiding `bartonchentw.github.io` connection-reset flakes on GitHub Actions runners.

## 2026-11-19 (Heat pumps in §3.7; energy fusion comparisons in §2.7.1; chapter diagrams; tool & G9 citations; consistency fixes)

**Why.** Barton asked to pick up improvements from the to-do list, structure, and information gaps in a 30–60 minute batch.

**1. Consistency & script fixes.**
- **§2.4:** updated the sub-page list from pre-v3.0 numbering (`2.4.5` geospatial / `2.4.6` load) to the actual five sub-pages (`2.4.1`–`2.4.5`) and updated §2.4.2's status to "first released models, moving fast".
- **§4.7:** fixed the stale `4.9.1`–`4.9.3` link labels to `4.7.1`–`4.7.3`.
- **§4.7.1:** fixed the pre-v3.2 contradiction in Step 2 claiming `TabPFN-TS` takes static metadata (aligned with §2.4.1 and §4.1: `Chronos-2`, `TimesFM 3.0`, `TiRex-2` and `Timestral` model covariates jointly, `TabPFN-TS` drops static covariates, and `TimesFM 2.5` accepts static covariates via XReg).
- **`scripts/link_glossary.py` & `scripts/link_models.py`:** normalized `glob` paths with `.replace('\\', '/')` and opened/wrote files in UTF-8 with `\n` line endings so `SKIP_FILES` and `ONLY_IN` work on Windows as on POSIX; added `'charge points, transformers'` and `'250 kVA transformer'` to `SKIP_IF_LINE['transformer']` so electrical transformers in §3.7 are not linked to the ML Transformer entry.

**2. Heat pumps and building thermal mass in §3.7 (+ §4.6, G10, Appendix E).**
- Added a new subsection **Heat pumps and building thermal mass** to **§3.7** (title and intro updated, along with `chapter-3-sim-opt/index.md`, `index.md`, `README.md` and `chapter-4-directions/index.md`'s Previous link), covering: conic temperature-aware European optimisation (`malacek2026temphp`, up to 22% cost cut), Swiss wholesale aggregation (`ellemund2026biddingflex`, Losone, 98% savings), distribution-grid peak synchronisation (`hein2026pricepeaks`, 97-bus feeder, 253% transformer load at 30% penetration), HVAC virtual-battery mixing inefficiency (`lin2025airmixing`), `VB-NET` physics-constrained grey-box virtual-battery learning (`qi2026vbnet`, 2–6% adaptation data), and `amria2026tsfmmpc` testing TSFMs inside residential heat-pump MPC (input–response recovery needs independent control excitation in context even after fine-tuning).
- Updated §3.7's dated search (arXiv, 19 November 2026: 2 FM hits, 51 HP flexibility hits, 4 aggregate-learning hits, no pretrained thermal-flexibility FM) and linked `amria2026tsfmmpc` in **§4.6** (T12) and **§6.1** (G10).
- Added `amria2026tsfmmpc` (verified from OpenAlex and arXiv HTML affiliations) to `_data/institutes.yml` under **University of Freiburg** (5 → 6 papers) and **Norwegian University of Science and Technology** (1 → 2 papers), keeping descending count / alphabetical order; updated `appendices/e-research-institutes.md` from 144 to 145 publications.

**3. Information gaps (`TODO.md` & `refs-to-add.md`).**
- **§2.7.1:** added two in-domain energy studies comparing fusion stages under "Where to fuse": sky-image solar ramp forecasting (`zhang2023skyfusion`, early gated transformer vs late CNN) and 9-sensor building energy forecasting (`hasan2026multisensor`, early vs late vs attention-weighted).
- **Tool & mission citations:** cited `crawley2001energyplus` (§3.2, §3.4), `fritzson2020openmodelica`, `ihlemann2022spineopt`, `howells2011osemosys`, `coffrin2018powermodels` (§3.4), and `drusch2012sentinel2` (§4.5).
- **§3.3 & §6.1 G9:** cited `ledee2025messurrogate` in §3.3's amortisation argument, and cited `ledee2025messurrogate`, `sharif2021renovationvae` and `gasse2019learn2branch` in G9 (closing the last uncited gap in §6.1).
- **§5.3.4:** added an explicit defence of `embodied_emissions` on the device token, linking to whole-life carbon in §3.5.

**4. Diagram redesigns (`diagram-ideas.md`).**
- Replaced the four remaining TOC flowcharts on chapter landings with substantive domain diagrams: **Chapter 1** (bespoke-per-study vs amortised FM cost structure), **Chapter 2** (the five design decisions D1–D5 anchored by D2 basic element and D5 UES evaluation), **Chapter 3** (the twelve tasks T1–T12 arranged as inputs → building → inner solvers → expensive outer loops → outcomes), and **Chapter 5** (bipartite carrier-bus and device graph of the 50-building district, including the one-way quality edge `B3 → B4`).
- Also inserted the bipartite graph diagram in **§5.3.3** and annotated **§4.7**'s Tier 1 → Tier 2 → Tier 3 diagram with what changes at each tier.

**References (bib 337 → 351).** 14 new BibTeX entries (`crawley2001energyplus`, `howells2011osemosys`, `ihlemann2022spineopt`, `fritzson2020openmodelica`, `coffrin2018powermodels`, `drusch2012sentinel2`, `zhang2023skyfusion`, `hasan2026multisensor`, `malacek2026temphp`, `ellemund2026biddingflex`, `hein2026pricepeaks`, `lin2025airmixing`, `qi2026vbnet`, `amria2026tsfmmpc`), all verified via Crossref, arXiv API and OpenAlex.

**Version:** Version 3.4 is recorded in Appendix C, `_config.yml` and the README.

**Verified:** local script checks pass with 0 missing/unused bib keys (351/351), 0 footnote mismatches across all public pages, balanced `{}` in `.bib`, 0 broken internal `.html` links or `#anchors`, `link_glossary.py` and `link_models.py` re-run cleanly without touching `SKIP_FILES`, and `_data/institutes.yml` ordering and publication counts verified. Note: a full Jekyll build was not run locally (no Ruby/Jekyll in this environment); GitHub Actions `site-check.yml` and `link-check.yml` cover the live build and external links.

## 2026-11-20 (Platonic Representation Hypothesis in §2.7)

**Why.** Barton asked to add the Platonic Representation Hypothesis (PRH) and its limits for UES as a focused subsection of §2.7, with light cross-references, not a new page.

**Changes.**
- **§2.7:** new subsection "Do unimodal models converge? The Platonic Representation Hypothesis" under "How models combine modalities", just before the pointer to §2.7.1. It gives the hypothesis (`huh2024platonic`, with the survey `lu2025reppotentials` for the follow-up work). It then covers what would follow for the unimodal FMs of §2.4: post-hoc connection through relative representations (`moschella2022relrep`) or unsupervised embedding translation (`jha2025universalgeometry`), each with its limit (shared anchors; text only; attribute leakage, linked to §2.8 dimension 8). Last comes the UES caveat (`tjandrasuwita2025alignment`): alignment and its value depend on how much unique versus redundant information the modalities carry, which motivates designed fusion (§2.7.1).
- **§2.8 dimension 3:** CKA (`kornblith2019cka`) as a representation-similarity check beyond task accuracy, noting it needs paired inputs across modalities.
- **§4.9:** one sentence after the discussion of shared learned representations, linking to the new §2.7 subsection.
- **§5.5 risk 4:** models trained on the same simulators may align on shared simulator simplifications; latent similarity does not imply feasibility (conservation, capacity bounds; §5.4 physics loss). This is the notes' own reasoning, uncited.
- **Appendix A:** glossary entry "Platonic Representation Hypothesis"; matching line in `TERMS` of `scripts/link_glossary.py`.

**References (bib 351 → 357).** All six checked on DataCite (arXiv DOI, title, authors) and Semantic Scholar (venue, abstract); venues confirmed by arXiv comments or journal refs where present (ICML 2025, ICLR 2023, ICML 2019, EMNLP 2025), and Crossref for the EMNLP DOI and pages. Claims are taken from the abstracts. dblp was not used (it now serves an anti-bot challenge to scripts). Pages for the PMLR and NeurIPS entries were left out rather than guessed.

**Considered and not done.** A §5.2 callback (§5.5 risk 4, on synthetic-first data, is the closer fit). Adding the six papers' institutions to Appendix E: none of them builds, pretrains, adapts or evaluates an energy foundation model in the sense Appendix E uses, and two (relative representations, CKA) are not about foundation models at all.

**Version:** released as 3.5 (Barton's call), recorded in Appendix C, `_config.yml` and the README. The 3.5 entry also lists the two corrections from PR #69 (SolCloudLLM wording; published Van Hentenryck chapter), which merged after the 3.4 text was written.

**Verified:** footnote refs and definitions match on all changed pages; all six keys in the bib and cited; no duplicate keys; balanced `{}`; the new `#do-unimodal-models-converge-the-platonic-representation-hypothesis` anchor resolves from §2.8, §4.9, §5.5 and Appendix A; `link_glossary.py --dry` and `link_models.py --dry` report 0 changes.

## 2026-11-22 (TODO follow-ups: FiLM energy studies, multimodal-fusion glossary, Spoek v2 full text, TimesFM 3.0 licence)

**Why.** Barton asked to work through the open follow-up items in `TODO.md` suggested after the v3.5 release.

**Changes.**
- **§2.7.1 (`chapter-2-fm-foundations/2-7-1-fusion-strategies.md`):** replaced the "not been tested" note in the FiLM bullet and updated row 1 of the pairing table (`Building attributes → building load`) with two verified 2026 energy studies: `xie2026pvfilm` (*Algorithms* 19(8), 646, Crossref + OpenAlex abstract — Physical FiLM on static installed capacity in multi-station PV forecasting, −21.6% MSE vs PatchTST and −44.0% vs Autoformer) and `soleimani2026bcnp` (`arXiv:2607.16168`, HTML full text — FiLM decoder conditioning in an Attentive Neural Process on user-disjoint SGSC smart-meter splits, −7.9% MAE and −6.9% CRPS vs ANP, conditioning on context-inferred behavioural classes rather than external register attributes). Noted explicitly that FiLM conditioning of a pretrained load model on real building-register attributes remains untested. Updated `last_reviewed` to `2026-11-22` and linked `PatchTST` via `scripts/link_models.py`.
- **Glossary (`appendices/a-glossary.md`, `scripts/link_glossary.py`, `chapter-2-fm-foundations/2-7-multimodal-models.md`):** added `Multimodal fusion` (`#multimodal-fusion`) in alphabetical order before `Multimodality`, inserted `(r'multimodal fusion', 'multimodal-fusion', False)` ahead of `multimodality|multimodal` in `TERMS`, and updated `cands.sort()` to `cands.sort(key=lambda x: (x[0], -(x[1] - x[0])))` so longer matches win ties at the same start offset. Re-running `scripts/link_glossary.py` linked `multimodal fusion` on §2.7 line 43 with no unintended changes elsewhere.
- **§4.1 (`chapter-4-directions/4-1-off-the-shelf-fms.md`):** read Sections 5.3–5.4 of `spoek2026tabpfndh` (`arXiv:2608.20024` v2 HTML) and restored the verified daily CVRMSE critical-difference findings (α = 0.05: TabPFN-TS within the critical difference of Chronos-2 on both networks; Munich leading group vs broader Flensburg group) and PIT calibration findings (Chronos-2 full-year CRPS 60.49 vs 63.66 kW in Munich and 5.62 vs 5.94 MW in Flensburg; TabPFN-TS shifting toward higher PIT values in Munich and Chronos-2 showing upper-tail under-coverage in the highest PIT bin on both networks). Updated `last_reviewed` to `2026-11-22`.
- **TimesFM 3.0 (`chapter-2-fm-foundations/2-4-1-time-series-fms.md`, `chapter-4-directions/4-1-off-the-shelf-fms.md`, `_data/models.yml`, `references/fm-for-ues.bib`):** re-checked `google-research/timesfm` README on 22 November 2026 — still no paper; recorded the `timesfm-non-commercial-license-v1.0` weight restriction (commercial/production use via Google Cloud / BigQuery ML) and added the Hugging Face checkpoint URL to `_data/models.yml`.
- **`TODO.md`:** marked the FiLM (§2.7.1), `multimodal fusion` glossary, and Spoek v2 full-text items done; appended dated status checks for TimesFM 3.0 and EDPB Guidelines 02/2026 (public consultation closed 30 October 2026; final adopted version not yet published).

**References (bib 357 → 359).** Added `xie2026pvfilm` (Crossref + OpenAlex; `10.3390/` already excluded in `.github/lychee.toml`) and `soleimani2026bcnp` (DataCite + arXiv HTML). Neither builds or adapts a foundation model, so neither was added to `_data/models.yml` or `_data/institutes.yml`.

**Checked and left open.** `ferdaus2025cleanenergy` journal §5.2 (Elsevier/ScienceDirect behind scripted block), Geo2UBEM and DBE-Fed (SSRN blocked), SCAle-BEM and Sketch-to-Energy (Elsevier blocked), `zaman2025bloomllm` (ACM DL blocked; title/abstract confirmed on OpenAlex `10.1145/3736425.3770103`), `wang2025llmstatedpref` (`arXiv:2503.10652` has no HTML/ar5iv text and needs PDF inspection), Swiss national data platform operational status (StromVG Art. 17g / UVEK 2025 constitution process confirmed, live research-access status not yet verified), and §4.9's own measured chained example.

**Verified:** local verification script confirms 359 bib entries, 0 duplicate keys, balanced `{}`, matching footnotes on all changed pages, valid `_data/models.yml` entries, resolving `#multimodal-fusion` / `2-7-1-fusion-strategies.html` links, and `link_glossary.py --dry` / `link_models.py --dry` reporting `links 0`.

## 2026-11-24 (Tool & textbook citations, §2.3/§2.7.1/§5.1 diagrams, playground benchmarks in §4.1/§4.9, Wang 2025 full text, and status review pass)

**Why.** Barton asked to execute all five recommended next-step tracks after PR #73 merged (`9063dbd`).

**Changes.**
- **Track 1 — Uncited tools, textbook & Bayesian baselines (`refs-to-add.md`, §3.2, §3.4, §2.8, §4.1, §4.2):**
  - Verified and cited canonical primary sources for **CitySim** (`robinson2009citysim`, Building Simulation 2009, §3.2 and §3.4), **SimStadt** (`nouvel2015simstadt`, CISBAT 2015, §3.4), **CityBES** (`chen2017citybes`, *Applied Energy* 205, §3.4), **DisHeatLib** (`ait2026disheatlib`, `AIT-IES/DisHeatLib` GitHub repository, §3.4), and **PyCity** (`schiefelbein2019pycity`, *Building and Environment* 149, confirmed via `RWTH-EBC/pyCity` README, §3.4).
  - Added **Hyndman et al. (2026)** Chapter 15 ("Foundation forecasting models", `hyndman2026fpppy`) in §4.1, **Scutari (2010)** (`bnlearn`, `scutari2010bnlearn`) in §2.8 Dimension 6 as a classical Bayesian-network baseline, and **Sokol, Cerezo Davila & Reinhart (2017)** (`sokol2017bayesianarchetypes`) in §4.2's hierarchical calibration section. Marked §A2, §A3, §B and §C complete in `refs-to-add.md`.
- **Track 2 — Mechanism diagrams (`§2.3`, `§2.7.1`, `§5.1`, `diagram-ideas.md`):**
  - Added a four-requirements filter diagram (`flowchart TD`) to §2.3.2 showing why the power-grid bus passes R1–R4 while all five building candidates fail or trade off.
  - Added an Early / Intermediate / Late fusion mechanism diagram (`flowchart LR`) to §2.7.1.
  - Upgraded §5.1's roadmap flowchart into three validation tiers (grounded in precedent, partial precedent, open scientific bets) and updated `diagram-ideas.md`.
- **Track 3 — Companion Playground benchmarks (`§4.1`, `§4.9`):**
  - Added Module 1 of the companion [FM4UES Playground](https://bartonchentw.github.io/FM4UES-playground/)'s full-year 2019 day-ahead benchmark (Swiss electricity load & German solar PV, NVIDIA Quadro RTX 6000) to §4.1 (`Chronos-Bolt`, `Chronos-2`, `Chronos-2 + weather`, `TimesFM 2.5`, `TiRex` vs `Last week`, `Ridge`, `LightGBM`), including runtime, GPU energy, `fp16` precision trade-offs, and peak/daytime/negative-output regimes.
  - Added Module 1's forecast-to-balancing-cost chain (`80 EUR/MWh` upward shortfall, `40 EUR/MWh` downward surplus) to §4.9 (`Chronos-Bolt` lower MAE than `LightGBM` yet higher annual balancing cost, `136.8` vs `132.3 MEUR/yr`; `Chronos-2 + weather` cutting balancing cost to `127.2 MEUR/yr` on Swiss load and from `547.5` to `270.3 MEUR/yr` on German solar PV).
- **Track 4 — Wang, Pawlak & Sivakumar (2025) full text (`§4.3`, `arXiv:2503.10652`):**
  - Decoded the `arXiv:2503.10652` PDF and replaced the "abstract does not report" note in §4.3 with verified full-text results on choice-distribution alignment (Jensen–Shannon distance, DeepSeek-R1 vs mixed-logit and non-reasoning LLMs) and stratified household subgroup variation (`With-Seniors` / `With-Children`).
- **Track 5 — Status review pass & linkers:**
  - Promoted 51 complete pages (39 section pages, 5 appendices, 7 landing/index pages) from `status: draft` to `status: reviewed`, kept the five partial Chapter 4 pages (`4-1`–`4-4`, `4-9`) as `draft`, and set `last_reviewed: 2026-11-24` on all modified pages (`2-3`, `2-7-1`, `2-8`, `3-2`, `3-4`, `4-1`, `4-2`, `4-3`, `4-9`, `5-1`).
  - Re-ran `scripts/link_glossary.py` and `scripts/link_models.py _data/models.yml` (linked `MILP` in §4.9, `TimeGPT`, `Moirai` and `Chronos-Bolt` in §4.1, and `LLaMA` in §4.3); updated `TODO.md`.

**References (bib 359 → 367).** Added 8 verified entries (`robinson2009citysim`, `nouvel2015simstadt`, `chen2017citybes`, `ait2026disheatlib`, `schiefelbein2019pycity`, `scutari2010bnlearn`, `hyndman2026fpppy`, `sokol2017bayesianarchetypes`).

**Verified:** local verification script confirms 367 bib entries, 0 duplicate keys, balanced `{}`, 0 footnote mismatches across all 56 chapter/appendix pages, all 8 new keys cited, resolving internal links/anchors on all modified pages, valid `flowchart` Mermaid blocks without HTML tags in node labels, and `link_glossary.py --dry` / `link_models.py --dry` reporting `links 0`.

## 2026-11-30 (Release v3.6)

**Why.** Barton asked for the v3.6 entry after PR #74 merged (`74b957b`).

**Changes.** Appendix C has a 3.6 entry covering PR #73 (2026-11-22) and PR #74 (2026-11-24), both merged after 3.5. `notes_version` and `notes_version_date` in `_config.yml` and the README Status line now read 3.6 / 30 November 2026. Counts: 44 section pages (unchanged), 367 bib entries, 55 entries in `_data/models.yml`, 202 in `_data/institutes.yml`.

**Still to do after merge:** tag the merge commit and run `gh release create v3.6 --target main --title "Version 3.6" --notes-file notes.md` (CONTRIBUTING.md).

## 2026-12-01 (Release v3.6 published + Playground Modules 1–4 & single-building / multi-carrier hub benchmarks integrated)

**Why.** Barton asked to execute Tracks 1, 3, and 2 after PR #75 merged (`c1b571f`).

**Changes.**
- **Release v3.6 & git cleanup:** Published GitHub Release `v3.6` on `main` (`c1b571f`), fast-forwarded local `main`, and removed merged local branches `release/v3.6` and `docs/tools-diagrams-benchmarks-review`.
- **Companion Playground (`FM4UES-playground`, PR #1):** Added and executed `module1_timeseries/03_single_building_benchmark.ipynb` (OPSD Konstanz `Residential5`, `Residential4`, `Industrial1`, 365 days `2016-10`–`2017-09` with measured weather and synthetic AR(1) NWP noise) and `module1_timeseries/04_multicarrier_hub_dispatch.ipynb` (50-building district hub from `DE_KN_residential1`, 365 days `2016-03`–`2017-03`, HiGHS two-stage LP with carried battery + thermal tank SoC, cross-carrier spillover and storage-buffering ablations); rebuilt `benchmarks/summary_*.csv` and `docs/benchmarks.html` across all 11 notebooks with zero audit issues.
- **Playground Module 1 additions (`§4.1`, `§4.9`):** Integrated Module 1 `02b_recent_holdout_solar.ipynb` (2026 German solar PV hold-out, archived Open-Meteo forecasts retaining 92–97% of measured-weather gain, `17.9%` capacity-scaling error) and `03_single_building_benchmark.ipynb` into `chapter-4-directions/4-1-off-the-shelf-fms.md`, and `04_multicarrier_hub_dispatch.ipynb` (`Oracle 32,706 EUR/yr`, `LightGBM 50,973` vs `Chronos-2 + weather 53,931`, `3,158 EUR/yr` heat-only spillover, `24.4–33.3%` storage buffering) into `chapter-4-directions/4-9-ecosystem.md`.
- **Playground Modules 2–4 integration (`§2.4.4`, `§4.2`, `§2.7`, `§2.7.1`, `§2.4.2`, `§4.7.2`):** Added measured Module 2 Chicago EUI cross-split validation (`TabPFN v2` & `TabICLv2` vs OLS/GBDTs, calibration and stock bias) to §2.4.4 and §4.2; Module 3 IGN 20 cm rooftop PV probes (`SatlasPretrain` vs local VLMs) and 600-building Chicago aerial–tabular ablation to §2.7 and §2.7.1; and Module 4 `GENCO Base` contingency checks (30/118-bus OPF gap, slack-bus error concentration, contingency-depth scaling, and `54.0×` forward vs `11.2×` end-to-end speedup) to §2.4.2 and §4.7.2. Widened `.github/lychee.toml` exclusion to all `FM4UES-playground/` subpages. Updated `last_reviewed: 2026-12-01` across all 8 modified pages and logged progress in `TODO.md`.

## 2026-12-06 (Checklist & reading paths, G12, draft promotion, Dec 2026 citation refresh, and lychee fix)

**Why.** After merging PR #76 and deciding to keep `FM4UES-playground` and `FM4UES` maintained separately, Barton asked for a notes-only polish pass covering Appendix B, §1.4, §4.9→§6.1, Dec 2026 verification checks, and `.github/lychee.toml` flake removal.

**Changes.**
- **Appendix B & §1.4 (`appendices/b-checklist.md`, `chapter-1-background/1-4-why-now-and-how-to-use.md`):** Added items 14–17 to the pre-project checklist (modality-shuffle & single-modality baseline check, downstream dispatch cost vs point error, meter-data privacy audit, and weight/corpus licence fit) and added a 4-track *Reading paths by role* table to §1.4.
- **Closed §4.9 → §6.1 loop & promoted Chapter 4 pages (`chapter-6-outlook/6-1-open-gaps.md`, `chapter-4-directions/4-9-ecosystem.md`, `4-2-fms-for-building-stocks.md`, `4-4-generative-design.md`, `2-7-multimodal-models.md`):** Logged **G12** (coupled ecosystem interfaces and error propagation) in §6.1, linking back from §4.9; promoted complete survey pages §4.2 and §4.4 from `draft` to `reviewed`; refreshed the 20 October 2026 dated arXiv searches in §2.7, §4.2 and §4.4 on 6 December 2026 (0 new matching papers).
- **Dec 2026 external verification (`references/fm-for-ues.bib`, `_data/models.yml`, `2-4-1`, `4-1`, `3-7`, `4-6`, `4-8`):** Upgraded `mistral2026timestral` from blog-only to technical report `arXiv:2610.37585` (27 October 2026, Petralia et al. / Mistral AI, Decoupled Horizon Forecasting); recorded NeurIPS 2026 oral acceptance for `podest2026tirex2`, IEEE IES ONCON 2026 for `hein2026pricepeaks`, and NeurIPS 2026 TS-LIMITS Workshop for `amria2026tsfmmpc`; confirmed TimesFM 3.0 still has no paper and EDPB Guidelines 02/2026 still await final adoption; updated §4.8.1 on Switzerland's national Datahub (2025–2027 transition phase toward 2027 operation).
- **CI hygiene (`.github/lychee.toml`):** Excluded self-repo `https://github.com/BartonChenTW/FM4UES/blob/main/` URLs (which `site-check.yml` / local repo already cover, stopping intermittent GitHub `503` failures on runners). Updated `TODO.md` and set `last_reviewed: 2026-12-06` on all modified pages.

## 2026-12-06 (Release v3.7)

**Why.** Barton asked for the local git tidy-up and Version 3.7 release PR after PR #77 merged (`e860b73`).

**Changes.** Added the 3.7 entry to `appendices/c-version-history.md` covering PR #76 (2026-12-05) and PR #77 (2026-12-06), updated `notes_version` and `notes_version_date` in `_config.yml`, updated `README.md` (Version 3.7 / twelve open gaps G1–G12), and set `last_reviewed: 2026-12-06` on Appendix C. Counts: 44 section pages, 367 references, 55 models in `_data/models.yml`, 202 institutions in `_data/institutes.yml`.

**Still to do after merge:** tag the merge commit on `main` and publish GitHub Release `v3.7` via `gh release create v3.7` (`CONTRIBUTING.md`).

## 2026-12-23 (Planning notes removed)

**Why.** The planning-notes file was only excluded from the site build, not from this public repository, and part of it was out of date.

**Changes.** Deleted the file, after moving the parts still worth keeping to a private location. Removed it from `_config.yml`'s `exclude:` list and from `scripts/build_ai_files.py`, and shortened the mentions of it in `TODO.md`, `outline.md` and earlier entries of this log. No published page changed.

## 2026-12-24 (Paper watch: a monthly list of new papers)

**Why.** Barton asked for a monthly search for new papers that proposes candidates and changes nothing by itself.

**Changes.** New `scripts/paper_watch.py` (standard library only), its settings `scripts/paper_watch.toml` (eleven topics from Chapters 2–4), tests without internet in `scripts/test_paper_watch.py`, and the workflow `.github/workflows/paper-watch.yml` (1st of the month and by hand; `contents: read`, `issues: write`). It searches OpenAlex and arXiv without a key and opens one issue with at most 25 papers. Short entry in `CONTRIBUTING.md`. No published page changed; `scripts/` is already excluded from the site and from the AI-readable copies.

**Decisions.** The earlier issues with the label `paper-watch` are the memory, because a workflow cannot commit to `main`. The search looks back 60 days, not 31, because journal papers reach the databases late. Abstracts are quoted from arXiv (CC0) and, for journals, only from papers with a Creative Commons licence that allows adaptations.
