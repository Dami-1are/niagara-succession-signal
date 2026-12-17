# Sources and transformations

This file records every data source, its version or download date, its licence, and every transformation from raw file to submitted figure, so that no step is unrecorded (brief 6.1). Dates and licences are from `data/raw/DATA_SOURCES.md`.

## 1. Data sources

| # | Source | Identifier | Reference period | Downloaded | Licence | Used in layer table(s) |
|---|---|---|---|---|---|---|
| 1 | Consolidated Niagara Employment Inventory (NEI), Niagara Open Data | file `OpenData_Consolidated_NEI_Opendata_-482263215789080610.csv` | 2016-2019 and 2022-2025 | 2026-09-28 | Open Government Licence 2.0, Niagara Region | `nei_municipality_sector`, `nei_business_age_proxy`, `nei_turnover_proxy`, `core_*` |
| 2 | Canadian Business Counts (Statistics Canada) | table 33-10-1176-01 | 2026-01 | 2026-10-01 | Statistics Canada Open Licence | `cbc_municipality_sector`, `core_*` |
| 3 | Business Dynamics by industry (Statistics Canada) | table 33-10-0087-01 | 2001-2023 | 2026-10-01 | Statistics Canada Open Licence | `benchmark_ontario_dynamics_sector` |
| 4 | Business Dynamics by firm size (Statistics Canada) | table 33-10-0088-01 | 2001-2023 | 2026-10-01 | Statistics Canada Open Licence | `benchmark_ontario_dynamics_size` |
| 5 | Census age (Statistics Canada) | table 98-10-0022-01 | 2021 Census, 2016 also included | 2026-10-01 | Statistics Canada Open Licence | `context_census_age_municipality` |
| 6 | Census class of worker and self-employment (Statistics Canada) | table 98-10-0592-01 | 2021 Census | 2026-10-01 | Statistics Canada Open Licence | `context_selfemployment_niagara` |
| 7 | Sale and transfer intentions (Statistics Canada) | tables 33-10-1196-01, 1197-01, 1198-01 and 1199-01 | 2026 | 2026-10-02 | Statistics Canada Open Licence | `benchmark_ontario_succession` |
| 8 | CFIB, Succession Tsunami: Preparing for a Decade of Small Business Transitions in Canada (PDF) | file `CFIB_Succession_Tsunami.pdf`, stored at `data/raw/cfib/succession/` | survey of 27 June to 17 August 2022 | 2026-10-02 | Recorded in the CFIB row of `references/DATA_LICENSES.md` | `benchmark_canada_cfib` |

One input is not downloaded: `data/processed/layer/naics_sector_list.csv` (20 two-digit NAICS sectors plus `UNCLASSIFIED`) is maintained by hand and no script generates it.

## 2. Transformations, in order

**A. Cleaning (raw to cleaned files).** Raw files in `data/raw/` are never edited. Cleaned files are written to `data/interim/` and `data/processed/statcan|cfib/`.

| Cleaned file | Source | How it is produced, and where the source is audited |
|---|---|---|
| `data/interim/nei_cleaned_deidentified.csv` | 1 | The identified NEI file is not tracked. The de-identified file is the one the build reads (`LAYER_RELEASE_NOTES.md`, section 4); the de-identification script is `src/make_nei_deidentified.py` |
| `data/interim/canadian_business_counts_niagara_cleaned.csv` | 2 | Cleaned from the raw CBC file (stored with Git LFS). The source is audited in `docs/data_audits/CANADIAN_BUSINESS_COUNTS_AUDIT.md` |
| `data/processed/statcan/business_dynamics/business_dynamics_industry_ontario_cleaned.csv` and `..._firm_size_ontario_cleaned.csv` | 3, 4 | `scripts/02_business_dynamics_cleaning.py`; documented in `docs/data_audits/BUSINESS_DYNAMICS_CLEANING_REPORT.md` |
| `data/interim/census_age_niagara_cleaned.csv` | 5 | Notebook `02_census_age_cleaning`. The source is audited in `docs/data_audits/CENSUS_DEMOGRAPHICS_AUDIT.md` |
| `data/interim/census_self_employment_niagara_cleaned.csv` | 6 | Notebook `02_census_self_employment_cleaning`. The source is audited in `docs/data_audits/CENSUS_DEMOGRAPHICS_AUDIT.md` |
| `data/interim/statcan_33101196_ontario_cleaned.csv` and the files for 1197, 1198 and 1199 | 7 | Cleaned from the four raw tables. The tables are audited in `docs/data_audits/SUCCESSION_DATA_AUDIT.md` |
| `data/processed/cfib/cfib_succession_evidence_structured.csv` | 8 | The 13 findings of the report, one row each with the report page in `source_page`. None of the eight build scripts writes this file; they read it as an input. The report is audited in `docs/data_audits/SUCCESSION_DATA_AUDIT.md` |

**B. Layer build.** `python src/build_data_layer.py` runs 8 scripts in this order and writes 16 of the 17 layer files: sector crosswalk, size-band crosswalk, NEI aggregates, Canadian Business Counts aggregate, Business Dynamics benchmark, Census context, succession benchmarks, core table. The rules for each step are in `docs/layer_notes/` and in report section `03_methods.md`. The build fixes seed 42 and writes LF line endings so that checksums match on any system.

**C. Tests and checks.** `tests/test_data_layer.py`, `src/check_consistency.py`, `src/check_totals.py` and `src/check_spot.py`.

**D. Figures.** `python src/build_figures.py` runs the figure scripts in `visuals/scripts/`. Each reads only from `data/processed/layer/` through `src/visual_style.py` and writes a PNG, a PDF and a plotted-data CSV. Each figure is listed in `visuals/FIGURE_REGISTER.md`.

**E. Model (4.5).** `notebooks/05_modelling/01_model_table.ipynb` builds `models/inputs/model_table.csv` from layer files only. The remaining model steps are added to `run_all` when 4.5 is released.

## 3. Manual steps

Every manual step is listed here, so none is unrecorded.

| Manual step | Where it is described |
|---|---|
| Maintaining `naics_sector_list.csv` by hand | `LAYER_RELEASE_NOTES.md`, section 5 |
| Downloading each raw file from its source | `data/raw/DATA_SOURCES.md` |
| Saving the two Census raw files, which are not committed | `data/raw/DATA_SOURCES.md` (section "Week 4 QA corrections") |
| Extracting the 13 CFIB findings from the PDF into the structured table | Each row cites its report page in `source_page` (`docs/layer_notes/succession_benchmark_notes.md`); the report is audited in `docs/data_audits/SUCCESSION_DATA_AUDIT.md` |
