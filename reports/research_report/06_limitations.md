# Limitations, Known Gaps and Uncertainty

**Author:** Precious Ubanwa  
**Date:** 2026-10-28  
**Status:** in review

## 1. Purpose and overall limitation

This section explains what the Niagara Succession Signal data can and cannot establish. The project brings together Niagara business counts, demographic context, self-employment data and external succession benchmarks. These sources provide useful context about the local business landscape, but they do not directly measure which Niagara businesses are likely to experience a succession problem.

Four important gaps remain:

1. There is no confirmed direct Niagara measure of owners’ retirement intentions, succession plans or successor availability in the current data layer.
2. There are no municipal entry and exit data. Entry and exit rates exist only for Ontario, and no source says why a business left.
3. Exact employment is not available for Niagara businesses. Jobs are estimated from size bands (low, midpoint and high) and are proxies.
4. Population age and business age do not establish the age of a business owner.

Terms used in this section: a value is suppressed when Statistics Canada withholds it as too unreliable to publish; a quality flag is Statistics Canada's letter grade for an estimate (E means use with caution); random rounding means Statistics Canada randomly rounds counts, so sums can differ slightly from published totals; a proxy is an indirect measure of something the data do not measure directly.

These gaps limit the conclusions that can be drawn. The findings should be interpreted as descriptive evidence and context, not as a prediction of succession risk for an individual business or municipality.

## 2. Four known gaps and their implications

### 2.1 No direct Niagara succession measure

**Evidence type:** `observed_niagara` for the available business data; external succession results are `benchmark_not_niagara`.

The current Niagara data layer does not contain confirmed fields for owner age, retirement intention, successor availability or succession-plan status. The 2026 NEI succession responses have not been confirmed as publicly accessible for this analysis.

This means the project cannot calculate the number or proportion of Niagara businesses facing a succession challenge from direct local evidence. External Canadian or Ontario findings can describe the wider issue, but they must not be presented as Niagara estimates.

**Evidence needed:** A representative Niagara business-owner survey or a verified, appropriately licensed local dataset containing succession intentions and plans. These are evidence needs, not claims that the data will become available.

**Related risks:** R01, R02 and R17.

### 2.2 No complete municipal entry-and-exit history

**Evidence type:** `proxy` for local inventory changes; `benchmark_not_niagara` for Ontario business-dynamics data.

The NEI provides business-inventory information, but changes between records or survey periods do not independently establish why a business entered or left the inventory. A business may close, relocate, be sold, merge or change status for other reasons.

Statistics Canada Business Dynamics data provides broader historical context, primarily at the national or provincial level. An exit in that series is not proof of retirement, succession or a closure caused by succession difficulties.

Consequently, the project cannot count Niagara businesses that closed specifically because succession failed, nor rank municipalities by succession-related exits.

**Evidence needed:** Consistent municipality-level entry and exit records, with documented definitions and, where possible, verified reasons for exit.

**Related risks:** R03, R05 and R13 where experimental opening-and-closure estimates are discussed.

### 2.3 Exact employment is not available for every business

**Evidence type:** `proxy`.

The NEI records employee-size categories rather than an exact employee count for every business. Canadian Business Counts (CBC) provides employer-business counts by size category, but it does not make the NEI a source of exact business-level employment.

Employment estimates calculated from size bands depend on assumptions about the number of employees represented by each band. The `500+` category is open-ended, so the high estimate cannot establish an exact upper bound on employment. CBC also excludes businesses without employees from its employer-business counts.

These estimates can indicate a plausible employment range under stated assumptions. They cannot be described as observed employment or used to establish exact employment totals for all Niagara businesses.

**Evidence needed:** Reliable employment counts at a suitable geographic and industry level, with definitions and reference periods that can be compared consistently.

**Related risks:** R12, R14 and R17.

### 2.4 Owner age is not available from population-age data

**Evidence type:** `context` and `proxy`.

The 2021 Census provides information about the age of Niagara residents, not the ages of business owners. Census self-employment data describes self-employed people; it does not identify every person who owns a business or establish whether they intend to retire.

Similarly, the age of a business, estimated from its recorded opening year, is not the age of its owner. Missing or implausible opening-year values further limit business-age analysis.

These measures may help describe demographic and business context. They cannot establish how many owners are approaching retirement or which businesses need succession support.

**Evidence needed:** Appropriately collected owner-age data linked to business ownership, with suitable privacy safeguards, alongside evidence of succession intentions if succession risk is to be assessed directly.

**Related risks:** R02, R07, R17 and R19.

## 3. Limitations of the Niagara business data

### 3.1 NEI and CBC count different populations

The NEI records **9,759 operating businesses (2025)**. CBC records **14,395 employer businesses (January 2026)**. These are different sources, populations and reference periods. The figures must not be added, averaged or subtracted to produce a combined business count.

The CBC reference period is January 2026, as recorded in the table metadata. The table title reads June 2026. Statistics Canada advises against using these data as a time series, and this report treats CBC as a single-period snapshot.

The two sources can be compared cautiously to identify differences in their reported coverage. A difference between counts does not, by itself, prove that one source is incorrect or that the business population has grown or declined.

### 3.2 Municipality-sector comparisons are descriptive

The core comparison contains **245 municipality-sector cells**. The `gap_flag` categories identify differences between the source counts using defined thresholds. The `cbc_much_higher` and `nei_much_higher` labels describe those count differences; they are not statistical tests and do not measure succession risk.

Cells with fewer than **10** businesses are not interpreted as meaningful local patterns. A missing source combination must not automatically be treated as a true zero. Differences can reflect source coverage, business definitions, classifications or reference periods.

**Sources:** `core_municipality_sector.csv`, `cbc_municipality_sector.csv` and `nei_municipality_sector.csv`; see the layer notes for comparison rules.

### 3.3 Missing and implausible opening years

The NEI aggregation notes record **8,414 of 39,508** operating records without a usable `opening_year`. A further **13** implausible values were treated as missing: values dated too early or later than the applicable survey year.

Business-age summaries therefore describe only the records for which a usable opening year is available. Missing opening years should not be interpreted as zero business age, and the resulting business-age measure must not be treated as owner age.

**Source:** `docs/layer_notes/nei_aggregate_notes.md`.

### 3.4 Coverage and classification of the Niagara counts

The data layer uses NEI for 2022 to 2025, and the core table uses 2025 only. Earlier NEI years (2016 to 2019) are not included. A record marked closed or vacant in the NEI is not necessarily a closure. In 2025, 661 NEI records have no size band, so they cannot be placed in a size group. In CBC, 772 employer businesses are unclassified by sector. Of the 245 municipality-by-sector cells, 82 are flagged `cbc_much_higher` and 7 `nei_much_higher`. These flags describe differences between two sources, not errors in either.

**Sources:** `core_municipality_sector.csv`, `core_reconciliation_summary.csv`, `nei_municipality_sector.csv`.

## 4. Limitations of context and benchmark data

### 4.1 Census population age

The reported **23.3%** of Niagara’s population aged 65 or older refers to the **2021 Census** population. It is demographic context, not a measure of the age of business owners. Census age data also reflects its reference period and should not automatically be treated as representative of conditions in 2026.

**Source:** `context_census_age_municipality.csv`, measure `share_65_plus`, Niagara census division (Statistics Canada 98-10-0022-01, 2021).

### 4.2 Census self-employment

The self-employment data comes from the **2021 Census 25% sample** and is reported for the Niagara Census Division. Census estimates may be randomly rounded. Self-employment is not equivalent to business ownership, and these data do not directly identify succession intentions.

**41 of the table's 189** cells are not available, all of them in sector rows, and Public administration has no value in any age group. Unavailable values are not zero. The published sector cells add up to **29,025**, which is **30** fewer than the all-industries total of **29,055**. The source does not state the cause, and random rounding is one possible explanation. The figures are not adjusted to force agreement.

**Source:** `docs/layer_notes/census_context_notes.md` and the relevant Census context layer files.

### 4.3 Ontario and Canadian succession benchmarks

Ontario business-dynamics estimates describe provincial patterns, not Niagara-specific business exits. An exit does not establish that succession was the reason.

The Ontario succession benchmark includes **367** records carrying quality flag `E`, which the layer dictionary identifies as requiring caution. These results should not be presented as precise local estimates. Canadian Federation of Independent Business (CFIB) evidence is national context, not a Niagara or Ontario result. The CFIB report is a survey of 2,479 small-business owners, and where answers allow more than one choice, percentages are not mutually exclusive. The Ontario entry and exit source does not cover four sectors (utilities, educational services, health care and social assistance, and public administration) and uses the 2012 edition of NAICS. In the Ontario succession table, 592 of 3,332 rows are suppressed and 498 are not available. They are left empty and not set to zero.

**Sources:** `benchmark_*.csv`, `docs/layer_notes/succession_benchmark_notes.md` and `docs/LAYER_DATA_DICTIONARY.md`.

## 5. Data handling and classification limitations

The project maps source industry classifications and business-size categories into shared categories where the definitions allow it. These mappings support comparison but cannot remove every difference between sources.

- **Industry mapping:** A mapped sector is a classification choice, not proof that every source defines the industry identically. `UNCLASSIFIED` must not be treated as an ordinary industry sector.
- **Size bands:** Source categories are not always identical. The `500+` band is open-ended, and some external benchmark size groups cannot be directly compared with the main Niagara bands.
- **Missing, suppressed and unavailable values:** These represent different data conditions and must not be converted to zero without evidence.
- **Absent rows:** A missing municipality-sector combination does not automatically mean that no businesses exist.
- **Proxy interpretation:** Population age, self-employment, business age and inventory changes are indirect measures. None is a direct measure of succession risk.
- **Validation:** The layer validation run recorded **190 tests passed, 5 skipped and no failures** on 2026-10-25. These checks support structural and consistency testing; they do not independently prove that every source value is accurate or that every interpretation is correct.
- **Licensing:** The NEI is published under the Open Government Licence 2.0 - Niagara Region (confirmed 2026-10-18, see `references/DATA_LICENSES.md`). The licence does not cover personal information, and the project publishes aggregated results only. Statistics Canada data are used under the Statistics Canada Open Licence, and the CFIB report carries no separate licence text (CFIB website terms apply by analogy).

**Sources:** `LAYER_RELEASE_NOTES.md`, `docs/layer_notes/validation_report.md`, `docs/WEEK_6_LAYER_SPEC.md`, `references/DATA_LICENSES.md` and the relevant layer notes.

## 6. What the evidence can and cannot support

### The evidence can support

- Descriptive counts of businesses recorded by each source, with the source and reference period stated.
- Comparisons of sector and municipality patterns within the limits of the source definitions.
- Identification of differences between NEI and CBC counts without treating the difference as a verified change over time.
- Clearly labelled, assumption-based employment estimates.
- Demographic context and external Ontario or Canadian benchmarks, provided their geography, reference period and evidence type are explicit.
- A transparent account of missing data, classification choices and unresolved uncertainties.

### The evidence cannot support

- A verified count of Niagara businesses that will close because of succession problems.
- A ranking of municipalities or sectors by direct succession risk.
- Claims about an individual business owner’s age, retirement intention or succession plan.
- Exact employment totals inferred solely from employee-size bands.
- Claims that an inventory change or provincial exit represents a confirmed local closure or succession.
- Treating Ontario or Canadian benchmark percentages as Niagara results.
- Treating a proxy or demographic pattern as direct proof of succession risk.

## 7. Evidence that could change the conclusions

The following evidence would help address the limitations. These are requirements for stronger future analysis, not promises of availability.

| Evidence need | What it could improve |
|---|---|
| Representative Niagara owner survey or verified local succession data | Direct evidence of retirement intentions, plans and successor availability |
| Consistent municipality-level entry and exit records | Better measurement of local business turnover and, where documented, reasons for exit |
| Reliable employment counts with compatible definitions | Better employment estimates and less reliance on size-band assumptions |
| Verified owner-age information collected with privacy safeguards | A more direct assessment of owner demographics |
| Investigation of Census roll-up differences and unavailable cells | Clearer understanding of the self-employment totals and their uncertainty |
| Confirmed source licensing and documented classification decisions | Greater confidence in lawful reuse and reproducible interpretation |

## 8. Risk-register mapping and review status

The following mappings connect limitations in this report to the existing `RISK_REGISTER.md`. They do not create new risk IDs.

| Limitation in this report | Related risk IDs |
|---|---|
| No direct Niagara succession measure or confirmed owner age | R01, R02, R17, R19 |
| Business entries and exits do not establish the reason for exit | R03, R05, R13 where experimental estimates are discussed |
| National and provincial benchmarks are not Niagara results | R04, R05 |
| Different reference periods and geographic levels | R08, R09, R10, R20 |
| Industry classifications and business-size categories differ | R11, R12 |
| Missing, unavailable, suppressed or inconsistent data | R14, R15 |
| Sources cannot always be joined at business level | R16 |
| Self-employment and other proxies may be mistaken for direct ownership or succession evidence | R07, R17, R19 |

## 9. Number trace

| Number in text | Value | Layer file | Column or measure | Evidence label | Source and period |
|---|---|---|---|---|---|
| NEI operating businesses | 9,759 | nei_municipality_sector.csv | operating_businesses, 2025, summed | observed_niagara | NEI, 2025 |
| CBC employer businesses | 14,395 | cbc_municipality_sector.csv | business_count, municipalities summed | observed_niagara | Statistics Canada 33-10-1176-01, January 2026 |
| Municipality-by-sector cells | 245 | core_municipality_sector.csv | municipality rows | observed_niagara | NEI 2025; CBC January 2026 |
| Cells flagged cbc_much_higher; nei_much_higher | 82; 7 | core_municipality_sector.csv | gap_flag | observed_niagara | NEI 2025; CBC January 2026 |
| Small-cell threshold | 10 | core_municipality_sector.csv | small_count flag | observed_niagara | NEI 2025; CBC January 2026 |
| NEI records without a size band | 661 | core_reconciliation_summary.csv | nei_count_no_size_band | observed_niagara | NEI, 2025 |
| Unclassified CBC businesses | 772 | core_municipality_sector.csv | cross_check_count, UNCLASSIFIED | observed_niagara | CBC, January 2026 |
| NEI operating records without a usable opening year; total; implausible values | 8,414; 39,508; 13 | nei_business_age_proxy.csv (build output of src/build_nei_aggregate.py) | opening_year checks | proxy | NEI, 2022 to 2025 |
| Share of residents aged 65 or over | 23.3% | context_census_age_municipality.csv | share_65_plus, niagara_cd | context | Statistics Canada Census 98-10-0022-01, 2021 |
| Census sample | 25% | context_selfemployment_niagara.csv | source text | context | Statistics Canada Census 98-10-0592-01, 2021 |
| Cells not available; cells in table | 41; 189 | context_selfemployment_niagara.csv | value_status = not_available | context | Statistics Canada Census 98-10-0592-01, 2021 |
| Sector-cell sum; all-industries total; difference | 29,025; 29,055; 30 | context_selfemployment_niagara.csv | value, summed (calculated) | context | Statistics Canada Census 98-10-0592-01, 2021 |
| Ontario succession rows; flag E; suppressed; not available | 3,332; 367; 592; 498 | benchmark_ontario_succession.csv | all rows; quality_flag; value_status | benchmark_not_niagara | Statistics Canada 33-10-1196-01 to 1199-01, Ontario, 2026 |
| CFIB owners surveyed | 2,479 | benchmark_canada_cfib.csv | population | benchmark_not_niagara | CFIB Succession Tsunami (2022) |
| Sectors absent from Ontario entry and exit source | four | benchmark_ontario_dynamics_sector.csv | naics_sector_code (calculated) | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 |
| Open-ended size band | 500+ | crosswalk_size_band.csv | size_band | observed_niagara | Layer crosswalk |
| Tests passed; skipped; failed | 190; 5; 0 | not a layer table (tests/test_data_layer.py) | pytest result, 2026-10-25 | not applicable | LAYER_RELEASE_NOTES.md |
| CBC reference period; title period | January 2026; June 2026 | cbc_municipality_sector.csv | ref_period | observed_niagara | Statistics Canada 33-10-1176-01 metadata |
