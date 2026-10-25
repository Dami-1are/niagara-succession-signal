# Data Layer Validation Report

**Date:** 2026-10-25
**Test command:** `python -m pytest tests/test_data_layer.py -v -rs`
**Result:** 195 collected, 190 passed, 5 skipped, 0 failed
**Duration:** 4.54 seconds
**Environment:** Windows, Python 3.12.10, pytest 9.1.1

## 1. Validation Results

All 190 applicable checks passed. The 5 skips are intentional (see section 2).

The suite covers, for every table in `data/processed/layer/` and the reference files:

- Expected files exist, are not empty, and have the standard columns
- Geography level and geography name agree
- Municipal tables contain exactly the 12 municipalities
- Benchmark and Niagara-wide tables use the correct geography level
- No fully duplicated rows and no duplicate keys
- Counts are non-negative whole numbers (long and wide tables)
- Year is a whole number where present
- `size_band` values are standard where the column exists
- `evidence_type` is present and one of the four allowed values
- `value_status` matches missing values, and suppressed or unavailable values stay missing (not zero), including in the core table
- No identifying columns or values (business name, address, postal code, website, `nei_id`)
- CBC layer contains no control totals in business counts, and its size bands agree with the size crosswalk
- NEI aggregate counts do not exceed the filtered NEI row total, in total and per year
- Core table totals match the NEI and CBC layer tables; NEI parts add up; the employment range is ordered and labelled as a proxy; shares sum to 100 per geography

## 2. Skipped Tests (Intentional)

`test_size_band_values_are_standard_where_column_exists` is skipped for tables that have no `size_band` column, because the check does not apply:

- `nei_business_age_proxy`
- `nei_turnover_proxy`
- `context_census_age_municipality`
- `context_selfemployment_niagara`
- `core_municipality_sector`

## 3. Canadian Business Counts Control Totals

The control-total check found 51 complete control groups.

- Matching groups: 51
- Mismatching groups: 0
- Missing or non-numeric counts: 0
- Negative counts: 0
- Non-whole-number counts: 0

**Result:** All 51 complete control groups matched.

## 4. NEI Aggregate Check

The filtered NEI dataset contained 98,065 rows across the available years. NEI aggregate counts did not exceed the filtered row total, either in total or for any single year.

## 5. Failures and Pull Request Comments

No tests failed in this run, so no failure comments are needed on the pull request.

## 6. Limitations

- The tests check structure, key integrity, allowed values and internal consistency. They do not independently verify values against the original source publications.
- The run was made on one machine. Another environment should reproduce the same counts using `pip install -r requirements.txt`.

## 7. Conclusion

The data layer passes all applicable automated checks: 190 passed, 5 skipped intentionally, 0 failed.