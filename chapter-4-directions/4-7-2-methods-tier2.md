---
title: "4.7.2 Tier 2 — Multi-Hub, Multi-Carrier"
parent: "4.7 A Proposed Development Path"
grand_parent: Chapter 4 — Directions for FMs in UES
nav_order: 2
status: reviewed
last_reviewed: 2026-12-01
redirect_from:
  - /07-methods-tier2.html
  - /chapter-4-directions/4-9-2-methods-tier2.html
---

# 4.7.2 Tier 2 — Multi-Hub, Multi-Carrier, Dispatch Only
{: .no_toc }

{% include page-status.html %}

{: .note }
Tier 2 of the notes' proposed development path toward a multi-carrier [foundation model](../appendices/a-glossary.html#foundation-model) ([§4.7](4-7-methods-landing.html)): a proposal, not a survey of established practice.

1. TOC
{:toc}

---

## What changes

Topology enters as a variable. You now have a **heterogeneous graph**: hub nodes, conversion nodes, storage nodes, demand nodes, connected by carrier-specific edges (electrical lines, heat pipes, gas mains) with their own physical properties and losses.

The learning problem becomes: *given a graph and boundary conditions, predict the operational state on that graph* — including for graphs never seen in training.

## Architecture family: graph neural networks

The power-systems community has developed this thoroughly and the lessons transfer directly. See [§2.6](../chapter-2-fm-foundations/2-6-architectures.html) for what a graph neural network is, if you have not met one before.

**Heterogeneous message passing is the right default.** Recent work proposes a hybrid heterogeneous graph neural network combined with a scalable [transformer](../appendices/a-glossary.html#transformer) for AC-OPF that explicitly models power system components as distinct node and edge types, specifically to address topology adaptability and scalability.[^arowolo2026gnnopf] In multi-carrier systems the heterogeneity is even more pronounced — a heat pipe and a power line are not the same edge type in any useful sense.

**Devices with more than two ports.** An edge joins two nodes, but a CHP unit takes gas and delivers both electricity and heat. RTE's hyper heterogeneous multi graph treats every device as a hyper-edge with one, two or three ports, and has been run on the full French transmission grid with the open-source EnerGNN library ([§2.4.2](../chapter-2-fm-foundations/2-4-2-power-grid-fms.html#trained-on-a-real-national-grid-rte-and-energnn)). It has not been tried on a multi-carrier network.

**Local message passing plus global attention.** A representative design ([LG-HGNN](../appendices/d-model-index.html#lg-hgnn)) performs type-specific local message passing over heterogeneous graphs and applies a global Transformer only on bus nodes, capturing system-wide correlations efficiently.[^wen2026lghgnn] This hybrid pattern is worth copying: message passing handles local physics, attention handles system-wide coupling.

**Positional encoding matters and should be physical.** Effective-resistance positional encodings and resistance-biased attention enhance electrical awareness in this setting.[^wen2026lghgnn] The multi-carrier analogue is an open question — what is the "effective resistance" of a heat network? Thermal transport delay and pipe conductance are candidates.

## Topology generalisation — the core claim of this tier

This is where a foundation-model framing earns its name. Reported results in power systems: LG-HGNN generalises to thousands of unseen N-1 contingency topologies without retraining, with up to 190× speedup versus interior-point solvers before power-flow correction and over 10× after, on GOC 2000-bus systems.[^wen2026lghgnn]

Also relevant: topology-informed GNNs are described as very friendly to transfer to a new topology with slight modification of the pre-trained graph filter, with a short re-training step on new post-contingency data quickly restoring accuracy.[^arowolo2026gnnopf] In the companion [FM4UES Playground](https://bartonchentw.github.io/FM4UES-playground/module4.html)'s evaluation of `GENCO Base` on IEEE 118-bus AC-OPF contingencies, mean nodal mismatch `|ΔP|` rises with contingency severity from `1.084 MW` (line-intact) and `1.205 MW` ($N-1$) to `1.519 MW` ($N-2..10$, cost gap `1.208% → 1.593%`), while batched speedup falls from `54.0×` forward-only (`3.0 ms`) to `11.2×` end-to-end (`14.5 ms`) once graph construction is included — underscoring both contingency-depth degradation and full-pipeline timing.

**For multi-carrier systems this has not been done.** That is the gap [Chapter 5](../chapter-5-case-study/index.html) addresses.

{: .note }
This is the "building as a network of connected parts" representation of [§2.3.3](../chapter-2-fm-foundations/2-3-choosing-a-basic-element.html#233-representation-strategies-and-testable-predictions), applied at network scale, and it works here precisely because the network element is unambiguous. The same strategy applied *within* a building runs into the zoning problem of [§2.3.2(b)](../chapter-2-fm-foundations/2-3-choosing-a-basic-element.html#232-basic-elements-for-buildings), which is why that representation is more principled and less available at building scale than at district scale.

## Time and graph together

Tier 2 requires both dimensions. Three composition strategies:

| Strategy | How | Trade-off |
| :--- | :--- | :--- |
| **Spatial-then-temporal** | GNN encodes graph per timestep → sequence model over embeddings | Simple, modular; may lose fast spatiotemporal coupling |
| **Temporal-then-spatial** | Encode each node's series → GNN over node embeddings | Efficient; weaker on propagating transients |
| **Joint spatiotemporal attention** | Attention over (node, time) jointly | Most expressive; quadratic cost, needs care |

For district multi-carrier systems with slow thermal transport, spatial-then-temporal is usually the pragmatic starting point.

## The alternative: neural operators

If the network physics is genuinely continuous — thermal transport in pipes, pressure dynamics — **operator learning** is the other credible family (see [§2.6](../chapter-2-fm-foundations/2-6-architectures.html)). DeepONet learns solution operators of governing equations and solves a family of parametric PDEs, rather than a single instance; Fourier [Neural Operators](../appendices/a-glossary.html#neural-operator) learn mappings between function spaces rather than finite-dimensional mappings.

Reported performance in adjacent thermal problems is strong: a physics-informed Fourier neural operator predicting tunnel-fire temperature fields reports maximum errors below 5% with prediction times at the second level, a two-to-four-order-of-magnitude acceleration versus CFD.[^gao2026tunnelfno]

A practically important pattern: **latent operator learning**. High-dimensional simulation data contains redundant features that induce the curse of dimensionality; because physical constraints confine the data to a lower-dimensional manifold, a [reduced-order model](../appendices/a-glossary.html#rom) can extract essential features first, with the operator learned in the compact latent space. Combining an autoencoder with DeepONet (L-DeepONet) is the concrete realisation.[^kontolati2023latentdeeponet]

**When to choose which:** GNN if the object is genuinely a discrete network with device-level decisions; neural operator if the object is a continuous field (temperature along pipes, pressure). District heating with detailed hydraulics is arguably both, and hybrids are an open research direction.

[^arowolo2026gnnopf]: Arowolo, O., Cremer, J. L. (2026). [Towards generalization of graph neural networks for AC optimal power flow](https://doi.org/10.1016/j.egyai.2026.100842). *Energy and AI*, 25, 100842.
[^wen2026lghgnn]: Wen, A., Wen, B., Li, J., Xu, J. (2026). [Heterogeneous graph neural network with local and global message passing for AC-optimal power flow solutions](https://doi.org/10.3390/asi9010018). *Applied System Innovation*, 9(1), 18.
[^gao2026tunnelfno]: Gao, P., Jin, Y. (2026). [Physics-informed Fourier neural operator for surrogate prediction of tunnel fire temperature field](https://doi.org/10.1016/j.applthermaleng.2026.130757). *Applied Thermal Engineering*, 296, 130757.
[^kontolati2023latentdeeponet]: Kontolati, K., Goswami, S., Karniadakis, G. E., Shields, M. D. (2023). [Learning in latent spaces improves the predictive accuracy of deep neural operators](https://arxiv.org/abs/2304.07599). arXiv:2304.07599

---
[← Previous: 4.7.1 Tier 1 — Single Hub Dispatch](4-7-1-methods-tier1.html) · [Back to Chapter 4](index.html) · [Next: 4.7.3 Tier 3 — Design & Sizing →](4-7-3-methods-tier3.html)
