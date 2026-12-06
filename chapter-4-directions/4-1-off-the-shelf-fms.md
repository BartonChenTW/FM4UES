---
title: "4.1 Using Existing FMs Off the Shelf"
parent: Chapter 4 — Directions for FMs in UES
nav_order: 1
status: draft
last_reviewed: 2026-12-06
---

# 4.1 Using Existing Foundation Models Off the Shelf
{: .no_toc }

{% include page-status.html %}

The most useful direction to a practitioner today, and the one requiring the least new work.
{: .fs-6 .fw-300 }

{: .note }
**Partial.** Worked examples with measured numbers are below — a published evaluation on district heating and the companion [FM4UES Playground](https://bartonchentw.github.io/FM4UES-playground/module1.html)'s reproducible benchmarks on Swiss national electricity load, German solar PV (2019 and a post-release 2026 hold-out), and three individual buildings in Konstanz — together with a table of which inputs each model accepts. What remains open is evaluating a real NWP weather forecast on a recent single-building series and testing static metadata passed as a constant covariate.

1. TOC
{:toc}

---

## The direction

Before building anything bespoke, the cheapest and most immediately useful thing a UES practitioner can do is evaluate an already-pretrained, general-purpose time-series foundation model **[zero-shot](../appendices/a-glossary.html#zero-shot)** on their own forecasting problem — no training, no [fine-tuning](../appendices/a-glossary.html#fine-tuning), just point the model at the series and read off a forecast. The current generation of these models ([Chronos-2](../appendices/d-model-index.html#chronos-2), [TimesFM 2.5](../appendices/d-model-index.html#timesfm-2-5), [Moirai 2.0](../appendices/d-model-index.html#moirai-2-0), [TabPFN-TS](../appendices/d-model-index.html#tabpfn-ts) — see [§2.4.1](../chapter-2-fm-foundations/2-4-1-time-series-fms.html)) is production-grade and free or cheap to run.

This is directly applicable to **load forecasting** — predicting building or district electricity, heat, or cooling demand a few hours to days ahead (T3 in [§3.1](../chapter-3-sim-opt/3-1-taxonomy-of-tasks.html)) — where the task screen ([§4.5](4-5-screening-fields.html#screening-the-tasks), [§4.6](4-6-reading-the-screen.html)) finds it close to solved for aggregated load but still open for a single building, on the evidence collected in [§2.4.5](../chapter-2-fm-foundations/2-4-5-load-forecasting-fms.html).

## Why try existing models before building your own

Building and training a model of your own is a large project. Testing an existing one zero-shot needs no training at all, and the result tells you whether the larger project is worth starting. If a pretrained model already forecasts your load well enough, you can stop there. Mainstream forecasting textbooks now introduce pretrained time-series models in this role: the Python edition of *Forecasting: Principles and Practice* devotes a chapter to zero-shot and covariate-conditioned foundation forecasters, illustrating [TimeGPT](../appendices/d-model-index.html#timegpt) and [Moirai](../appendices/d-model-index.html#moirai) on Nord Pool day-ahead electricity prices with day-ahead load and wind forecasts as known-future covariates, evaluated by rolling cross-validation.[^hyndman2026fpppy]

The notes' proposed development path puts this test second in its first tier, predicting how a single [energy hub](../appendices/a-glossary.html#energy-hub) operates ([§4.7.1](4-7-1-methods-tier1.html), "Step 2"), right after setting up simple baselines. For a hub, the test is only a starting point: a hub model must also keep energy in balance and track how full the storage is, which a forecaster does not do. For load forecasting alone, the zero-shot test is often the whole job.

## A worked example: zero-shot heat-load forecasting in district heating

A published evaluation carries out exactly this exercise for one UES carrier. TabPFN-TS and Chronos-2 were run zero-shot on probabilistic heat-load forecasting for district heating networks, against trained machine-learning baselines.[^spoek2026tabpfndh] The figures below are from the published version, which matches the revised preprint (version 2, 6 October 2026); that revision changed some of the numbers and the title. The reported configuration and numbers are specific enough to be useful rather than merely illustrative:

- **Configuration that mattered:** hourly 24-hour-ahead forecasting with a 12-week rolling context and ambient temperature as the [covariate](../appendices/a-glossary.html#covariate) — a parsimonious setup, and longer context windows did *not* improve accuracy. This is a concrete data point for the "how far back is worth feeding in" question the [Tier 1 build path](4-7-1-methods-tier1.html) leaves open. The main benchmark feeds in measured temperature as if it were the forecast, which the authors call assuming perfect weather forecasts; a separate sensitivity analysis uses retrospective weather predictions instead. In operation only the forecast is available, so the main figures are an upper bound on what the setup achieves.
- **Accuracy:** TabPFN-TS reached [CVRMSE](../appendices/a-glossary.html#cv-rmse) 13.07% against Chronos-2's 12.48% on the main dataset, and both models beat every trained baseline in full-year point accuracy. In daily CVRMSE critical-difference comparisons (α = 0.05), TabPFN-TS sits within the critical difference of Chronos-2 on both networks; on Munich the two foundation models form the leading group ahead of all trained AutoGluon baselines, whereas on Flensburg TFT, DeepAR and AutoGluon Ensemble also sit within the critical difference. Chronos-2 achieves the lower full-year continuous ranked probability score (CRPS, which scores the whole predicted distribution rather than a single value) on both networks (60.49 vs 63.66 kW in Munich; 5.62 vs 5.94 MW in Flensburg), with TabPFN-TS close behind. However, approximate probability integral transform (PIT) histograms show both models deviate from uniformity: TabPFN-TS shifts toward higher PIT values in Munich (underpredicting heat load), while Chronos-2 concentrates excess mass in the highest PIT bin on both networks, meaning its upper predictive tail under-covers peak observed loads. The calibration of the predicted distribution matters for the uncertainty-awareness criterion in [§2.8](../chapter-2-fm-foundations/2-8-ues-fm-evaluation-criteria.html) (dimension 6).
- **Transferability actually tested, not assumed:** the configuration was validated on a second, different network — precisely what [§2.8](../chapter-2-fm-foundations/2-8-ues-fm-evaluation-criteria.html) (dimension 2) asks for and what a single-network evaluation cannot show.

One caveat worth carrying forward: TabPFN-TS is pretrained on **synthetic** data rather than real time series, which sidesteps train/test leakage but leaves open whether its learned prior actually captures district-heating dynamics specifically, or transfers on general time-series structure alone — the same synthetic-vs-real question these notes raise for their own corpus in [§4.8.1](4-8-building-it.html#481-data-generation-and-sampling-design).

## Companion playground benchmark: Swiss electricity load and German solar PV

To ground these notes in a reproducible run of our own, Module 1 of the companion [FM4UES Playground](https://bartonchentw.github.io/FM4UES-playground/) evaluates four zero-shot time-series FMs alongside simple persistence and trained `Ridge` and `LightGBM` baselines (with weather and lag features) across all 365 days of 2019 (day-ahead, 24-hour horizon, 2,048-hour context, run on an NVIDIA Quadro RTX 6000) on two contrasting OPSD series paired with Open-Meteo weather: **Swiss national electricity load** and **German solar PV generation**.

| Model | Load MAE (MW) | Load Peak-5% MAE (MW) | Load CRPS (MW) | Solar MAE (MW) | Solar nMAE (%) | Load GPU energy (J) / time (s) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Last week (persistence) | 401.9 | 328.1 | — | 1,694.0 | 35.4 | — |
| Ridge (+ weather & lags) | 303.4 | 262.7 | — | 781.6 | 16.3 | — |
| LightGBM (+ weather & lags) | 268.0 | 179.3 | 183.8 | 681.1 | 14.2 | — |
| TimesFM 2.5 (200M) | 264.1 | 191.8 | 170.6 | 1,318.6 | 27.6 | 749.9 / 3.5 |
| TiRex (35M xLSTM) | 254.6 | 198.4 | 164.0 | 1,091.5 | 22.8 | 462.7 / 3.4 |
| [Chronos-Bolt](../appendices/d-model-index.html#chronos-bolt) (base) | 254.5 | 171.9 | 165.4 | 1,061.6 | 22.2 | 216.3 / 1.5 |
| Chronos-2 (univariate) | 247.3 | 185.7 | 159.6 | 1,085.0 | 22.7 | 356.6 / 2.1 |
| **Chronos-2 + weather** | **242.0** | **170.5** | **157.2** | **545.5** | **11.4** | 1,150.7 / 5.2 |

Three empirical takeaways follow from the run:

1. **Smooth national load favours zero-shot FMs.** All four univariate FMs (`MAE 247.3–264.1 MW`, `3.9–4.2%` MAPE, `1.5–3.5 s` for 365 days on GPU) beat trained `LightGBM` (`268.0 MW`, `4.3%`) without any training on Swiss load.
2. **Weather covariates sharpen peaks more than averages.** Supplying measured Open-Meteo temperature and shortwave radiation to `Chronos-2` trims overall load MAPE modestly (`3.9% → 3.8%`, `242.0 MW`), but cuts **Peak-5% MAE** during the highest-demand hours from `185.7` to `170.5 MW` (an upper bound, since measured rather than forecast weather is used).
3. **Irradiance-driven PV fails without exogenous weather.** On German solar PV, every univariate zero-shot FM (`MAE 1,061.6–1,318.6 MW`, `nMAE 22.2–27.6%`) loses to trained `LightGBM` (`681.1 MW`, `14.2%`) and `Ridge` (`781.6 MW`, `16.3%`) by 26–48%, and unclipped outputs go negative on 26.0% of hours for `TiRex` and 9.4% for `Chronos-Bolt`. Conditioning **`Chronos-2 + weather`** halves solar MAE to `545.5 MW` (`11.4%` nMAE), beating `LightGBM`. On inference cost, `fp16` precision halves `Chronos-Bolt` peak VRAM (`4.92 → 2.59 GB`) and cuts GPU energy from `197.6` to `80.3 J` at identical `254.5 MW` load MAE on the Turing GPU.

A follow-up post-release hold-out on **179 days of 2026 German solar PV** (`1 June – 26 November 2026`, Energy-Charts output, issued at `12:00 UTC` the day before; `02b_recent_holdout_solar.ipynb` on [Module 1](https://bartonchentw.github.io/FM4UES-playground/module1.html)) removes any 2019 pretraining-overlap concern and separates real weather forecasts (archived Open-Meteo Previous Runs) from measured weather: `Chronos-2 + forecast weather` reaches `11.2%` nMAE vs. `10.3%` with measured weather and `20.8%` univariate, while capacity-scaled `LightGBM` reaches `12.0%` (`11.7%` measured, `21.8%` without weather). Archived NWP forecasts retain 92–97% of the measured-weather gain, 2019 model rankings hold out-of-sample, and failing to divide by installed PV capacity causes trained `LightGBM` to under-forecast total energy by `17.9%` (`20.0%` nMAE) under fleet growth.

### Single-building electricity benchmark: where spatial aggregation ends

To test directly whether national-load accuracy holds at individual buildings, Module 1 (`03_single_building_benchmark.ipynb`) evaluates the same pipeline day-ahead over **365 days (`2016-10-01` to `2017-09-30`)** on three metered Konstanz buildings from the Open Power System Data Household dataset (hourly diff from cumulative kWh counters, trained `Ridge` / `LightGBM` fit on `2016-01` to `2016-09`, paired with Konstanz Open-Meteo weather and an AR(1) synthetic NWP-noise sensitivity):

| Model | Residential 5 nMAE (%) / Peak-5% (kW) | Residential 4 nMAE (%) / Peak-5% (kW) | Industrial 1 nMAE (%) / Peak-5% (kW) | Res5 / Res4 / Ind1 CRPS (kW) |
| :--- | ---: | ---: | ---: | ---: |
| Last week | 59.7 / **0.604** | 54.5 / **1.119** | 17.6 / 13.57 | — |
| Ridge (+ weather & lags) | 46.1 / 0.620 | 42.2 / 1.203 | 18.8 / 11.95 | — |
| LightGBM (+ weather & lags) | 43.4 / 0.636 | 38.5 / 1.477 | 18.8 / 11.24 | 0.094 / 0.145 / 4.31 |
| TimesFM 2.5 (200M) | 41.6 / 0.653 | 37.3 / 1.180 | 11.9 / 7.71 | 0.089 / 0.132 / 2.67 |
| TiRex (35M) | 41.4 / 0.657 | 36.1 / 1.135 | 12.0 / 8.83 | 0.087 / 0.126 / 2.69 |
| Chronos-Bolt (base) | 41.3 / 0.655 | 36.2 / 1.151 | 11.8 / 7.47 | 0.088 / 0.126 / 2.64 |
| Chronos-2 (univariate) | **41.1** / 0.639 | 36.1 / 1.153 | 11.6 / 7.56 | **0.087** / 0.125 / 2.61 |
| **Chronos-2 + weather** | 41.4 / 0.652 | **35.5** / 1.179 | **11.4** / **6.81** | **0.087** / **0.122** / **2.56** |
| Chronos-2 + noisy weather | 41.5 / 0.652 | 35.9 / 1.159 | 11.5 / 6.82 | 0.088 / 0.124 / 2.60 |

Four findings sharpen [§2.4.5](../chapter-2-fm-foundations/2-4-5-load-forecasting-fms.html)'s aggregation split:

- **A 3× to 11× jump in normalised error.** Compared with Swiss national load (`3.8–4.2%` nMAE), normalised error rises roughly threefold on the industrial plant (`Industrial 1`, mean `34.4 kW`, `11.4–12.0%` nMAE) and nine- to eleven-fold on single dwellings (`Residential 4`, mean `0.50 kW` with PV + heat pump, `35.5–37.3%`; `Residential 5`, mean `0.32 kW`, `41.1–41.6%`).
- **Median FMs miss dwelling peaks; adaptive context helps non-stationary plants.** On both single dwellings, every model's Peak-5% MAE (`0.636–0.657 kW` on `Residential 5`; `1.135–1.477 kW` on `Residential 4`) is slightly *worse* than repeating `Last week` (`0.604` and `1.119 kW`) because stochastic appliance spikes sit outside past series history. Conversely, on `Industrial 1`, zero-shot FMs cut error well below `LightGBM` (`11.4–12.0%` vs. `18.8%`) and nearly halve Peak-5% MAE (`6.81–7.71` vs. `11.24 kW`), partly because the 9-month `January–September 2016` training window omits winter regimes while a `2,048 h` rolling context adapts immediately.
- **Weather covariates help only where electric heating or PV is present.** Measured weather adds no accuracy on `Residential 5` (`41.4%` vs. `41.1%` univariate) and yields a small reduction on `Residential 4` (`35.5%` vs. `36.1%`, retaining most of that margin at `35.9%` under synthetic NWP noise) and on `Industrial 1` peaks (`6.81` vs. `7.56 kW`).
- **Unclipped negative predictions reappear on intermittent net load.** On `Residential 4` (`21.6%` zero-import hours during midday PV surplus), unclipped forecasts go negative on `12.8%` of hours for `TiRex`, `6.3%` for `Chronos-Bolt`, and `6.0%` for `LightGBM`, whereas `Chronos-2` univariate and `TimesFM 2.5` stay non-negative (`0.0%`).

## Which covariates each model accepts

The worked example uses one covariate, ambient temperature. A building or district forecast usually has three more candidates: calendar features (hour, weekday, holidays), a weather forecast, and fixed facts about the building such as floor area or heating type. Whether a model can use each one depends on the kind of covariate, and the models differ more here than anywhere else ([§2.4.1](../chapter-2-fm-foundations/2-4-1-time-series-fms.html)). A **past-only** covariate is known up to the present but not over the forecast horizon (measured weather). A **known-future** covariate is available over the horizon (a weather forecast, the calendar). A **static** covariate does not change over time (building metadata).

The table is read from each model's paper or official documentation on 20 October 2026. Documentation for these models changes often, so check it again before relying on a row.

| Model | Past-only | Known-future | Categorical | Static | Several target series together | Source |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| [Chronos-2](../appendices/d-model-index.html#chronos-2) | Yes | Yes | Yes | Not listed | Yes | Paper[^ansari2025chronos2] |
| [TabPFN-TS](../appendices/d-model-index.html#tabpfn-ts) | No: dropped | Yes, supplied for the horizon | Yes | No: currently dropped | No: split into separate single-series forecasts | Library documentation;[^priorlabs2026tabpfntsreadme] categorical from the Chronos-2 paper[^ansari2025chronos2] |
| [TimesFM 2.5](../appendices/d-model-index.html#timesfm-2-5) | No: covariates must cover the context and the horizon | Yes, through an added regression model (XReg) | Yes | Yes | No | Repository documentation[^google2026timesfm3] |
| [TimesFM 3.0](../appendices/d-model-index.html#timesfm-3-0) (August 2026) | Yes | Yes | Not stated | Not stated | Yes | Repository documentation only; no paper (non-commercial weight licence)[^google2026timesfm3] |
| [Timestral](../appendices/d-model-index.html#timestral) (October 2026) | Yes | Yes | Yes | Not stated | Yes | Technical report[^mistral2026timestral] |
| [Moirai 2.0](../appendices/d-model-index.html#moirai-2-0) | No | No | No | No | No | Paper: support for covariates and several target series was dropped from version 2.0[^liu2025moirai2] |
| [TiRex](../appendices/d-model-index.html#tirex) | No | No | No | No | No | Chronos-2 paper's comparison table[^ansari2025chronos2] |
| [TiRex-2](../appendices/d-model-index.html#tirex-2) (July 2026) | Yes | Yes | Not stated | Not stated | Yes | NeurIPS 2026 oral[^podest2026tirex2] |
| [Toto 2.0](../appendices/d-model-index.html#toto-2-0) | No | No | No | No | Yes | Repository: covariate support planned, not yet available[^datadog2026totoreadme] |
| [Toto](../appendices/d-model-index.html#toto) (1.0) | Yes | Yes, since February 2026 | Not stated | Not stated | Yes | Repository[^datadog2026totoreadme] and Chronos-2 paper[^ansari2025chronos2] |

TimesFM 2.5's covariate route works differently from the others. It first fits a regression model on the covariates and then uses the pretrained model to forecast what the regression leaves unexplained, so the pretrained part never sees the covariates directly.[^google2026timesfm3] Chronos-2 and TabPFN-TS model the target and the covariates together.

**What this means in practice.**

- **Weather.** Chronos-2 can take weather either as past measurements or as a forecast. TabPFN-TS and TimesFM 2.5 need it as a known-future covariate, which in operation means a weather forecast. An evaluation that supplies measured weather in its place, as the worked example's main benchmark does, reports a better result than the model would achieve in use.
- **Calendar.** Hour, weekday and holidays are known in advance, so every model that accepts covariates can use them. TabPFN-TS also generates calendar features itself.[^priorlabs2026tabpfntsreadme]
- **Building metadata.** Of the models in the table, only TimesFM 2.5 documents support for static covariates. A static value could be passed to another model as a constant known-future series, but no documentation or evaluation of that was found, so it is untested.

Accepting a covariate is not the same as using it well. On synthetic series with simple, known relationships between target and covariate, TabPFN-TS captured those relationships better than Chronos-2.[^berthelier2026covariate] On national electricity demand, Chronos-2 was the best of the [foundation models](../appendices/a-glossary.html#foundation-model) zero-shot, but a simple baseline often beat all of them in Singapore's stable climate; the foundation models' advantage showed mainly in more variable climates.[^cheong2026exogenous] For a single building, the question to test first is therefore whether adding the weather forecast improves on the model run without it.

## What would still need to be added here

- Extending the companion [FM4UES Playground](https://bartonchentw.github.io/FM4UES-playground/module1.html)'s single-building electricity benchmark (which uses historical archive weather with synthetic AR(1) noise) to a post-release single-building series paired with archived real NWP weather forecasts.
- The comparison above is for one carrier (heat) on two networks. Published numbers for electricity, from single households to whole grids, are collected in [§2.4.5](../chapter-2-fm-foundations/2-4-5-load-forecasting-fms.html), and the companion playground confirms the same aggregation gap directly across Konstanz buildings.
- A test of whether building metadata helps when passed as a constant series to a model that does not document static covariates.

[^spoek2026tabpfndh]: Spoek, B., Ben Hicham, K. K., Derzsi, K. et al. (2026). [Systematic evaluation of TabPFN-TS and Chronos-2 for zero-shot heat load forecasting in district heating networks](https://doi.org/10.1016/j.egyai.2026.100942). *Energy and AI*, 26, 100942. arXiv:2608.20024.
[^ansari2025chronos2]: Ansari, A. F., Shchur, O., Küken, J. et al. (2025). [Chronos-2: From univariate to universal forecasting](https://arxiv.org/abs/2510.15821). arXiv:2510.15821.
[^priorlabs2026tabpfntsreadme]: Prior Labs (2026). [tabpfn-time-series: GitHub repository README, covariate model table](https://github.com/PriorLabs/tabpfn-time-series). *GitHub*. Read 20 October 2026.
[^google2026timesfm3]: Google Research (2026). [TimesFM: GitHub repository README (TimesFM 2.5 covariates via XReg; TimesFM 3.0 release)](https://github.com/google-research/timesfm). *GitHub*. Read 6 December 2026. TimesFM 3.0 still has no paper; released August 2026 under a non-commercial weight licence (commercial use via Google Cloud / BigQuery ML).
[^liu2025moirai2]: Liu, C., Aksu, T., Liu, J. et al. (2025). [Moirai 2.0: When less is more for time series forecasting](https://arxiv.org/abs/2511.11698). arXiv:2511.11698.
[^podest2026tirex2]: Podest, P., Pichler, M., Bürger, E. et al. (2026). [TiRex-2: Generalizing TiRex to multivariate data and streaming](https://arxiv.org/abs/2607.01204). Accepted as a NeurIPS 2026 oral. arXiv:2607.01204.
[^datadog2026totoreadme]: Datadog (2026). [Toto: GitHub repository README](https://github.com/DataDog/toto). *GitHub*. Read 20 October 2026.
[^berthelier2026covariate]: Berthelier, G., Baranova, M., Pantea, A.-T. et al. (2026). [Investigating simple target-covariate relationships for Chronos-2 and TabPFN-TS](https://arxiv.org/abs/2605.12200). arXiv:2605.12200.
[^cheong2026exogenous]: Cheong, W. S., Jiang, L. L., Ling, J. N. S. (2026). [Assessing electricity demand forecasting with exogenous data in time series foundation models](https://arxiv.org/abs/2602.05390). AI4TS Workshop at AAAI 2026. arXiv:2602.05390.
[^mistral2026timestral]: Petralia, A., Gavaudan, A., Joosen, A. et al. / Mistral AI (2026). [Timestral](https://arxiv.org/abs/2610.37585). Technical report (27 October 2026), arXiv:2610.37585; [blog post](https://mistral.ai/news/timestral/), [model card](https://huggingface.co/mistralai/Timestral-209M) and [code](https://github.com/mistralai/timestral).
[^hyndman2026fpppy]: Hyndman, R. J., Athanasopoulos, G., Garza, A. et al. (2026). [Foundation forecasting models](https://otexts.com/fpppy/15-foundation-models.html). Chapter 15 in *Forecasting: Principles and Practice, the Pythonic Way*. OTexts.

---
[← Previous: Chapter 4 — Directions for FMs in UES](index.html) · [Back to Chapter 4](index.html) · [Next: 4.2 FMs for Whole Building Stocks →](4-2-fms-for-building-stocks.html)
