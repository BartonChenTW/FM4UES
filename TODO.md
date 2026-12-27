# TODO

Private working list — excluded from the Jekyll site via `_config.yml`. Key changes are recorded in [log.md](log.md).

Items tagged **[Claude]** are suggestions from Claude (2026-09-11), not yet agreed. Untagged items are Barton's.

## Aim of the repo

- A living knowledge base that helps people in the urban energy systems (UES) domain learn about foundation models (FMs).
- Long-term goal: build an FM for UES.

## In progress

- [ ] 

## Next

- [ ] **Paper watch (2026-12-24): after the first two or three monthly lists, adjust the search words** in `scripts/paper_watch.toml`: which topics brought papers worth ticking, and which only noise?
- [x] ~~**Van Hentenryck, *Optimization learning* (§4.7.3): check the published version.**~~ **Done 2026-11-16.** The published chapter (De Gruyter 2025, pp. 121–136, doi:10.1515/9783111376776-009) is the same work retitled: its abstract matches the preprint's word for word apart from "trustworthy" in the first sentence (Crossref and OpenAlex). The publisher page and full text were not readable, so the footnote cites the chapter but says the figures were read in the preprint.
- [x] **Improve the three weakest Chapter 4 sections** (review of 2026-10-02). **Done 2026-10-03**; see log.md.
  1. **§4.7.1 Tier 1.** The oldest page in the chapter, with one footnote in about 1,080 words.
     - Model facts now contradict Appendix D: "Chronos-2 ships in five sizes from 9M to 710M" describes the original Chronos.
     - It recommends Moirai's multi-patch design and Moirai 2.0 for a covariate-heavy problem, though Moirai 2.0 dropped that design and §2.4.1 says it ignores covariates.
     - "Nothing in the TSFM literature handles…" claims are uncited.
     - l.29–37 copies §3.3 word for word.
     - Undefined jargon ("DLinear-class", "autoregressive rollout"), and reviewer-facing tone.

     Half-day rewrite plus 4–6 sources, most already in refs-to-add §B and the bib.
  2. **§4.5–§4.6 the task screen.**
     - No citations at all.
     - T3 is marked "Solved", which §2.4.5 contradicts for single buildings.
     - §4.1 l.29 points to a T3 discussion in §4.6 that doesn't exist.
     - The S1–S5 and T1–T11 labels and the ✔/◐/✘ marks are not explained on the page.
     - §4.6 explains only some rows.

     Half-day.
  3. **§4.8.3–§4.8.4 evaluation and budget.**
     - Several uncited paraphrases (l.44, l.77, l.82, l.99).
     - An unexplained "CHF 30k/year" figure.
     - Grant and paper strategy ("reviewers who know the field will notice", the publication-format advice) mixed into a survey page, without §4.7's "proposal" label.

     Half-day.
- [ ] **Follow-ups from §2.7 Multimodal models (v3.0).**
  - ~~Confirm venues that come only from arXiv comments (Time-LLM ICLR 2024, SysCaps ICLR 2025, Wu et al. TMLR).~~ Done 2026-11-02 on OpenReview: Time-LLM and SysCaps confirmed; Wu et al. is TMLR 2026, not 2024 (corrected).
  - Check that the journal version of the clean-energy review (`ferdaus2025cleanenergy`) keeps its section 5.2 on fusion.
  - Watch for a multimodal load model conditioned on real building-register attributes. None existed at the dated search (2026-10-20).
- [ ] **Follow-ups from §2.7.1 Fusion strategies (2026-11-16).**
  - ~~Look for energy studies that compare early, intermediate and late fusion (e.g. sky-image solar forecasting), to replace the audio-visual MBT result as the main evidence on where to fuse.~~ **Done 2026-11-19:** added in-domain energy fusion comparisons in §2.7.1 (`zhang2023skyfusion` for sky-image solar forecasting; `hasan2026multisensor` for multi-sensor building energy forecasting).
  - ~~Look for FiLM-style or gated conditioning of a load model on building attributes; the attributes → load row of the pairing table is currently a proposal.~~ **Done 2026-11-22:** added in-domain energy FiLM studies in §2.7.1 (`xie2026pvfilm` for multi-station PV capacity conditioning; `soleimani2026bcnp` preprint for behaviour-conditioned residential load); FiLM conditioning of a pretrained load model on real building-register attributes remains untested.
  - ~~Decide whether "multimodal fusion" deserves a glossary entry (needs a linker change, see log).~~ **Done 2026-11-22:** added `Multimodal fusion` to Appendix A and fixed `scripts/link_glossary.py` to prefer longer matching phrases at the same start offset.
- [ ] **Follow-ups from v3.1 (flexible loads).**
  - ~~Rank G10 against G1–G9.~~ Done 2026-10-20 (v3.2): between G4 and G5, label kept.
  - ~~Re-check the 2026 preprints in §2.4.2 and §3.7 for published versions.~~ Done 2026-11-02 for the whole bibliography: 96 arXiv-only entries checked against arXiv, Semantic Scholar and Crossref; 20 updated (see log). Repeat every few months.
  - ~~Consider whether heat pumps and building thermal mass belong in §3.7 alongside EVs and data centres.~~ **Done 2026-11-19:** added "Heat pumps and building thermal mass" to §3.7 with six verified sources (`malacek2026temphp`, `ellemund2026biddingflex`, `hein2026pricepeaks`, `lin2025airmixing`, `qi2026vbnet`, `amria2026tsfmmpc`), linked in §4.6 and G10.
- [x] **Smaller items from the same review.** **Done 2026-10-20 (v3.2)**; the §4.8 units item had already been fixed.
  - §4.9's Demand row says "Mature" without "for aggregated load" and links §2.4.2 instead of §2.4.5. Neither §4.9 Shape 1 nor §4.6 links §2.7 "Multimodal models".
  - §4.6 doesn't define CESAR-P and has no citations.
  - §4.7.3 repeats a sentence (l.41) and doesn't yet cite Lédée et al. 2025 (refs-to-add A1).
  - §4.5's S1–S5 task screen and its sub-field table use different axes.
  - §4.8 l.50 mixes power and energy units ("kW electricity versus MWh seasonal heat storage").
  - §3.3's runtime table is uncited, and §3.3 has no citations.
- [ ] **Follow-ups from v3.2 (Chapter 4 stubs, 2026-10-20).**
  - ~~Read the Spoek et al. v2 full text: the "critical difference" and calibration wording were dropped from §4.1 because the v2 abstract no longer supports them.~~ **Done 2026-11-22:** read arXiv:2608.20024 v2 Sections 5.3–5.4 and restored verified critical-difference (Munich vs Flensburg) and PIT calibration (upper-tail under-coverage) findings in §4.1.
  - Read the sources listed as not verified in the research notes before citing them: Geo2UBEM (LLM parameter inference for UBEM, SSRN), the 2026 *Energy and Buildings* zoning and geometry papers (SCAle-BEM, Sketch-to-Energy, thermal-zoning automation), ~~Sokol et al. 2017 on Bayesian residential archetypes~~ (**Done 2026-11-24** in §4.2).
  - ~~Wang, Pawlak & Sivakumar 2025 (§4.3): check the full text for variance and subgroup results.~~ **Done 2026-11-24:** read arXiv:2503.10652 full text (Tables 6–7, B7–B16) and added choice-distribution (Jensen–Shannon), mixed-logit comparison, and stratified subgroup findings (With-Seniors / With-Children variation) to §4.3.
  - TimesFM 3.0 is cited from its README only; replace with the paper when there is one. ~~Check TiRex-2's affiliations for Appendix D.~~ Done 2026-11-02 (NXAI, JKU Linz). (Re-checked 2026-12-06: TimesFM 3.0 still has no paper; `mistral2026timestral` upgraded to technical report `arXiv:2610.37585` and `podest2026tirex2` updated to NeurIPS 2026 oral.)
- [ ] **Follow-ups from v3.3 (privacy and federated learning, 2026-10-21).**
  - Read DBE-Fed (SSRN 2026, decentralised federated fine-tuning of TSFMs for buildings) before citing; it is the closest lead and only its title was readable.
  - `zaman2025bloomllm` (BuildSys 2025, LLM load forecaster with "99% membership privacy"): read the full text for what the metric measures.
  - ~~Check whether the Swiss national data platform (StromVG Art. 17g) is running and serving research requests under StromVV Art. 8a septies(5)(d).~~ **Checked 2026-12-06:** Swiss Datahub is in its 2025–2027 transition phase toward full national operation slated for 2027; updated §4.8.1 (re-check in 2027).
  - EDPB Guidelines 02/2026 on anonymisation are a consultation draft; check for the final version. (Re-checked 2026-12-06: consultation closed 30 October 2026; final adopted version still pending.)
  - Rank G11 again once G4 or G10 moves.
- [x] **Check the new site features in a browser.** **Done 2026-10-21** with a headless Chromium (Playwright) on the live site: footnote, glossary, section-title and model hover cards, diagram Enlarge and Open in new tab, dark mode (including the §4.9 labels) and phone width all work. Found and fixed (PR #58): the sidebar title overflowed the header on wide screens. Still open: the per-page view count stays hidden until "Allow using the visitor counter" is switched on in the GoatCounter site settings (the counter endpoint answers 403).
- [ ] **Key next step: improve Chapter 4 so it gives a more solid picture of what the future ecosystem of UES foundation models could look like** (Barton, 2026-09-29). **Progressed 2026-09-29:** new closing page [§4.9](chapter-4-directions/4-9-ecosystem.md) — components by layer (with basic element and status), interface types (physical quantities / shared representations / language), the concrete model-to-model interfaces, three shapes the ecosystem could take (one multimodal FM, a federation, an orchestrating agent), and what an ecosystem needs that no single model does. **Progressed 2026-10-20 (v3.2):** §4.9 now has FMI, HELICS and mosaik as templates and a worked example of forecast error carried into the dispatch decision, from published studies; the interface problem became G10 in v3.1. **Progressed 2026-11-24:** added the companion FM4UES Playground's measured forecast-to-balancing-cost chain (365 days of 2019 on Swiss load and German solar PV) to §4.1 and §4.9. **Progressed 2026-12-01:** integrated Playground Module 1's single-building electricity benchmark (`03_single_building_benchmark.ipynb`) into §4.1, Module 1's 50-building multi-carrier hub dispatch LP (`04_multicarrier_hub_dispatch.ipynb`) into §4.9, Module 1 `02b` (2026 solar PV hold-out) into §4.1, Module 2 (Chicago EUI) into §2.4.4 and §4.2, Module 3 (EO/VLM/aerial-tabular fusion) into §2.7 and §2.7.1, and Module 4 (`GENCO Base`) into §2.4.2 and §4.7.2. **Progressed 2026-12-06:** logged the coupled-ecosystem interface and error-propagation problem as [G12](chapter-6-outlook/6-1-open-gaps.md#g12) in §6.1, promoted §4.2 and §4.4 from `draft` to `reviewed`, and added role reading paths (§1.4) and Appendix B checks (items 14–17).
- [ ] **Follow-ups from §3.6 (social dimensions, 2026-09-29).** (a) **Done 2026-10-20 (v3.2)** as §2.8 dimension 8 and a §5.5 row: Kind 3 — the social properties of an FM itself (representativeness of training data, meter-data privacy, explainability, misuse) — was deliberately left out; it belongs in §2.8 (a new criterion) and §5.5. (b) Rai & Robinson 2015's finding is written from a search summary of its abstract (SSRN and ScienceDirect block scripted access); check against the paper. (c) Three of §3.6/§4.3's energy sources are 2026 arXiv preprints (AgentHomeID, Faiud et al., EqGrid); re-check for peer-reviewed versions. Faiud et al. is now in LNCS and BuildOcc in *SoftwareX* (bib and §4.3 updated 2026-10-20); EqGrid is now in the NLP4PI 2026 workshop proceedings (updated 2026-11-02). (d) T11's runtime ("minutes–hours") is an estimate, like the other rows.
- [ ] **Follow-ups from §3.5 (retrofit and whole-life carbon, 2026-09-29).** (a) **Done 2026-10-20 (v3.2)**: §3.5 "What learned models have been tried", with a dated search. Run a dated search for ML / foundation-model work on building LCA and on retrofit recommendation, and for any published paired (building, measure set) → (operational, embodied) corpus; §3.5 currently says honestly that no search has been run. (b) T10's runtime in §3.1 ("minutes–days") is an estimate like the other rows; source it or add a retrofit-loop row to §3.3. (c) **Done 2026-11-19**: `embodied_emissions` in the §5.3.4 device token defended and linked to §3.5. (d) §3.5 is written from abstracts and publisher/standards landing pages; EN 15978:2026's module list was cross-checked against secondary summaries, not the standard text.
- [x] **Fill in the four stub sections in Chapter 4.** [§4.1](chapter-4-directions/4-1-off-the-shelf-fms.md) (off-the-shelf FMs), [§4.2](chapter-4-directions/4-2-fms-for-building-stocks.md) (FMs for building stocks), [§4.3](chapter-4-directions/4-3-llm-agents-for-simulation.md) (LLM agents for simulation), [§4.4](chapter-4-directions/4-4-generative-design.md) (generative design) are each marked `{: .note }` "Stub — needs expansion" — they state the direction and cross-reference the rest of the notes but don't yet contain a worked example, benchmark numbers, or a literature survey specific to that sub-topic. **Progressed 2026-09-19:** each now has at least one verified citation tied to the direction — §4.1 a worked zero-shot district-heating evaluation with reported numbers, §4.2 the nearest empirical result (and a dated search confirming no stock-level FM exists yet), §4.3 one grounded LLM-agent example for the occupant-behaviour assumption category, §4.4 an adjacent-domain precedent validated on power-system test cases plus an in-domain example clarifying the input-vs-design distinction. None has these notes' own benchmark run — see log.md for what's still open per section. **Done 2026-10-20 (v3.2):** each "What would still need" list was worked through from a dated search on arXiv and OpenAlex — §4.1 a covariate table for nine models and the Spoek v2 corrections, §4.2 residential and European evidence, composition methods and the four-requirement comparison, §4.3 envelope/HVAC tools, expert-divergence studies, a nine-point verification checklist and energy silicon-sample tests, §4.4 feasibility methods and decision-space representation. What remains is on each page's list: these notes' own benchmark run (§4.1), a stock-level FM (none exists), an agent that chooses thermal zoning (none found), a generator of hub configurations (none found).
- [ ] **Add remaining diagrams.** Every Part landing page (1–5), the Tier progression page (§4.7), the roadmap (§5.1), and the token schema/temporal hierarchy (§5.3, plus the §5.3.3 bipartite graph added 2026-11-19) now have Mermaid diagrams (enabled via `mermaid:` in `_config.yml`, 2026-09-11). **Progressed 2026-11-24:** added mechanism diagrams to §2.3 (four basic-element requirements filter) and §2.7.1 (early, intermediate and late fusion stages), and upgraded §5.1's roadmap diagram with validation tiers. Not yet illustrated: other individual section pages within each chapter — the phasing note below still applies to these.
- [x] **The existing chapter-landing diagrams aren't very helpful (Barton, 2026-09-12).** All six started as flowcharts of the table of contents. See [diagram-ideas.md](diagram-ideas.md) for a page-by-page critique and concrete replacement ideas. **Chapter 4's landing is done (2026-09-13):** replaced the TOC flowchart with a screening 2×2 (public-data availability × basic-element clarity) placing the five sub-fields from §4.5/§4.6. **Done 2026-11-19:** replaced Chapters 1, 2, 3 and 5 landing diagrams (cost-structure contrast, five design decisions pipeline, UES modelling stack & cost loops, 50-building bipartite graph) and annotated §4.7's tier progression diagram. (§5.1 roadmap kept as-is.)
- [x] **Verify the just-the-docs Mermaid version pin (`11.4.1` in `_config.yml`) still resolves** once this is actually built via GitHub Pages/`bundle exec jekyll serve` — set from current documented just-the-docs convention but not yet build-verified in this repo. The Chapter 4 landing uses `quadrantChart`, which requires Mermaid ≥10.2.0, so the 11.4.1 pin is fine and a `flowchart` fallback is **not** needed. (The "Syntax error in text" seen on 2026-09-13 was unquoted semicolons in two quadrant labels, not the version — fixed by quoting, and the fixed block verified against a real Mermaid 11.4.1 parser. See log.md.) **Done:** the deployed site loads Mermaid 11.4.1, and the diagrams render, including §4.9 and the Chapter 4 quadrant chart.

## Restructure (done 2026-09-11)

- [x] **Merged `add/` notes into the textbook.** `add/FM_for_UES.md` and `add/reference.md` fully folded into the new section pages (see [log.md](log.md) for the detailed mapping) and deleted, along with `add/`.
- [x] **Added detailed references with footnotes** throughout the new section pages, using the citation keys in `references/fm-for-ues.bib` (extended from ~16 to ~22 entries during the merge).
- [x] **Restructured the textbook into six Parts**, one page per numbered section, per [outline.md](outline.md) as amended (6-part split: Chapter 4 neutral survey vs. Chapter 5 case study vs. Chapter 6 outlook, instead of the outline's original 5-part draft). See [log.md](log.md) for the full before/after mapping.
- [x] **Broadened Chapter 4** with off-the-shelf FMs, building-stock FMs, LLM/agent-built simulation models, and generative design (stubs, see Next above).
- [x] **Added ML-basics content to Chapter 2**: self-supervised pretraining, fine-tuning, scaling laws (§2.5), transformer/GNN/neural-operator architectures (§2.6), and a surrogates-vs-FMs section (§2.1).
- [x] **Added illustrations to the highest-value spots**: every Part landing page, the tier-progression page, the roadmap, and the token schema/temporal hierarchy. Per-section illustration (previously flagged as ~40 diagrams of work) intentionally deferred — see Next above.
- [x] **Removed the former Appendix C and the paper-planning notes** from the public notes; they are kept outside this repository.
- [x] **Added `redirect_from:` front matter** for all 13 old public URLs (`01-the-domain.html` through `11-references.html`, plus both old appendices) so existing links don't 404.

## Suggestions from Claude (2026-09-11) — to review

### Setup

- [x] **[Claude] Exclude `add/` from the site now.** Done 2026-09-11: added `add/` to `exclude:` in `_config.yml`.
- [x] **[Claude] Decide the references workflow before writing footnotes.** **Decided:** (a), hand-written footnotes whose names match `.bib` keys, as described in `CONTRIBUTING.md`'s References workflow. `jekyll-scholar` (auto-build citations from a `.bib`) is not supported by the standard GitHub Pages build. Choose one:
  - (a) hand-written footnotes whose names match `.bib` citation keys — simple, but two copies to keep in sync;
  - (b) build the site with a GitHub Actions workflow so `jekyll-scholar` can run — more setup, single source of truth.
  - Either way: manage references in Zotero with the Better BibTeX plugin, which gives stable citation keys and auto-exports the `.bib`. Key convention `firstauthorYEARshortname` (e.g. `raissi2019physics`) already used in `references/fm-for-ues.bib` — confirm or change.
- [x] **[Claude] Add `jekyll-redirect-from` before renaming files.** Done 2026-09-11: added to `plugins:` in `_config.yml` (bundled via the `github-pages` gem already in the Gemfile, no Gemfile change needed). Not yet *used* — add `redirect_from:` front matter when pages are actually renamed in the restructure.
- [x] **[Claude] Add a LICENSE.** Done 2026-09-11: [`LICENSE`](LICENSE), CC BY 4.0 for the written content.
- [x] **[Claude] Add `CONTRIBUTING.md` and GitHub issue templates.** Done 2026-09-11: [`CONTRIBUTING.md`](CONTRIBUTING.md) plus three templates in `.github/ISSUE_TEMPLATE/` (error report, reference suggestion, section proposal).
- [x] **[Claude] Add a status / last-reviewed line to each page** (e.g. `status: draft | reviewed`, `last_reviewed: 2026-09-11` in front matter, displayed at the top), so readers can tell mature pages from rough ones. Done 2026-09-11: `_includes/page-status.html` renders the badge; added `status: draft` + `last_reviewed: 2026-09-10` (the v1.1 publish date, from git history) to front matter and the include call to all 14 chapter/appendix pages. Skipped `index.md` — it already shows a version/date label. Flip `status` to `reviewed` and bump `last_reviewed` per page as each is actually re-checked. **Progressed 2026-11-24:** promoted 51 complete pages (39 section pages, 5 appendices, 7 chapter/appendix landing pages) from `status: draft` to `status: reviewed`, keeping the five partial Chapter 4 pages (`4-1`–`4-4`, `4-9`) as `draft`.
- [x] **[Claude] Add an automated link checker** (e.g. lychee or html-proofer in GitHub Actions). Reference-heavy pages collect broken links quickly. Done 2026-09-11: `.github/workflows/link-check.yml` (lychee, runs on push/PR to main + weekly cron), config in `.github/lychee.toml`. Chose lychee over html-proofer since it doesn't require building the Jekyll site first (no Ruby/remote-theme build step in CI). Internal `chapter-name.html` cross-links are excluded from the check (see comment in `lychee.toml`) since those are Jekyll-rendered paths that don't exist as literal files against the raw `.md` source — a real check of those would need to run against the *built* site instead.
  - **Found a real pre-existing broken link while setting this up:** `add/reference.md` linked to `inbox.md` (~20 times) and to `FM_for_UES.md` once, but `inbox.md` never existed in the repo. **Resolved 2026-09-11**: `add/reference.md` was deleted as part of the restructure (its content merged into `references/fm-for-ues.bib` and per-page footnotes), which removed the broken links along with it.

### Outline

All items below are now implemented as part of the 2026-09-11 restructure (see "Restructure (done 2026-09-11)" above and [log.md](log.md) for details).

- [x] **[Claude] Separate the neutral survey from the research proposal.** Implemented as the Chapter 4 (neutral survey) / Chapter 5 (case study) / Chapter 6 (outlook) split.
- [x] **[Claude] Broaden Chapter 4 (Directions).** Added as §4.1–4.4 (off-the-shelf FMs, building-stock FMs, LLM/agent-built simulation models, generative design) — currently stubs, see Next above.
- [x] **[Claude] Add ML basics to Chapter 2.** Added as §2.5 (self-supervision, fine-tuning, scaling laws) and §2.6 (transformers, GNNs, neural operators).
- [x] **[Claude] Add a "surrogate models vs FMs" section to Chapter 2.** Added as §2.1.
- [x] **[Claude] Frame Chapter 3 as "UES through an ML lens".** Reframed throughout — see e.g. §3.2 ("Framed for an ML reader"), §3.3, §3.3.
- [x] **[Claude] Add a dedicated data and benchmarks section to Chapter 3.** Added as §3.2 (BuildingsBench, EnergyBench, ResStock/ComStock, CESAR-P).
- [x] **[Claude] Resolve the overlap between basic elements and the representation problem.** §2.3 (Chapter 2) is the general criterion and concept; §5.2 (Chapter 5) is its application to the specific case-study representation — explicitly cross-referenced both ways.
- [x] **[Claude] Phase the illustrations.** Done for Part landing pages, the tier-progression page, the roadmap, and the token schema. Per-section illustration remains open — see Next above.

## Later / ideas

- [ ] 

## Done

- [x] Publish v1.1 textbook as Jekyll site (just-the-docs)
- [x] Create `TODO.md`, `outline.md` and `log.md` as private planning files
