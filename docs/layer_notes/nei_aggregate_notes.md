# NEI aggregate tables: methods note (Week 6)

Script: `src/build_nei_aggregate.py`. Outputs: `data/processed/layer/nei_municipality_sector.csv`, `nei_business_age_proxy.csv`, `nei_turnover_proxy.csv`. Rules follow `docs/WEEK_6_LAYER_SPEC.md`.

## Input
The script reads `data/interim/nei_cleaned_deidentified.csv` (98,065 rows), not `nei_cleaned.csv`, because `nei_cleaned.csv` contains business names and addresses and is no longer tracked. The de-identified file is tracked, so the script runs from a clean clone. `nei_id` is used only inside the script to follow businesses across years. No business name, address, postal code, website, coordinate, `objectid` or `nei_id` is written to any output.

## Selection rules and records removed
1. Years 2022 to 2025 are kept. 45,281 rows from 2016 to 2019 are removed. 2016 to 2019 are not included.
2. Rows with `nei_id_conflict = True` are removed (the same `nei_id` appears in one year under more than one business name).
3. Repeated `nei_id` within a year are dropped, keeping the lowest `objectid`.

| Year | Records | Conflict rows removed | Duplicates removed | Kept |
|---|---|---|---|---|
| 2022 | 13,033 | 0 | 0 | 13,033 |
| 2023 | 12,692 | 138 | 2 | 12,552 |
| 2024 | 13,335 | 138 | 0 | 13,197 |
| 2025 | 13,724 | 0 | 0 | 13,724 |

Records and operating counts before these rules match the spec for every year.

## Mapping
- Sector: the first two digits of `primary_naics`, through `crosswalk_naics_sector.csv`. 58 records in the full file are UNCLASSIFIED (5 invalid codes and 53 blank); 3 of them are among the kept records, all closed or vacant; none are operating businesses.
- Size: `size_range_of_employees` through `crosswalk_size_band.csv`. The short labels Small, Micro, Medium and Large map like the long ones. Operating records with no size band: Undetermined 4,577, Zero Employees 32, Aggregate 22. The Aggregate records keep `size_reported_as_aggregate = True`.
- "Permanently Closed or Vacant" records are not counted as businesses. They are counted separately as `closed_or_vacant_records` (12,998 in total across the four years), with `size_band = no_size_band`.

## Tables
- `nei_municipality_sector`: municipality, sector, size band and year. Measures: `operating_businesses` and `closed_or_vacant_records`. Only combinations with at least one record are written; absent combinations are not zeros.
- `nei_business_age_proxy` (proxy): years since `opening_year` in each survey year, for operating records, as the share of businesses with an opening year in three age groups (under 10, 10 to 19, 20 or more), for each municipality, sector and year. It is business age, not owner age. Records without a usable `opening_year` are counted separately: 8,414 of 39,508 operating records have no `opening_year` (2,612 in 2022, 2,441 in 2023, 1,788 in 2024, 1,573 in 2025), 12 have a value of 1800 or earlier and 1 is later than its survey year; these 13 are also treated as without an opening year.
- `nei_turnover_proxy` (proxy): operating businesses in a year followed to the next year by `nei_id` (2022 to 2023, 2023 to 2024, 2024 to 2025). The `year` column is the first year of the pair. Measures: `operating_start`, `still_operating`, `became_closed_or_vacant`, `not_listed_next_year`, `newly_listed`. A `nei_id` flagged as a conflict in either year of a pair is left out of that pair. `newly_listed` counts `nei_id` values present in the second year of the pair and not present in the first year; years before 2022 are not consulted, so an ID that appeared in an earlier year and returned is also counted. A new listing includes records already closed or vacant when first listed (42, 37 and 40 per pair). In 2023 to 2024 and 2024 to 2025, 137 and 52 of the newly listed IDs had appeared in an earlier survey year, so they are returning listings, not new businesses. Note carried in the file: "NEI turnover. Closed or vacant is not necessarily a closure, and a new listing is not necessarily a new business. No data for 2020 and 2021. Not a succession measure."

## ID stability check
| Pair | Operating at start | Still listed | Still operating | Newly listed |
|---|---|---|---|---|
| 2022 to 2023 | 9,710 | 9,400 (96.8%) | 8,670 (89.3%) | 1,214 |
| 2023 to 2024 | 10,062 | 9,923 (98.6%) | 9,110 (90.5%) | 796 |
| 2024 to 2025 | 9,974 | 9,942 (99.7%) | 9,027 (90.5%) | 495 |

IDs left out of a pair because they were flagged as a conflict in either year: 69 (2022 to 2023), 73 (2023 to 2024) and 69 (2024 to 2025). Operating businesses removed from the start count by this rule: 0, 3 and 0. Still operating means listed in the second year and not recorded as closed or vacant.

The issue expects about 97% to 99.7% still listed and about 90% still operating. The results match, except that 2022 to 2023 is slightly lower (96.8% listed, 89.3% operating). The conflict rule does not affect this pair, because 2022 has no conflict rows. The 310 operating businesses not listed in 2023 are spread across all 12 municipalities and most sectors, so no single area explains the gap. The cause is unknown.

## Small cells
Cells with fewer than 5 businesses are kept and flagged `small_cell = True`. In `nei_municipality_sector` the flag applies to the cell's own count (1,640 of 3,438 rows). In `nei_business_age_proxy` it applies to the number of businesses with an opening year in the cell, including its share rows (1,270 of 4,450 rows). In `nei_turnover_proxy` it applies to `operating_start`, or to `newly_listed` for that measure (1,100 of 3,355 rows). Many municipality-by-sector cells are small, so shares calculated from them are unstable.

## Validation
For each year, operating plus closed or vacant records equal the records kept. There are no negative or fractional counts, all 12 municipalities appear in every table and year, and no output column is identifying.

## Limitations
- Rows are business records, not unique businesses. The same business can appear in several years.
- NEI has size bands, not exact employee numbers.
- There are no NEI data for 2020 and 2021, so no pair covers them.
- Closed or vacant is a status in the inventory, not a closure, and the share changes with how premises are recorded. A business absent from a later year is not necessarily closed. Nothing here measures succession, owner age or retirement.
- Business age depends on `opening_year`, which is missing for about 21% of operating records.
- In `nei_business_age_proxy` the `value` column holds both counts and percentages, so counts may display as `1.0`. They are whole numbers.

## Choices to confirm
1. The de-identified file is used as the input instead of `nei_cleaned.csv`.
2. For the turnover table, a `nei_id` flagged as a conflict in either year of a pair is excluded from that pair.
3. The age and turnover tables have no `size_band` column, and no table has `quality_flag`, because neither applies.