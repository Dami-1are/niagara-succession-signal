# Section 6 Checklist (`SECTION6_CHECKLIST.md`)

**Status:** complete for final report package  
**Author:** Stephen Olusoji Ayankoso

This checklist records compliance with Brief Section 6 ("Research, Data & Ethics Standards") across the final report (`week11-report-final`). Every item is either met or states plainly why it is not met.

## Reproducibility statement

To rebuild the report from the repository on Windows/Linux using Python 3.12.1 (`numpy 2.5.5`, `pandas 3.0.5`, `reportlab 5.0.1`, `markdown-it-py 4.2.0`), run the data/model scripts in order with fixed **seed 42** (no random steps are used in validation or forecasting), run `python reports/research_report/check_report.py`, and run `python reports/research_report/build_report.py` (with `--date` fixed for byte-identical output). All sources, versions, and transformations are recorded in `02_data_sources.md`, `03_methods.md`, `models/MODEL_RESULTS.md`, and `references/DATA_LICENSES.md`, without manual unrecorded edits to raw or processed data files.

## Correlation and causation statement

Observed patterns, sector concentrations, municipal business counts, historical Ontario exit rates (`benchmark_not_niagara`), and census/survey context (`context`) show associations and descriptive structure only; **correlation is not causation**, and historical co-movement or benchmark shares do not establish causal drivers of business exit, closure, or succession outcomes.

## Checklist items

| Brief section / item | Status | Evidence / plain explanation |
|---|---|---|
| **6.1 Reproducibility** — Another analyst can re-run the work | Met | Documented in `03_methods.md` and the reproducibility statement above. |
| **6.1 Reproducibility** — Code and clear instructions submitted | Met | Scripts and notebooks exist in the repository (`check_report.py`, `build_report.py`, `03_methods.md`). |
| **6.1 Reproducibility** — Fixed random seeds (`seed = 42`) | Met | Fixed seed 42 is used; no random sampling/splitting is used in the model/validation build. |
| **6.1 Reproducibility** — Every source, version, and transformation documented | Met | Documented in `02_data_sources.md`, `03_methods.md`, `models/MODEL_RESULTS.md`, and `references/DATA_LICENSES.md`. |
| **6.1 Reproducibility** — Avoid manual, unrecorded steps | Met | Raw (`data/raw/`) and processed (`data/processed/layer/`) files are not manually altered to fit numbers. |
| **6.2 Statistical reporting** — Report uncertainty, not just point estimates | Met | Reports MAE ranges/bounds, 80% interval empirical coverage (54.1% / 11.8% / 35.3%), job proxy bounds (135,599 / 212,090.5 / 288,582), and scenario bounds/limits. |
| **6.2 Statistical reporting** — State assumptions and limitations plainly | Met | Detailed across `06_limitations.md`, `08_forecast.md`, `09_local_economy_impact.md`, and Appendix C. |
| **6.2 Statistical reporting** — Distinguish correlation from causation | Met | Explicitly stated in the correlation and causation statement above and in report sections. |
| **6.2 Statistical reporting** — Baseline comparison and honest validation for any model | Met | `models/MODEL_RESULTS.md` and `08_forecast.md` compare `C1_level_smoothing` against `B1_last_value` and `B2_mean_last3` across rolling origins and report poor interval coverage. |
| **6.2 Statistical reporting** — Do not over-claim what data can support | Met | Keeps NEI (9,759, 2025) and CBC (14,395, 2026-01) separate, labels Ontario/Canada benchmarks (`benchmark_not_niagara`), and states there is no Niagara succession variable, risk map, or risk ranking. |
| **6.3 Data ethics & licensing** — Use only open or properly licensed data and attribute every source | Met | Sources and licences are documented in `02_data_sources.md`, `REFERENCES.md`, and `references/DATA_LICENSES.md`. |
| **6.3 Data ethics & licensing** — Aggregate level only; no individual/business profiling | Met | All reported figures are aggregate; no individual owners or identifiable businesses are profiled. |
| **6.3 Data ethics & licensing** — Where data is thin, say so; no silent imputation | Met | Missing/suppressed values and small cells (<10 businesses) remain un-imputed and flagged as thin/unreliable. |
| **6.4 Regulatory line** — Analysis and generic frameworks only; no transaction advice for identifiable businesses | Met | No transaction advice or recommendations for any specific or identifiable business appear anywhere in the report. |