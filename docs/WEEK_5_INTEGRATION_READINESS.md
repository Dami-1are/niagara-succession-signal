# Week 5 — Data Integration Readiness

**Issue:** Week 5: EDA Coordination, Data Integration Readiness, and Quality Review  
**Branch:** `week5-eda-integration-review`  
**Related deliverables:** 4.1, 4.2, 4.4  
**Builds on:** `docs/DATA_INTEGRATION_READINESS.md` (Week 3), `docs/WEEK4_HANDOVER.md`, the cleaning reports in `docs/data_audits/`

> No datasets are merged in this document. It records *which* datasets can be combined, at *what level*, and why.

---

## 1. Week 4 outputs reviewed

| Dataset | Cleaned file | Rows x cols (per Week 4 handover / inspected) | Cleaning report | Status |
|---|---|---|---|---|
| NEI | `data/interim/nei_cleaned.csv` | 98,065 x 22 | `NEI_CLEANING_REPORT.md` | Reviewed |
| Canadian Business Counts | `data/interim/canadian_business_counts_niagara_cleaned.csv` | 10,462 x 14 | audit + `reports/cbc_cleaning_report.md` | Reviewed |
| Business Dynamics | `data/processed/statcan/business_dynamics/*.csv` (industry, firm size) | 2,484 x 18; 828 x 15 | `BUSINESS_DYNAMICS_CLEANING_REPORT.md` | Reviewed |
| Census age | `data/interim/census_age_niagara_cleaned.csv` | 3,328 x 12 | `CENSUS_AGE_CLEANING_REPORT.md` | Reviewed |
| Census self-employment | `data/interim/census_self_employment_niagara_cleaned.csv` | 125,714 x 21 | `CENSUS_SELF_EMPLOYMENT_CLEANING_REPORT.md` | Reviewed |
| StatCan succession 1196–1199 | `data/interim/statcan_3310119{6,7,8,9}_ontario_cleaned.csv` | 476 / 476 / 1,360 / 1,020 rows | `STATCAN_SUCCESSION_CLEANING_REPORT.md` | Reviewed |
| CFIB succession evidence | `data/processed/cfib/cfib_succession_evidence_structured.csv` | 13 rows | `CFIB_SUCCESSION_EVIDENCE_NOTES.md` | Reviewed |

**Incomplete cleaning / validation items found** (checked against the repository on `main`)
1. **Identifying fields in a cleaned file.** `data/interim/nei_cleaned.csv` still holds `business_name`, street address fields, `business_postal_code`, `business_website` and map coordinates (`x`, `y`). The brief (sections 6.3 and 11) requires aggregate-level work with no named businesses. These columns must be removed from anything shared, and only aggregated tables go into Deliverable 4.1.
2. **NEI licence is not settled.** `data/raw/DATA_SOURCES.md` records "no license provided", while `references/DATA_LICENSES.md` expects an Open Government Licence and is still written as a Week 3 to-do. The repository's own rule is not to redistribute data when the licence is unclear.
3. **Census age raw file is not in the repository.** Only `98100022_MetaData.csv` is present; the Census self-employment raw file (`9810059201-eng.csv`) is. The age file therefore cannot be re-run from a clean clone.
4. **EDA notebooks need a clean re-run.** The Census age and Census self-employment EDA notebooks were saved with cells run out of order, and the Census age notebook has a leftover debug cell that errors (`inspect.getsource`).
5. **Reproducibility files are empty.** `requirements.txt` is a placeholder, and `src/`, `tests/` and `models/` hold only READMEs.
6. **`.gitignore` is corrupted.** Its last block was saved as UTF-16, so those ignore rules do not work.
7. **`DATA_SOURCES.md` has encoding errors and duplicate sections.**
8. NEI has repeated `nei_id` values within 2023 and 2024 (278 conflict rows in total) and about 29% of 2025 records are closed or vacant. NEI must be filtered by year and operating status before any count is used, and a few stray size labels ("Small", "Micro", "Aggregate", "Zero Employees") need a documented mapping.
9. The Week 4 handover says re-runs of Census Age, Self-Employment and the StatCan succession tables were outstanding. This was not independently verified.

---

## 2. Dataset profile

| Dataset | Geography | Years | Industry classification | Size categories | Business counts | Employment | Entry / exit | Succession indicator |
|---|---|---|---|---|---|---|---|---|
| NEI | Niagara, 12 municipalities | 2016–19, 2022–25 (no 2020/21) | `primary_naics`, `primary_sector`, `industry` | Micro 1–4, Small 5–99, Medium 100–499, Large 500+ (ranges only) | Yes (records, repeated across years) | **No exact job counts** (size bands only) | Closed/vacant flag only | None |
| Canadian Business Counts | Niagara, 12 municipalities (DGUID); CMA separate | 2026-01 only | NAICS 2–4 digit | 1–4, 5–9, 10–19, 20–49, 50–99, 100–199, 200–499, 500+ (employer businesses only) | Yes | No | No | None |
| Business Dynamics | **Ontario only** | 2001–2023 | 16 NAICS sectors, changes in 2002/2007/2012 | 4 non-overlapping groups (<5, 5–19, 20–49, 50+) plus overlapping ones | Active counts | No | Yes (counts and rates, industry file; counts only, size file) | None (exit reason unknown) |
| Census age | Niagara CD + 12 municipalities | 2016, 2021 | None | None | No | No | No | Demographic proxy only (population age) |
| Census self-employment | **Niagara CD only** | 2021 (25% sample) | NAICS 2017 groups | None | No | People, not jobs at businesses | No | Demographic proxy only (self-employed, not owners) |
| StatCan succession 1196–1199 | **Ontario only** | 2026 | 16 NAICS sectors | 4 size groups | Percent only | No | No | Yes: intentions, expectations, considerations, fallback scenarios |
| CFIB | **Canada only** | 2022 | None | None | No | No | No | Yes: plan status, exit intention, obstacles (owner-level, national) |

---

## 3. Compatibility table

Legend: **Direct** = can be joined on shared keys at the same level. **Aggregate first** = needs aggregation or mapping before it can be combined. **Separate** = keep as contextual evidence; do not join.

| Pair / use | Decision | Level | Why |
|---|---|---|---|
| NEI x Canadian Business Counts | **Aggregate first** | Municipality x NAICS sector | Both have Niagara municipalities and NAICS. NEI has several years, closed/vacant records and size ranges; CBC is one 2026-01 snapshot of employer businesses. Select one NEI year, drop closed/vacant, map NEI size ranges to CBC bands (NEI Micro = CBC 1–4; NEI Small 5–99 = CBC 5–9 + 10–19 + 20–49 + 50–99). Use as a **cross-check**, not a sum. Counts will not match exactly (different definitions). |
| NEI sectors x StatCan succession (Ontario %) | **Separate (benchmark only)** | Sector label | A sector-level *side-by-side display* is fine. Do **not** multiply Ontario percentages by Niagara counts: it would present an Ontario rate as a Niagara rate. |
| CBC x Business Dynamics | **Separate (benchmark only)** | Sector | Business Dynamics is Ontario. Niagara cannot be placed above or below the provincial rate. NAICS edition changes in the time series must be handled. |
| NEI x Census age (municipality) | **Aggregate first** | Municipality | Both have the same 12 municipalities. Census age is population, not owners. Join as a **context column** per municipality (65+ share, median age), clearly labelled. |
| NEI / CBC x Census self-employment | **Separate** | Niagara CD only | Self-employment is Niagara Census Division only, no municipality. It could be attached as a region-wide sector context table, not a municipal one. |
| Business Dynamics x StatCan succession | **Separate** | Ontario x sector | Both are Ontario and share 16 sectors, so they *can* be displayed together as an Ontario benchmark panel, but one measures flows and the other intentions. No arithmetic between them. |
| CFIB x anything | **Separate** | Canada | Different survey, year, unit (owner) and geography. Reference only. |
| Succession tables 1196–1199 with each other | **Direct** (within StatCan) | Ontario x business characteristic | Same survey and geography, so the tables can be linked. Respect suppression (F, `..`) and the quality flags. |

### Decisions in plain language
1. The **only truly joinable Niagara pair** is NEI and CBC (municipality x sector), and even then only as a cross-check.
2. **Business dynamics, succession intentions and CFIB are benchmarks.** They tell us what to look for; they do not describe Niagara.
3. Census age can be attached to **municipalities** as context. Self-employment stays at the region level.
4. There is **no municipal-level entry/exit data and no Niagara succession variable** in any current source.

---

## 4. Proposed structure for Deliverable 4.1 (for the next issues)

| Table | Level | Contents | Label |
|---|---|---|---|
| `core_municipality_sector` | Municipality x NAICS 2-digit | NEI businesses (chosen year, operating only), CBC counts and size bands | Observed (Niagara) |
| `context_municipality` | Municipality | Census 65+ share, median age (2016, 2021) | Context |
| `context_niagara_selfemp` | Niagara CD x sector | Self-employed by age group (2021) | Context |
| `benchmark_ontario_sector` | Ontario x NAICS sector | Business Dynamics rates, StatCan succession measures (with quality flags) | Benchmark (not Niagara) |
| `benchmark_canada` | Canada | CFIB evidence | Benchmark (not Niagara) |

Every variable should carry a `evidence_type` field: **direct**, **proxy** or **context** (risk register R17).

---

## 5. Integration limitations

1. **Geography mismatch** (R10): Niagara municipality, Niagara CD, Ontario and Canada are not interchangeable.
2. **Time mismatch** (R09): NEI 2016–2025, CBC 2026-01, Census 2016/2021, StatCan succession 2026, CFIB 2022, Business Dynamics to 2023.
3. **NAICS**: Business Dynamics uses several NAICS editions; Census uses NAICS 2017; NEI has its own `primary_sector` with 50 distinct values. A mapping table to 2-digit sectors is required (R11).
4. **Size definitions** (R12): NEI uses ranges (Medium 100–499, Large 500+), CBC uses eight bands, Business Dynamics four groups with overlaps, StatCan succession four groups. Only 1–4 employees is common to all.
5. **NEI has no exact employment**, only size bands. "Jobs exposed" can only be an assumption-based range (for example, band midpoints), never an observed number.
6. **CBC is a single snapshot** (R20) and must not be used for trends.
7. **Suppression**: StatCan `F` and `..` values stay missing, never zero. Quality E values need a caution flag.
8. **Proxy risk** (R17, R19, R07): population age is not owner age, self-employment is not ownership, exit is not succession-related closure, intention is not behaviour.

---

## 6. Remaining gaps for Deliverable 4.1 and modelling

| Gap | Impact | Suggested next step |
|---|---|---|
| No confirmed Niagara succession variable (R01, R02) | Cannot label risk directly | Ask mentors whether any 2026 NEI succession subset was obtained (brief §8.4); otherwise build a proxy-based method |
| No municipal entry/exit data | Cannot calibrate municipal closure forecast | Use Ontario rates as a prior, and derive Niagara closure signals from NEI year-to-year changes (with care: open/closed flags, repeated records) |
| No owner age for Niagara businesses | Core exposure variable missing | Proxies only (business age from `opening_year`, size, sector); label clearly |
| NEI to NAICS 2-digit mapping not done | Blocks the core table | Day 1 task of the 4.1 plan |
| NEI size-band mapping not documented | Blocks NEI/CBC cross-check | Write a mapping table |
| Census age raw file missing; EDA notebooks need clean re-runs | Reproducibility | Add the download steps and re-run |
| Identifying fields and licence uncertainty in NEI | Ethics / compliance | Remove identifiers from shared files; confirm the licence |
| No tests, `src/` empty | Reproducibility score | Add a build script for the data layer |

**Not done on purpose:** no unsupported municipal estimates, no succession-risk scores, no merged files.
