# Core table notes: `core_municipality_sector` (Deliverable 4.1)

**Script:** `src/build_core_table.py` (run from the repo root: `python src/build_core_table.py`)
**Outputs:** `data/processed/layer/core_municipality_sector.csv`, `core_reconciliation_summary.csv`, and `core_municipality_sector_size_band.csv` (supporting detail)
**Inputs:** `nei_municipality_sector.csv`, `cbc_municipality_sector.csv`, `crosswalk_size_band.csv`, `WEEK_6_LAYER_SPEC.md`

## 1. What the table is

Business counts by municipality and sector from two sources side by side, with a reconciliation and an assumption-based employment range. It covers the 12 Niagara municipalities, plus one `Niagara` row per sector (the sum of the 12; `geography_level = niagara_cd`). It holds no business names, addresses, postal codes, websites or `nei_id`. It holds no Ontario or Canada benchmarks and no scenario estimates.

## 2. The two universes

| | NEI | Canadian Business Counts (CBC) |
|---|---|---|
| What is counted | Public-facing business records of all sizes | Employer businesses only (at least one employee) |
| Year used | 2025 (core year in the spec) | 2026-01 |
| Rows used | `operating_businesses` only | `business_count` at detail size bands, sectors only (no `ALL` totals) |
| Closed or vacant records | Excluded (counted separately in the NEI table) | Not applicable |

The two are not the same population, so they are not expected to match. NEI records with a size band are compared with CBC. NEI records with no size band (Undetermined, Zero Employees, Aggregate; 661 records) cannot be compared with CBC and are kept in `nei_count_no_size_band`.

## 3. Join rules

- Keys: `geography`, `naics_sector_code`, `size_band` (standard bands from the size crosswalk). The version without size band is `geography` x `naics_sector_code`.
- CBC detail bands are rolled up to standard bands using `crosswalk_size_band.csv`. The script stops if a band is not in the crosswalk.
- Outer join. Rows that exist in only one source are kept and flagged with `in_nei` and `in_cbc`.
- A cell missing from a source is left empty. It is never filled with 0, because we cannot tell a true zero from a cell that was not published.
- Checks in the script: 12 municipalities in each source; no duplicate keys; and no records lost or duplicated (the joined totals equal the source totals).

Join result:

| Level | In both | NEI only | CBC only |
|---|---|---|---|
| Municipality x sector (245 cells) | 218 | 4 | 23 |
| Municipality x sector x size band (767 cells) | 455 | 206 | 106 |

Of the 23 CBC-only municipality x sector cells, 12 are `UNCLASSIFIED` (NEI has none in 2025), 7 are sector 55, and 4 are single-digit counts. The 4 NEI-only cells have 1 or 2 records in sectors 21 and 22. The band-level NEI-only cells are mostly the `no_size_band` records.

## 4. Reconciliation results

Overall (municipality x sector, NEI records with a size band vs CBC): **NEI 9,098, CBC 14,395, difference -5,297, ratio 0.632.**

- **By size band.** The 1-4 band accounts for 4,089 of the gap (77%): NEI 3,550 vs CBC 7,639. The 5-99 band accounts for 1,214 (23%). The 100-499 band is close (245 vs 252) and 500+ is slightly higher in NEI (35 vs 22).
- **By sector.** CBC is much higher in Construction (23: 287 vs 1,825), Professional services (54), Admin and support (56), Transportation (48-49), Agriculture (11), Real estate (53), and Wholesale (41). NEI is higher in Public administration (91: 178 vs 19), Accommodation and food (72), Retail (44-45), and Arts and recreation (71). CBC also has 772 `UNCLASSIFIED` businesses that NEI does not.
- **By municipality.** The NEI/CBC ratio is lowest in the smaller and more rural municipalities (Wainfleet 0.28, West Lincoln 0.31, Pelham 0.42, Lincoln 0.44) and highest in St. Catharines (0.75).
- **Direction.** Of the 218 cells in both sources, CBC is higher in 150, NEI is higher in 60, and 8 are equal.

Explanations tested. None was forced to fit, and the sources were not adjusted.

| Explanation | What the data shows | Conclusion |
|---|---|---|
| Timing (NEI 2025 vs CBC 2026-01) | NEI records with a size band: 8,184 (2022), 8,895 (2023), 8,700 (2024), 9,098 (2025). The largest one-year change is 711. | Cannot explain a gap of 5,297. |
| Definitions: employer businesses with no public-facing location (home-based, mobile, contractors) | The gap sits mostly in the 1-4 band and in sectors such as construction, professional services and real estate. | Most consistent explanation. **A hypothesis. Not tested directly.** |
| Unclassified businesses | CBC has 772 `UNCLASSIFIED`, about 15% of the gap. NEI has none in 2025. | Explains part of the gap. |
| Businesses without employees | These would raise NEI, not lower it. Only 32 NEI records are "Zero Employees", and records without a size band are already excluded from the comparison. | Does not explain the gap. |
| Opposite direction (sector 91, 72, 44-45, 71) | NEI lists institutional and storefront locations (schools, libraries, restaurants, shops) that CBC may count differently. | **A hypothesis. Not tested.** |

`gap_flag` marks each cell: `similar`, `cbc_much_higher` (NEI/CBC ratio below 0.5), `nei_much_higher` (ratio above 2.0), `small_count` (both counts under 10), or `one_source_only`. The thresholds are judgement calls, not statistical tests. Counts: similar 83, cbc_much_higher 82, small_count 46, one_source_only 27, nei_much_higher 7.

## 5. Reference-count decision

- **`reference_count` is the NEI operating count, all records including those with no size band.** `cross_check_count` is the CBC count. The two are **never averaged**, and when NEI has no record the reference count stays empty. It does not fall back to CBC (`reference_source` says "none (CBC only)").
- **Why NEI:** it covers businesses of all sizes, it is local and verified, and it gives the municipal and sector detail the exposure analysis needs. CBC is the cross-check because it covers employer businesses only.
- **Limit:** NEI is not complete in every sector. In sectors flagged `cbc_much_higher` (for example Construction and Professional services), NEI probably undercounts employer businesses. Later work should read `reference_count` together with `gap_flag` and `cross_check_count`, and should not treat NEI as a full count of businesses.
- Shares of businesses use `reference_count`, so the `UNCLASSIFIED` row has no share of businesses.

## 6. Employment range (proxy)

Calculated from CBC detail bands only, so it covers **employer businesses only** and is **not observed employment**. For each municipality x sector:

- `jobs_low` = businesses in each band x the band's minimum employees, summed.
- `jobs_high` = businesses in each band x the band's maximum employees, summed.
- `jobs_mid` = businesses in each band x the band midpoint, summed. **Midpoint rule: (minimum + maximum) / 2** (for example 1 to 4 gives 2.5; 5 to 9 gives 7).
- **500+ band (no maximum):** the minimum (500) is used for all three estimates and `jobs_high_open = True`. In those cells `jobs_high` is a floor, not a true maximum. 20 municipality x sector cells are affected.
- Cells with no CBC rows have empty jobs columns. They are not 0.
- `jobs_evidence_type = proxy`, and `jobs_note` reads: "Estimated from size bands. Not observed employment. Employer businesses only."

Totals for the 12 municipalities: `jobs_low` 135,599; `jobs_mid` 212,090.5; `jobs_high` 288,582.

Limits:
1. The bands are wide (for example 200 to 499), so the low-to-high range is wide. The midpoint is a convention, not an expected value.
2. The range excludes self-employed people and owners with no employees, and it cannot see part-time or seasonal work.
3. The range comes from CBC, but the reference count comes from NEI. Businesses per sector in the two sources differ (section 4), so jobs per reference business should not be calculated from these columns.
4. Because of limit 3, `share_of_jobs_mid_pct` and `share_of_businesses_pct` come from different sources and are not directly comparable. A sector can look larger on one than on the other because of the source gap, not a real difference. Only the jobs share includes `UNCLASSIFIED` (1.61%).

## 7. Composition and concentration

- `share_of_businesses_pct`: the sector's share of the geography's `reference_count`.
- `share_of_jobs_mid_pct`: the sector's share of the geography's `jobs_mid`.
- `top3_sector_share_pct` and `top3_sector_codes`: the three largest sectors by `reference_count`, as a share of the geography's total. `UNCLASSIFIED` is excluded from the ranking.
- `n_sectors_under_10`: sectors with an NEI record of fewer than 10 businesses.
- `n_sectors_no_record`: of the 20 standard sectors, those with no NEI record at all. This is kept separate from `n_sectors_under_10` so that a missing record is never counted as 0. For a combined view, add the two columns.
- No risk scores are created.

## 8. Known limits

- Counts are of businesses and records, not owners. Nothing here measures owner age or succession.
- The NEI closed-or-vacant share is not a closure rate (see the layer spec, section 4).
- NEI cells under 5 businesses are kept and flagged `small_cell` in the NEI table, not in this one. Small municipalities (Wainfleet has 68 operating records) have thin sector detail.
- The CBC and NEI years differ (2026-01 vs 2025).
- The table is wide (one row per municipality x sector, with the standard columns plus count columns). It does not use the long `measure` / `value` / `unit` layout.