# Niagara Succession Signal - Layer Data Dictionary

Covers every column of every table in `data/processed/layer/` (17 tables, 4 evidence types). Built from the actual files on branch `week6-documentation-validation`. See `docs/DATA_DICTIONARY.md` for the earlier Week 4 files and `docs/WEEK_6_LAYER_SPEC.md` for the specification.

## 1. How to read this document

- **Table, source and evidence_type** are given once per table in its header block. They apply to every column in that table unless a row says otherwise.
- **Types:** text, integer, decimal, boolean.
- **`value_status`** (where present): `ok`, `suppressed` or `not_available`. Missing values stay empty. They are never converted to zero.
- **Absent rows are not zeros.** Where a table lists only combinations that exist, a missing combination means "no record", not a count of zero.
- **To confirm** marks anything the files do not show.
- Layer files contain no business names, addresses, postal codes, websites, map coordinates or `nei_id` (checked by `tests/test_data_layer.py`).

## 2. Table catalogue

| Path | Level | Rows | Cols | Period | Sources | Evidence type | Built by (script) |
|---|---|---|---|---|---|---|---|
| nei_municipality_sector.csv | municipality | 3,438 | 14 | 2022-2025 | NEI (Niagara Open Data) | observed_niagara | src/build_nei_aggregate.py |
| cbc_municipality_sector.csv | municipality, Niagara CD | 1,340 | 14 | 2026-01 | Statistics Canada 33-10-1176-01 | observed_niagara, proxy | src/build_cbc_aggregate.py |
| nei_business_age_proxy.csv | municipality | 4,450 | 13 | 2022-2025 | NEI | proxy | src/build_nei_aggregate.py |
| nei_turnover_proxy.csv | municipality | 3,355 | 14 | 2022-2025 (pairs) | NEI | proxy | src/build_nei_aggregate.py |
| context_census_age_municipality.csv | municipality, Niagara CD | 195 | 13 | 2016, 2021 | Statistics Canada Census | context | src/build_census_context.py |
| context_selfemployment_niagara.csv | Niagara CD | 189 | 16 | 2021 | Statistics Canada 98-10-0592-01 | context | src/build_census_context.py |
| benchmark_ontario_dynamics_sector.csv | Ontario | 1,182 | 16 | 2012-2023 | Statistics Canada 33-10-0087-01 | benchmark_not_niagara | src/build_dynamics_benchmark.py |
| benchmark_ontario_dynamics_size.csv | Ontario | 264 | 16 | 2012-2023 | Statistics Canada 33-10-0088-01 | benchmark_not_niagara | src/build_dynamics_benchmark.py |
| benchmark_ontario_succession.csv | Ontario | 3,332 | 19 | 2026 | Statistics Canada 33-10-1196-01 to 1199-01 | benchmark_not_niagara | src/build_succession_benchmarks.py |
| benchmark_canada_cfib.csv | Canada | 13 | 16 | 2022 | CFIB, Succession Tsunami (2022) | benchmark_not_niagara | src/build_succession_benchmarks.py |
| core_municipality_sector.csv | municipality, Niagara CD | 266 | 34 | NEI 2025; CBC 2026-01 | NEI + CBC layer tables | observed_niagara (jobs columns: proxy) | src/build_core_table.py |
| core_municipality_sector_size_band.csv | municipality | 767 | 15 | NEI 2025; CBC 2026-01 | NEI + CBC layer tables | observed_niagara | src/build_core_table.py |
| core_reconciliation_summary.csv | municipality, Niagara CD | 54 | 21 | NEI 2025; CBC 2026-01 | NEI + CBC layer tables | observed_niagara | src/build_core_table.py |
| proxy_register.csv | reference | 10 | 8 | n/a | project documentation | context, proxy, benchmark_not_niagara | src/build_succession_benchmarks.py |
| crosswalk_naics_sector.csv | reference | 483 | 7 | n/a | project rules over 5 source datasets | none (reference) | src/build_sector_crosswalk.py |
| crosswalk_size_band.csv | reference | 34 | 7 | n/a | project rules over 4 source datasets | none (reference) | src/build_size_crosswalk.py |
| naics_sector_list.csv | reference | 21 | 2 | n/a | project sector list | none (reference) | Input file read by the build scripts (author: To confirm) |

"Built by" names the script. Team member names: To confirm (from `git log`).

## 3. Standard columns (used by most tables)

| Column | Meaning |
|---|---|
| geography_level | `municipality`, `niagara_cd`, `ontario` or `canada` |
| geography | One of the 12 municipalities, `Niagara` (Niagara census division), `Ontario` or `Canada` |
| year | Reference year |
| naics_sector_code / label | 2-digit NAICS sector from `naics_sector_list.csv`, or `ALL` for all sectors |
| size_band | `1-4`, `5-99`, `100-499`, `500+`, `no_size_band` or `not_comparable` |
| measure / value / unit | What is measured, its value, and its unit |
| value_status | `ok`, `suppressed`, `not_available` |
| quality_flag | Statistics Canada quality letter where the source gives one; empty otherwise |
| evidence_type | `observed_niagara`, `proxy`, `context`, `benchmark_not_niagara` |
| source | Source table or file |

The 12 municipalities: Fort Erie, Grimsby, Lincoln, Niagara Falls, Niagara-on-the-Lake, Pelham, Port Colborne, St. Catharines, Thorold, Wainfleet, Welland, West Lincoln.

---

## 4. Tables

Columns in every table below: Column | Description | Type | Unit | Allowed values or range | Missing-value rule | Limitations.

### `nei_municipality_sector`
Table: nei_municipality_sector. Source: NEI (Niagara Region Open Data), via data/interim. evidence_type: observed_niagara.

| Column | Description | Type | Unit | Allowed values / range | Missing | Limitations |
|---|---|---|---|---|---|---|
| geography_level | Geography level | text | - | municipality | Never | - |
| geography | Municipality | text | - | 12 municipalities | Never | - |
| year | NEI snapshot year | integer | year | 2022-2025 | Never | - |
| naics_sector_code | Sector code | text | - | codes in naics_sector_list | Never | Derived from NEI primary NAICS (first two digits) |
| naics_sector_label | Sector name | text | - | labels in naics_sector_list | Never | - |
| size_band | Employee size band | text | - | 1-4, 5-99, 100-499, 500+, no_size_band | Never | Size not determined for some records (no_size_band) |
| measure | What is counted | text | - | operating_businesses, closed_or_vacant_records | Never | Closed or vacant records are not operating businesses |
| value | Number of records | integer | count | 1-409 | Never; all-zero combinations are absent, not zero | Absence means no record |
| unit | Unit | text | - | count | Never | - |
| value_status | Status | text | - | ok | Never | - |
| evidence_type | Evidence type | text | - | observed_niagara | Never | - |
| source | Source note | text | - | NEI path | Never | - |
| size_reported_as_aggregate | NEI size range was the value `Aggregate` | boolean | - | True, False | Never | True when the NEI size range was reported as `Aggregate` (no real size band) |
| small_cell | Flags a small count | boolean | - | True, False | Never | True when the count is below 5 |

### `cbc_municipality_sector`
Table: cbc_municipality_sector. Source: Statistics Canada Table 33-10-1176-01 (Canadian Business Counts), reference 2026-01. evidence_type: observed_niagara for `business_count`; proxy for the three share measures.

| Column | Description | Type | Unit | Allowed values / range | Missing | Limitations |
|---|---|---|---|---|---|---|
| geography_level | Geography level | text | - | municipality, niagara_cd | Never | - |
| geography | Municipality or Niagara | text | - | 12 municipalities + Niagara | Never | - |
| year | Year | integer | year | 2026 | Never | - |
| ref_period | CBC reference month | text | - | 2026-01 | Never | - |
| naics_sector_code | Sector code | text | - | The 21 codes in naics_sector_list plus `ALL` (All industries) on share rows | Never | - |
| naics_sector_label | Sector name | text | - | matches code | Never | - |
| size_band | Standard size band | text | - | 1-4, 5-99, 100-499, 500+ | Empty (288 rows) for measures not split by size | Control totals are excluded from the layer |
| size_band_detail | Original CBC employee band | text | - | 8 bands (1 to 4 ... 500 plus employees) | Empty where size_band is empty | - |
| measure | What is measured | text | - | business_count, micro_business_share_1_4, sector_share_of_employer_businesses, small_business_share_1_99 | Never | Employer businesses only |
| value | Value | decimal | per unit | 0.02-281 | Never | Counts are whole numbers; shares are decimals |
| unit | Unit | text | - | count, percent | Never | - |
| value_status | Status | text | - | ok | Never | - |
| evidence_type | Evidence type | text | - | observed_niagara, proxy | Never | - |
| source | Source note | text | - | Statistics Canada Table 33-10-1176-01 | Never | - |

### `nei_business_age_proxy`
Table: nei_business_age_proxy. Source: NEI opening_year. evidence_type: proxy.

| Column | Description | Type | Unit | Allowed values / range | Missing | Limitations |
|---|---|---|---|---|---|---|
| geography_level | Geography level | text | - | municipality | Never | - |
| geography | Municipality | text | - | 12 municipalities | Never | - |
| year | NEI snapshot year | integer | year | 2022-2025 | Never | - |
| naics_sector_code | Sector code | text | - | 20 codes from naics_sector_list | Never | - |
| naics_sector_label | Sector name | text | - | matches code | Never | - |
| measure | Age measure | text | - | businesses_with_opening_year, businesses_without_opening_year, share_age_under_10_pct, share_age_10_to_19_pct, share_age_20_plus_pct | Never | Business age is not owner age |
| value | Value | decimal | count or percent | 0-688 | Empty (96 rows) when value_status is not_available | Shares not computed where data are unavailable |
| unit | Unit | text | - | count, percent | Never | - |
| value_status | Status | text | - | ok, not_available | Never | - |
| evidence_type | Evidence type | text | - | proxy | Never | Not a direct measure of succession |
| source | Source note | text | - | NEI path | Never | - |
| small_cell | Flags a small count | boolean | - | True, False | Never | True when the underlying count is below 5 |
| note | Caveat | text | - | one fixed note | Never | Opening year may be missing or inaccurate |

### `nei_turnover_proxy`
Table: nei_turnover_proxy. Source: NEI snapshots compared year to year. evidence_type: proxy.

| Column | Description | Type | Unit | Allowed values / range | Missing | Limitations |
|---|---|---|---|---|---|---|
| geography_level | Geography level | text | - | municipality | Never | - |
| geography | Municipality | text | - | 12 municipalities | Never | - |
| year | First year of the pair | integer | year | 2022-2024 | Never | - |
| year_pair | Snapshot pair compared | text | - | 2022-2023, 2023-2024, 2024-2025 | Never | - |
| naics_sector_code | Sector code | text | - | 20 codes | Never | - |
| naics_sector_label | Sector name | text | - | matches code | Never | - |
| measure | Turnover measure | text | - | operating_start, still_operating, not_listed_next_year, newly_listed, became_closed_or_vacant | Never | Not listed or closed/vacant is not proof of closure or succession |
| value | Number of records | integer | count | 0-773 | Never | Zeros are real counts for listed combinations |
| unit | Unit | text | - | count | Never | - |
| value_status | Status | text | - | ok | Never | - |
| evidence_type | Evidence type | text | - | proxy | Never | - |
| source | Source note | text | - | NEI path | Never | - |
| small_cell | Flags a small count | boolean | - | True, False | Never | True when the underlying count is below 5 |
| note | Caveat | text | - | one fixed note | Never | Inventory changes can reflect data coverage |

### `context_census_age_municipality`
Table: context_census_age_municipality. Source: Statistics Canada Census Table 98-10-0022-01 (source file 98100022.csv). evidence_type: context.

| Column | Description | Type | Unit | Allowed values / range | Missing | Limitations |
|---|---|---|---|---|---|---|
| geography_level | Geography level | text | - | municipality, niagara_cd | Never | - |
| geography | Municipality or Niagara | text | - | 12 municipalities + Niagara | Never | - |
| year | Census year | integer | year | 2016, 2021 | Never | - |
| naics_sector_code | Sector code | text | - | ALL | Never | Not sector-specific |
| naics_sector_label | Sector name | text | - | All sectors | Never | - |
| measure | Population measure | text | - | total_population, population_55_64, population_65_plus, share_55_64, share_65_plus, median_age, change_median_age_years, change_share_55_64_pp, change_share_65_plus_pp | Never | Changes compare 2016 and 2021 |
| value | Value | decimal | per unit | -4 to 477,940 | Never | Negative values occur only in change measures |
| unit | Unit | text | - | persons, percent, years | Never | Change measures in percentage points: unit label is percent (To confirm) |
| value_status | Status | text | - | ok | Never | - |
| quality_flag | Quality letter | - | - | always empty | Always empty | Not provided by this source |
| evidence_type | Evidence type | text | - | context | Never | - |
| source | Source note | text | - | Statistics Canada Census | Never | - |
| not_owner_age_note | Caveat | text | - | one fixed note | Never | Resident age is not business-owner age |

### `context_selfemployment_niagara`
Table: context_selfemployment_niagara. Source: Statistics Canada Census 2021 (25% sample), Table 98-10-0592-01. evidence_type: context.

| Column | Description | Type | Unit | Allowed values / range | Missing | Limitations |
|---|---|---|---|---|---|---|
| geography_level | Geography level | text | - | niagara_cd | Never | Niagara only, no municipalities |
| geography | Geography | text | - | Niagara | Never | - |
| year | Census year | integer | year | 2021 | Never | - |
| naics_sector_code | Sector code | text | - | 21 codes | Never | - |
| naics_sector_label | Sector name | text | - | matches code | Never | - |
| age_group | Age group | text | - | 15 to 19 years ... 75 years and over (9 groups) | Never | - |
| measure | What is counted | text | - | self_employed_excl_unpaid_family_workers | Never | Self-employed is not business owner |
| value | Persons | decimal | persons | 10-7,460 | Empty (41 rows) when not_available | Small cells not published |
| unit | Unit | text | - | persons | Never | - |
| value_status | Status | text | - | ok, not_available | Never | - |
| quality_flag | Quality letter | - | - | always empty | Always empty | - |
| rollup_check_value | Roll-up value used as a consistency check | decimal | persons | 10-7,265 | Empty (48 rows) | Check column, not a result. See rollup_minus_published |
| rollup_minus_published | rollup_check_value minus value (as built in build_census_context.py) | decimal | persons | -235 to 10 | Empty (48 rows) | Differences come from source rounding or suppression |
| evidence_type | Evidence type | text | - | context | Never | - |
| source | Source note | text | - | Statistics Canada Census 2021 (25% sample) | Never | - |
| not_owner_age_note | Caveat | text | - | one fixed note | Never | - |

### `benchmark_ontario_dynamics_sector`
Table: benchmark_ontario_dynamics_sector. Source: Statistics Canada Table 33-10-0087-01 (Business Dynamics), plus values derived in src/build_dynamics_benchmark.py. evidence_type: benchmark_not_niagara.

| Column | Description | Type | Unit | Allowed values / range | Missing | Limitations |
|---|---|---|---|---|---|---|
| geography_level | Geography level | text | - | ontario | Never | Not Niagara |
| geography | Geography | text | - | Ontario | Never | - |
| year | Year | decimal | year | 2012-2023 | Empty (102 rows) on `summary` rows | Stored as decimal because of the missing values |
| naics_sector_code | Sector code | text | - | 18 values incl. ALL | Never | - |
| naics_sector_label | Sector name | text | - | matches code | Never | - |
| size_band | Size band | text | - | no_size_band | Never | - |
| size_band_detail | Detailed band | - | - | always empty | Always empty | - |
| measure | Measure | text | - | active_businesses, entrants, exits, entry_rate, exit_rate, and avg/min/max 2012-2023 versions of the rates | Never | Exit means an employer business no longer active |
| value | Value | decimal | per unit | 6.1-470,330 | Never | Ontario rates must not be presented as Niagara rates |
| unit | Unit | text | - | count, rate_percent | Never | - |
| value_status | Status | text | - | ok | Never | - |
| quality_flag | Quality letter | - | - | always empty | Always empty | - |
| evidence_type | Evidence type | text | - | benchmark_not_niagara | Never | - |
| source | Source note | text | - | Table 33-10-0087-01 or derived note | Never | - |
| row_type | Row kind | text | - | yearly, summary | Never | Summary rows have no year |
| definition_note | Definition of exit | text | - | one fixed note | Never | - |

### `benchmark_ontario_dynamics_size`
Table: benchmark_ontario_dynamics_size. Source: Statistics Canada Table 33-10-0088-01, plus derived rates. evidence_type: benchmark_not_niagara.

| Column | Description | Type | Unit | Allowed values / range | Missing | Limitations |
|---|---|---|---|---|---|---|
| geography_level | Geography level | text | - | ontario | Never | - |
| geography | Geography | text | - | Ontario | Never | - |
| year | Year | decimal | year | 2012-2023 | Empty (24 rows) on summary rows | - |
| naics_sector_code | Sector code | text | - | ALL | Never | All sectors only |
| naics_sector_label | Sector name | text | - | All sectors | Never | - |
| size_band | Standard band | text | - | not_comparable | Never | Source firm-size bands do not align with layer bands |
| size_band_detail | Source firm-size band | text | - | Less than 5; 5 to less than 20; 20 to less than 50; 50 or more employees | Never | - |
| measure | Measure | text | - | active_businesses, entrants, exits, entry_rate_derived, exit_rate_derived, and avg/min/max versions | Never | Derived rates computed by the build script |
| value | Value | decimal | per unit | 0.24-364,050 | Never | Benchmark only |
| unit | Unit | text | - | count, rate_percent | Never | - |
| value_status | Status | text | - | ok | Never | - |
| quality_flag | Quality letter | - | - | always empty | Always empty | - |
| evidence_type | Evidence type | text | - | benchmark_not_niagara | Never | - |
| source | Source note | text | - | Table 33-10-0088-01 or DERIVED note | Never | - |
| row_type | Row kind | text | - | yearly, summary | Never | - |
| definition_note | Definition of exit | text | - | one fixed note | Never | - |

### `benchmark_ontario_succession`
Table: benchmark_ontario_succession. Source: Statistics Canada Tables 33-10-1196-01 to 33-10-1199-01 (the table used is in `table_id`). evidence_type: benchmark_not_niagara.

| Column | Description | Type | Unit | Allowed values / range | Missing | Limitations |
|---|---|---|---|---|---|---|
| geography_level | Geography level | text | - | ontario | Never | - |
| geography | Geography | text | - | Ontario | Never | - |
| year | Reference year | integer | year | 2026 | Never | - |
| table_id | Source table | text | - | 33-10-1196-01, -1197-01, -1198-01, -1199-01 | Never | - |
| business_characteristic | Source breakdown label | text | - | 68 labels | Never | - |
| characteristic_group | Group of the breakdown | text | - | business age, other, ownership, sector, size | Never | - |
| naics_sector_code | Sector code | text | - | 17 codes incl. ALL | Empty (2,499 rows) when not a sector breakdown | - |
| naics_sector_label | Sector name | text | - | matches code | Empty with code | - |
| size_band | Size band | text | - | no_size_band, not_comparable | Never | - |
| size_band_detail | Source size band | text | - | 1 to 4; 5 to 19; 20 to 99; 100 or more employees | Empty (3,136 rows) | Source bands differ from layer bands |
| measure | Survey question | text | - | 10 questions | Never | - |
| category | Answer category | text | - | 23 values | Never | - |
| value | Percent of Ontario businesses | decimal | percent | 0-100 | Empty (1,090 rows) when suppressed or not_available | Never a Niagara rate |
| unit | Unit | text | - | percent | Never | - |
| value_status | Status | text | - | ok, suppressed, not_available | Never | - |
| quality_flag | Statistics Canada quality letter | text | - | A to F, `..` | Never | `..` means not available |
| caution | Flags values needing extra care | boolean | - | True, False | Never | True where quality_flag is E (use with caution); D is not flagged. Rule awaiting spec-author confirmation (build notes) |
| evidence_type | Evidence type | text | - | benchmark_not_niagara | Never | - |
| source | Source note | text | - | Statistics Canada table ID | Never | - |

### `benchmark_canada_cfib`
Table: benchmark_canada_cfib. Source: CFIB, Succession Tsunami (2022). evidence_type: benchmark_not_niagara.

| Column | Description | Type | Unit | Allowed values / range | Missing | Limitations |
|---|---|---|---|---|---|---|
| geography_level | Geography level | text | - | canada | Never | - |
| geography | Geography | text | - | Canada | Never | - |
| year | Report year | integer | year | 2022 | Never | - |
| naics_sector_code | Sector code | text | - | ALL | Never | Not sector-specific |
| naics_sector_label | Sector name | text | - | All sectors | Never | - |
| size_band | Size band | text | - | no_size_band | Never | - |
| measure | Survey measure | text | - | 13 measures | Never | - |
| value | Share of respondents | decimal | percent | 6-76 | Never | National survey, not Niagara |
| unit | Unit | text | - | percent | Never | - |
| value_status | Status | text | - | ok | Never | - |
| quality_flag | Quality letter | - | - | always empty | Always empty | - |
| evidence_type | Evidence type | text | - | benchmark_not_niagara | Never | - |
| source | Source | text | - | CFIB Succession Tsunami (2022) | Never | - |
| population | Respondent group the percent applies to | text | - | 3 groups | Never | Percent base differs by group |
| source_page | Page in the report | integer | page | 4, 8, 11, 12, 14 | Never | - |
| notes | Interpretation caution | text | - | 9 notes | Never | - |

### `core_municipality_sector`
Table: core_municipality_sector. Source: NEI (2025, operating businesses) and CBC (2026-01) layer tables. evidence_type: observed_niagara; jobs columns are proxy (see jobs_evidence_type).

| Column | Description | Type | Unit | Allowed values / range | Missing | Limitations |
|---|---|---|---|---|---|---|
| geography_level | Geography level | text | - | municipality, niagara_cd | Never | - |
| geography | Municipality or Niagara | text | - | 12 municipalities + Niagara | Never | - |
| year | NEI year used | integer | year | 2025 | Never | CBC is 2026-01, see ref_period |
| ref_period | CBC reference month | text | - | 2026-01 | Never | - |
| naics_sector_code | Sector code | text | - | 21 codes | Never | - |
| naics_sector_label | Sector name | text | - | matches code | Never | - |
| reference_count | NEI operating businesses (sized + no size band) | decimal | count | 1-2,134 | Empty (24) where only CBC has the cell | Whole numbers, stored as decimal because of gaps |
| reference_source | Where reference_count comes from | text | - | NEI, none (CBC only) | Never | - |
| cross_check_count | CBC count used as cross-check | decimal | count | 1-1,873 | Empty (4) where only NEI has the cell | - |
| cross_check_source | Source of cross-check | text | - | CBC, none (NEI only) | Never | - |
| nei_count_sized | NEI operating businesses with a size band | decimal | count | 1-2,068 | Empty (24) | - |
| nei_count_no_size_band | NEI operating businesses with no size band | decimal | count | 0-112 | Empty (24) | - |
| cbc_count | CBC business count | decimal | count | 1-1,873 | Empty (4) | Employer businesses only |
| difference | NEI minus CBC | decimal | count | -1,538 to 241 | Empty (28) if either source is missing | Sources differ in scope and date |
| ratio_nei_to_cbc | NEI divided by CBC | decimal | ratio | 0.057-21 | Empty (28) | Unstable for small counts |
| gap_flag | Size of the NEI/CBC gap | text | - | cbc_much_higher (ratio below 0.5), nei_much_higher (above 2.0), similar, small_count (under 10), one_source_only | Never | Thresholds from build script |
| in_nei | Cell present in NEI | boolean | - | True, False | Never | - |
| in_cbc | Cell present in CBC | boolean | - | True, False | Never | - |
| evidence_type | Evidence type | text | - | observed_niagara | Never | See jobs_evidence_type for jobs columns |
| source | Source note | text | - | NEI and layer path | Never | - |
| jobs_low | Lower employment estimate | decimal | jobs | 1-20,799 | Empty (4) | Assumption-based, not observed. Built from CBC size bands (inferred from build script and missing pattern) |
| jobs_mid | Midpoint employment estimate | decimal | jobs | 2.5-32,870.5 | Empty (4) | As above |
| jobs_high | Upper employment estimate | decimal | jobs | 4-44,942 | Empty (4) | Open-ended 500+ band has no true maximum |
| jobs_high_open | Upper estimate uses open-ended band | boolean | - | True, False | Empty (4) | Stored as object because of gaps |
| jobs_evidence_type | Evidence type of jobs columns | text | - | proxy | Empty (4) | - |
| jobs_note | Caveat | text | - | one fixed note | Empty (4) | Estimated from size bands |
| geography_total_businesses | NEI businesses in the geography (sized + no size band) | integer | count | 68-9,759 | Never | - |
| geography_total_jobs_mid | Sum of jobs_mid in the geography | decimal | jobs | 1,611-212,090.5 | Never | Proxy |
| share_of_businesses_pct | Sector share of geography businesses | decimal | percent | 0.04-27.2 | Empty (24) | - |
| share_of_jobs_mid_pct | Sector share of geography jobs_mid | decimal | percent | 0.01-29.89 | Empty (4) | Proxy |
| top3_sector_share_pct | Combined share of the three largest sectors | decimal | percent | 39.71-58.97 | Never | Concentration indicator |
| top3_sector_codes | Codes of the three largest sectors | text | - | codes joined by " \| " | Never | - |
| n_sectors_under_10 | Sectors with fewer than 10 businesses | integer | count | 1-16 | Never | - |
| n_sectors_no_record | Sectors with no record | integer | count | 0-3 | Never | - |

### `core_municipality_sector_size_band`
Table: core_municipality_sector_size_band. Source: NEI and CBC layer tables. evidence_type: observed_niagara.

| Column | Description | Type | Unit | Allowed values / range | Missing | Limitations |
|---|---|---|---|---|---|---|
| geography_level | Geography level | text | - | municipality | Never | No Niagara total rows |
| geography | Municipality | text | - | 12 municipalities | Never | - |
| year | NEI year | integer | year | 2025 | Never | - |
| ref_period | CBC reference month | text | - | 2026-01 | Never | - |
| naics_sector_code | Sector code | text | - | 21 codes | Never | - |
| naics_sector_label | Sector name | text | - | matches code | Never | - |
| size_band | Size band | text | - | 1-4, 5-99, 100-499, 500+, no_size_band | Never | - |
| nei_count | NEI operating businesses | decimal | count | 1-396 | Empty (106) if absent in NEI | Absence is not zero |
| cbc_count | CBC business count | decimal | count | 1-396 | Empty (206) if absent in CBC or no_size_band | - |
| difference | NEI minus CBC | decimal | count | -225 to 127 | Empty (312) | - |
| ratio_nei_to_cbc | NEI / CBC | decimal | ratio | 0.01-22 | Empty (312) | Unstable for small counts |
| in_nei | Present in NEI | boolean | - | True, False | Never | - |
| in_cbc | Present in CBC | boolean | - | True, False | Never | - |
| evidence_type | Evidence type | text | - | observed_niagara | Never | - |
| source | Source note | text | - | NEI and layer path | Never | - |

### `core_reconciliation_summary`
Table: core_reconciliation_summary. Source: NEI and CBC layer tables. evidence_type: observed_niagara.

| Column | Description | Type | Unit | Allowed values / range | Missing | Limitations |
|---|---|---|---|---|---|---|
| summary_type | Kind of summary row | text | - | overall, municipality, sector, size_band, top_gap_cell | Never | - |
| geography_level | Geography level | text | - | municipality, niagara_cd | Never | - |
| geography | Geography | text | - | 12 municipalities + Niagara | Never | - |
| year | NEI year | integer | year | 2025 | Never | - |
| ref_period | CBC reference month | text | - | 2026-01 | Never | - |
| naics_sector_code | Sector code | text | - | 22 values incl. ALL | Never | - |
| naics_sector_label | Sector name | text | - | matches code | Never | - |
| size_band | Size band | text | - | 1-4, 5-99, 100-499, 500+, no_size_band | Empty (49) when not a size summary | - |
| nei_count | NEI businesses in the summary | decimal | count | 4-9,098 | Empty (1) | Sized NEI count in overall row (excludes 661 no-size-band) |
| cbc_count | CBC businesses in the summary | decimal | count | 9-14,395 | Empty (1) | - |
| difference | NEI minus CBC | decimal | count | -5,297 to 241 | Empty (2) | - |
| ratio_nei_to_cbc | NEI / CBC | decimal | ratio | 0.069-9.368 | Empty (2) | - |
| share_of_total_gap | Share of the overall gap | decimal | fraction | -0.045 to 1 | Empty (2) | - |
| nei_count_no_size_band | NEI businesses with no size band | decimal | count | 0-661 | Empty (6) | - |
| nei_count_in_nei_only_cells | NEI businesses in cells CBC lacks | decimal | count | 1-661 | Empty (42) | - |
| cbc_count_in_cbc_only_cells | CBC businesses in cells NEI lacks | decimal | count | 1-820 | Empty (32) | - |
| cells_both | Cells in both sources | integer | cells | 0-218 | Never | - |
| cells_nei_only | Cells only in NEI | integer | cells | 0-146 | Never | - |
| cells_cbc_only | Cells only in CBC | integer | cells | 0-45 | Never | - |
| evidence_type | Evidence type | text | - | observed_niagara | Never | - |
| source | Source note | text | - | NEI and layer path | Never | - |

### `proxy_register`
Table: proxy_register. Source: project documentation. evidence_type: context, proxy or benchmark_not_niagara (per row).

| Column | Description | Type | Unit | Allowed values / range | Missing | Limitations |
|---|---|---|---|---|---|---|
| proxy_name | Name of the indicator | text | - | 10 unique names | Never | - |
| table | Layer table(s) the indicator uses | text | - | layer table names | Never | May list several tables |
| what_it_measures | Plain description | text | - | free text | Never | - |
| why_relevant_to_succession | Why it matters | text | - | free text | Never | - |
| what_it_is_not | What it must not be read as | text | - | free text | Never | - |
| evidence_type | Evidence type | text | - | benchmark_not_niagara, context, proxy | Never | - |
| source | Source | text | - | 9 sources | Never | - |
| limitations | Limits of use | text | - | free text | Never | - |

### `crosswalk_naics_sector`
Table: crosswalk_naics_sector. Source: 5 datasets (Business Dynamics, CBC, Census self-employment, NEI, StatCan succession). evidence_type: none (reference table).

| Column | Description | Type | Unit | Allowed values / range | Missing | Limitations |
|---|---|---|---|---|---|---|
| source | Source dataset | text | - | 5 datasets | Never | - |
| source_code | Code as used by the source | text | - | 414 values | Never | - |
| source_label | Source label | text | - | 467 values | Never | - |
| naics_sector_code | Standard sector code | text | - | 21 values incl. UNCLASSIFIED | Never | Unclassified is not a real sector |
| naics_sector_label | Standard sector name | text | - | matches code | Never | - |
| n_records_in_source | Source records mapped | integer | count | 1-14,264 | Never | - |
| rule | Mapping rule applied | text | - | 11 rules | Never | - |

### `crosswalk_size_band`
Table: crosswalk_size_band. Source: 4 datasets (Business Dynamics, CBC, NEI, StatCan succession). evidence_type: none (reference table).

| Column | Description | Type | Unit | Allowed values / range | Missing | Limitations |
|---|---|---|---|---|---|---|
| source | Source dataset | text | - | 4 datasets | Never | - |
| source_label | Source size label | text | - | 33 values | Never | - |
| size_band | Standard band | text | - | 1-4, 5-99, 100-499, 500+, control_total, no_size_band, not_comparable | Never | control_total rows must not be added to size bands |
| n_records_in_source | Source records mapped | integer | count | 1-37,584 | Never | - |
| min_employees | Lowest employees in band | decimal | employees | 1-500 | Empty (18) where no numeric range | - |
| max_employees | Highest employees in band | decimal | employees | 4-499 | Empty (21), including open-ended 500+ | - |
| rule | Mapping rule | text | - | 14 rules | Never | - |

### `naics_sector_list`
Table: naics_sector_list. Source: project sector list. evidence_type: none (reference table).

| Column | Description | Type | Unit | Allowed values / range | Missing | Limitations |
|---|---|---|---|---|---|---|
| naics_sector_code | Standard sector code | text | - | 21 unique values | Never | Includes combined codes such as 31-33 |
| naics_sector_label | Standard sector name | text | - | 21 unique values | Never | - |

## 5. Open items

Still **To confirm**: team member names for each build script; who maintains `naics_sector_list.csv`; whether the unit label `percent` on Census change measures (percentage points) should be renamed; the `caution` rule for quality letter D.
