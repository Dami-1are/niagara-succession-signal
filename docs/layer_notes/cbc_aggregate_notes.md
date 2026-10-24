# CBC aggregate table: methods note (Week 6)

Script: `src/build_cbc_aggregate.py`. Output: `data/processed/layer/cbc_municipality_sector.csv`. Rules follow issue #56 and `docs/WEEK_6_LAYER_SPEC.md`.

## Snapshot warning (risk R20)
Canadian Business Counts here is a single snapshot, reference period 2026-01 (`ref_period = 2026-01` on every row, `year = 2026`). It must not be used for trends, growth or change over time.

## Input
`data/interim/canadian_business_counts_niagara_cleaned.csv` (10,462 rows, 12 municipalities). The St. Catharines-Niagara CMA is not in this file and does not appear in the output. Sector and size mapping use `crosswalk_naics_sector.csv` and `crosswalk_size_band.csv` (rows with source CBC).

## Rows kept and excluded
| Rule | Rows |
|---|---|
| Input rows | 10,462 |
| Removed: subsector rows (would double count) | 3,189 |
| Removed: industry-group rows (would double count) | 5,778 |
| Removed: aggregate rows (Total, all industries; Sub-total, classified) | 202 |
| Removed: `Total, with employees` rows for sectors and Unclassified | 241 |
| **Kept: sector and Unclassified rows in the eight size bands** | **1,052** |

The all-industries rows and the `Total, with employees` rows are used only for the control checks. They are never added to the bands. Unclassified is kept as its own sector code (`UNCLASSIFIED`, 39 rows, 772 businesses).

## Mapping
- Sector: two-digit NAICS sector through the crosswalk (20 sectors plus `UNCLASSIFIED`). Unclassified is matched by its label because its source code is not a NAICS code.
- Size: the eight source bands map to `1-4`, `5-99` (5 to 9, 10 to 19, 20 to 49, 50 to 99), `100-499` (100 to 199, 200 to 499) and `500+`. The original band stays in `size_band_detail`.
- Combinations with no source row are absent, not zero: 229 of the 240 municipality-by-sector cells have data (plus Unclassified in all 12 municipalities).

## Control checks (differences are reported, not fixed)
1. Sector rows plus Unclassified vs `Total, all industries`, for each municipality: **0 differences in all 12 municipalities** (Niagara total 14,395). Leaving Unclassified out would leave 772 businesses unexplained.
2. Sum of the size bands vs `Total, with employees`, for every municipality-by-sector cell (253 cells including Unclassified and all industries): **0 differences**.

## Tables and measures
| Measure | Unit | evidence_type | Rows |
|---|---|---|---|
| `business_count` (municipality x sector x size band) | count | observed_niagara | 1,052 |
| `sector_share_of_employer_businesses` | percent | observed_niagara | 262 |
| `micro_business_share_1_4` | percent | proxy | 13 |
| `small_business_share_1_99` | percent | proxy | 13 |

Share rows are not size-band rows: `size_band` and `size_band_detail` are empty. Niagara rows (`geography_level = niagara_cd`, `geography = Niagara`) hold shares only, never counts, so counts are not double counted.

## Denominators
- **Denominator used for every share: all employer businesses**, meaning `Total, all industries` (businesses with employees, including Unclassified). For a municipality this is its own total (for example Grimsby 814). For Niagara it is **14,395**, the figure from the Week 5 notebook `03_business_counts_eda.ipynb`.
- The Week 5 notebook also showed a classified-only denominator (13,623). It is not used here.
- Micro share = businesses with 1 to 4 employees as a share of the denominator (Niagara 7,639 = 53.07%). Small share = 1 to 99 employees (Niagara 14,121 = 98.10%). Micro businesses are a subset of small businesses, so the two shares must not be added.
- The micro and small shares are labelled `proxy` because they describe size structure, not succession or owner age.

## Validation
- Band counts per municipality equal `Total, all industries`, and sum to 14,395 for Niagara.
- No negative or fractional counts; all 12 municipalities present.
- Sector shares sum to 100% for every municipality and for Niagara.
- No business name, address, postal code or website exists in the source, so none is in the output. Geography codes (DGUID) are not written.

## Limitations
- Single snapshot (see R20).
- Counts are businesses with employees only. Businesses with no employees are outside this table.
- Size is a band, not an exact number of employees.
- The cleaned file carries no StatCan quality letters, so the table has no `quality_flag` column.