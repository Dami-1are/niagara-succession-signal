# Data Layer Release Notes - Deliverable 4.1

**Project:** Niagara Succession Signal
**Branch:** `week6-layer-release`
**Release link:** https://drive.google.com/drive/folders/1WH9bVM0dUOeU6Xj5_xt-_tQkBHQ2eh4W?usp=sharing

## 1. What is in 4.1

A rebuildable data layer of 17 CSV files in `data/processed/layer/`: 13 data tables, 1 proxy register and 3 lookup tables. Every table is at aggregate level (municipality, Niagara census division, Ontario or Canada). Full column definitions are in `docs/LAYER_DATA_DICTIONARY.md`.

| Evidence type | Tables | What it means |
|---|---|---|
| **Observed (Niagara)** | `nei_municipality_sector`, `cbc_municipality_sector` (counts), `core_municipality_sector`, `core_municipality_sector_size_band`, `core_reconciliation_summary` | Business counts for the 12 Niagara municipalities, from the Niagara Employment Inventory (2022-2025) and Canadian Business Counts (2026-01). |
| **Proxy** | `nei_business_age_proxy`, `nei_turnover_proxy`, `cbc_municipality_sector` (share rows), jobs columns in `core_municipality_sector` | Indirect signals. Business age is not owner age. NEI turnover is not necessarily closure. Jobs are estimated from size bands, not observed. |
| **Context** | `context_census_age_municipality`, `context_selfemployment_niagara` | Census 2016 and 2021 population age and self-employment. Population age is not business-owner age. Self-employment is not business ownership. |
| **Benchmark (not Niagara)** | `benchmark_ontario_dynamics_sector`, `benchmark_ontario_dynamics_size`, `benchmark_ontario_succession`, `benchmark_canada_cfib` | Ontario or Canada figures used for comparison only. They must never be read as Niagara results. |
| **Reference** | `proxy_register`, `crosswalk_naics_sector`, `crosswalk_size_band`, `naics_sector_list` | Registers and lookups. The three lookups carry no `evidence_type` by design. |

## 2. Known gaps

These are stated plainly. The layer does **not** contain:

1. **No Niagara succession variable.** No table measures whether a Niagara business intends to sell or transfer. The only intention figures (for example 18.9% of Ontario businesses, StatCan 33-10-1196) are Ontario benchmarks.
2. **No municipal entry and exit data.** Business entry and exit rates exist only for Ontario (Business Dynamics). The NEI turnover table is a proxy, and a business that is closed or vacant is not necessarily a closure.
3. **No exact employment.** Jobs are estimated from size bands only (`jobs_low`, `jobs_mid`, `jobs_high`). Employment is not observed. The 500+ band is open-ended.
4. **No owner age for Niagara businesses.** Census age describes the population, not business owners. NEI business age is the age of the business, not of the owner.

Other limits users should know:

- NEI and CBC differ in coverage. In the core table, 82 of 245 municipality x sector cells are flagged `cbc_much_higher` and 7 `nei_much_higher`. Differences are reported, never forced to agree.
- NEI covers 2022-2025 only. The 2016-2019 NEI years are not included.
- Some cells are suppressed or not available at the source. They are labelled in `value_status`, not filled.
- The Census sector x age table has 41 `not_available` cells. Published sector cells sum to 29,025 against a published all-industries total of 29,055.
- Small cells are flagged (`small_cell`, `small_count`). Do not read municipal sector patterns from cells under 10.

## 3. Checks run for this release

| Check | Result |
|---|---|
| Clean-room rebuild (delete 16 generated files, rebuild, compare SHA-256) | All 17 files identical |
| `tests/test_data_layer.py` | 190 passed, 5 skipped, 0 failed. The 5 skips are the size-band check on tables that have no `size_band` column, by design. |
| `src/check_consistency.py` (municipality names, sector codes and labels, evidence types) | 78 passed, 0 failed |
| `src/check_totals.py` (core totals vs NEI and CBC) | 8 passed, 0 failed |
| `src/check_spot.py` (five spot-checks) | 5 passed, 0 failed |

Spot-checked numbers: 14,395 Niagara employer businesses (CBC, 2026-01); 9,759 operating NEI businesses (2025); 23.3% aged 65+ in Niagara (Census 2021); 111,350 / 477,940 people aged 65+ (recomputed 23.3%); 18.9% Ontario sale/transfer intention (StatCan 33-10-1196).

## 4. Ethics and regulatory line

- Aggregate level only. No named business or owner. No identifying columns in any table.
- The build starts from `data/interim/nei_cleaned_deidentified.csv`. No non-public NEI material is used. The raw NEI file is the public Niagara Open Data download (Open Government Licence 2.0 - Niagara Region).
- No advice is given to any identifiable business.
- Every table with a `source` column has no empty source cells. Licences are in `references/DATA_LICENSES.md`.

## 5. How to rebuild

Environment: Python 3.12.10, pandas 3.1.0, numpy 2.5.4, pytest 9.1.1 (pinned in `requirements.txt`). No step uses randomness. The build still fixes seed 42 and prints package versions.

    pip install -r requirements.txt
    python src/build_data_layer.py
    python -m pytest tests/test_data_layer.py -q
    python src/check_consistency.py
    python src/check_totals.py
    python src/check_spot.py

The build runs eight steps in order: sector crosswalk, size-band crosswalk, NEI, Canadian Business Counts, Business Dynamics, Census context, succession benchmarks, core table. It writes LF line endings so checksums match on any operating system. `naics_sector_list.csv` is a hand-maintained input and is not regenerated.

Two Census raw files are not in the repository (`data/raw/98100022.csv` and `data/raw/9810059201_databaseLoadingData.csv`). They are needed only to recreate the `data/interim/census_*_cleaned.csv` files. The committed interim files are enough to run the build. Download steps are in `data/raw/DATA_SOURCES.md`.
Verified: running the two Census cleaning notebooks (`02_census_age_cleaning` and `02_census_self_employment_cleaning`) on those downloads regenerated the committed `data/interim/census_*_cleaned.csv` files with no differences.

## 6. Open items

- Team member names for each build script: to confirm from `git log`.
- Maintainer of `naics_sector_list.csv`: to confirm.
- Review by a second team member (Ayomide or Precious): pending.