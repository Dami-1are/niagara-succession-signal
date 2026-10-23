# Census context tables: methods note

**Branch:** `week6-census-context` | **Script:** `src/build_census_context.py`

**Outputs:** `data/processed/layer/context_census_age_municipality.csv`, `data/processed/layer/context_selfemployment_niagara.csv`

## Purpose and limits

These tables are **context only** (`evidence_type = context`). Population age is not business-owner age. Self-employment is not business ownership. Every row carries this in `not_owner_age_note`.

## Reproducing

From a clean clone, run `python src/build_census_context.py` from the repo root. Inputs are `data/interim/census_age_niagara_cleaned.csv`, `data/interim/census_self_employment_niagara_cleaned.csv` and `data/processed/layer/crosswalk_naics_sector.csv`. Nothing in `data/raw/` is read or changed. The script stops with an error if a built-in check fails, and prints the missing-cell counts and the unmapped industry labels.

## Age table (municipality x census year)

- 12 municipalities plus Niagara, for 2016 and 2021. The year comes from `Census year (2)`; `REF_DATE` is 2021 on every row and is not used.

- Age groups are built from single-year ages (Under 1 year, 1 to 99, 100 years and over). The published `x to y years` roll-up rows are never added together.

- 55 to 64 is the sum of single years 55 to 64. 65+ and median age are the published records.

- Shares use the published total population as the denominator.

- `naics_sector_code = ALL` and `naics_sector_label = All sectors` are on every row, because this table has no sector split. It lets the table stack with the other layer tables.

- Change from 2016 to 2021 is stored on the 2021 row: percentage points for shares, years for median age.

- The table holds no ranking. Niagara (`geography_level = niagara_cd`) must be left out of any municipal ranking built from it.

- Documented differences, kept and not adjusted:
  - Niagara's single-year sum differs from the published total by -25 (2016) and +30 (2021). The script asserts both.
  - These two figures are for Niagara only. For individual municipalities the single-year sum differs from the published total by between -35 and +35 in either year, and the municipal differences do not add up to the Niagara difference. Each geography keeps its own difference.

- Checks: Niagara 2021 share aged 65+ is 23.3% (111,350 of 477,940). In 2016 it is 21.4%. Niagara median age goes from 45.6 to 46.0 years.

- `quality_flag` is empty because the Niagara census subset has no status symbols (age cleaning report, section 6).

## Self-employment table (Niagara, 2021, sector x age group)

- Definition: self-employed, **excluding unpaid family workers** (`class_worker_id = 6`). Id 5 is the same label "Self-employed" but includes unpaid family workers, so rows are filtered on the id, never on the label text.

- Filters: Total - Gender, **Employed** (`labour_status_id = 2`), Niagara, 2021. This matches `03_census_self_employment_eda.ipynb`, whose `Total - Age` count is 29,050. The labour-force status is also written into the `source` column of every row.

- Age groups (non-overlapping): 15 to 19, 20 to 24, 25 to 29, 30 to 34, 35 to 44, 45 to 54, 55 to 64, 65 to 74, 75 and over. The `age_group` column name is not defined in the layer spec and is proposed here.

- Comparison with the notebook: the sector x age figures agree up to rounding. For All industries, 15 to 19 (190), 20 to 24 (710), 25 to 34 (4,035 = 1,505 + 2,530), 35 to 44 (5,695), 45 to 54 (6,410) and 55 to 64 (7,460) match exactly. The notebook has one 65+ group (4,560); here 65 to 74 (3,610) and 75 and over (945) add to 4,555, a rounding difference of 5.

- `value` is the published sector x age cell for each of the 20 two-digit NAICS sectors, plus `ALL` for All industries.

- `rollup_check_value` is the sum of the 4-digit NAICS 2017 industry groups, mapped to sectors with the Census rows of `crosswalk_naics_sector.csv`. Only one industry level is summed. `rollup_minus_published` is the difference. Nothing is adjusted.

### Decision on `value` and the roll-up gap

The published sector x age cell is used as `value`. The 4-digit roll-up is kept only as an informational check, because it is lower than the published figures:

- The nine age groups of the roll-up sum to 27,730 against 29,055 for the nine published All industries age cells (-4.6%). The `Total - Age` cell itself is 29,050.
- The gap depends on how finely the data are sliced. At `Total - Age` the roll-up is 28,890 against 29,050 (-0.6%); across the nine age cells it is -4.6%.
- It is not caused by the 4-digit filter. A roll-up built from every leaf row (4-digit groups, range-coded groups and 3-digit rows with no 4-digit breakdown) is 27,805 against 29,025 for the summed published sector cells (-4.2%).
- It is concentrated in a few sectors. By sector, the 4-digit roll-up is below the published cells by 39% for Manufacturing (31-33), 23% for Wholesale trade (41), 15% for Information and cultural industries (51) and 8% for Retail trade (44-45), and by 0-6% for most other sectors.
- The cleaned file has no missing values and the cleaning report states all 125,714 rows were kept, so the missing detailed rows were not in the file we were given. The cause has not been confirmed; rounding and omission of small detailed cells would fit the pattern.

`rollup_check_value` should therefore not be used as a count, especially for Manufacturing and Wholesale trade.

### Missing values

- 41 of 180 sector x age cells have no published row. They are empty with `value_status = not_available`, never 0. Sector 91 (Public administration) has no row for any age group.

- The cleaning report lists 28 of 428 industry identifiers as absent from the download, cause unconfirmed.

- The cleaned file has no quality-flag column, so `quality_flag` is empty.

### Unmapped industry labels

Three labels in the file have no sector in the crosswalk, and the script prints them:

- "All industries" (not mapped to a sector; its values are used for the `ALL` rows).
- "Total - Industry - Groups - North American Industry Classification System (NAICS) 2017" (the total row).
- "Industry - not applicable". It has no rows in the Employed, self-employed slice used here.

## Sampling and rounding

Self-employment comes from the 2021 Census 25% sample, and Census counts are randomly rounded. Rounded parts do not add exactly to rounded totals. For All industries the `Total - Age` cell is 29,050 and the nine age cells add to 29,055. The published sector cells add to 29,025 because some cells are not published (see Missing values). Differences are documented and not adjusted.
