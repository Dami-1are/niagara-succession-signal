# Findings: The Niagara Business Landscape

**Author:** Ani Chinaecherem Emmanuella
**Date:** 2026-10-27
**Status:** in review

## How many businesses

This section describes the business landscape across Niagara Region. It covers business counts, municipalities, sectors, size bands, how the two sources differ, and estimated jobs.

Two sources are used. The Niagara Employment Inventory (NEI) is a regional inventory of public-facing business records of all sizes. Canadian Business Counts (CBC) is a Statistics Canada count of employer businesses. NAICS (the North American Industry Classification System) groups businesses into industry sectors. A size band groups businesses by number of employees. A proxy is an indirect measure of something the data do not measure directly.

The two sources count different things and must not be added, averaged or subtracted.

| | NEI | CBC |
|---|---|---|
| What it counts | Public business records of all sizes, including businesses with no employees | Employer businesses only |
| Period | 2025 | January 2026 |
| Niagara total | 9,759 operating businesses | 14,395 employer businesses |

The CBC reference period is January 2026, as recorded in the table metadata. The table title reads June 2026. Statistics Canada advises against using these data as a time series, and this section does not do so.

Both totals are `observed_niagara`. The core table treats NEI as the reference count and CBC as the cross-check.

The core reconciliation compares 9,098 NEI records that have a size band with the 14,395 CBC businesses. The difference is −5,297. A further 661 NEI records have no size band, so 9,098 is not the NEI total (9,098 + 661 = 9,759).

The municipality-by-sector comparison has 245 cells. Of these, 218 appear in both sources, 4 in NEI only and 23 in CBC only. The layer flags 83 cells as similar, 82 as `cbc_much_higher`, 46 as `small_count`, 27 as `one_source_only` and 7 as `nei_much_higher`. These flags describe differences between the sources. They do not show which source is correct or that any business has closed.

## Where they are: municipalities

St. Catharines and Niagara Falls have the largest counts in both sources. Wainfleet has the smallest in both.

**Table 1. Business counts and estimated jobs by municipality**

| Municipality | NEI operating businesses (2025) | CBC employer businesses (Jan 2026) | Estimated jobs, midpoint |
|---|---:|---:|---:|
| St. Catharines | 3,204 | 4,021 | 61,876 |
| Niagara Falls | 2,147 | 2,725 | 45,800 |
| Welland | 916 | 1,256 | 17,628 |
| Lincoln | 510 | 1,110 | 16,867 |
| Niagara-on-the-Lake | 537 | 1,027 | 17,451 |
| Grimsby | 436 | 814 | 9,440 |
| Fort Erie | 582 | 810 | 11,417 |
| Pelham | 313 | 686 | 6,170 |
| Thorold | 498 | 683 | 10,647 |
| West Lincoln | 184 | 544 | 5,680 |
| Port Colborne | 364 | 499 | 7,506 |
| Wainfleet | 68 | 220 | 1,611 |

Source: `core_municipality_sector.csv`, sector rows summed within each municipality. NEI and CBC counts are `observed_niagara`. Estimated jobs are a `proxy`: estimated from size bands, not observed employment.

The counts show where each source's records sit. They do not show which municipalities face succession challenges.

## What they do: sectors

Retail trade, Construction, Health care and social assistance, and Other services (except public administration) have the largest CBC counts.

**Table 2. Businesses by sector**

| Sector | CBC employer businesses | Share of CBC total | NEI operating businesses | Share of NEI total |
|---|---:|---:|---:|---:|
| Agriculture, forestry, fishing and hunting | 465 | 3.2% | 126 | 1.3% |
| Mining, quarrying, and oil and gas extraction | 9 | 0.1% | 7 | 0.1% |
| Utilities | 15 | 0.1% | 32 | 0.3% |
| Construction | 1,825 | 12.7% | 314 | 3.2% |
| Manufacturing | 656 | 4.6% | 675 | 6.9% |
| Wholesale trade | 474 | 3.3% | 215 | 2.2% |
| Retail trade | 1,873 | 13.0% | 2,134 | 21.9% |
| Transportation and warehousing | 585 | 4.1% | 159 | 1.6% |
| Information and cultural industries | 150 | 1.0% | 94 | 1.0% |
| Finance and insurance | 504 | 3.5% | 343 | 3.5% |
| Real estate and rental and leasing | 619 | 4.3% | 244 | 2.5% |
| Professional, scientific and technical services | 1,237 | 8.6% | 489 | 5.0% |
| Management of companies and enterprises | 58 | 0.4% | 4 | 0.0% |
| Administrative and support, waste management and remediation services | 678 | 4.7% | 177 | 1.8% |
| Educational services | 145 | 1.0% | 190 | 1.9% |
| Health care and social assistance | 1,618 | 11.2% | 1,163 | 11.9% |
| Arts, entertainment and recreation | 238 | 1.7% | 331 | 3.4% |
| Accommodation and food services | 1,189 | 8.3% | 1,542 | 15.8% |
| Other services (except public administration) | 1,266 | 8.8% | 1,312 | 13.4% |
| Public administration | 19 | 0.1% | 208 | 2.1% |
| Unclassified | 772 | 5.4% | n/a | n/a |
| **Total** | **14,395** | **100.0%** | **9,759** | **100.0%** |

Source: `core_municipality_sector.csv` (counts) and `cbc_municipality_sector.csv` (CBC shares). Both are `observed_niagara`. CBC shares use all 14,395 employer businesses, including unclassified. NEI shares use the 9,759 NEI operating businesses. The core table reports no NEI count for Unclassified.

The four largest CBC sectors hold 6,582 businesses, or 45.7% of the CBC total. The six largest hold 9,008, or 62.6%.

Shares differ between the sources because they count different populations. Retail trade is 21.9% of NEI businesses and 13.0% of CBC businesses. The NEI top three sectors (Retail trade, Accommodation and food services, and Other services) hold 51.1% of NEI businesses. The CBC top three (Retail trade, Construction, and Health care and social assistance) hold 36.9% of CBC businesses. These two measures are not comparable.

## How big they are: size bands

**Table 3. Businesses by size band**

| Size band | NEI businesses | CBC employer businesses |
|---|---:|---:|
| 1–4 employees | 3,550 | 7,639 |
| 5–99 employees | 5,268 | 6,482 |
| 100–499 employees | 245 | 252 |
| 500+ employees | 35 | 22 |
| NEI, no size band | 661 | not applicable |
| **Total** | **9,759** | **14,395** |

Source: `core_municipality_sector_size_band.csv` and `core_reconciliation_summary.csv`. `observed_niagara`. NEI 2025; CBC January 2026.

In CBC, 53.1% of Niagara employer businesses have 1 to 4 employees (7,639 of 14,395), and 98.1% have 1 to 99 employees (14,121 of 14,395). Both shares use all employer businesses as the denominator. The 1 to 4 group is part of the 1 to 99 group, so the two shares must not be added.

Most Niagara employer businesses are therefore very small. In NEI, the largest size group is 5 to 99 employees (5,268 records). The 500+ band is open-ended, which limits estimates built from size bands.

## Concentration

Business activity is concentrated in a few sectors, and the pattern differs by municipality.

**Table 4. Sector concentration by municipality**

| Municipality | Top three sectors, share of NEI businesses | Sectors with fewer than 10 businesses |
|---|---:|---:|
| St. Catharines | 51.6% | 1 |
| Niagara Falls | 59.0% | 4 |
| Welland | 54.0% | 4 |
| Lincoln | 47.8% | 4 |
| Niagara-on-the-Lake | 50.8% | 3 |
| Grimsby | 47.7% | 8 |
| Fort Erie | 54.6% | 5 |
| Pelham | 49.5% | 7 |
| Thorold | 43.0% | 4 |
| West Lincoln | 45.7% | 13 |
| Port Colborne | 56.6% | 11 |
| Wainfleet | 39.7% | 16 |

Source: `core_municipality_sector.csv`, columns `top3_sector_share_pct` and `n_sectors_under_10`. `observed_niagara`. The top-three share uses NEI reference counts (2025).

In every municipality, the top three sectors hold between 39.7% and 59.0% of NEI businesses. Wainfleet, West Lincoln and Port Colborne have the most sectors with fewer than 10 businesses. Cells under 10 are not interpreted.

These measures describe how businesses are spread across sectors. The layer contains no risk scores, and concentration does not show that a sector or municipality is more exposed to anything.

## Where the two sources agree and differ

At Niagara level, 8 sectors are flagged `cbc_much_higher` and 1 is flagged `nei_much_higher`.

| Sector | NEI | CBC |
|---|---:|---:|
| Construction | 314 | 1,825 |
| Professional, scientific and technical services | 489 | 1,237 |
| Administrative and support services | 177 | 678 |
| Real estate and rental and leasing | 244 | 619 |
| Transportation and warehousing | 159 | 585 |
| Wholesale trade | 215 | 474 |
| Agriculture, forestry, fishing and hunting | 126 | 465 |
| Management of companies and enterprises | 4 | 58 |
| Public administration (NEI higher) | 208 | 19 |

Source: `core_municipality_sector.csv`, columns `reference_count` (NEI) and `cross_check_count` (CBC), Niagara rows. `observed_niagara`.

These are source-specific counts. They are not estimates of businesses missing from either source.

One possible explanation is that the sources capture different kinds of businesses. For example, a business without a public-facing location may appear in CBC but not in NEI. This is a hypothesis, not a demonstrated cause. Differences in classification, coverage, definitions and reference periods may also play a part.

Cells with fewer than 10 businesses are flagged `small_count` and are not interpreted. Missing and suppressed values stay missing.

## Estimated jobs

Estimated jobs are a proxy. They are calculated from CBC size bands, not from observed job counts. They cover employer businesses only.

**Table 5. Estimated jobs, 12 municipalities combined**

| Measure | Estimated jobs |
|---|---:|
| Low estimate | 135,599 |
| Midpoint estimate | 212,091 |
| High estimate | 288,582 |

Source: `core_municipality_sector.csv`, sum of `jobs_low`, `jobs_mid` and `jobs_high` across the 12 municipality rows. `proxy`. The midpoint sums to 212,090.5 and is rounded here.

The low and high estimates multiply the number of businesses in each size band by the band's minimum and maximum employees. The midpoint uses the band midpoint. The 500+ band has no maximum. In the 20 municipality-by-sector cells flagged `jobs_high_open`, the high estimate is therefore a floor, not a true maximum. Part-time and seasonal work within size bands is not captured.

The midpoint is an approximate indicator of scale. It is not the number of people employed by Niagara businesses.

## What this section does not show

These findings describe business counts, sector and municipal distribution, size bands and estimated jobs. They say nothing about owners, owner age, retirement, succession intentions or closures. A difference between sources does not show that a business is missing, closed or changing hands.

For population age and succession benchmarks, see `05_findings_succession_context.md`. For data gaps and uncertainty, see `06_limitations.md`.

## Number trace

| Number in text | Value | Layer file | Column or measure | Evidence label | Source and period |
|---|---|---|---|---|---|
| NEI operating businesses | 9,759 | `core_municipality_sector.csv` | `reference_count`, Niagara rows summed | `observed_niagara` | NEI, 2025 |
| CBC employer businesses | 14,395 | `core_municipality_sector.csv`; `cbc_municipality_sector.csv` | `cbc_count`; `business_count` | `observed_niagara` | Statistics Canada CBC, January 2026 |
| NEI records with size band | 9,098 | `core_reconciliation_summary.csv` | `nei_count` | `observed_niagara` | NEI, 2025 |
| NEI records without size band | 661 | `core_reconciliation_summary.csv` | `nei_count_no_size_band` | `observed_niagara` | NEI, 2025 |
| Reconciliation difference | −5,297 | `core_reconciliation_summary.csv` | `difference` | `observed_niagara` | Sized NEI minus CBC |
| Cells in both, NEI only, CBC only | 218; 4; 23 | `core_reconciliation_summary.csv` | `cells_both`, `cells_nei_only`, `cells_cbc_only` | `observed_niagara` | NEI 2025; CBC January 2026 |
| Cells flagged similar | 83 | `core_municipality_sector.csv` | `gap_flag` | `observed_niagara` | NEI 2025; CBC January 2026 |
| Cells flagged `cbc_much_higher` | 82 | `core_municipality_sector.csv` | `gap_flag` | `observed_niagara` | NEI 2025; CBC January 2026 |
| Cells flagged `small_count` | 46 | `core_municipality_sector.csv` | `gap_flag` | `observed_niagara` | NEI 2025; CBC January 2026 |
| Cells flagged `one_source_only` | 27 | `core_municipality_sector.csv` | `gap_flag` | `observed_niagara` | NEI 2025; CBC January 2026 |
| Cells flagged `nei_much_higher` | 7 | `core_municipality_sector.csv` | `gap_flag` | `observed_niagara` | NEI 2025; CBC January 2026 |
| Municipality counts (Table 1) | see Table 1 | `core_municipality_sector.csv` | `reference_count`, `cbc_count`, summed | `observed_niagara` | NEI 2025; CBC January 2026 |
| Municipality job midpoints (Table 1) | see Table 1 | `core_municipality_sector.csv` | `jobs_mid`, summed | `proxy` | Estimated from CBC size bands |
| Sector counts (Table 2) | see Table 2 | `core_municipality_sector.csv` | `reference_count`, `cross_check_count` | `observed_niagara` | NEI 2025; CBC January 2026 |
| CBC sector shares (Table 2) | see Table 2 | `cbc_municipality_sector.csv` | `sector_share_of_employer_businesses` | `observed_niagara` | CBC, January 2026 |
| NEI sector shares (Table 2) | see Table 2 | `core_municipality_sector.csv` | `share_of_businesses_pct` | `observed_niagara` | NEI, 2025 |
| Unclassified CBC businesses | 772 | `core_municipality_sector.csv` | `cross_check_count`, `UNCLASSIFIED` | `observed_niagara` | CBC, January 2026 |
| Top four CBC sectors | 6,582; 45.7% | `core_municipality_sector.csv` | Sum of four `cross_check_count` values; denominator 14,395 | `observed_niagara` | CBC, January 2026 |
| Top six CBC sectors | 9,008; 62.6% | `core_municipality_sector.csv` | Sum of six `cross_check_count` values; denominator 14,395 | `observed_niagara` | CBC, January 2026 |
| NEI top three sectors | 51.1% | `core_municipality_sector.csv` | `top3_sector_share_pct`, Niagara row | `observed_niagara` | NEI, 2025 |
| CBC top three sectors | 36.9% | `core_municipality_sector.csv` | Sum of three `cross_check_count` values; denominator 14,395 | `observed_niagara` | CBC, January 2026 |
| Size-band counts (Table 3) | see Table 3 | `core_municipality_sector_size_band.csv` | `nei_count`, `cbc_count` | `observed_niagara` | NEI 2025; CBC January 2026 |
| Micro share (1 to 4 employees) | 53.1% | `cbc_municipality_sector.csv` | `micro_business_share_1_4` | `observed_niagara` | CBC, January 2026 |
| Small share (1 to 99 employees) | 98.1% | `cbc_municipality_sector.csv` | `small_business_share_1_99` | `observed_niagara` | CBC, January 2026 |
| Concentration by municipality (Table 4) | see Table 4 | `core_municipality_sector.csv` | `top3_sector_share_pct`, `n_sectors_under_10` | `observed_niagara` | NEI, 2025 |
| Sectors where CBC is much higher (8) and NEI is much higher (1) | 8; 1 | `core_municipality_sector.csv` | `gap_flag`, Niagara rows | `observed_niagara` | NEI 2025; CBC January 2026 |
| Estimated jobs low, midpoint, high | 135,599; 212,090.5; 288,582 | `core_municipality_sector.csv` | `jobs_low`, `jobs_mid`, `jobs_high`, summed | `proxy` | Estimated from CBC size bands |
| Open-ended cells | 20 | `core_municipality_sector.csv` | `jobs_high_open` | `proxy` | 500+ band has no maximum |