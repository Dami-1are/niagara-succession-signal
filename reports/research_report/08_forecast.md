# 08. Model, Validation, Uncertainty, and Benchmark-Applied Scenarios

**Status:** complete (summary of Deliverable 4.5)  
**Author:** Stephen Olusoji Ayankoso (for review by the Deliverable 4.5 model owner)

## What the model does and baseline comparison

The Deliverable 4.5 modelling work evaluates short-horizon annual business exit rates across **Ontario** North American Industry Classification System (NAICS) sectors from 2012 to 2023 (17 series: all sectors plus 16 sectors, 12 annual points each; `UNCLASSIFIED` excluded). **Ontario benchmark, not a Niagara result** (Statistics Canada 33-10-0087-01, 2012–2023; see Figure G06 and Figure G07). An exit means an employer business is no longer active as an employer; it is not a business closure and not a succession event.

Validation uses a rolling-origin expanding window (initial training window 2012–2017; horizons of 1, 2, and 3 years across 6, 5, and 4 test origins, respectively; no random split). Level-only exponential smoothing (`C1`, with fixed seed 42 and no random step) is compared against two baselines: `B1_last_value` (last observed value) and `B2_mean_last3` (mean of the last three years). Across all years, pooled Mean Absolute Error (MAE) in percentage points is:
* **1 year ahead (102 cases):** `B1_last_value` 1.437 pp, `B2_mean_last3` 1.326 pp, `C1_level_smoothing` 1.323 pp.
* **2 years ahead (85 cases):** `B1_last_value` 1.972 pp, `B2_mean_last3` 1.610 pp, `C1_level_smoothing` 1.758 pp.
* **3 years ahead (68 cases):** `B1_last_value` 2.069 pp, `B2_mean_last3` 1.688 pp, `C1_level_smoothing` 1.896 pp.

Because `C1_level_smoothing` beats the better baseline across all three horizons in only 3 of 17 series (both with all years and in the sensitivity check excluding 2020 and 2021 as target years), the adopted model is `B2_mean_last3`.

**Source:** `models/MODEL_RESULTS.md`, `models/outputs/validation_metrics_overall.csv`, and `benchmark_ontario_dynamics_sector.csv` (measure `exit_rate`, 2012–2023). **Evidence label:** `benchmark_not_niagara`.

## Uncertainty and model limits

Nominal 80% prediction intervals (10th to 90th percentiles of prior errors, floored at zero) under-deliver on the hold-out window for `B2_mean_last3`: empirical coverage is 54.1% at 1 year ahead (85 of 102 cases with intervals), 11.8% at 2 years ahead (51 of 85 cases), and 35.3% at 3 years ahead (17 of 68 cases). Hold-out windows are short (4 to 6 test origins), early intervals rely on limited prior error counts, and pooling errors across series does not separate volatile from stable sectors.

**There is no Niagara succession variable in the dataset, so there is no Niagara risk map and no risk ranking.** The data do not record owner age, owner plans, successor availability, or reasons why a business stops operating.

**Source:** `models/MODEL_RESULTS.md` and `models/outputs/validation_interval_coverage.csv`. **Evidence label:** `benchmark_not_niagara` (validation metrics).

## Benchmark-applied scenarios (Ontario and Canada benchmarks applied to Niagara)

Using `B2_mean_last3` on the Ontario exit-rate series produces a 2026 (3-year-ahead) **Ontario benchmark, not a Niagara result** (all-sectors central rate 12.63%, low 11.49%, high 16.42%; see Figure G07). Two scenarios apply external rates/shares to observed Niagara business counts (keeping NEI 9,759 operating businesses in 2025 and CBC 14,395 employer businesses in January 2026 separate; see Figure IG01 and Figure G05):

* **Scenario A (benchmark-applied scenario):** Applies Ontario 2012–2023 exit-rate bounds (Statistics Canada 33-10-0087-01) to observed Niagara Canadian Business Counts (CBC) employer businesses (14,395 total across 21 sector rows; Statistics Canada 33-10-1176-01, January 2026). Across the 15 calculated sectors, implied annual exits are 1,135 (low), 1,311 (central), and 1,625 (high); sectors without an Ontario benchmark or with fewer than 10 businesses are left blank.
* **Scenario B (what-if range, not an estimate of Niagara owner intentions):** Applies external 10-year benchmark shares—18.9% (Ontario benchmark, Statistics Canada 33-10-1196-01, 2026, quality A) and 76.0% (Canada benchmark, CFIB *Succession Tsunami*, 2022), plus a 47.45% midpoint convention—to a base of 14,121 Niagara CBC employer businesses in size bands 1–4 and 5–99 (January 2026), yielding 2,669, 6,700, and 10,732 businesses over a 10-year horizon (no separate 5-year figure). **Ontario and Canada benchmarks, not Niagara results.**

**Source:** `models/MODEL_RESULTS.md`, `models/outputs/scenario_niagara_benchmark_applied.csv`, `models/outputs/scenario_niagara_5to10yr_whatif.csv`, and `cbc_municipality_sector.csv` (measure `cbc_employer_businesses`, 2026-01). **Evidence label:** `benchmark_not_niagara` applied to `observed_niagara`.

## Number trace

| Claim / metric | Value | Source file and column / measure | Evidence label | Period |
|---|---|---|---|---|
| Ontario pooled MAE (`B2_mean_last3`, h=1 / 2 / 3) | 1.326 / 1.610 / 1.688 pp | `models/outputs/validation_metrics_overall.csv`, `MAE_pp` | `benchmark_not_niagara` | 2012–2023 |
| `B2_mean_last3` empirical interval coverage (h=1 / 2 / 3) | 54.1% / 11.8% / 35.3% | `models/outputs/validation_interval_coverage.csv`, `coverage` | `benchmark_not_niagara` | 2012–2023 |
| Scenario A implied exits (15 sectors, low / central / high) | 1,135 / 1,311 / 1,625 | `models/outputs/scenario_niagara_benchmark_applied.csv`; `cbc_municipality_sector.csv` (`cbc_employer_businesses`) | `benchmark_not_niagara` / `observed_niagara` | 2012–2023 / 2026-01 |
| Scenario B what-if businesses (base 14,121) | 2,669 / 6,700 / 10,732 | `models/outputs/scenario_niagara_5to10yr_whatif.csv`; `cbc_municipality_sector.csv` (`cbc_employer_businesses`) | `benchmark_not_niagara` / `observed_niagara` | 10-yr / 2026-01 |