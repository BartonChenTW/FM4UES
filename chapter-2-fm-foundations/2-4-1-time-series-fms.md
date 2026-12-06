---
title: "2.4.1 Time-Series FMs"
parent: "2.4 Existing FMs Relevant to Energy"
grand_parent: Chapter 2 — Foundation Knowledge of FMs
nav_order: 1
status: reviewed
last_reviewed: 2026-12-06
---

# 2.4.1 Time-Series Foundation Models (Mature)
{: .no_toc }

{% include page-status.html %}

1. TOC
{:toc}

---

A well-populated field with production-grade options. The current generation includes [Chronos-2](../appendices/d-model-index.html#chronos-2),[^ansari2025chronos2] [Moirai 2.0](../appendices/d-model-index.html#moirai-2-0),[^liu2025moirai2] [TimesFM 2.5](../appendices/d-model-index.html#timesfm-2-5), [TiRex](../appendices/d-model-index.html#tirex),[^auer2025tirex] [TabPFN-TS](../appendices/d-model-index.html#tabpfn-ts),[^hoo2025tabpfnts] [Lag-Llama](../appendices/d-model-index.html#lag-llama),[^rasul2023laglama] [Time-MoE](../appendices/d-model-index.html#time-moe),[^shi2024timemoe] [Toto](../appendices/d-model-index.html#toto),[^cohen2025toto] [MOMENT](../appendices/d-model-index.html#moment),[^goswami2024moment] [Timer](../appendices/d-model-index.html#timer),[^liu2024timer] [Timestral](../appendices/d-model-index.html#timestral)[^mistral2026timestral] and [TTM](../appendices/d-model-index.html#ttm).[^ekambaram2024ttm]

Architecturally distinct approaches worth knowing:

- **[Chronos](../appendices/d-model-index.html#chronos)** converts continuous values into discrete tokens via uniform binning and forecasts recursively with a T5 encoder–decoder;[^ansari2024chronos] **Chronos-2** adds multivariate support and [covariate](../appendices/a-glossary.html#covariate) handling, using time and group attention layers to exchange information across series, and is pretrained on synthetic multivariate data.[^ansari2025chronos2]
- **[Moirai](../appendices/d-model-index.html#moirai)** handles an arbitrary number of input series through an [any-variate attention](../appendices/a-glossary.html#any-variate-attention) mechanism, with mixture-distribution outputs for uncertainty;[^woo2024moirai] **Moirai 2.0** shows smaller, better-trained models can match larger predecessors via multi-token prediction and improved [tokenisation](../appendices/a-glossary.html#tokenisation).[^liu2025moirai2]
- **[TimesFM](../appendices/d-model-index.html#timesfm)** is a patch-based decoder-only model;[^das2024timesfm] TimesFM-2.0 extends context to 2048 points.
- **TiRex** is a decoder-only model built on the xLSTM recurrent architecture rather than a [transformer](../appendices/a-glossary.html#transformer), marking future timesteps as masked and letting the recurrent hidden state carry forward both point forecast and uncertainty.[^auer2025tirex]
- **Time-MoE** scales a decoder-only architecture to 2.4B parameters using a sparse mixture-of-experts design that activates only a subset of the network per prediction, pretrained on a 300-billion-point corpus spanning nine domains.[^shi2024timemoe]
- **MOMENT** and **Timer** are [patch](../appendices/a-glossary.html#patch)-based pretrained models aimed at more time-series tasks than forecasting alone, but they are built in opposite ways. MOMENT is a transformer encoder, built like the encoder of the T5 language model and pretrained like BERT: patches of a series are masked and the model learns to reconstruct them. That suits forecasting, imputation, anomaly detection and classification.[^goswami2024moment] Timer is a GPT-style decoder, pretrained to predict the next patch, and covers forecasting, imputation and anomaly detection; its authors note that classification does not yet fit this generative framing.[^liu2024timer]
- **Timestral** (Mistral AI, October 2026) comes in four sizes from 5M to 209M parameters, with open weights. It is a causal patch-based transformer using Decoupled Horizon Forecasting (separating prediction tokens from causally encoded context) and attention across variates. Each input series is labelled as a target, a past-only covariate or a known-future covariate, and information flows only from covariates to targets, so a weather forecast can be used without leaking the target's own future into its forecast. The model is pretrained on synthetic series only, then post-trained on a mix of real and synthetic data with a context of up to 32,768 steps. Its technical report states that the 209M model ranks first among zero-shot models on GIFT-Eval, TIME and fev-bench by small margins (GIFT-Eval MASE 0.658 against 0.667 for TimesFM-3), and Mistral's release note reports forecasting one day of 15-minute steps from three weeks of history in 113 ms on an eight-thread CPU. Overlap of the real post-training data with benchmark test sets remains an external check to make, and the licence withdraws all rights from companies with monthly revenue above $20 million.[^mistral2026timestral]
- **TabPFN-TS** is a tabular foundation model pretrained on millions of synthetic regression tasks, adapted to time series by combining lightweight temporal featurisation with the pretrained TabPFN-v2,[^hoo2025tabpfnts]. Its library takes covariates that are known over the forecast horizon, such as a weather forecast or calendar features, but its documentation says covariates known only up to the present (such as measured weather) and **static** covariates (such as a plant's peak power or a building's floor area) are currently dropped.[^priorlabs2026tabpfntsreadme] See [§2.4.4](2-4-4-tabular-fms.html) for the underlying model family, which is a distinct representational proposition rather than just another [TSFM](../appendices/a-glossary.html#tsfm).

**Covariate handling is the key differentiator and it is uneven.** The first generation lacked native covariate handling except Moirai. TiRex and Moirai 2.0 remain univariate with respect to covariates; TimesFM 2.5 combines a pretrained univariate backbone with an auxiliary linear regressor on covariates estimated at inference, and accepts only covariates known over the forecast horizon and static ones;[^google2026timesfm3] Chronos-2 models target and covariates jointly, and TabPFN-TS does so for covariates known over the horizon. Newer versions are closing the gap: [TiRex-2](../appendices/d-model-index.html#tirex-2) (NeurIPS 2026 oral) adds past and future covariates and several target series,[^podest2026tirex2] and [TimesFM 3.0](../appendices/d-model-index.html#timesfm-3-0) (August 2026, documented in its repository with no paper yet; downloaded weights are restricted to non-commercial, non-production use, with commercial access via Google Cloud services such as BigQuery ML) adds the same natively.[^google2026timesfm3] [Timestral](../appendices/d-model-index.html#timestral) (October 2026; technical report `arXiv:2610.37585`) accepts both kinds, categorical ones included.[^mistral2026timestral] [§4.1](../chapter-4-directions/4-1-off-the-shelf-fms.html#which-covariates-each-model-accepts) tabulates which kinds of covariate each model accepts.

**Known limitations to design around:**

- **Long-horizon degradation.** All models degrade beyond their trained maximum prediction length.
- **Covariate usage is under-verified.** Recent work notes that benchmark results offer limited insight into actual covariate usage, and finds that TabPFN-TS captures simple, deliberately-constructed covariate–target relationships more reliably than Chronos-2 does — despite Chronos-2's stronger aggregate benchmark scores.[^berthelier2026covariate]

{: .note }
Using these models off the shelf, [zero-shot](../appendices/a-glossary.html#zero-shot), for load forecasting is covered as a practical direction in [§4.1](../chapter-4-directions/4-1-off-the-shelf-fms.html), and as a build path in [§4.7.1 (Tier 1)](../chapter-4-directions/4-7-1-methods-tier1.html).

[^ansari2024chronos]: Ansari, A. F., Stella, L., Turkmen, C. et al. (2024). [Chronos: Learning the language of time series](https://arxiv.org/abs/2403.07815). *Transactions on Machine Learning Research*. arXiv:2403.07815.
[^woo2024moirai]: Woo, G., Liu, C., Kumar, A. et al. (2024). [Unified training of universal time series forecasting transformers](https://arxiv.org/abs/2402.02592). ICML 2024. arXiv:2402.02592.
[^das2024timesfm]: Das, A., Kong, W., Sen, R., Zhou, Y. (2024). [A decoder-only foundation model for time-series forecasting](https://arxiv.org/abs/2310.10688). ICML 2024. arXiv:2310.10688.
[^ansari2025chronos2]: Ansari, A. F., Shchur, O., Küken, J. et al. (2025). [Chronos-2: From univariate to universal forecasting](https://arxiv.org/abs/2510.15821). arXiv:2510.15821.
[^mistral2026timestral]: Petralia, A., Gavaudan, A., Joosen, A. et al. / Mistral AI (2026). [Timestral](https://arxiv.org/abs/2610.37585). Technical report (27 October 2026), arXiv:2610.37585; [blog post](https://mistral.ai/news/timestral/), [model card](https://huggingface.co/mistralai/Timestral-209M) and [code](https://github.com/mistralai/timestral).
[^liu2025moirai2]: Liu, C., Aksu, T., Liu, J. et al. (2025). [Moirai 2.0: When less is more for time series forecasting](https://arxiv.org/abs/2511.11698). arXiv:2511.11698.
[^auer2025tirex]: Auer, A., Podest, P., Klotz, D. et al. (2025). [TiRex: Zero-shot forecasting across long and short horizons with enhanced in-context learning](https://arxiv.org/abs/2505.23719). NeurIPS 2025. arXiv:2505.23719.
[^hoo2025tabpfnts]: Hoo, S. B., Müller, S., Salinas, D., Hutter, F. (2025). [From tables to time: Extending TabPFN-v2 to time series forecasting](https://arxiv.org/abs/2501.02945). *Transactions on Machine Learning Research*. arXiv:2501.02945.
[^rasul2023laglama]: Rasul, K., Ashok, A., Williams, A. R. et al. (2023). [Lag-Llama: Towards foundation models for probabilistic time series forecasting](https://arxiv.org/abs/2310.08278). arXiv:2310.08278.
[^shi2024timemoe]: Shi, X., Wang, S., Nie, Y. et al. (2024). [Time-MoE: Billion-scale time series foundation models with mixture of experts](https://arxiv.org/abs/2409.16040). ICLR 2025. arXiv:2409.16040.
[^cohen2025toto]: Cohen, B., Khwaja, E., Doubli, Y. et al. (2025). [This time is different: An observability perspective on time series foundation models](https://arxiv.org/abs/2505.14766). NeurIPS 2025. arXiv:2505.14766.
[^goswami2024moment]: Goswami, M., Szafer, K., Choudhry, A. et al. (2024). [MOMENT: A family of open time-series foundation models](https://arxiv.org/abs/2402.03885). ICML 2024. arXiv:2402.03885.
[^liu2024timer]: Liu, Y., Zhang, H., Li, C. et al. (2024). [Timer: Generative pre-trained transformers are large time series models](https://arxiv.org/abs/2402.02368). ICML 2024. arXiv:2402.02368.
[^ekambaram2024ttm]: Ekambaram, V., Jati, A., Dayama, P. et al. (2024). [Tiny Time Mixers (TTMs): Fast pre-trained models for enhanced zero/few-shot forecasting](https://arxiv.org/abs/2401.03955). NeurIPS 2024. arXiv:2401.03955.
[^berthelier2026covariate]: Berthelier, G., Baranova, M., Pantea, A.-T. et al. (2026). [Investigating simple target-covariate relationships for Chronos-2 and TabPFN-TS](https://arxiv.org/abs/2605.12200). arXiv:2605.12200.
[^priorlabs2026tabpfntsreadme]: Prior Labs (2026). [tabpfn-time-series: GitHub repository README, covariate model table](https://github.com/PriorLabs/tabpfn-time-series). *GitHub*. Read 20 October 2026.
[^google2026timesfm3]: Google Research (2026). [TimesFM: GitHub repository README (TimesFM 2.5 covariates via XReg; TimesFM 3.0 release)](https://github.com/google-research/timesfm). *GitHub*. Read 6 December 2026. TimesFM 3.0 still has no paper; released August 2026 under a non-commercial weight licence (commercial use via Google Cloud / BigQuery ML).
[^podest2026tirex2]: Podest, P., Pichler, M., Bürger, E. et al. (2026). [TiRex-2: Generalizing TiRex to multivariate data and streaming](https://arxiv.org/abs/2607.01204). Accepted as a NeurIPS 2026 oral. arXiv:2607.01204.

---
[← Previous: 2.4 Existing FMs Relevant to Energy](2-4-existing-fms-relevant-to-energy.html) · [Back to Chapter 2](index.html) · [Next: 2.4.2 Power-Grid FMs →](2-4-2-power-grid-fms.html)
