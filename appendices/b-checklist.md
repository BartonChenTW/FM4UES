---
title: Appendix B — Pre-Project Checklist
parent: Appendices
nav_order: 2
status: reviewed
last_reviewed: 2026-12-06
redirect_from: /appendix-b-checklist.html
---

# Appendix B — Questions to Ask Before Starting Any Project in This Space
{: .no_toc }

{% include page-status.html %}

1. What is one training example? (D1, [§2.2](../chapter-2-fm-foundations/2-2-five-design-decisions.html))
2. **What is the [basic element](a-glossary.html#basic-element), and does it satisfy all four requirements of [§2.3.1](../chapter-2-fm-foundations/2-3-choosing-a-basic-element.html#231-the-criterion)?** If not, which one does it break, and what does that cost?
3. Where does ground truth come from, and how much can I generate?
4. What is the loop where the existing method is actually too slow?
5. What am I claiming to generalise over — and does my held-out split test exactly that?
6. **What does a representation-free baseline score, and did I run it before committing to an architecture?**
7. What physical constraints must hold, and by which mechanism ([§4.8.2](../chapter-4-directions/4-8-building-it.html#482-enforcing-physics))?
8. What is the honest speedup, including data generation and correction?
9. What are the baselines, and have I included a domain heuristic?
10. Which rare regimes matter, and how am I guaranteeing coverage?
11. **Is this genuinely multi-task, or is it a transferable [surrogate](a-glossary.html#surrogate) being called a [foundation model](a-glossary.html#foundation-model)?** ([§2.1](../chapter-2-fm-foundations/2-1-what-defines-an-fm.html#surrogates-vs-fms))
12. What survives if the trained model is thrown away? (Usually: the dataset, the benchmark, the representation.)
13. Has someone already done this in power systems? *(Frequently, yes — check [§2.4.2](../chapter-2-fm-foundations/2-4-2-power-grid-fms.html) first.)*
14. **If combining modalities, does the fused model beat the strongest single-modality model and degrade under a modality-shuffle test?** ([§2.7.1](../chapter-2-fm-foundations/2-7-1-fusion-strategies.html#checking-that-the-fusion-does-anything))
15. **Does lower point forecast error actually reduce downstream dispatch or design cost?** ([§2.8](../chapter-2-fm-foundations/2-8-ues-fm-evaluation-criteria.html), [§4.9](../chapter-4-directions/4-9-ecosystem.html#a-worked-example-error-along-a-chain))
16. If trained or [fine-tuned](a-glossary.html#fine-tuning) on household meter data, has the model passed a privacy and memorisation audit before sharing? ([§4.8.1](../chapter-4-directions/4-8-building-it.html#data-that-cannot-leave-its-owner), [G11](../chapter-6-outlook/6-1-open-gaps.html#g11))
17. Do the pretrained weight and training-corpus licences permit your target deployment (commercial, production, or redistribution)? ([§2.4.1](../chapter-2-fm-foundations/2-4-1-time-series-fms.html), [§4.8.1](../chapter-4-directions/4-8-building-it.html#data-that-cannot-leave-its-owner))

---
[← Previous: Appendix A — Glossary](a-glossary.html) · [Next: Appendix C — Version History →](c-version-history.html) · [Back to Appendices](index.html) · [Back to Home](../index.html)
