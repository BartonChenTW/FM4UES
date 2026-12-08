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

  <div class="fm-card">
    <span class="fm-card-icon" aria-hidden="true">🧭</span>
    <a class="fm-card-title" href="chapter-1-background/index.html">New here? Chapter 1</a>
    <p>What an urban energy system contains, and what foundation models are, in plain terms.</p>
  </div>

  <div class="fm-card">
    <span class="fm-card-icon" aria-hidden="true">⭐</span>
    <a class="fm-card-title" href="chapter-2-fm-foundations/2-3-choosing-a-basic-element.html">The one page to read: §2.3</a>
    <p>Choosing a basic element: the test for whether a foundation model can work in a sub-domain at all.</p>
  </div>

  <div class="fm-card">
    <span class="fm-card-icon" aria-hidden="true">🛠️</span>
    <a class="fm-card-title" href="chapter-4-directions/4-7-methods-landing.html">The proposal: §4.7</a>
    <p>A three-tier development path, from single-hub dispatch to multi-hub networks to design and sizing.</p>
  </div>

  <div class="fm-card">
    <span class="fm-card-icon" aria-hidden="true">🧪</span>
    <a class="fm-card-title" href="https://bartonchentw.github.io/FM4UES-playground/">Hands-on playground</a>
    <p>Four notebook modules that run pretrained foundation models on real energy data against simple baselines.</p>
  </div>

  <div class="fm-card">
    <span class="fm-card-icon" aria-hidden="true">💬</span>
    <a class="fm-card-title" href="https://huggingface.co/spaces/bartonchen/FM4UES_chatbot">Chat with the notes</a>
    <p>Ask questions about the notes in the FM4UES chatbot on Hugging Face. Nothing to set up.</p>
  </div>

  <div class="fm-card">
    <span class="fm-card-icon" aria-hidden="true">🤖</span>
    <a class="fm-card-title" href="#use-these-notes-with-your-own-ai">Use your own AI</a>
    <p>Copy a ready-made prompt: your assistant reads the notes' index, opens the relevant pages and cites them.</p>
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
