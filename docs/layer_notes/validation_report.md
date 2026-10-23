# Data Layer Validation Report

**Date:** 2026-10-22  
**Test command:** `pytest tests/test_data_layer.py -v`  
**Result:** 15 passed, 0 failed  
**Duration:** 2.93 seconds  
**Environment:** Windows, Python 3.13.15, pytest 9.1.1

## 1. Validation Results

All 15 tests in the current test suite passed.

The tests covered:
- Expected layer reference files and standard columns
- Identifying-column restrictions
- Allowed evidence types where the column exists
- NAICS sector list and crosswalk validation
- Size-band crosswalk validation
- Non-negative whole-number crosswalk counts
- The 12 expected municipalities in CBC and NEI data
- Duplicate keys in CBC and NEI tables
- Non-negative whole-number CBC counts
- Canadian Business Counts control totals
- NEI crosswalk aggregate-count bounds
- Preservation of suppressed or unavailable values as missing

## 2. Canadian Business Counts Control Totals

The control-total check found 51 complete control groups.

- Matching groups: 51
- Mismatching groups: 0
- Missing or non-numeric counts: 0
- Negative counts: 0
- Non-whole-number counts: 0

**Result:** All 51 complete control groups matched.

## 3. NEI Aggregate Check

The filtered NEI dataset contained 98,065 rows across the available years.

The current automated aggregate-count check passed: the NEI crosswalk aggregate counts did not exceed the filtered row total.

## 4. Failures and Pull Request Comments

No tests failed in this run. Therefore, there are no failing tables identified by this test run that require failure comments on the pull request.

## 5. Coverage Limitation

The evidence-type test validates allowed values only in files where the `evidence_type` column exists. Passing this test does not establish that every expected layer table contains that column or that all required layer outputs have been generated and validated.

The current test run should therefore be reported as successful for the checks implemented, rather than as proof that every requirement in the issue has been fully covered.

## 6. Conclusion

The current automated test suite passed with 15 tests and no failures. Canadian Business Counts control totals matched for all 51 complete groups. The coverage limitation noted above should be resolved before claiming complete validation of every required data-layer table.
