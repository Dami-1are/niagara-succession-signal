# Week 6 — Data Layer Specification (Deliverable 4.1)

**Author:** Joyce Ebruphyo Etata  
**Branch:** `week6-layer-spec-crosswalks`  
**Status:** Draft for review. Items marked **[confirm]** are proposals that need a decision.  
**Builds on:** `docs/WEEK_5_INTEGRATION_READINESS.md`

This document fixes how the aggregated data layer is built, so that every team member's table joins correctly. All tables are aggregate level. No business name, address, postal code, website or map coordinate appears in any layer table.

---

## 1. Layer tables

| Table | Level | Sources | Evidence type |
|---|---|---|---|
| `nei_municipality_sector` | municipality × sector × size band × year | NEI | `observed_niagara` |
| `nei_business_age_proxy` | municipality × sector × year | NEI (`opening_year`) | `proxy` |
| `nei_turnover_proxy` | municipality × sector × year pair | NEI | `proxy` |
| `cbc_municipality_sector` | municipality × sector × size band, 2026-01 | Canadian Business Counts | `observed_niagara` |
| `core_municipality_sector` | municipality × sector | NEI and CBC, reconciled. Also holds: sector composition (each sector's share of businesses and of estimated jobs per municipality and for Niagara), concentration indicators (top-three sector share, number of sectors with fewer than 10 businesses) and the employment range (`jobs_low`, `jobs_mid`, `jobs_high`) | `observed_niagara` for counts and shares; `proxy` for the employment range |
| `context_census_age_municipality` | municipality × census year (2016, 2021) | Census age | `context` |
| `context_selfemployment_niagara` | Niagara × sector × age group, 2021 | Census self-employment | `context` |
| `benchmark_ontario_dynamics` | Ontario × sector × year (2012–2023) and × size group | Business Dynamics | `benchmark_not_niagara` |
| `benchmark_ontario_succession` | Ontario × business characteristic × measure | StatCan 33-10-1196 to 1199 | `benchmark_not_niagara` |
| `benchmark_canada_cfib` | Canada | CFIB, *Succession Tsunami* (2022) | `benchmark_not_niagara` |
| `proxy_register` | one row per proxy | all | documentation |

## 2. Standard columns

| Column | Meaning | Allowed values |
|---|---|---|
| `geography_level` | Level of the row | `municipality`, `niagara_cd`, `ontario`, `canada` |
| `geography` | Name | the 12 municipalities as written in NEI and CBC, or `Niagara`, `Ontario`, `Canada` |
| `year` | Reference year | whole number (CBC also has `ref_period` = `2026-01`) |
| `naics_sector_code`, `naics_sector_label` | Two-digit NAICS sector | the 20 sectors in `naics_sector_list.csv`, plus `UNCLASSIFIED` and `ALL` |
| `size_band` | Business size | `1-4`, `5-99`, `100-499`, `500+`, `no_size_band`, `not_comparable` (Ontario benchmark size groups; original group name kept in `size_band_detail`) |
| `age_group` | Age band of people (Census context tables). Person age only; business age keeps its own measures in `nei_business_age_proxy` | `15 to 19 years`, `20 to 24 years`, `25 to 29 years`, `30 to 34 years`, `35 to 44 years`, `45 to 54 years`, `55 to 64 years`, `65 to 74 years`, `75 years and over` |
| `measure`, `value`, `unit` | What was measured | `unit`: `count`, `percent`, `rate_percent`, `years`, `persons` |
| `value_status` | Why a value is missing | `ok`, `suppressed`, `not_available` (StatCan quality letter kept in `quality_flag`) |
| `evidence_type` | What the variable is | `observed_niagara`, `proxy`, `context`, `benchmark_not_niagara` |
| `source` | Source and file used | text |

Extra columns used by some tables: `size_band_detail` and `row_type` (Ontario benchmark tables), `age_group` and `not_owner_age_note` (Census context tables), `rollup_check_value` and `rollup_minus_published` (Census self-employment table, informational checks only).

## 3. Crosswalks (built by `src/build_sector_crosswalk.py` and `src/build_size_crosswalk.py`)

**Sector crosswalk** (`data/processed/layer/crosswalk_naics_sector.csv`)

- Standard list: 20 two-digit NAICS sectors plus `UNCLASSIFIED` (`naics_sector_list.csv`). The StatCan succession tables cover 16 of them (not 22, 55, 61, 91). Business Dynamics has 16 but includes 55 and has no Health care (62). Benchmark tables only fill the sectors they cover.
- **NEI:** first two digits of `primary_naics`; the code wins over the `primary_sector` text. `42` → `41`; `92` and `93` → `91`; prefixes `17`, `24`, `39`, `46` and blank codes → `UNCLASSIFIED` (5 coded records and 53 blank, out of 98,065).
- **CBC:** `naics_level_name = sector` rows only; control totals are not mapped. 20 sectors plus Unclassified.
- **Business Dynamics:** 2012 NAICS edition only (2012–2023); the `Private sector` total is not mapped; `Unclassified businesses` → `UNCLASSIFIED`.
- **Census self-employment:** 397 industry labels roll up by the first two digits of the NAICS 2017 code; totals and "not applicable" rows are not mapped (123,868 of 125,714 rows covered).
- **StatCan succession:** the sector code in square brackets.

**Size crosswalk** (`data/processed/layer/crosswalk_size_band.csv`)

| Standard band | NEI label | CBC bands |
|---|---|---|
| `1-4` | Micro (1-4) | 1 to 4 |
| `5-99` | Small (5-99) | 5 to 9, 10 to 19, 20 to 49, 50 to 99 |
| `100-499` | Medium (100-499) | 100 to 199, 200 to 499 |
| `500+` | Large (500+) | 500 plus |
| `no_size_band` | Permanently Closed or Vacant, Undetermined, Zero Employees, Aggregate | not applicable |

The short labels "Micro", "Small", "Medium" and "Large" (28 records in 2025) map to the same bands. The StatCan succession groups (1–4, 5–19, 20–99, 100+) and the Business Dynamics groups (under 5, 5–19, 20–49, 50+) cannot be rolled into these bands, so they stay as separate Ontario benchmark tables. Business Dynamics groups that overlap the main four are not used.

## 4. NEI selection rules **[confirm]**

Facts below come from `src/nei_selection_check.py` on `nei_cleaned_deidentified.csv` (98,065 rows, 8 survey years: 2016–2019 and 2022–2025; there is no 2020 or 2021).

| Year | Records | Closed or vacant | Operating | Repeated `nei_id` rows |
|---|---|---|---|---|
| 2022 | 13,033 | 25.5% | 9,710 | 0 |
| 2023 | 12,692 | 19.8% | 10,179 | 142 |
| 2024 | 13,335 | 24.4% | 10,086 | 138 |
| 2025 | 13,724 | 28.9% | 9,759 | 0 |

1. **Core year: 2025.** It is the latest, has the most records and no repeated IDs. 2022–2025 are kept for trend. 2016–2019 are not used in the core table.
2. **Closed or vacant records** ("Permanently Closed or Vacant") are not counted as businesses. They are counted separately as `closed_or_vacant`.
3. **Duplicates and conflicts.** The 2025 core table is unaffected. For trend years, rows with `nei_id_conflict = True` (278 in total) are excluded, any remaining repeats are dropped by `nei_id`, and the number removed is reported.
4. **Records without a size band.** "Undetermined" (607 in 2025) and "Zero Employees" (32) stay as operating businesses in `no_size_band`. The 22 "Aggregate" records (all 2025; schools, libraries, restaurants and similar establishments across 9 municipalities) also stay as operating businesses in `no_size_band`, with the flag `size_reported_as_aggregate = True`. We do not know why their size is reported as an aggregate; this is an assumption.
5. **The closed or vacant share is not a closure rate.** It rises from 5.8% (2016) to 28.9% (2025), which may reflect how vacant premises are recorded.
6. **Turnover rule.** Businesses are followed across years by `nei_id`, excluding conflict rows. The result is labelled a proxy, never a closure rate, and carries the note: "NEI turnover. Closed or vacant is not necessarily a closure, and a new listing is not necessarily a new business. No data for 2020 and 2021." On our check about 97–99.7% of operating businesses stay listed the next year and about 90% stay operating; Adeleye confirms this when building the table.
7. **Small cells.** Cells with fewer than 5 businesses are kept and flagged `small_cell = True`. For example, Wainfleet has only 68 operating records in 2025 across 20 sectors. **[confirm]** whether the model later groups sectors for small municipalities.

## 5. Evidence types

- `observed_niagara`: counted directly for Niagara (NEI and CBC business counts).
- `proxy`: an indirect signal for something we cannot measure directly.
- `context`: Niagara demographic background that is not about business owners.
- `benchmark_not_niagara`: Ontario or Canada evidence. It must never be presented as a measured Niagara rate. Scenario estimates that apply benchmarks to Niagara counts belong in Deliverables 4.5 and 4.7, labelled with their range, not in this data layer.

## 6. Proxy list

| # | Proxy | What it is | What it is NOT | Evidence type |
|---|---|---|---|---|
| 1 | Business age (NEI `opening_year`) | Years since the business opened, in bands | The owner's age | `proxy` |
| 2 | Micro-business share (CBC, 1–4 employees) | Share of employer businesses with 1–4 employees | A measure of owner-operators | `proxy` |
| 3 | Sector | Which industry the business is in | A direct measure of succession risk | `proxy` |
| 4 | Population aged 65+ share (Census) | Share of residents aged 65 or over, by municipality | The share of business owners aged 65+ | `context` |
| 5 | Population aged 55–64 share (Census) | Share of residents approaching retirement age | Owners' retirement plans | `context` |
| 6 | Self-employed by age and sector (Census, Niagara-wide) | Counts of self-employed people by age group | Business ownership; a municipal figure | `context` |
| 7 | NEI turnover (became closed or vacant, newly listed) | Year-to-year changes in the inventory | A closure rate; a succession measure | `proxy` |
| 8 | Ontario sale or transfer intention by sector (StatCan) | Share of businesses planning to sell or transfer within 10 years | A Niagara rate; evidence that a sale happens | `benchmark_not_niagara` |
| 9 | Ontario exit rate by sector and size (Business Dynamics) | Share of employer businesses that stopped being active | A closure rate; a succession-related closure rate | `benchmark_not_niagara` |
| 10 | CFIB planning gaps (Canada) | Share of owners with no plan, and the obstacles they name | A Niagara or Ontario figure | `benchmark_not_niagara` |

Survey periods: StatCan tables 33-10-1196 to 1199 are from the third quarter of 2026 (collected 2 July to 6 August 2026). CFIB is from 2022.

## 7. Known gaps (stated plainly in the release notes)

- No Niagara succession variable and no Niagara owner age.
- No municipal entry or exit data (Business Dynamics is Ontario only); the NEI turnover proxy is the closest Niagara signal.
- No exact employment in NEI. "Jobs" will be an assumption-based range from size bands, labelled as a proxy.
- The 2026 NEI succession responses are not part of this layer.

## 8. Open questions

1. **NEI licence.** `data/raw/DATA_SOURCES.md` says "no license provided"; `references/DATA_LICENSES.md` expects an Open Government Licence. This must be confirmed before anything is redistributed.
2. **Git history.** `nei_cleaned.csv` (with names and addresses) is no longer tracked but remains in history. Decide what to do, if anything, once the licence is known.
3. **Census age raw file** (`98100022.csv`) is not tracked, so that table cannot be rebuilt from a clean clone. Add the download steps to `data/raw/DATA_SOURCES.md`.
4. **Small-cell rule** for modelling (see section 4, rule 7).
5. **Submission window.** The portal currently reports that submissions have closed. Check the page and record what it shows.

## 9. How this meets the Deliverable 4.1 brief

| The brief asks for | Where it is in the layer | Honest label |
|---|---|---|
| Business counts, sector and municipal level | `nei_municipality_sector`, `cbc_municipality_sector`, `core_municipality_sector` | Observed (Niagara) |
| Business dynamics (entrants and exits) | `benchmark_ontario_dynamics` (Ontario); `nei_turnover_proxy` (Niagara) | Benchmark; proxy |
| Employment | `jobs_low`, `jobs_mid`, `jobs_high` in the core table, estimated from size bands | Proxy (assumption-based, employer businesses only) |
| Sector composition | share columns in the core table | Observed (Niagara) |
| Owner-age or succession proxies | `proxy_register` and the context and benchmark tables | Proxy, context, benchmark |

Two limits stated plainly:
1. **Linked tables, not one flat join.** Only NEI and Canadian Business Counts share Niagara municipalities. The other sources link by sector keys and stay labelled as benchmarks or context.
2. **Employment is estimated, not observed.** NEI has size bands, not job counts.
