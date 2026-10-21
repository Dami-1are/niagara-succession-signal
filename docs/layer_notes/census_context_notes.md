# Census context tables: methods note

**Branch:** `week6-census-context` | **Script:** `src/build_census_context.py`

**Outputs:** `data/processed/layer/context_census_age_municipality.csv`, `data/processed/layer/context_selfemployment_niagara.csv`

## Purpose and limits

These tables are **context only** (`evidence_type = context`). Population age is not business-owner age. Self-employment is not business ownership. Every row carries this in `not_owner_age_note`.

## Reproducing

From a clean clone, run `python src/build_census_context.py` from the repo root. Inputs are `data/interim/census_age_niagara_cleaned.csv`, `data/interim/census_self_employment_niagara_cleaned.csv` and `data/processed/layer/crosswalk_naics_sector.csv`. Nothing in `data/raw/` is read or changed. The script stops with an error if a built-in check fails.

## Age table (municipality x census year)

- 12 municipalities plus Niagara, for 2016 and 2021. The year comes from `Census year (2)`; `REF_DATE` is 2021 on every row and is not used.

- Age groups are built from single-year ages (Under 1 year, 1 to 99, 100 years and over). The published `x to y years` roll-up rows are never added together.

- 55 to 64 is the sum of single years 55 to 64. 65+ and median age are the published records.

- Shares use the published total population as the denominator.

- Change from 2016 to 2021 is stored on the 2021 row: percentage points for shares, years for median age.

- Niagara is not part of any municipal ranking.

- Documented difference, kept and not adjusted: Niagara's single-year sum differs from the published total by -25 (2016) and +30 (2021). The script asserts both.

- Check: Niagara 2021 share aged 65+ is 23.3%.

## Self-employment table (Niagara, 2021, sector x age group)

- Definition: self-employed, **excluding unpaid family workers** (`class_worker_id = 6`). Id 5 is the same label "Self-employed" but includes unpaid family workers, so rows are filtered on the id, never on the label text.

- Filters: Total - Gender, **Employed** (`labour_status_id = 2`), Niagara, 2021. This matches `03_census_self_employment_eda.ipynb`, whose `Total - Age` count is 29,050; the sector x age figures here agree with it up to rounding (for example 55 to 64 = 7,460 in both).

- Age groups (non-overlapping): 15 to 19, 20 to 24, 25 to 29, 30 to 34, 35 to 44, 45 to 54, 55 to 64, 65 to 74, 75 and over. The `age_group` column name is not defined in the layer spec and is proposed here.

- `value` is the published sector x age cell for each of the 20 two-digit NAICS sectors, plus `ALL` for All industries.

- `rollup_check_value` is the sum of the 4-digit NAICS 2017 industry groups, mapped to sectors with the Census rows of `crosswalk_naics_sector.csv`. Only one industry level is summed. `rollup_minus_published` is the difference. Nothing is adjusted.

### Open decision (provisional rule)

The 4-digit roll-up is lower than the published figures: the nine age groups sum to 27,730 against 29,055 published (4.6%), and at Total - Age the roll-up is 28,890 against 29,050. The cleaned file has no missing values and the cleaning report states all 125,714 rows were kept, so the missing sector x age rows were not in the file we were given. The cause has not been confirmed. Using the published cell as `value` is provisional, pending reviewer confirmation. The roll-up as `value` is the alternative.

### Missing values

- 41 of 180 sector x age cells have no published row. They are empty with `value_status = not_available`, never 0. Sector 91 (Public administration) has no row for any age group.

- The cleaning report lists 28 of 428 industry identifiers as absent from the download, cause unconfirmed.

- The cleaned file has no quality-flag column, so `quality_flag` is empty.

### Unmapped industry labels

Two labels have no sector: "All industries" (used for the `ALL` rows) and the "Total - Industry - Groups ..." total row. "Industry - not applicable" is absent from the self-employed rows.

## Sampling and rounding

Self-employment comes from the 2021 Census 25% sample, and Census counts are randomly rounded. Rounded parts do not add exactly to rounded totals; for example, the published sector cells add to 29,025 against 29,055 for All industries. Differences are documented and not adjusted.

