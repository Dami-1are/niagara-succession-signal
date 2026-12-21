# Niagara Local Economy Impact Analysis

## 1. Scope and purpose

This report examines the structure of Niagara's local economy using business-count data, sector distribution, municipal composition and estimated employment associated with employer businesses.

The purpose is to describe the potential economic context of business succession and identify areas where further investigation or early engagement may be useful.

The analysis addresses five impact questions:

1. What jobs are associated with the employer businesses represented in the data?
2. How concentrated are businesses across sectors?
3. How does business composition differ across Niagara municipalities?
4. What potential knock-on effects could follow business disruption?
5. Which business segments may warrant further investigation or early intervention?

This analysis does not predict which businesses will close, which owners intend to retire, or which businesses will experience succession difficulties.

## 2. Scope, sources and evidence labels

The analysis uses the processed data layers in `data/processed/layer/`.

### 2.1 Evidence labels

| Evidence label | Meaning |
|---|---|
| `observed_niagara` | A count or measure observed in the Niagara dataset. |
| `proxy` | An indirect or assumption-based measure used because the required concept is not directly measured. |
| `context` | Background information that provides context but does not directly measure business succession. |
| `benchmark_not_niagara` | An external Ontario or Canadian benchmark that must not be presented as a Niagara-specific finding. |

**Source:** Project reporting standards (`reports/research_report/REPORT_STANDARDS.md`).

### 2.2 Main data sources

| Measure | Source file and column | Source | Period | Evidence label | Interpretation |
|---|---|---|---|---|---|
| NEI operating businesses | `core_municipality_sector.csv`: `reference_count` | NEI | 2025 | `observed_niagara` | Listed operating businesses in Niagara. |
| CBC employer businesses | `core_municipality_sector.csv`: `cbc_count` | Statistics Canada CBC | 2026-01 in the processed layer | `observed_niagara` | Employer businesses represented in the CBC data. |
| Sector distribution | `core_municipality_sector.csv`: `share_of_businesses_pct` | NEI | 2025 | `observed_niagara` | Distribution of listed businesses across sectors. |
| CBC sector distribution | `core_municipality_sector.csv`: `cbc_count` | Statistics Canada CBC | 2026-01 in the processed layer | `observed_niagara` | Employer-business counts by sector. |
| Estimated employment | `core_municipality_sector.csv`: `jobs_low`, `jobs_mid`, `jobs_high` | CBC employee size bands | 2026-01 in the processed layer | `proxy` | Estimated jobs associated with employer businesses. |
| Municipal business counts | `core_municipality_sector.csv`: `reference_count` | NEI | 2025 | `observed_niagara` | Listed operating businesses by municipality. |
| Municipal sector concentration | `core_municipality_sector.csv`: `top3_sector_share_pct` | NEI | 2025 | `observed_niagara` | Share represented by the three largest sectors in each municipality. |
| Municipal estimated employment | `core_municipality_sector.csv`: `geography_total_jobs_mid` | CBC employee size bands | 2026-01 in the processed layer | `proxy` | Estimated midpoint employment associated with employer businesses in each municipality. |
| Population age context | `context_census_age_municipality.csv`: `value` | Statistics Canada Census | 2016 | `context` | Population age patterns; not business-owner age. |
| Self-employment context | `context_selfemployment_niagara.csv`: `value` | Statistics Canada Census | 2021 | `context` | Labour-market context; self-employment is not equivalent to business ownership. |
| NEI turnover proxy | `nei_turnover_proxy.csv`: `value`, `measure` | NEI | 2022–2023 | `proxy` | Changes in NEI listings; not a direct measure of business closures or succession. |

**Source:** Processed analytical layer (`data/processed/layer/`), see `references/DATA_LICENSES.md` for source attributions.

**Important source distinction:** NEI and CBC measure different business populations. NEI records listed operating businesses, while CBC records employer businesses. Their totals must remain separate. They must not be added, averaged, subtracted or treated as interchangeable.

## 3. Sectoral concentration

### 3.1 NEI sector concentration

The NEI layer records **9,759 listed operating businesses** in Niagara for 2025.

The three largest sectors by NEI reference count are:

| Sector | NEI business count |
|---|---:|
| Retail trade | 2,134 |
| Accommodation and food services | 1,542 |
| Other services | 1,312 |

**Source:** `core_municipality_sector.csv`, columns `reference_count` and `top3_sector_share_pct`.

Together, these three sectors account for approximately **51.1%** of listed NEI businesses.

This indicates that a substantial share of the listed businesses is concentrated in a relatively small number of sectors.

**Source:** `core_municipality_sector.csv`, columns `reference_count` and `top3_sector_share_pct`.
**Period:** 2025.
**Evidence label:** `observed_niagara` - observed Niagara business data.

### 3.2 CBC sector concentration

The CBC layer records **14,395 employer businesses**. Of these, 13,623 are classified by sector, while 772 are unclassified.

The three largest classified CBC sectors are:

| Sector | CBC employer businesses |
|---|---:|
| Retail trade | 1,873 |
| Construction | 1,825 |
| Health care and social assistance | 1,618 |

**Source:** `cbc_municipality_sector.csv` and `core_municipality_sector.csv`, CBC business counts.

Together, these account for approximately **36.9% of all 14,395 CBC employer businesses**, including unclassified businesses.

Looking only at classified CBC businesses, the four largest sectors account for 6,582 businesses, or approximately 48.3% of the 13,623 classified businesses. The six largest sectors account for 9,008 businesses, or approximately 66.1% of classified businesses.

**Source:** `cbc_municipality_sector.csv` and `core_municipality_sector.csv`, CBC business counts.
**Period:** 2026-01 in the processed layer.
**Evidence label:** `observed_niagara`.

### 3.3 Comparing the two sources

The NEI and CBC concentration figures should be interpreted independently because the two sources cover different business populations.

The NEI top-three sectors are Retail, Accommodation and food services, and Other services. The CBC top-three sectors are Retail, Construction, and Health care and social assistance.

Retail appears among the largest sectors in both sources. However, the differences in sector rankings and concentration should not be interpreted as evidence that one source is missing businesses or that a particular sector has greater succession risk.

The figures describe the composition of the respective datasets, not the likelihood of business failure or ownership-transfer difficulty.

## 4. Municipal business composition and dependence

Business distribution differs across Niagara's 12 municipalities.

The NEI municipal counts and top-three sector shares provide a way to describe how listed businesses are distributed geographically and across sectors.

### Table 1. Municipal business counts, estimated employment and sector concentration

| Municipality | NEI listed businesses | Estimated jobs midpoint | Top-three sector share |
|---|---:|---:|---:|
| St. Catharines | 3,204 | 61,876.0 | 51.59% |
| Niagara Falls | 2,147 | 45,800.0 | 58.97% |
| Welland | 916 | 17,628.0 | 54.04% |
| Fort Erie | 582 | 11,416.5 | 54.64% |
| Niagara-on-the-Lake | 537 | 17,451 | 50.84% |
| Lincoln | 510 | 16,867.0 | 47.84% |
| Thorold | 498 | 10,646.5 | 42.97% |
| Grimsby | 436 | 9,440.0 | 47.71% |
| Port Colborne | 364 | 7,506.0 | 56.59% |
| Pelham | 313 | 6,169.5 | 49.52% |
| West Lincoln | 184 | 5,679.5 | 45.65% |
| Wainfleet | 68 | 1,611.0 | 39.71% |

**Source:** `core_municipality_sector.csv`, columns `geography_total_businesses`, `geography_total_jobs_mid` and `top3_sector_share_pct`, using municipality-level records.
**Period:** NEI 2025; CBC 2026-01 in the processed layer.
**Evidence labels:** `observed_niagara` for NEI business counts and sector concentration; `proxy` for estimated jobs.

St. Catharines has the largest NEI listed-business count and the highest estimated employment midpoint in the table. Niagara Falls has the highest top-three sector concentration at approximately 59.0%, while Wainfleet has the lowest at approximately 39.7%.

These differences describe municipal business composition. They do not establish that one municipality is more vulnerable to succession problems than another.

### 4.1 Municipal dependence and sector composition

A municipality with a larger share of businesses concentrated in a few sectors may have a different economic structure from one with a more distributed sector composition.

The top-three sector share is useful for describing this concentration. However, it does not independently measure economic dependence, business-owner age, succession readiness or the likelihood of business closure.

Municipal sector reliance should therefore be discussed in terms of business composition rather than as a succession-risk score.

**Data limitation: owner-operated sector reliance:** The available data do not establish the proportion of businesses that are owner-operated in each municipality. No owner-operated reliance measure or municipal ranking is produced. Top-three sector concentration is not used as a substitute.

**Proxy interpretation:** Top-three sector concentration is a measure of how listed businesses are distributed across sectors. It is not a direct measure of economic vulnerability or succession risk.

## 5. Jobs associated with employer businesses

The CBC employee size bands provide a basis for estimating the number of jobs associated with employer businesses in Niagara.

The estimates are derived from employee-size categories. They are not observed employment counts.

### Table 2. Estimated jobs associated with Niagara employer businesses

| Measure | Estimated jobs |
|---|---:|
| Lower estimate | 135,599 |
| Midpoint estimate | 212,091 |
| Upper estimate | 288,582 |

**Source:** `core_municipality_sector.csv`, sum of `jobs_low`, `jobs_mid` and `jobs_high` across Niagara municipality-sector records.
**Period:** 2026-01 in the processed layer.
**Evidence label:** `proxy`.

**Proxy interpretation:** These are estimated jobs associated with employer businesses, derived from CBC employee size bands. They are not observed employment counts and do not represent jobs that would necessarily be lost through a business closure or failed succession.

### 5.1 Employment-size limitations

The CBC 500+ employee category is open-ended. Consequently, the reported upper estimate is a floor for businesses in that category rather than a true maximum.

The layer identifies 20 municipality-sector cells affected by this open-ended employment band.

The estimates also do not treat self-employed individuals or owners without employees as equivalent to employer-business employment.

The midpoint is therefore best understood as a broad indicator of the scale of employment represented by the CBC employer-business data.

The employment estimates are calculated from Canadian Business Counts (CBC) employee-size bands. For each band, the business count is multiplied by the minimum employee count to produce the low estimate, the band midpoint to produce the central estimate, and the maximum employee count to produce the high estimate. The midpoint is calculated as (minimum + maximum) / 2. The open-ended 500+ band uses 500 for all three estimates because it has no published maximum. Consequently, the high estimate is a floor rather than a true upper limit wherever this band applies.

The spread between the low and high estimates reflects the different employee counts represented by each size band's lower and upper boundaries. These figures are assumption-based proxies, not observed employment.

### 5.2 Scenario B: Ten-year business-count what-if

Scenario B applies external succession-related benchmark shares to the observed Niagara CBC employer-business count. It is a hypothetical business-count scenario, not an estimate of jobs, business closures or Niagara owners' actual succession intentions.

The calculation uses a base of 14,121 CBC employer businesses in size bands 1-4 and 5-99. The low and high scenarios apply different external benchmark shares, while the central scenario uses the midpoint of those shares.

| Scenario period | Low | Central | High |
|---|---:|---:|---:|
| 10-year what-if business count | 2,668.9 | 6,700.4 | 10,732.0 |

**Source:** `models/outputs/scenario_niagara_5to10yr_whatif.csv`; CBC employer-business counts from Statistics Canada Table 33-10-1176-01; Ontario low benchmark from Table 33-10-1196-01; Canada high benchmark from the CFIB Succession Tsunami 2022.

**Period:** 10-year what-if scenario; CBC base period recorded as 2026-01 in the processed layer.

**Evidence label:** `benchmark_not_niagara` - external benchmark shares applied to an observed Niagara business count.

The low scenario uses the Ontario benchmark share of 18.9%, while the high scenario uses the Canada CFIB benchmark share of 76.0%. The central share of 47.45% is simply the midpoint of these two percentages and has no independent empirical meaning. Neither benchmark represents a measured Niagara succession rate. The results should therefore be interpreted as a what-if range, not a prediction or an estimate of Niagara owners' intentions.

**Jobs range not calculated.** A jobs translation of the Scenario B range was planned but has not been calculated. The Scenario B total uses a base of size bands 1-4 and 5-99 only, the sector rows use all CBC size bands, and the top CBC size band (500+) is open-ended, so any conversion to jobs would rest on an unstated assumption. Scenario B is therefore reported as a business-count range only.

## 6. Municipal vulnerability

Municipal vulnerability is considered here through differences in business composition and sector concentration.

The available data support describing how heavily a municipality's listed businesses are represented in a small number of sectors. They do not support assigning a definitive vulnerability ranking.

For example, Niagara Falls has a higher top-three sector share than St. Catharines, while Wainfleet has a lower top-three sector share. These figures describe differences in sector composition, not differences in the probability of business failure.

Population age and self-employment context may provide additional background, but neither establishes the age of business owners or their intentions regarding ownership transfer.

The available sources do not currently establish municipal owner-operated sector reliance. Census self-employment is contextual evidence only and cannot be treated as a direct count of owner-operated businesses. No municipal owner-operated reliance ranking is therefore reported.

**Reporting decision:** Describe municipal reliance and composition without assigning risk scores or declaring a municipality the most vulnerable.

**Evidence label:** `observed_niagara` for business composition and `context` for demographic and labour-market background.

## 7. Potential knock-on effects

Business disruption can have consequences beyond the business itself. Depending on the sector and local context, possible connections may include:

- Changes in employment and household income.
- Reduced demand for suppliers and service providers.
- Changes in local purchasing and spending.
- Effects on customers and businesses that depend on particular services.
- Changes in the availability of services within a municipality.

These are possible economic connections, not quantified effects established by the current data.

The available layer does not provide a validated economic multiplier or a direct measure of indirect and induced employment effects.

**Reporting decision:** Keep knock-on effects qualitative. Do not calculate or invent a multiplier. Any quantified effects would require an appropriate external source and an agreed methodology.

## 8. Segments where early intervention may have greatest impact

The available evidence can help identify business segments and municipal contexts that may warrant further investigation or engagement.

Potential areas for further attention include:

1. **Sectors with larger business counts:** Retail, construction, health care and social assistance, accommodation and food services, and other services are represented prominently in the respective source datasets.
2. **Sectors associated with higher estimated employment:** CBC size-band estimates can help identify business segments associated with larger employment ranges.
3. **Municipalities with concentrated sector composition:** Differences in top-three sector shares may help guide further local research and engagement.
4. **Businesses represented in employer-size categories:** Employment estimates can help describe the scale of employment associated with different business types.

These are candidate areas for further investigation, not proven intervention priorities.

The data do not establish which segment will generate the greatest return from intervention or which businesses are most likely to experience succession difficulties.

**Reporting decision:** Present potential areas for further engagement or investigation, not a definitive intervention ranking or return-on-investment estimate.

## 9. Limitations and what this analysis cannot say

The following limitations apply to the interpretation of all findings.

1. NEI and CBC represent different business populations and reference periods. Their totals must remain separate.
2. CBC job estimates are derived from employee-size bands and are not observed employment counts.
3. The CBC 500+ employee category is open-ended; its upper estimate is a floor rather than a true maximum.
4. Census population age does not establish business-owner age.
5. Self-employment does not establish business ownership.
6. NEI closed or vacant records do not necessarily represent business closures.
7. Business exits are not necessarily succession failures.
8. Ontario and Canadian succession-intention benchmarks must not be presented as Niagara findings.
9. Cells containing fewer than 10 businesses must not be interpreted as stable evidence.
10. The analysis must preserve quality flags and report uncertain or suppressed values with caution.
11. No validated economic multiplier is available in the current layer for quantifying knock-on effects.
12. The current analysis does not establish the number of businesses that will fail to transfer ownership.

### What this analysis cannot say

This analysis cannot establish:

- How many Niagara business owners intend to retire.
- How many businesses will close or fail to transfer ownership.
- How many jobs would actually be lost through succession failure.
- Which municipality has the highest succession risk.
- Which sector is most likely to experience succession failure.
- The quantified indirect or induced economic effects of a business closure.
- Which intervention will produce the greatest return.

The findings should be interpreted as evidence about business composition, sector distribution and estimated employment context, not as predictions of succession outcomes.

## 10. Scope decisions and source verification

| Item | Decision or evidence | Status |
|---|---|---|
| Owner-operated sector reliance | Excluded because an agreed definition and supporting aggregate municipal data are unavailable. Top-three sector concentration is not a substitute. | OUT OF SCOPE |
| Estimated jobs wording | Use "estimated jobs associated with employer businesses". These are CBC size-band proxies, not observed employment or jobs exposed to succession failure. | CONFIRMED |
| Scenario B ten-year business-count what-if | Low: 2,668.9; central: 6,700.4; high: 10,732.0, applied to a base of 14,121 CBC employer businesses. | VERIFIED |
| Scenario range drivers | Low and high values use external Ontario and Canadian benchmarks. The central value is their arithmetic midpoint, not an independent empirical estimate. | DOCUMENTED |
| Economic multiplier | No multiplier is applied. Potential knock-on effects remain qualitative because the available layer does not establish indirect or induced effects. | NOT APPLIED |
| Intervention criteria | No intervention ranking or return-on-investment estimate is produced. Candidate areas are presented for further investigation only. | SCOPE LIMIT |
| CBC reference period | Raw data and metadata both record January 2026 (`2026-01`). The cube title identifies the release as June 2026; the difference is not explained in the downloaded documentation. | VERIFIED WITH CAVEAT |
| Figure identifiers | Use existing identifiers in `FIGURE_REGISTER.md`. No new figure identifiers are introduced. | EXISTING REGISTER |

**Source:** Project decisions and verification records (`docs/week10_review_gate/REVIEW_RECORD.md`, `models/outputs/scenario_niagara_5to10yr_whatif.csv`, `visuals/FIGURE_REGISTER.md`).

### CBC reference-period note

The downloaded Statistics Canada table 33-10-1176-01 contains a single reference period: January 2026 (`2026-01`). This is confirmed by the raw CSV and the metadata fields `Start Reference Period` and `End Reference Period`, both of which record January 1, 2026.

The metadata cube title describes the dataset as June 2026. The downloaded documentation does not explain the difference between the cube title and the underlying reference period.

Accordingly, this report uses January 2026 as the CBC data reference period, consistent with the raw data and processed layer. The June 2026 cube-title designation is retained as a source-documentation caveat and is not interpreted as the data reference period.
## 11. Overall conclusion

The current data layers provide a basis for describing the structure and distribution of listed businesses across Niagara, comparing NEI and CBC business counts as separate source populations, and estimating employment associated with CBC employer-business size bands.

The findings show differences in sector concentration across the two sources and across Niagara municipalities. They also provide an employment estimate that can support further scenario analysis using a separate ten-year business-count what-if based on external benchmark shares.

However, the available evidence does not establish which businesses will experience succession difficulties, how many owners intend to retire, how many jobs would be lost through succession failure, or which municipality is most vulnerable.

The analysis should therefore be used to guide further investigation, stakeholder engagement and evidence-based planning rather than to make definitive predictions about business closures or succession outcomes.

## 12. Ten-number verification

The following values were checked against the processed analytical layer.

| # | Metric | Verified value | Evidence |
|---|---|---:|---|
| 1 | NEI listed operating businesses | 9,759 | observed_niagara |
| 2 | CBC employer businesses | 14,395 | observed_niagara |
| 3 | CBC classified businesses | 13,623 | observed_niagara |
| 4 | CBC unclassified businesses | 772 | observed_niagara |
| 5 | NEI top-three sector concentration | 51.11% | observed_niagara |
| 6 | CBC top-three sector concentration | 36.93% | observed_niagara |
| 7 | Estimated jobs lower bound | 135,599 | proxy |
| 8 | Estimated jobs midpoint | 212,091 | proxy |
| 9 | Estimated jobs upper estimate | 288,582 | proxy |
| 10 | Municipal open-ended employment cells | 20 | proxy limitation |

**Source:** `data/processed/layer/core_municipality_sector.csv`, supported by the processed NEI and CBC layer files.

**Period:** NEI 2025; CBC January 2026 (`2026-01`) as recorded in the processed layer.

**Verification note:** NEI and CBC business populations remain separate. Employment figures are estimates derived from CBC employee-size bands, not observed employment. The 500+ employee category is open-ended, so the upper employment estimate is a floor rather than a confirmed maximum.
