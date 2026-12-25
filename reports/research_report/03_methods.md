# 3. Methods and reproducibility

**Author:** Pesilade Lucky
**Date:** 2026-10-29
**Status:** in review

## Purpose

This section shows how the data layer was built from raw files, which decisions shaped it, and how another analyst can rebuild it exactly.

## Body

### Overview

The data layer is a set of 17 CSV files in `data/processed/layer/`: 13 data tables, 1 proxy register and 3 lookup tables. It combines business counts for the 12 Niagara municipalities, Ontario and Canadian benchmarks, and Census context. Every table is aggregate: no business name, address, postal code, website, map coordinate or `nei_id` appears in any of them. The command `python src/build_data_layer.py` rebuilds the 16 generated files; the 17th, `naics_sector_list.csv`, is maintained by hand. Numbers here describe the build (files, rows, tests, versions), not findings, so they carry no evidence label; Niagara counts are labelled. See `02_data_sources.md` for sources and `06_limitations.md` for limitations.

### Data handling

Raw files in `data/raw/` are never edited. Cleaning writes separate files to `data/interim/` and `data/processed/statcan/` or `cfib/`, so each cleaned value traces back to its download. Missing and suppressed values stay missing: tables carry a `value_status` (`ok`, `suppressed` or `not_available`), and a missing value is never turned into zero, because zero would claim that nothing happened rather than that nothing is known. An absent row means "no record", not zero. The build of the Niagara Employment Inventory (NEI) starts from `data/interim/nei_cleaned_deidentified.csv`, not `nei_cleaned.csv`, which contains business names and addresses and is no longer tracked. The only manual steps, a hand-maintained `naics_sector_list.csv` and the Census raw downloads, are recorded under "How to reproduce".

### Pipeline

Raw files in `data/raw/` → cleaning notebooks → `data/interim/` and `data/processed/statcan|cfib/` → 8 build steps → `data/processed/layer/`. `src/build_data_layer.py` runs the 8 scripts in this order and stops at the first failure.

1. **Sector crosswalk.** `build_sector_crosswalk.py` writes `crosswalk_naics_sector.csv`. A *crosswalk* is a lookup table that maps each source's own category names onto a standard list, here the 20 two-digit sectors of NAICS (the North American Industry Classification System) plus `UNCLASSIFIED`. It reads `naics_sector_list.csv` and the 5 cleaned source files described under Key decisions.
2. **Size-band crosswalk.** `build_size_crosswalk.py` writes `crosswalk_size_band.csv`, which aligns the size bands used by the sources. It reads the cleaned NEI, CBC, StatCan succession and Business Dynamics firm-size files.
3. **NEI aggregates.** `build_nei_aggregate.py` reads `nei_cleaned_deidentified.csv` (98,065 NEI records, survey years 2016-2019 and 2022-2025, observed_niagara) and both crosswalks, and writes `nei_municipality_sector.csv`, `nei_business_age_proxy.csv` and `nei_turnover_proxy.csv`.
4. **Canadian Business Counts (CBC) aggregate.** `build_cbc_aggregate.py` reads `canadian_business_counts_niagara_cleaned.csv` (10,462 rows, Statistics Canada 33-10-1176-01, 2026-01, observed_niagara) and both crosswalks, and writes `cbc_municipality_sector.csv`.
5. **Business Dynamics benchmark.** `build_dynamics_benchmark.py` reads 2 cleaned Business Dynamics files and both crosswalks, and writes `benchmark_ontario_dynamics_sector.csv` and `benchmark_ontario_dynamics_size.csv`. These are Ontario benchmarks, not Niagara results. The script keeps 2012-2023, the years of a single NAICS edition, and only the non-overlapping size groups. Rates are derived as a count divided by the average number of active businesses in the previous and the current year, and the build stops if a derived rate differs from Statistics Canada's published rate by more than 0.1 percentage points. Rates are derived as a count divided by the average number of active businesses in the previous and the current year, and the build stops if a derived rate differs from Statistics Canada's published rate by more than 0.1 percentage points.
6. **Census context.** `build_census_context.py` reads 2 cleaned Census files in `data/interim/` and the sector crosswalk, and writes `context_census_age_municipality.csv` and `context_selfemployment_niagara.csv`. These are context: population age is not owner age, and self-employment is not business ownership.
7. **Succession benchmarks.** `build_succession_benchmarks.py` reads 4 cleaned Ontario StatCan tables (33-10-1196 to 1199), the 13-row `data/processed/cfib/cfib_succession_evidence_structured.csv` and both crosswalks, and writes `benchmark_ontario_succession.csv`, `benchmark_canada_cfib.csv` and `proxy_register.csv`. These are Ontario and Canada benchmarks, not Niagara results.
8. **Core table.** `build_core_table.py` reads `nei_municipality_sector.csv` (2025) and `cbc_municipality_sector.csv` (2026-01) and writes `core_municipality_sector.csv`, `core_municipality_sector_size_band.csv` and `core_reconciliation_summary.csv`. Its assertions stop the build if counts are lost, keys repeat or shares do not sum to 100.

The steps write 16 files (1 + 1 + 3 + 1 + 2 + 2 + 3 + 3). With `naics_sector_list.csv` that makes 17.

### Key decisions

**Sector crosswalk.** Five sources label industries differently, so each has its own rule. For NEI the build maps the first two digits of the NAICS code (`primary_naics`) to a sector: `42` to `41`, `92` and `93` to `91`, and blank or invalid codes to `UNCLASSIFIED` (58 of 98,065 NEI records). CBC uses sector-level rows only. Business Dynamics uses the 2012 NAICS edition. Census self-employment labels roll up by the first two digits of their NAICS 2017 code. StatCan succession tables use the code in square brackets. A shared list lets every table join on the same sector codes.

**Size-band crosswalk.** The layer uses the bands `1-4`, `5-99`, `100-499`, `500+` and `no_size_band`. NEI size labels and CBC's 8 employee bands map onto them. The StatCan succession groups (1-4, 5-19, 20-99, 100+) and the Business Dynamics groups (under 5, 5-19, 20-49, 50+) have boundaries that cut across the standard bands, so they are not forced into them: they carry `size_band = not_comparable`, with the original name in `size_band_detail`.

**NEI selection.** The build keeps survey years 2022 to 2025. 2016 to 2019 (45,281 NEI records) are removed because the build issue made them optional; the `YEARS` list in `build_nei_aggregate.py` is the only place to change this. Records flagged as conflicting IDs (276) are removed and repeated IDs (2) are dropped. "Permanently closed or vacant" records are not counted as businesses. They are counted separately, because an empty premises is not an operating business and a closed or vacant record is not necessarily a closure.

**CBC rules.** Only sector-level rows are kept (1,052 of 10,462). Subsector (3,189), industry-group (5,778), aggregate (202) and "total, with employees" (241) rows are excluded because they subdivide or repeat the sector rows, and adding them would count a business more than once. They are used only as control totals, which matched.

**Different universes.** NEI holds public-facing business records of all sizes, while CBC counts employer businesses only. They answer different questions, so the core table shows both with a `gap_flag` and never forces them to agree.

**Reference-count rule.** In the core table `reference_count` is the NEI operating count (all records, including those with no size band) and `cross_check_count` is the CBC count. They are never added or averaged, because they count different populations. When NEI has no record, the reference count stays empty and does not fall back to CBC. NEI is the reference because it covers all sizes and gives municipal detail.

**Employment estimate.** Neither source reports exact job counts, so employment is a range (`jobs_low`, `jobs_mid`, `jobs_high`) computed from CBC size bands: each band's minimum, midpoint and maximum times its business count. The open-ended 500+ band uses 500 for `jobs_low`, `jobs_mid` and `jobs_high` and is flagged. The range covers employer businesses only and is a proxy: it is estimated from size bands, not observed employment. The band limits are written into `build_core_table.py` (copied from `crosswalk_size_band.csv`), so a change to the crosswalk needs a matching change there. The band limits are written into `build_core_table.py` (copied from `crosswalk_size_band.csv`), so a change to the crosswalk needs a matching change there.

### Evidence labels

Every statistic carries one of 4 evidence labels, the `evidence_type` values in the layer. `observed_niagara` means counted for Niagara. `proxy` is an indirect signal and is worded "Proxy: [what it is] is not [what it is not]". `context` is background that is not about business owners. `benchmark_not_niagara` is an Ontario or Canada figure, worded "Ontario benchmark, not a Niagara result". The 3 lookup tables carry no label by design.

### Validation

- **Clean-room rebuild.** The 16 generated files were deleted and rebuilt, and all 17 files had identical SHA-256 checksums. A *checksum* is a fingerprint of a file's contents: identical files give identical fingerprints. The build writes LF line endings (one end-of-line style on every system) so checksums match.
- **Tests.** `tests/test_data_layer.py` collected 195 tests on Windows: 190 passed, 5 skipped, 0 failed. The 5 skips are by design: the size-band check does not apply to the 5 tables with no `size_band` column. They are not failures.
- **Consistency scripts.** `check_consistency.py`: 78 checks passed. `check_totals.py`: 8 passed. `check_spot.py`: 5 passed.
- **CBC control totals.** All 51 complete control groups matched. The NEI and CBC scripts also stop if their results differ from figures fixed in the code.
- **Census.** Re-running the 2 Census cleaning notebooks reproduced the committed interim Census files with no differences.

These checks test structure, key integrity, allowed values and internal consistency. They do not verify values against the original publications.

### Environment

`requirements.txt` pins pandas 3.1.0, numpy 2.5.4 and pytest 9.1.1. Python is not pinned there; the release was built and tested on Python 3.12.10. No step uses randomness. The build still fixes seed 42 (a fixed starting value for any random step) with `random.seed` and `PYTHONHASHSEED`, and prints the Python and package versions at the start.

### How to reproduce

Use a clean clone and a new virtual environment (an isolated set of packages) on Python 3.12.10, then run:

```
pip install -r requirements.txt
python src/build_data_layer.py
python -m pytest tests/test_data_layer.py -q
python src/check_consistency.py
python src/check_totals.py
python src/check_spot.py
```

Expected result: the build ends with "BUILD COMPLETE: 8 steps", all checks pass, and `git status` shows no changes under `data/processed/layer/`. This was the result of the clean-room rebuild described under Validation, run in the working copy of the repository.

The Census raw files `98100022.csv` and `9810059201_databaseLoadingData.csv` are not in the repository. They are needed only to regenerate the Census files in `data/interim/`; the committed interim files are enough to run the build. To regenerate, download table 98-10-0022-01 as `data/raw/98100022.csv` and table 98-10-0592-01 (database-loading CSV format) as `data/raw/9810059201_databaseLoadingData.csv`, using the links in `data/raw/DATA_SOURCES.md`. Do not commit either. Separately, `naics_sector_list.csv` is a hand-maintained input that no script generates, so changes to it are made and reviewed by hand (its maintainer is an open item in `docs/LAYER_DATA_DICTIONARY.md`).

## Number trace

Every number in the text appears here. Build counts (files, rows, tests, versions) describe the build and carry no evidence label.

| Number in text | Value | Layer file | Column or measure | Evidence label | Source and period |
|---|---|---|---|---|---|
| Layer files | 17 | all files in `data/processed/layer/` | n/a | n/a (build count) | `LAYER_RELEASE_NOTES.md` section 1 |
| Data tables / proxy register / lookup tables | 13 / 1 / 3 | all files in `data/processed/layer/` | n/a | n/a (build count) | `LAYER_RELEASE_NOTES.md` section 1 |
| Niagara municipalities | 12 | `nei_municipality_sector.csv` | `geography` (distinct values) | observed_niagara | NEI, 2022-2025 |
| Generated files | 16 | all files except `naics_sector_list.csv` | n/a | n/a (build count) | `LAYER_RELEASE_NOTES.md` section 3 |
| Build steps | 8 | n/a | `STEPS` in `build_data_layer.py` | n/a (build count) | `src/build_data_layer.py` |
| Files written per step | 1, 1, 3, 1, 2, 2, 3, 3 (sum 16) | the 16 generated files | n/a | n/a (build count) | `nei_aggregate_notes.md`, `cbc_aggregate_notes.md`, `dynamics_benchmark_notes.md`, `census_context_notes.md`, `succession_benchmark_notes.md`, `core_table_notes.md`, `LAYER_DATA_DICTIONARY.md` |
| NAICS sectors in the standard list | 20 | `crosswalk_naics_sector.csv` | `naics_sector_code` | n/a (lookup) | `naics_sector_list.csv` |
| NEI records in the input file | 98,065 | n/a (input `nei_cleaned_deidentified.csv`) | n/a | observed_niagara | NEI, Niagara Region Open Data, 2016-2019 and 2022-2025 |
| NEI survey years kept / removed | 2022-2025 / 2016-2019 | `nei_municipality_sector.csv` | `year` | observed_niagara | `YEARS` in `build_nei_aggregate.py` |
| NEI records from 2016-2019 removed | 45,281 | n/a (input `nei_cleaned_deidentified.csv`) | n/a | observed_niagara | `nei_aggregate_notes.md`; printed by the build |
| NEI conflicting-ID records removed / repeated IDs dropped | 276 (138 + 138) / 2 | n/a (build log) | n/a | observed_niagara | `nei_aggregate_notes.md`; printed by the build, 2022-2025 |
| NEI records mapped to `UNCLASSIFIED` | 58 | n/a (build log) | n/a | observed_niagara | `nei_aggregate_notes.md`; printed by the build |
| CBC rows in the input file | 10,462 | n/a (input `canadian_business_counts_niagara_cleaned.csv`) | n/a | observed_niagara | Statistics Canada 33-10-1176-01, 2026-01 |
| CBC rows kept | 1,052 | `cbc_municipality_sector.csv` | `measure = business_count` | observed_niagara | `cbc_aggregate_notes.md`, 2026-01 |
| CBC rows removed: subsector / industry group / aggregate / total with employees | 3,189 / 5,778 / 202 / 241 | n/a (build log) | n/a | observed_niagara | `cbc_aggregate_notes.md`, 2026-01 |
| CBC employee size bands | 8 | `cbc_municipality_sector.csv` | `size_band_detail` | observed_niagara | `cbc_aggregate_notes.md`, 2026-01 |
| Business Dynamics window | 2012-2023 | `benchmark_ontario_dynamics_sector.csv` | `year` | benchmark_not_niagara | Statistics Canada 33-10-0087-01, 2012-2023 |
| Cleaned Ontario succession tables | 4 | `benchmark_ontario_succession.csv` | n/a | benchmark_not_niagara | Statistics Canada 33-10-1196 to 1199, 2026 |
| CFIB rows | 13 | `benchmark_canada_cfib.csv` | n/a | benchmark_not_niagara | CFIB, Succession Tsunami, 2022 |
| NEI year / CBC reference period in the core table | 2025 / 2026-01 | `core_municipality_sector.csv` | `year`, `ref_period` | observed_niagara | `build_core_table.py` |
| Share totals checked in the core build | 100 | `core_municipality_sector.csv` | `share_of_businesses_pct`, `share_of_jobs_mid_pct` | observed_niagara | `build_core_table.py` assertions |
| Open-ended band value | 500 | `core_municipality_sector.csv` | `jobs_low`, `jobs_mid`, `jobs_high` | proxy | `build_core_table.py`, CBC 2026-01 |
| Evidence labels | 4 | all layer tables | `evidence_type` | n/a (build count) | `REPORT_STANDARDS.md` section 2 |
| Sources mapped by the sector crosswalk | 5 | `crosswalk_naics_sector.csv` | `source` | n/a (build count) | `LAYER_DATA_DICTIONARY.md` |
| Digits of the NAICS code used to map a sector; NEI codes remapped | 2; 42 to 41, 92 and 93 to 91 | `crosswalk_naics_sector.csv` | `source_code`, `naics_sector_code` | n/a (lookup) | `crosswalk_naics_sector.csv`, NEI rows |
| NAICS edition used for Census self-employment labels | 2017 | `crosswalk_naics_sector.csv` | `rule` | n/a (lookup) | `WEEK_6_LAYER_SPEC.md` section 3 |
| Size groups, StatCan succession | 1-4, 5-19, 20-99, 100+ | `benchmark_ontario_succession.csv` | `size_band_detail` | benchmark_not_niagara | Statistics Canada 33-10-1196 to 1199, 2026 |
| Size groups, Business Dynamics | under 5, 5-19, 20-49, 50+ | `benchmark_ontario_dynamics_size.csv` | `size_band_detail` | benchmark_not_niagara | Statistics Canada 33-10-0088-01, 2012-2023 |
| Cleaned Business Dynamics files / cleaned Census files read | 2 / 2 | n/a (inputs in `data/processed/statcan/business_dynamics/` and `data/interim/`) | n/a | n/a (build count) | `dynamics_benchmark_notes.md`, `census_context_notes.md` |
| Checksum algorithm | SHA-256 | n/a | n/a | n/a (build count) | `LAYER_RELEASE_NOTES.md` section 3 |
| Lookup tables with no label | 3 | `crosswalk_naics_sector.csv`, `crosswalk_size_band.csv`, `naics_sector_list.csv` | n/a | n/a (lookup) | `LAYER_RELEASE_NOTES.md` section 1 |
| Tests collected / passed / skipped / failed | 195 / 190 / 5 / 0 | n/a | n/a | n/a (build count) | `validation_report.md`, 2026-10-25 |
| Tables with no `size_band` column | 5 | n/a | n/a | n/a (build count) | `validation_report.md` section 2 |
| Consistency / totals / spot checks passed | 78 / 8 / 5 | n/a | n/a | n/a (build count) | `LAYER_RELEASE_NOTES.md` section 3 |
| CBC control groups matched | 51 | n/a | n/a | n/a (build count) | `validation_report.md` section 3 |
| Census cleaning notebooks re-run | 2 | n/a | n/a | n/a (build count) | `LAYER_RELEASE_NOTES.md` section 5 |
| Python / pandas / numpy / pytest versions | 3.12.10 / 3.1.0 / 2.5.4 / 9.1.1 | n/a | n/a | n/a (build count) | `requirements.txt`; Python from `validation_report.md` |
| Random seed | 42 | n/a | `SEED` in `build_data_layer.py` | n/a (build count) | `src/build_data_layer.py` |
| Census tables to download | 98-10-0022-01, 98-10-0592-01 | n/a | n/a | context | Statistics Canada, Census 2021, `data/raw/DATA_SOURCES.md` |
| Tolerance for derived entry and exit rates | 0.1 percentage points | benchmark_ontario_dynamics_sector.csv | `TOL_SECTOR_RATE_PP` in `build_dynamics_benchmark.py` | n/a (build count) | `src/build_dynamics_benchmark.py` |
| Tolerance for derived entry and exit rates | 0.1 percentage points | benchmark_ontario_dynamics_sector.csv | `TOL_SECTOR_RATE_PP` in `build_dynamics_benchmark.py` | n/a (build count) | `src/build_dynamics_benchmark.py` |

## Self-check before opening the pull request

- [ ] Every number in the text is in the Number trace table.
- [ ] Every number has an evidence label beside it.
- [ ] No Ontario or Canada figure is worded as a Niagara result.
- [ ] No banned claim from `REPORT_STANDARDS.md` appears.
- [ ] Anything uncertain is marked `TO CONFIRM`.
