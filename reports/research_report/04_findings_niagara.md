# Findings: The Niagara Business Landscape

## How many businesses

This section describes the business landscape across Niagara Region to establish an evidence-based foundation for the Niagara Succession Signal project. It examines business counts, municipal distribution, industry sectors, employment-size bands, source differences and estimated employment.

The analysis uses National Establishment Information (NEI) data and Canadian Business Counts (CBC). The North American Industry Classification System (NAICS) groups businesses by industry. A sector is a broader industry grouping, while a size band groups businesses by employment size. A proxy is an indirect measure of something the available data do not measure directly.

**Finding.** The two sources report different business populations and must not be treated as interchangeable.

The NEI layer records **9,759 operating businesses in Niagara for 2025** (`observed_niagara`). CBC records **14,395 employer businesses for the January 2026 reference period** (`observed_niagara`). These figures come from different sources and describe different populations. NEI includes operating records of different sizes, while CBC counts employer businesses with at least one employee.

The core reconciliation compares 9,098 NEI records with a reported size band against the 14,395 CBC employer businesses. The difference is −5,297, calculated as sized NEI records minus CBC businesses. Another 661 NEI records have no reported size band and are retained separately. Therefore, the 9,098 comparison count is not the total number of NEI operating businesses.

The municipality–sector comparison contains 245 cells: 218 represented in both sources, four represented only in NEI and 23 represented only in CBC. The reconciliation flags 83 cells as similar, 82 as `cbc_much_higher`, 46 as `small_count`, 27 as `one_source_only` and seven as `nei_much_higher`.

These figures describe differences between the sources. They do not establish which source is correct, identify businesses missing from either source, or show that a business has closed.

**Evidence:** `observed_niagara`. Sources: `core_municipality_sector.csv` and `core_reconciliation_summary.csv`. NEI reference year: 2025. CBC layer reference period: January 2026; the discrepancy with the source table title remains **TO CONFIRM**.

## Where they are: municipalities

**Finding.** St. Catharines and Niagara Falls have the largest counts in both datasets among the 12 municipalities. The figures below describe source-specific business counts, not municipal succession risk.

### Table 1. Business counts and estimated employment by municipality

| Municipality        | NEI operating businesses | CBC employer businesses | Estimated jobs midpoint |
| ------------------- | -----------------------: | ----------------------: | ----------------------: |
| St. Catharines      |                    3,204 |                   4,021 |                61,876.0 |
| Niagara Falls       |                    2,147 |                   2,725 |                45,800.0 |
| Welland             |                      916 |                   1,256 |                17,628.0 |
| Lincoln             |                      510 |                   1,110 |                16,867.0 |
| Niagara-on-the-Lake |                      537 |                   1,027 |                17,450.5 |
| Grimsby             |                      436 |                     814 |                 9,440.0 |
| Fort Erie           |                      582 |                     810 |                11,416.5 |
| Pelham              |                      313 |                     686 |                 6,169.5 |
| Thorold             |                      498 |                     683 |                10,646.5 |
| West Lincoln        |                      184 |                     544 |                 5,679.5 |
| Port Colborne       |                      364 |                     499 |                 7,506.0 |
| Wainfleet           |                       68 |                     220 |                 1,611.0 |

**Source:** `core_municipality_sector.csv`, summing sector rows within each municipality. NEI and CBC counts are `observed_niagara`; estimated job midpoints are `proxy`. NEI figures describe 2025 operating records. CBC figures use the layer's January 2026 reference period, subject to the unresolved source-title discrepancy.

These counts establish the distribution of the two source populations across Niagara. Their differences may reflect both actual business distributions and differences in source coverage and definitions. They should not be used alone to rank municipalities by succession exposure.

**Contribution to the project:** The municipal distribution provides geographic context for subsequent analysis. It does not establish which businesses or municipalities face succession challenges.

## What they do: sectors

**Finding.** Retail trade, Construction, Health care and social assistance, and Other services (except public administration) have the largest CBC employer-business counts among the classified sectors shown.

### Table 2. Largest sectors by CBC employer-business count

| Sector                                          | CBC employer businesses | Share of all CBC employer businesses |
| ----------------------------------------------- | ----------------------: | -----------------------------------: |
| Retail trade                                    |                   1,873 |                                13.0% |
| Construction                                    |                   1,825 |                                12.7% |
| Health care and social assistance               |                   1,618 |                                11.2% |
| Other services (except public administration)   |                   1,266 |                                 8.8% |
| Professional, scientific and technical services |                   1,237 |                                 8.6% |
| Accommodation and food services                 |                   1,189 |                                 8.3% |

**Source:** `core_municipality_sector.csv` for counts and `cbc_municipality_sector.csv` for sector shares. Evidence label: `observed_niagara`. CBC layer reference period: January 2026, with the source-title discrepancy marked **TO CONFIRM**. Percentages use the total of 14,395 CBC employer businesses, including unclassified businesses.

The CBC total includes 772 unclassified businesses. Subtracting these leaves 13,623 classified businesses. The four largest sectors contain 6,582 businesses, equivalent to **45.7% of all CBC employer businesses**. The six largest contain 9,008, equivalent to **62.6% of all CBC employer businesses**. These percentages use the full CBC total as the denominator, consistent with Table 2.

The core table also reports an NEI-based top-three sector concentration of 51.1%. This measure uses NEI reference counts and identifies Retail trade, Accommodation and food services, and Other services (except public administration) as the top three sectors. By contrast, the three largest CBC sectors are Retail trade, Construction, and Health care and social assistance, whose shares total 36.9%.

The NEI and CBC concentration measures use different source populations and denominators. They must not be presented as directly comparable measures of the same population.

Sector rankings describe industry distribution; they do not establish owner age, retirement intentions, business closure, or succession risk.

**Contribution to the project:** These sector patterns identify areas for further examination, including the later analysis of succession context. They do not independently establish sector-level succession exposure.

## How big they are: size bands

A size band groups businesses according to the number of employees. The comparison below shows how the two sources distribute their reported counts across employment-size categories.

### Table 3. Business counts by employment-size band

| Employment-size band                         | NEI businesses with reported size | CBC employer businesses |
| -------------------------------------------- | --------------------------------: | ----------------------: |
| 1–4 employees                                |                             3,550 |                   7,639 |
| 5–99 employees                               |                             5,268 |                   6,482 |
| 100–499 employees                            |                               245 |                     252 |
| 500+ employees                               |                                35 |                      22 |
| **Total with reported NEI size / CBC total** |                         **9,098** |              **14,395** |

**Source:** `core_reconciliation_summary.csv`. Evidence label: `observed_niagara`. NEI figures represent records with a reported size band; CBC figures represent employer businesses. The totals refer to different source populations and are not interchangeable.

The largest reported NEI size group is the 5–99 employee band, with 5,268 records. In CBC, the 1–4 employee band contains 7,639 employer businesses. These patterns describe the reported size distributions; they do not show the age of business owners or whether businesses are likely to transfer ownership.

The 500+ employee band is open-ended. This limits the precision of employment estimates derived from size bands, particularly for businesses in that category. The reported counts should not be used to infer exact employment totals.

## Concentration

Business activity is concentrated in a subset of sectors, but the measured concentration depends on which source is used.

For CBC, the three largest sectors are Retail trade, Construction, and Health care and social assistance. Together, their reported counts total 5,316, or **36.9% of all 14,395 CBC employer businesses**. The six sectors in Table 2 total 9,008, or 62.6% of the CBC total.

For NEI, the layer reports that the top three sectors account for 51.1% of NEI reference counts. This is a separate measure based on the NEI population.

**Evidence:** `observed_niagara`. Source: `core_municipality_sector.csv` for NEI concentration and CBC counts; `cbc_municipality_sector.csv` for CBC sector shares. CBC reference period recorded in the layer: January 2026, **TO CONFIRM** against the source table title.

These measures describe industry concentration, not risk. The layer contains no succession-risk scores, and concentration alone does not establish that a sector or municipality is more likely to experience succession difficulties.

## Where the two sources agree and differ

**Finding.** The size and direction of the differences vary by sector.

The core table reports 314 NEI reference businesses and 1,825 CBC employer businesses in Construction. For Agriculture, it reports 126 NEI reference businesses and 465 CBC employer businesses. These are source-specific counts, not estimates of businesses missing from NEI.

CBC counts are also substantially higher in several other sectors, including Transportation and warehousing, Professional, scientific and technical services, and Administrative and support services. NEI counts are higher in Public administration, among other sectors.

One possible explanation is that the sources capture different kinds of businesses and establishments. For example, businesses without a public-facing location may be represented differently across sources. This is a hypothesis, not a demonstrated cause. Differences in classification, coverage, business definitions, and reference periods may also affect comparisons.

Cells with fewer than 10 businesses are flagged `small_count` and are not interpreted as stable evidence of a meaningful difference. Missing and suppressed values remain missing; they must not be converted to zero. Where quality flag E applies, results must be shown with a **use with caution** note.

The layer's reconciliation flags describe differences in counts, not business outcomes. Neither the source gap nor the difference between business populations establishes a closure, a succession event, or a cause of business exit.

**Contribution to the project:** The findings identify source differences requiring careful interpretation and possible validation. They do not establish a definitive count of all businesses in Niagara.

## Estimated jobs

Estimated employment is a **proxy**: it is derived from CBC employer-business size bands, not directly observed job totals. It covers employer businesses represented by CBC size-band data and should not be treated as a count of self-employed people or owners without employees.

### Table 4. Estimated employment across the 12 Niagara municipalities

| Measure           | Estimated jobs |
| ----------------- | -------------: |
| Lower estimate    |        135,599 |
| Midpoint estimate |      212,090.5 |
| Upper estimate    |        288,582 |

**Source:** `core_municipality_sector.csv`, summing `jobs_low`, `jobs_mid`, and `jobs_high` across the 12 municipality rows. Evidence label: `proxy`. These are assumption-based estimates, not observed employment totals.

The estimates depend on the employment-size assumptions used in the layer. The 500+ employee band has no upper limit. For the 20 municipality–sector cells flagged by `jobs_high_open`, the value in `jobs_high` is not a true maximum; it is a floor based on the minimum of that open-ended band. Differences in part-time and seasonal employment within size bands also cannot be fully represented by these estimates.

The midpoint of 212,090.5 should therefore be read as an approximate indicator of employment scale represented by the CBC employer-business data, not as an exact number of jobs in Niagara. It must not be described as the observed number of people employed by small businesses.

## What this section does not show

These findings describe source-specific business counts, municipal and sector distributions, employment-size bands, and estimated employment. They do not establish which businesses are at risk of succession, whether owners intend to retire, whether a business will close, or whether a sale or transfer will occur.

Census population age is not business-owner age. Self-employment is not equivalent to business ownership. A source discrepancy does not establish that a business is missing, closed, or undergoing succession. No succession-risk ranking should be inferred from these descriptive findings.

The CBC source table title reportedly refers to June 2026, while the layer records a January 2026 reference period. **TO CONFIRM:** verify the correct period against the original source documentation before finalising the report. Until resolved, this section uses the layer's recorded period and does not present the data as a time series.

These findings should be read alongside `05_findings_succession_context.md` and `06_limitations.md`. All figures should be interpreted in light of source definitions, reference periods, small-cell handling, and the assumptions used to estimate employment.

## Number Trace

| Report figure                                                                         | Source file                                                          | Measure or column                                                                    | Evidence label     | Source period / interpretation                                              |
| ------------------------------------------------------------------------------------- | -------------------------------------------------------------------- | ------------------------------------------------------------------------------------ | ------------------ | --------------------------------------------------------------------------- |
| 9,759 NEI operating businesses                                                        | `core_municipality_sector.csv`                                       | `reference_count`, Niagara total                                                     | `observed_niagara` | NEI operating records, 2025; includes records without a reported size band  |
| 14,395 CBC employer businesses                                                        | `core_municipality_sector.csv`                                       | `cross_check_count` / `cbc_count`                                                    | `observed_niagara` | CBC layer reference period 2026-01; source-title discrepancy **TO CONFIRM** |
| 9,098 sized NEI records                                                               | `core_reconciliation_summary.csv`                                    | `nei_count`, overall summary                                                         | `observed_niagara` | NEI records with a reported size band                                       |
| 661 NEI records without a size band                                                   | `core_reconciliation_summary.csv`                                    | `nei_count_no_size_band`                                                             | `observed_niagara` | Retained separately; not treated as sized records                           |
| −5,297 reconciliation difference                                                      | `core_reconciliation_summary.csv`                                    | `difference`                                                                         | `observed_niagara` | Sized NEI count minus CBC count                                             |
| 218 both; 4 NEI only; 23 CBC only                                                     | `core_reconciliation_summary.csv`                                    | `cells_both`, `cells_nei_only`, `cells_cbc_only`                                     | `observed_niagara` | Municipality–sector comparison                                              |
| 83 similar; 82 CBC much higher; 46 small count; 27 one source only; 7 NEI much higher | `core_municipality_sector.csv`                                       | `gap_flag`                                                                           | `observed_niagara` | Municipality–sector reconciliation flags                                    |
| Municipality counts in Table 1                                                        | `core_municipality_sector.csv`                                       | `reference_count`, `cbc_count`                                                       | `observed_niagara` | Sector rows summed within each municipality                                 |
| Municipality job midpoints in Table 1                                                 | `core_municipality_sector.csv`                                       | `jobs_mid`                                                                           | `proxy`            | Estimated from CBC employer-business size bands                             |
| Sector counts in Table 2                                                              | `core_municipality_sector.csv`                                       | `cbc_count`                                                                          | `observed_niagara` | CBC employer-business counts; layer period 2026-01, **TO CONFIRM**          |
| 772 unclassified; 13,623 classified                                                   | `core_municipality_sector.csv`; `cbc_municipality_sector.csv`        | `cbc_count`; `sector_share_of_employer_businesses`                                   | `observed_niagara` | Classified count calculated as 14,395 minus 772                             |
| 6,582 and 45.7% for the top four sectors                                              | `core_municipality_sector.csv`                                       | Sum of four sector `cbc_count` values; denominator 14,395                            | `observed_niagara` | Derived calculation using all CBC employer businesses as denominator        |
| 9,008 and 62.6% for the top six sectors                                               | `core_municipality_sector.csv`                                       | Sum of six sector `cbc_count` values; denominator 14,395                             | `observed_niagara` | Derived calculation using all CBC employer businesses as denominator        |
| CBC sector shares in Table 2                                                          | `cbc_municipality_sector.csv`                                        | `sector_share_of_employer_businesses`                                                | `observed_niagara` | CBC layer reference period 2026-01, **TO CONFIRM**                          |
| 51.1% NEI top-three concentration                                                     | `core_municipality_sector.csv`                                       | `top3_sector_share_pct`                                                              | `observed_niagara` | Based on NEI reference counts, not CBC counts                               |
| 5,316 and 36.9% CBC top-three concentration                                           | `core_municipality_sector.csv`; `cbc_municipality_sector.csv`        | Sum of Retail, Construction, and Health care and social assistance counts and shares | `observed_niagara` | CBC top-three share uses 14,395 employer businesses as denominator          |
| Size-band counts in Table 3                                                           | `core_reconciliation_summary.csv`                                    | `nei_count`, `cbc_count`, size-band summary                                          | `observed_niagara` | NEI records with reported size versus CBC employer businesses               |
| 135,599 lower; 212,090.5 midpoint; 288,582 upper                                      | `core_municipality_sector.csv`                                       | `jobs_low`, `jobs_mid`, `jobs_high`                                                  | `proxy`            | Sum across the 12 municipality rows; estimates, not observed jobs           |
| 20 open-ended employment cells                                                        | `core_municipality_sector.csv`                                       | `jobs_high_open`                                                                     | `proxy`            | Municipality–sector cells affected by the open-ended 500+ employee band     |
| January 2026 layer period; June 2026 source-title discrepancy                         | `core_municipality_sector.csv` and original CBC source documentation | `ref_period` and source table title                                                  | `context`          | **TO CONFIRM** against original source documentation                        |
