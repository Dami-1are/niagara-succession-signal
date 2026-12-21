# Model card: Ontario sector business-exit-rate benchmark

**Model owner:** Deliverable 4.5 modelling work (Adeleye Theophilus)  
**Documentation owner:** Pesilade Lucky  
**Status:** documented baseline model; G11 diagnostic is a draft pending figure release review  
**Approved source results:** `models/MODEL_RESULTS.md` and `models/outputs/` (Joyce's Decision 3 and Adeleye's deliverable 4.5 confirmation have been received).  
**Reproducibility seed:** 42

## 1. Summary and purpose

This is a short-horizon forecasting exercise for the **Ontario annual employer-business exit rate by NAICS sector**. It tests whether a simple level-only exponential-smoothing candidate improves on two transparent baselines. It does not produce a Niagara exit forecast or a succession-risk score. The adopted method is the mean of the last three observed annual rates (`B2_mean_last3`), because the candidate model did not meet the pre-stated adoption rule.

The purpose is to provide an auditable Ontario benchmark and a reproducible comparison of forecasting methods. The Niagara scenario files are separate, explicitly labelled what-if calculations; they are not predictions of Niagara outcomes or owner intentions.

## 2. Target and prediction unit

- **Target:** annual employer-business `exit_rate` by NAICS sector.
- **Definition:** an exit is an employer business that is no longer active as an employer. The rate is exits as a percentage of the average number of active businesses in the previous and current year.
- **Geography:** Ontario, not Niagara.
- **Historical period:** 2012–2023, 12 annual observations for each of 17 series (the all-sector series plus 16 NAICS sectors).
- **Forecast horizon:** 1, 2 and 3 years ahead (2024–2026).
- **Excluded from modelling:** `UNCLASSIFIED`; it remains in the source table. Sectors absent from the Ontario target source have no modelled series.
- **Unit:** percentage of businesses; forecast interval bounds are percentage points on the same rate scale.

An exit does not identify why an employer business stopped being active. It may reflect a sale, merger, ceasing to have employees, retirement or failure. The source does not identify business succession, closure reason, owner age, owner plans or successor availability.

## 3. Data and files

The target series comes from `data/processed/layer/benchmark_ontario_dynamics_sector.csv`, `row_type = yearly`, `measure = exit_rate`, from Statistics Canada table 33-10-0087-01. The model input table is `models/inputs/model_table.csv`, rebuilt by `notebooks/05_modelling/01_model_table.ipynb` from the processed layer. The model/evaluation outputs are stored in `models/outputs/`.

Key output files:

- `forecast_ontario_sector.csv`: forecast values and low/central/high empirical interval bounds.
- `validation_cases.csv`: rolling-origin predictions, actual values, residuals and available prediction intervals.
- `validation_metrics_overall.csv` and `validation_metrics_by_sector.csv`: MAE, MAPE and error ranges.
- `validation_interval_coverage.csv`: observed interval coverage and mean interval width.
- `validation_model_vs_baseline.csv`: candidate-versus-best-baseline comparison by series and horizon.
- `model_artefact.json`: seed, selected method, horizons and model configuration.
- `scenario_niagara_benchmark_applied.csv` and `scenario_niagara_5to10yr_whatif.csv`: separate scenario outputs, not forecasts.

The model table also records context and scenario inputs. Those additional inputs are not features in the Ontario forecasting method. NEI (9,759 operating businesses, 2025) and CBC (14,395 employer businesses, January 2026) remain separate populations and are never combined, averaged or subtracted.

## 4. Method

Three methods were evaluated on the same rolling-origin hold-out:

1. **B1 — last value:** each forecast repeats the most recent observed rate.
2. **B2 — mean of last three:** each forecast repeats the mean of the three most recent observed annual rates.
3. **C1 — level-only exponential smoothing:** a single smoothing parameter is selected from a fixed grid using training data only.

The damped-trend candidate C2 described in the earlier specification was not fitted and is not part of the comparison. The adopted method is **B2_mean_last3**, the baseline with the lower pooled MAE after C1 failed the adoption rule. C1 beat the better baseline at all three horizons in only 3 of 17 series, below the required more-than-half threshold.

## 5. Validation design

Validation uses rolling-origin hold-out with an expanding training window. The first training window is 2012–2017. Forecast horizons are 1, 2 and 3 years, with 6, 5 and 4 test origins respectively. Each method is evaluated on the same series, horizon and origin combinations. There is no random train/test split and no future target year is used to fit an earlier forecast.

The 2020 and 2021 observations remain in the historical series and in fitting. The sensitivity analysis excludes those years as target years from scoring only; it does not delete them from the training series.

Metrics are mean absolute error (MAE, percentage points) and mean absolute percentage error (MAPE). The adoption rule requires C1 to beat the better of B1 and B2 at all three horizons in more than half of the 17 series. Otherwise, the baseline with the lower pooled MAE is adopted.

## 6. Results

All results below are **Ontario benchmark results, not Niagara results**. Overall pooled MAE (percentage points) is:

| Years ahead | B1 last value | B2 mean last 3 | C1 level smoothing |
|---:|---:|---:|---:|
| 1 | 1.437 | 1.326 | 1.323 |
| 2 | 1.972 | 1.610 | 1.758 |
| 3 | 2.069 | 1.688 | 1.896 |

B2 is adopted under the stated rule. Although C1's pooled one-year MAE is marginally lower than B2's, C1 does not consistently outperform the baselines across series and horizons. The small one-year difference is not evidence of a reliable improvement.

## 7. Uncertainty and interval performance

The forecast intervals are nominal 80% empirical intervals, formed from the 10th and 90th percentiles of earlier errors for the same method and horizon, pooled across series, using only errors available at the forecast origin and flooring the lower bound at zero.

For the adopted B2 method, observed hold-out coverage is poor:

| Horizon | Cases with interval | Coverage | Nominal coverage |
|---:|---:|---:|---:|
| 1 year | 85 of 102 | 54.1% | 80% |
| 2 years | 51 of 85 | 11.8% | 80% |
| 3 years | 17 of 68 | 35.3% | 80% |

Coverage is below nominal at every horizon. At early origins there are too few previous errors to issue an interval; at three years ahead only one test origin has an interval. Pooling errors across sectors also makes intervals potentially too wide for stable sectors and too narrow for volatile sectors. Consequently, these intervals should not be interpreted as calibrated probabilities or reliable guarantees of future outcomes.

## 8. Assumptions

The principal assumptions are:

- Ontario's 2012–2023 sector exit-rate patterns are used as a benchmark for the short forecast horizon; their continuation cannot be verified beyond the hold-out period.
- The source definition of employer-business exit is consistent over the historical series.
- The 2012 NAICS sector codes in the Ontario dynamics source are treated as comparable with the sector-level codes used in the CBC scenario inputs; this mapping assumption is not independently established by the forecast.
- Pandemic years 2020–2021 are retained without adjustment.
- Missing values remain missing; no imputation is used.
- The empirical interval method assumes earlier forecast errors are informative about later errors, despite the short series and low observed coverage.
- Scenario A applies Ontario historical exit-rate ranges to a single January 2026 CBC count as a labelled what-if approximation; it is not a Niagara forecast.
- Scenario B applies Ontario/Canada intention benchmarks to CBC counts as a what-if; the central share is a midpoint convention without empirical meaning. An intention to exit is not an outcome.

See `models/MODEL_SPEC.md`, `models/MODEL_RESULTS.md` and the assumption IDs in the output files for the complete specification and traceability.

## 9. Intended use

Appropriate uses are limited to:

- understanding and discussing a transparent Ontario sector exit-rate benchmark;
- reviewing how simple forecasting baselines perform on the historical Ontario hold-out;
- teaching, audit and methodological comparison;
- discussing the explicitly labelled Niagara what-if scenarios with their assumptions and caveats intact.

Any external presentation must retain the geography, period, evidence label and limitations. Ontario and Canada benchmarks must be identified as benchmarks, not Niagara results.

## 10. Do not use for

**Do not use this model or its outputs to:**

- judge, score, rank, target or make lending, investment, procurement, insurance, grant or support decisions about any individual or identifiable business;
- identify which Niagara business will close, exit, fail, be sold or be transferred;
- estimate Niagara business closures, successions, owner retirements or owner intentions;
- rank Niagara municipalities or sectors by succession risk;
- infer owner age or succession readiness from population age or business counts;
- treat an employer-business exit as a confirmed closure, failure or succession;
- treat scenario outputs as forecasts, observed outcomes or measured Niagara owner intentions;
- extrapolate beyond the three-year horizon or present the 5–10 year scenario as a forecast;
- infer causal relationships from these descriptive results.

## 11. Limitations

The target is Ontario rather than Niagara; the historical series is short; the hold-out contains only 4–6 origins per horizon; the candidate model does not consistently beat simple baselines; and the empirical intervals materially under-cover in validation. Sector-level pooling can conceal different error behaviour. The model contains no business-level records and no direct succession variables. Niagara CBC is a single January 2026 snapshot, while NEI is a separate 2025 inventory; neither supplies a Niagara historical exit series. The scenarios depend on assumptions that are not direct observations of succession.

## 12. Reproduction

From the repository root, using the pinned dependencies in `requirements.txt`:

1. Run `notebooks/05_modelling/01_model_table.ipynb` top to bottom to rebuild `models/inputs/model_table.csv`.
2. Run `notebooks/05_modelling/02_fit.ipynb` top to bottom to regenerate model forecasts and artefact outputs.
3. Run `notebooks/06_evaluation/01_validation.ipynb` top to bottom to regenerate validation outputs and `models/MODEL_RESULTS.md`.
4. Run `python -m pytest tests -q` to run the automated repository tests.
5. Run `python src/build_figures.py --only G11` to rebuild the G11 diagnostic figure.

The random seed is fixed at 42. The model table and forecasts are deterministic; the modelling pipeline does not use a random split. The generated G11 figure is registered as `draft` until reviewed and marked `released` by Joyce.

## 13. Sources and governance

Primary target source: Statistics Canada, table 33-10-0087-01, Ontario business dynamics by sector, 2012–2023. Niagara scenario source: Statistics Canada, table 33-10-1176-01, Canadian Business Counts, January 2026. Other benchmark and context sources, with their licences, are recorded in `references/DATA_LICENSES.md`. The project follows `reports/research_report/REPORT_STANDARDS.md` and `visuals/VISUAL_STANDARDS.md`. Only aggregate outputs are used; no business names, addresses, owner information or `nei_id` values are included.
