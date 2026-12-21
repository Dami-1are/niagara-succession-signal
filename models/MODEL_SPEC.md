# Model specification: forecasting business exits (Deliverable 4.5)

**Author:** Adeleye Theophilus
**Date:** 2026-11-21
**Updated:** 2026-11-23 (checked against the Week 10 issue; changes listed in section 12)
**Status:** historical planning specification. The initial draft predates model fitting; final implemented methods, approved results and validation decisions are recorded in `models/MODEL_RESULTS.md` and `models/MODEL_CARD.md`. Treat this file’s `PROPOSED` items as planning history where they differ from those final results.

## 1. Purpose

Brief 4.5 asks for "a documented model that forecasts business closures or at-risk business counts (by sector and/or municipality) forward over a stated horizon", with stated assumptions, quantified uncertainty, honest validation against a baseline, and an explicit statement of what the model can and cannot support. It also says that a transparent, well-validated simple model outscores an opaque complex one.

This file fixes what the model will predict, what data it may use, and what it can support, before anything is fitted. The layer holds no Niagara succession variable and no multi-year Niagara exit series (see `models/DATA_AVAILABILITY.md`). The specification is written around that fact.

**Standards followed.** This file follows `reports/research_report/REPORT_STANDARDS.md`. Scenario estimates are allowed here because they belong to deliverable 4.5 (section 3 of those standards); they must not appear in report sections 04 to 06. The work is analysis and generic frameworks only, never transaction advice for a specific, identifiable business. It describes patterns over time and does not show cause: correlation is not causation.

## 2. Target

**Target (PROPOSED):** the annual business exit rate by NAICS sector for Ontario, 2012 to 2023.
Source: `benchmark_ontario_dynamics_sector.csv`, measure `exit_rate`, `row_type = yearly`. Evidence label: `benchmark_not_niagara`. Source table: Statistics Canada 33-10-0087-01.

**Definition.** An exit is an employer business that is no longer active as an employer. A rate is the number of exits as a percentage of the average number of active businesses in the previous and the current year.

**Why the target is not succession.** Each reason below is a limit of the data:
1. An exit can be a sale, a merger, a business that stops having employees, a retirement or a failure. The data do not say which (risk register R03).
2. The series is for Ontario, not Niagara, and Ontario trends are not Niagara trends (R05).
3. No source in the layer records the owner's age, the owner's plans, or whether a successor exists. The target therefore measures exits of all kinds, and the model makes no statement about succession.

**Sectors modelled:** the all-sector series and the 16 NAICS sectors in the source (11, 21, 23, 31-33, 41, 44-45, 48-49, 51, 52, 53, 54, 55, 56, 71, 72, 81). `UNCLASSIFIED` is kept in the table but is not modelled. Sectors 22, 61, 62 and 91 are not in the source and have no target series.

## 3. Forecast horizon

**Series length.** Each modelled sector has 12 annual points (2012 to 2023).

**Validation design.** Rolling origin with an expanding window. The first training window has 6 years (2012 to 2017). For a forecast `h` years ahead, the number of origins that can be tested is `12 - 6 - h + 1`:

| Horizon h (years ahead) | Training window at first origin | Origins that can be tested | Test years covered |
|---|---|---|---|
| 1 | 6 years | 6 | 2018 to 2023 |
| 2 | 6 years | 5 | 2019 to 2023 |
| 3 | 6 years | 4 | 2020 to 2023 |
| 4 | 6 years | 3 | 2021 to 2023 |
| 5 | 6 years | 2 | 2022 to 2023 |

**Horizon (PROPOSED):** up to 3 years ahead (2024, 2025 and 2026), reported separately for 1, 2 and 3 years.

**Reasons.**
1. The history is short, so the horizon is short. With 12 annual points, held-out years are needed for validation, and every extra year of horizon removes one test origin.
2. At 3 years ahead there are still 4 test origins. At 4 or 5 years there are 3 or 2, which is too few to tell a model from a baseline. The thresholds (6 training years, at least 4 test origins) are judgements, not statistical rules, and are recorded as such in the pull request.
3. The years 2020 and 2021 fall inside the pandemic period. They stay in the series and in fitting and are not adjusted (A8). "Without 2020 and 2021" means one thing only: origins whose target year is 2020 or 2021 are left out of the scoring. No year is deleted from the series, so there are no gaps and nothing is imputed (A12).
4. The 5 to 10 year question in the brief is not answered by a forecast. It is answered by a what-if (Scenario B, section 7), because 12 annual points cannot support a 5 to 10 year forecast.

## 4. Assumptions

Each assumption has an ID (A1 to A14). The output files in Week 10 list the IDs they depend on (section 5b).

A1. An Ontario exit means an employer business no longer active as an employer, for any reason.
A2. The Ontario sector exit rate is used as a benchmark for Niagara sectors only inside a labelled scenario. It is never presented as a Niagara forecast (R05).
A3. Rates are defined against the average of previous-year and current-year active businesses. Applying them to the CBC January 2026 count is an approximation of that base.
A4. CBC (employer businesses, 2026-01) is the Niagara base for both scenarios. It is a single snapshot and is not used as a time series (R20).
A5. The Ontario dynamics tables use the 2012 edition of NAICS. CBC sector codes are assumed to match at the sector level (R11, `TO CONFIRM`).
A6. Sectors with no benchmark (22, 61, 62, 91 and `UNCLASSIFIED`) are shown with no benchmark and are not imputed.
A7. Ontario counts are rounded to units of 10, so rates for small sectors are noisy. The noise is treated as uncertainty and is not smoothed away.
A8. The years 2020 and 2021 stay in the series and in fitting, without adjustment. The sensitivity check removes them from scoring only.
A9. Past patterns from 2012 to 2023 are assumed to carry over to the next three years. The model cannot test this beyond the held-out years.
A10. For Scenario B, one business is assumed to correspond to one owner, and an intention to exit is not an outcome.
A11. NEI is used only as corroborating context. NEI and CBC are never added, averaged or subtracted.
A12. Missing values stay missing, and nothing is imputed.
A13. A CBC sector count under 10 businesses is shown but not interpreted, and no scenario value is calculated from it (REPORT_STANDARDS rule 8). The notebook marks such rows `under_10_not_interpreted`.
A14. A value with quality flag E is shown with a "use with caution" note (rule 9). The 18.9% figure below has quality A.

## 5. Baselines and validation

**Baselines**
- B1: last value. The forecast for every horizon is the most recent observed rate.
- B2: mean of the last three years.

**Validation:** rolling-origin hold-out with an expanding window, as set out in section 3.

**Error measures (PROPOSED).** Two measures, both reported per sector and overall, with each baseline beside the model, for the same hold-out origins:
1. MAE: mean absolute error in percentage points, per sector, per horizon step. The lowest and highest error across origins are reported as well as the mean, because with 4 to 6 origins a mean hides the spread.
2. MASE (mean absolute scaled error), the scale-free measure: the MAE divided by the mean absolute one-year change in that sector's rate over the training window at that origin. A value below 1 means the forecast error is smaller than the typical year-to-year swing. MASE is used because it works for series with very different levels and does not blow up for small rates, and it can be compared across sectors. If the scale is zero for a sector the value is shown as missing.
"Overall" means the all-sector series, plus the unweighted average of the 16 sector values.

**Candidate models considered in the planning specification.**
- C1: exponential smoothing with a level only, per sector.
- C2: exponential smoothing with a damped trend, per sector.

Smoothing parameters are chosen using only data before each forecast origin. No hold-out year is used to fit or tune (the issue forbids leakage), no random split is used because the data are in time order, and the seed is fixed at 42 for any step that needs one.

**Adoption rule (PROPOSED).** A candidate is reported as the model only if its mean absolute error is lower than the better of B1 and B2 at every horizon step (1, 2 and 3 years) in at least 9 of the 16 sectors (more than half; a judgement, `PROPOSED`). Otherwise the result is baseline-only, and the write-up states this plainly. A baseline-only result is acceptable.

**Uncertainty.** Prediction ranges come from the rolling-origin errors (empirical ranges), not from a distribution assumed in advance. Coverage is checked on the hold-out and reported, including when it is poor.
- The range at each origin uses only errors from earlier origins, so that coverage is not scored on the errors that built the range. When a sector has fewer than 3 earlier errors at that horizon, errors are pooled across sectors at the same horizon (`PROPOSED`).
- Each coverage figure is reported with the number of points it rests on. With 4 to 6 origins this is few, and the write-up says so.
- The final range for 2024 to 2026 uses all rolling-origin errors.
- With 12 annual points the ranges will be wide, and the write-up says so.

**Sensitivity.** Every result is repeated with origins whose target year is 2020 or 2021 left out of the scoring (section 3).

**5b. Outputs and the assumptions they depend on.** Every row of each Week 10 output carries source, period, label and these IDs.

| Output file | Assumption IDs |
|---|---|
| `models/outputs/forecast_ontario_sector.csv` (low, central, high) | A1, A7, A8, A9, A12 |
| `models/outputs/scenario_niagara_benchmark_applied.csv` (Scenario A) | A1, A2, A3, A4, A5, A6, A7, A12, A13 |
| `models/outputs/scenario_niagara_5to10yr_whatif.csv` (Scenario B) | A4, A10, A11, A12, A13, A14 |

## 6. Scenario A: benchmark-applied scenario

**Wording.** "Benchmark-applied scenario: if Niagara's employer businesses in this sector left at the Ontario sector exit rate, ..." It is never called a Niagara forecast.

**Method (PROPOSED).**
1. Take the CBC employer business count for each sector (Statistics Canada 33-10-1176-01, January 2026), summed over the 12 municipalities.
2. Take the Ontario exit rate for the same sector: the lowest, average and highest yearly rate from 2012 to 2023 (summary rows in `benchmark_ontario_dynamics_sector.csv`). Ontario benchmark, not a Niagara result.
3. Multiply count by rate to give implied exits per year, as low, central and high values.
4. Show sectors with no benchmark separately, with no value.
5. When a baseline or model is validated, its forecast range for 2024 to 2026 can replace the historical range as the central and outer values. The wording does not change.

**Why CBC and not NEI.** The Ontario exit definition applies to employer businesses, and CBC counts employer businesses. NEI counts public-facing business records, which are a different thing.

**Label.** `benchmark_not_niagara` applied to an `observed_niagara` count. The scenario label is "benchmark-applied scenario", the label set in the acceptance criteria of the Week 10 issue. The four standard evidence labels do not include a scenario, so each row also carries its evidence label.

**Limits.** Exits are not closures or successions. Four sectors and the unclassified group have no benchmark. The base is a single snapshot. Sectors with no Ontario benchmark (22, 61, 62, 91) and the unclassified group must be shown in outputs as "no benchmark", never as zero. Health care and social assistance (62) alone is 11.2% of CBC employer businesses (January 2026), so Scenario A totals leave it out.

## 7. Scenario B: the 5 to 10 year what-if

**Label and wording.** Label: "what-if, not an estimate of Niagara owner intentions" (the label in the Week 10 issue's acceptance criteria). Sentence form: "If Niagara businesses followed the survey shares in Canada (76.0%) and Ontario (18.9%), ...". The two figures are not both called Canadian. This is never an estimate of what Niagara owners intend, and it never states a Niagara rate (R04).

**Method (PROPOSED).**
1. Base: CBC employer businesses in the size bands 1-4 and 5-99 employees, summed over the 12 municipalities. The CFIB survey population is small-business owners. The match with the CFIB definition of small is `TO CONFIRM` against the CFIB report.
2. Share applied: three cases (low, central, high), set out below.
3. Output: the number of businesses, as low, central and high values, with every assumption listed beside the table.
4. Jobs: the same shares applied to the estimated jobs in the layer (`jobs_low`, `jobs_mid`, `jobs_high`, proxy). Those estimates cover all size bands, so applying a small-business share to them overstates jobs if the businesses that leave are smaller than average. The direction of this bias is stated beside the figures (`TO CONFIRM` whether a size-band jobs table is used instead).
5. Context only: Niagara population age, the self-employment age pattern, NEI business age and NEI turnover are shown beside the scenario as context. They are not inputs, and they do not change the numbers.

**The cases need a decision.** `benchmark_canada_cfib.csv` holds one exit-intention figure: 76.0% of 2,479 small-business owners plan to exit within the next 10 years (report page 4). A range cannot be built from one figure. Proposal:

| Case | Share | Source | What it is |
|---|---|---|---|
| High | 76.0% | CFIB, Canada, 2022 | Owners planning to exit within 10 years |
| Low | 18.9% | Statistics Canada 33-10-1196-01, Ontario, 2026, quality A | Businesses intending to sell or transfer within 10 years. A narrower question, so it is used as a lower case |
| Central | 47.5% | Midpoint of low and high | A convention with no empirical meaning, stated as such |

Beside the numbers: 76.0% is a Canada benchmark, not a Niagara or Ontario result (CFIB, Succession Tsunami, 2022, 2,479 small-business owners). 18.9% is an Ontario benchmark, not a Niagara result (Statistics Canada 33-10-1196-01, 2026, quality A). The base is CBC employer businesses (Statistics Canada 33-10-1176-01, January 2026).

If the team wants a CFIB-only scenario, the alternative is a single case at 76.0% with the uncertainty shown through the jobs range only. The choice is recorded in the pull request.

**Window.** The CFIB figure covers the next 10 years. The layer has no 5-year share of owners. The Ontario survey gives timeline shares only among businesses that answered yes, and Section 05 does not multiply them by the 18.9%. The scenario is therefore a 10-year what-if. It does not give a separate 5-year number. The Week 10 output file keeps the issue's name, `scenario_niagara_5to10yr_whatif.csv`, and every row states that it is a 10-year what-if with no separate 5-year figure.

**Limits.** An intention to exit is not an exit. The CFIB survey is national and covers small-business owners. A business is not an owner. The ages and self-employment context are Niagara-wide population or workforce figures, not owner data.

## 8. Succession versus failure

With this data only a bounding range can be stated, not a split. No source gives a reason for any exit, so the share of exits that are sales, transfers or retirements has a lower bound of zero and an upper bound of all exits. The Ontario survey (18.9% of businesses intend to sell or transfer within 10 years) and the CFIB survey (76.0% of owners plan to exit within 10 years) describe intentions, not the reasons behind observed exits. They are shown as context beside the bounds and are not used to divide exits into succession-related and ordinary-failure groups. Separating the two would need, for Niagara businesses, the owner's age, the owner's plans, the existence of a successor and the reason a business stopped.

## 9. Proxies and caveats

From `proxy_register.csv`. NEI is used as corroboration only.

| Proxy | Label | Caveat |
|---|---|---|
| Business age (NEI opening year) | proxy | Opening year may be missing or inaccurate. It is business age, not owner age (R17). |
| Micro-business share (CBC, 1 to 4 employees) | proxy | Excludes non-employer businesses and does not show owner age or transfer intentions (R17). |
| Population aged 65 or over, and 55 to 64 | context | Population age is not owner age (R19, R17). |
| Self-employed by age and sector | context | Self-employment is not business ownership. Niagara-wide only, 25% sample with random rounding (R07, R17). |
| NEI inventory turnover | proxy | A closed or vacant record is not a closure, and the reason is unknown. Three year-pairs only (R03, R17). |
| Ontario intention to sell or transfer | benchmark_not_niagara | Not a Niagara rate. A survey of intentions (R17). |
| Ontario exit rate by sector and size | benchmark_not_niagara | An exit is not a closure or a succession (R03, R17). |
| CFIB succession planning gaps | benchmark_not_niagara | Not a Niagara or Ontario estimate. One survey, 2022, with categories that can overlap (R04, R17). |

## 10. What the model can and cannot support

**It can support:**
- A description of how Ontario sector exit rates moved from 2012 to 2023 and how large the year-to-year swings were.
- A test of whether a simple forecast beats "last value" and "mean of the last three years" on held-out Ontario years, and by how much.
- A labelled what-if that applies Ontario sector exit rates to Niagara CBC counts.
- A labelled what-if for the next 10 years that applies Canadian and Ontario survey shares to Niagara CBC counts.

**It cannot support:**
- Any statement about how many Niagara businesses will be sold, transferred or closed.
- Any statement about the age, plans or retirement of Niagara business owners.
- Any split of exits into succession-related and ordinary-failure exits.
- A Niagara trend, because there is no Niagara exit series.
- A forecast beyond three years, or a separate 5-year number.
- Any ranking of municipalities or sectors by succession risk.
- Advice to any specific or identifiable business.

## 11. Reproducibility, sources and licences

- The modelling table is built by `notebooks/05_modelling/01_model_table.ipynb` into `models/inputs/model_table.csv`, from layer files only. The seed is fixed at 42. The notebook uses no random step, and it records every transformation.
- No business name, owner, address or `nei_id` appears in any file.
- Source attributions and licences are in `references/DATA_LICENSES.md`. The rows for Statistics Canada 33-10-0087-01, 33-10-0088-01, 33-10-1196-01 and the CFIB report were checked in that file before the pull request was opened.

## 12. Decisions to record in the pull request

1. Target: annual exit rate by sector, Ontario.
2. Horizon: up to 3 years, with the reasons in section 3 and the two judgement thresholds named.
3. Scenario A wording and label.
4. Scenario B wording, and how low, central and high are formed (section 7).
5. How succession versus failure is handled (section 8).
6. Whether a model is fitted at all. If no candidate beats both baselines, the result is baseline-only, and that outcome is stated.
7. Error measures: MAE and MASE (section 5).
8. Meaning of "without 2020 and 2021": left out of scoring only (section 3).
9. Interval method and coverage reporting (section 5).
10. Adoption rule threshold: at least 9 of 16 sectors (section 5).
11. Assumption IDs A1 to A14 and the output-to-assumption table (sections 4 and 5b).
12. Items marked `TO CONFIRM` above: the horizon, the NAICS match (R11), the CFIB small-business definition and the jobs table.

## 13. Number trace

| Number in text | Value | Layer file | Column or measure | Evidence label | Source and period |
|---|---|---|---|---|---|
| Annual points per Ontario sector | 12 (2012 to 2023) | `benchmark_ontario_dynamics_sector.csv` | distinct `year` where `measure = exit_rate`, `row_type = yearly`, by `naics_sector_code` (counted in the notebook) | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 |
| Test origins at 1, 2, 3, 4, 5 years ahead | 6, 5, 4, 3, 2 | none (design arithmetic) | 12 points minus 6 training years minus h plus 1 (calculated) | not a data value | Spec design, section 3 |
| Training window and minimum origins | 6 years; 4 origins | none | judgement, `PROPOSED` | not a data value | Spec design, section 3 |
| CFIB owners planning to exit within 10 years | 76.0% | `benchmark_canada_cfib.csv` | `measure` = "Exit intention \| Owners planning to exit within next 10 years \| Within next 10 years", `value` | benchmark_not_niagara | CFIB Succession Tsunami, 2022, page 4 |
| CFIB sample | 2,479 small-business owners | `benchmark_canada_cfib.csv` | `population` | benchmark_not_niagara | CFIB Succession Tsunami, 2022 |
| Ontario businesses intending to sell or transfer within 10 years | 18.9% (quality A) | `benchmark_ontario_succession.csv` | `category` = "Yes, business intends to sell or transfer ownership within the next 10 years", `naics_sector_code` = ALL, `value`, `quality_flag` | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026 |
| Central case | 47.5% | `benchmark_canada_cfib.csv`; `benchmark_ontario_succession.csv` | midpoint of 18.9 and 76.0 = 47.45 (calculated, shown as 47.5) | benchmark_not_niagara | Convention agreed with the team lead (Option 1), with no empirical meaning |
| Adoption threshold | 9 of 16 sectors | none | more than half, judgement, `PROPOSED` | not a data value | Spec design, section 5 |
| Minimum earlier errors before pooling | 3 | none | judgement, `PROPOSED` | not a data value | Spec design, section 5 |
