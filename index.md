---
title: Home
layout: home
nav_order: 1
---

# Foundation Models for Urban Energy Systems
{: .fs-9 }

What gets simulated in urban energy systems, what a foundation model could plausibly learn, and how one might build it.
{: .fs-6 .fw-300 }

[Start reading](chapter-1-background/index.html){: .btn .btn-primary .fs-5 .mb-4 .mb-md-0 .mr-2 }
[Chat with the notes](https://huggingface.co/spaces/bartonchen/FM4UES_chatbot){: .btn .fs-5 .mb-4 .mb-md-0 .mr-2 }
[Try the playground](https://bartonchentw.github.io/FM4UES-playground/){: .btn .fs-5 .mb-4 .mb-md-0 }

[Version {{ site.notes_version }} — {{ site.notes_version_date }}](appendices/c-version-history.html){: .label .label-blue } Open working notes. Every claim cites a checkable source; nothing here is peer-reviewed.
{: .fs-3 }

---

## Where to start

<div class="fm-cards">

  <div class="fm-card" style="--accent: 124, 92, 255">
    <div class="fm-card-head">
      <span class="fm-card-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"></circle><polygon points="16.24 7.76 14.12 14.12 7.76 16.24 9.88 9.88 16.24 7.76"></polygon></svg></span>
      <span class="fm-card-kicker">Start here</span>
    </div>
    <a class="fm-card-title" href="chapter-1-background/index.html">Chapter 1: Background</a>
    <p>What an urban energy system contains, and what foundation models are, in plain terms.</p>
    <div class="fm-card-visual fm-chips" aria-hidden="true">
      <span>⚡ Electricity</span><span>🔥 Heat</span><span>❄️ Cooling</span><span>💨 Gas</span>
    </div>
    <span class="fm-card-cta" aria-hidden="true">Read Chapter 1</span>
  </div>

  <div class="fm-card" style="--accent: 232, 89, 12">
    <div class="fm-card-head">
      <span class="fm-card-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg></span>
      <span class="fm-card-kicker">Key idea</span>
    </div>
    <a class="fm-card-title" href="chapter-2-fm-foundations/2-3-choosing-a-basic-element.html">§2.3 Choosing a Basic Element</a>
    <p>The one page to read: the test for whether a foundation model can work in a sub-domain at all.</p>
    <div class="fm-card-visual fm-checks" aria-hidden="true">
      <span>Unambiguous</span><span>Stable</span><span>Composable</span><span>Scale-free</span>
    </div>
    <span class="fm-card-cta" aria-hidden="true">Read §2.3</span>
  </div>

  <div class="fm-card" style="--accent: 9, 146, 104">
    <div class="fm-card-head">
      <span class="fm-card-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><polygon points="12 2 2 7 12 12 22 7 12 2"></polygon><polyline points="2 17 12 22 22 17"></polyline><polyline points="2 12 12 17 22 12"></polyline></svg></span>
      <span class="fm-card-kicker">The proposal</span>
    </div>
    <a class="fm-card-title" href="chapter-4-directions/4-7-methods-landing.html">§4.7 A Proposed Development Path</a>
    <p>Three tiers of increasing difficulty toward a multi-carrier foundation model, each with a build path.</p>
    <div class="fm-card-visual fm-steps" aria-hidden="true">
      <span><b>1</b>Dispatch</span><span><b>2</b>Multi-hub</span><span><b>3</b>Design</span>
    </div>
    <span class="fm-card-cta" aria-hidden="true">Read §4.7</span>
  </div>

  <div class="fm-card" style="--accent: 34, 139, 230">
    <div class="fm-card-head">
      <span class="fm-card-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline></svg></span>
      <span class="fm-card-kicker">Hands-on</span>
    </div>
    <a class="fm-card-title" href="https://bartonchentw.github.io/FM4UES-playground/">FM4UES Playground</a>
    <p>Four notebook modules that run pretrained foundation models on real energy data against simple baselines.</p>
    <div class="fm-card-visual fm-spark" aria-hidden="true">
      <svg viewBox="0 0 200 56" preserveAspectRatio="none"><polygon class="fm-band" points="120,24 135,11 150,17 165,7 180,13 200,4 200,24 180,33 165,27 150,37 135,29"></polygon><line class="fm-now" x1="120" y1="0" x2="120" y2="56" vector-effect="non-scaling-stroke"></line><polyline class="fm-actual" points="0,42 15,35 30,39 45,23 60,28 75,15 90,21 105,31 120,24" vector-effect="non-scaling-stroke"></polyline><polyline class="fm-forecast" points="120,24 135,20 150,27 165,17 180,23 200,14" vector-effect="non-scaling-stroke"></polyline></svg>
    </div>
    <span class="fm-card-cta fm-ext" aria-hidden="true">Open the playground</span>
  </div>

  <div class="fm-card" style="--accent: 214, 51, 108">
    <div class="fm-card-head">
      <span class="fm-card-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"></path></svg></span>
      <span class="fm-card-kicker">Ask</span>
    </div>
    <a class="fm-card-title" href="https://huggingface.co/spaces/bartonchen/FM4UES_chatbot">FM4UES Chatbot</a>
    <p>Ask questions about the notes in a chat on Hugging Face. Nothing to set up.</p>
    <div class="fm-card-visual fm-chat" aria-hidden="true">
      <span class="fm-chat-user">What is a basic element?</span><span class="fm-chat-bot"><i></i><i></i><i></i></span>
    </div>
    <span class="fm-card-cta fm-ext" aria-hidden="true">Open the chatbot</span>
  </div>

  <div class="fm-card" style="--accent: 76, 110, 245">
    <div class="fm-card-head">
      <span class="fm-card-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="4" y="4" width="16" height="16" rx="2"></rect><rect x="9" y="9" width="6" height="6"></rect><line x1="9" y1="1" x2="9" y2="4"></line><line x1="15" y1="1" x2="15" y2="4"></line><line x1="9" y1="20" x2="9" y2="23"></line><line x1="15" y1="20" x2="15" y2="23"></line><line x1="20" y1="9" x2="23" y2="9"></line><line x1="20" y1="14" x2="23" y2="14"></line><line x1="1" y1="9" x2="4" y2="9"></line><line x1="1" y1="14" x2="4" y2="14"></line></svg></span>
      <span class="fm-card-kicker">Any assistant</span>
    </div>
    <a class="fm-card-title" href="#use-these-notes-with-your-own-ai">Use your own AI</a>
    <p>Copy a ready-made prompt: your assistant reads the notes' index, opens the relevant pages and cites them.</p>
    <div class="fm-card-visual fm-prompt" aria-hidden="true">
      <span class="fm-prompt-bar"><i></i><i></i><i></i></span><span class="fm-prompt-text">First read ai-index.html, then open only the pages relevant to my question…</span>
    </div>
    <span class="fm-card-cta" aria-hidden="true">Get the prompt</span>
  </div>

</div>

## How the notes fit together

```mermaid
flowchart LR
    C1["1 · Background<br/>UES and FMs in brief"] --> C2["2 · FM toolkit<br/>What makes an FM,<br/>the basic element"]
    C1 --> C3["3 · The domain<br/>Tasks, data,<br/>energy hubs"]
    C2 --> C4["4 · Directions<br/>Neutral survey and<br/>a proposed path"]
    C3 --> C4
    C4 --> C5["5 · Case study<br/>An FM for multi-carrier<br/>energy hubs"]
    C5 --> C6["6 · Outlook<br/>Twelve open gaps"]
```

| | Chapter | Covers |
| :--- | :--- | :--- |
| 1 | [Background: UES and FMs](chapter-1-background/index.html) | What the domain is, what FMs are, why the two should meet now |
| 2 | [Foundation Knowledge of FMs](chapter-2-fm-foundations/index.html) | What makes a model a foundation model, choosing a [basic element](appendices/a-glossary.html#basic-element), existing energy FMs, ML basics, [multimodal](appendices/a-glossary.html#multimodality) models, evaluation criteria |
| 3 | [Simulation and Optimisation in UES](chapter-3-sim-opt/index.html) | Modelling tasks, building simulation data, the [energy hub](appendices/a-glossary.html#energy-hub) formalism, tools, retrofit and [whole-life carbon](appendices/a-glossary.html#whole-life-carbon), social dimensions, flexible loads |
| 4 | [Directions for FMs in UES](chapter-4-directions/index.html) | A neutral survey of directions, a screen of sub-fields, and the notes' proposed three-tier development path |
| 5 | [Case Study: A Foundation Model for Multi-Carrier Energy Hubs](chapter-5-case-study/index.html) | One concrete proposal: representation, token schema, modules, roadmap, risks |
| 6 | [Outlook](chapter-6-outlook/index.html) | Twelve open gaps; how to contribute |
| — | [Appendices](appendices/index.html) | [Glossary](appendices/a-glossary.html), [pre-project checklist](appendices/b-checklist.html), [version history](appendices/c-version-history.html), [model index](appendices/d-model-index.html), [research institutes](appendices/e-research-institutes.html) |

{: .warning }
**The field moves fast.** Publications on LLMs and energy alone went from about 1 in 2022 to 464 in 2025 ([§1.3](chapter-1-background/1-3-fm-landscape-by-domain.html)). Re-check any landscape or novelty claim before using it to justify a proposal or paper.

## Use these notes with your own AI

**The quickest way:** ask the [FM4UES chatbot](https://huggingface.co/spaces/bartonchen/FM4UES_chatbot) on Hugging Face. Nothing to set up.

**To use your own AI assistant,** copy this prompt into it and replace the "…" with your question:

```text
You are helping me understand the FM4UES notes (Foundation Models for
Urban Energy Systems). First read the index of the notes at

https://bartonchentw.github.io/FM4UES/ai-index.html

Then open only the pages relevant to my question. Answer only from those
pages and cite their links. If the notes don't cover something, say so.
My question: …
```

The notes are also published in machine-readable form, regenerated automatically whenever a page changes:

| File | What it is | Use it for |
| :--- | :--- | :--- |
| [ai-index.html](ai-index.html) | An index of every page, with a one-line summary and link for each | The prompt above: works with any AI that can open web pages |
| [llms.txt](llms.txt) | The same index as plain text, following the [llms.txt convention](https://llmstxt.org/) | AI tools that look for `llms.txt` |
| [llms-full.txt](llms-full.txt) | Every page in reading order, as one clean Markdown file | Uploading to an AI that cannot open links |
| [fm4ues_chunks.jsonl](https://raw.githubusercontent.com/BartonChenTW/FM4UES/main/data/fm4ues_chunks.jsonl) | One JSON record per section: `id`, `page`, `section`, `url`, `text` | Building your own search or retrieval (RAG) index |

{: .note }
If your AI can't open links, upload [llms-full.txt](llms-full.txt) instead and keep the rest of the prompt. The data files are covered by the repository's [LICENSE](https://github.com/BartonChenTW/FM4UES/blob/main/LICENSE) (CC BY 4.0), the same as the notes: reuse them freely, with attribution.

---

These notes come from a learning process: written while working out what foundation models could do for urban energy systems, and shared in case they help others doing the same. Initiated by [Barton Chen](https://github.com/BartonChenTW) from the [Urban Energy Systems Lab](https://www.empa.ch/web/s313) at [Empa](https://www.empa.ch/), and open for anyone to contribute: see [how to contribute](chapter-6-outlook/6-2-how-to-contribute.html). Most content was drafted and edited with AI assistance (Claude Opus 5 and Claude Sonnet 5, Anthropic) under Barton Chen's direction and review; see [`CONTRIBUTING.md`](https://github.com/BartonChenTW/FM4UES/blob/main/CONTRIBUTING.md) for how claims are sourced and checked.
{: .fs-2 }
