# Limitations, Known Gaps and Uncertainty

**Author:** Precious Ubanwa  
**Date:** 2026-10-28  
**Status:** Draft for review

## 1. Purpose and overall limitation

This section explains what the Niagara Succession Signal data can and cannot establish. The project brings together Niagara business counts, demographic context, self-employment data and external succession benchmarks. These sources provide useful context about the local business landscape, but they do not directly measure which Niagara businesses are likely to experience a succession problem.

Four important gaps remain:

1. There is no confirmed direct Niagara measure of owners’ retirement intentions, succession plans or successor availability in the current data layer.
2. There is no complete municipality-level record of business entries and exits that establishes why a business left the market.
3. Exact employment is not available for every business in the Niagara Employment Inventory (NEI); employment estimates derived from size bands are proxies.
4. Population age and business age do not establish the age of a business owner.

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

The CBC cube title refers to June 2026, while the downloaded data and metadata support January 2026 as the reference period. This discrepancy remains a documentation issue. CBC should be treated as a single-period snapshot, not a time series.

The two sources can be compared cautiously to identify differences in their reported coverage. A difference between counts does not, by itself, prove that one source is incorrect or that the business population has grown or declined.

### 3.2 Municipality-sector comparisons are descriptive

The core comparison contains **245 municipality-sector cells**. The `gap_flag` categories identify differences between the source counts using defined thresholds. The `cbc_much_higher` and `nei_much_higher` labels describe those count differences; they are not statistical tests and do not measure succession risk.

Cells with fewer than **10** businesses are not interpreted as meaningful local patterns. A missing source combination must not automatically be treated as a true zero. Differences can reflect source coverage, business definitions, classifications or reference periods.

**Sources:** `core_municipality_sector.csv`, `cbc_municipality_sector.csv` and `nei_municipality_sector.csv`; see the layer notes for comparison rules.

### 3.3 Missing and implausible opening years

The NEI aggregation notes record **8,414 of 39,508** operating records without a usable `opening_year`. A further **13** implausible values were treated as missing: values dated too early or later than the applicable survey year.

Business-age summaries therefore describe only the records for which a usable opening year is available. Missing opening years should not be interpreted as zero business age, and the resulting business-age measure must not be treated as owner age.

**Source:** `docs/layer_notes/nei_aggregate_notes.md`.

## 4. Limitations of context and benchmark data

### 4.1 Census population age

The reported **23.3%** of Niagara’s population aged 65 or older refers to the **2021 Census** population. It is demographic context, not a measure of the age of business owners. Census age data also reflects its reference period and should not automatically be treated as representative of conditions in 2026.

**Source:** `context_*.csv` and `docs/layer_notes/census_context_notes.md`; confirm the exact table and measure when citing the figure in the final report.

### 4.2 Census self-employment

The self-employment data comes from the **2021 Census 25% sample** and is reported for the Niagara Census Division. Census estimates may be randomly rounded. Self-employment is not equivalent to business ownership, and these data do not directly identify succession intentions.

The source notes identify **41 of 180** sector-by-age cells as unavailable. Unavailable values must remain distinct from zero. The published totals also do not reconcile exactly: the all-industry total is **29,050**, the age-group cells sum to **29,055**, and the sector cells sum to **29,025**. The reason for these differences has not been confirmed; the figures should not be silently adjusted to force agreement.

**Source:** `docs/layer_notes/census_context_notes.md` and the relevant Census context layer files.

### 4.3 Ontario and Canadian succession benchmarks

Ontario business-dynamics estimates describe provincial patterns, not Niagara-specific business exits. An exit does not establish that succession was the reason.

The Ontario succession benchmark includes **367** records carrying quality flag `E`, which the layer dictionary identifies as requiring caution. These results should not be presented as precise local estimates. Canadian Federation of Independent Business (CFIB) evidence is national context, not a Niagara or Ontario result. Where survey responses allow more than one answer, percentages may not represent mutually exclusive groups.

**Sources:** `benchmark_*.csv`, `docs/layer_notes/succession_benchmark_notes.md` and `docs/LAYER_DATA_DICTIONARY.md`.

## 5. Data handling and classification limitations

The project maps source industry classifications and business-size categories into shared categories where the definitions allow it. These mappings support comparison but cannot remove every difference between sources.

- **Industry mapping:** A mapped sector is a classification choice, not proof that every source defines the industry identically. `UNCLASSIFIED` must not be treated as an ordinary industry sector.
- **Size bands:** Source categories are not always identical. The `500+` band is open-ended, and some external benchmark size groups cannot be directly compared with the main Niagara bands.
- **Missing, suppressed and unavailable values:** These represent different data conditions and must not be converted to zero without evidence.
- **Absent rows:** A missing municipality-sector combination does not automatically mean that no businesses exist.
- **Proxy interpretation:** Population age, self-employment, business age and inventory changes are indirect measures. None is a direct measure of succession risk.
- **Validation:** The layer validation run recorded **190 tests passed, 5 skipped and no failures** on 2026-10-25. These checks support structural and consistency testing; they do not independently prove that every source value is accurate or that every interpretation is correct.
- **Licensing:** The NEI licence and redistribution terms remain to be confirmed. Public availability should not be assumed to mean unrestricted permission to redistribute the data.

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

| Figure or claim | Source / measure | Interpretation |
|---|---|---|
| 9,759 operating businesses (2025) | `nei_municipality_sector.csv`, business count | NEI inventory count |
| 14,395 employer businesses (January 2026) | `cbc_municipality_sector.csv`, `business_count`; Statistics Canada table 33-10-1176-01 | CBC snapshot; different population from NEI |
| 245 municipality-sector cells | `core_municipality_sector.csv` | Comparison coverage |
| Fewer than 10 businesses | `docs/layer_notes/core_table_notes.md` | Small-cell interpretation rule |
| 8,414 of 39,508 records without usable opening year | `docs/layer_notes/nei_aggregate_notes.md` | Missing opening-year information |
| 13 implausible opening-year values | `docs/layer_notes/nei_aggregate_notes.md` | Treated as missing |
| 23.3% aged 65 or older (2021) | Census context layer; exact table and measure to verify | Population context, not owner age |
| 2021 Census 25% sample | `docs/layer_notes/census_context_notes.md` | Self-employment data context |
| 41 of 180 sector-by-age cells unavailable | `docs/layer_notes/census_context_notes.md` | Unavailable is not zero |
| 29,050 all-industry total | `docs/layer_notes/census_context_notes.md` | Published Census roll-up |
| 29,055 sum of age-group cells | `docs/layer_notes/census_context_notes.md` | Roll-up discrepancy |
| 29,025 sum of sector cells | `docs/layer_notes/census_context_notes.md` | Roll-up discrepancy |
| 367 records with quality flag `E` | `docs/layer_notes/succession_benchmark_notes.md`; succession benchmark layer | Use with caution |
| 500+ employees | `docs/WEEK_6_LAYER_SPEC.md` and size-band crosswalk | Open-ended size band |
| 190 passed, 5 skipped, no failures (2026-10-25) | `docs/layer_notes/validation_report.md` | Validation results, not independent source verification |
| CBC title says June 2026; metadata supports January 2026 | CBC source metadata and `RISK_REGISTER.md`, R20 | Unresolved title/period discrepancy |

