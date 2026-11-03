# Claim-to-Figure Map

**Project:** Niagara Succession Signal  
**Issue:** Week 8, Issue 2 – Claim-to-Figure Map  
**Purpose:** Map quantitative, comparative and trend claims in report Sections 01–07 to supporting figures or tables. Identify unsupported claims and visualization gaps.  
**Rule:** A figure listed in the register as `planned` is a proposed match, not a completed figure.

## 1. Claim-to-figure mapping

| Report section | Claim (short) | Number | Evidence label | Supporting figure ID / “table suffices” / “no graph possible” | Note |
|---|---|---:|---|---|---|
| 01 Background and Scope | Niagara study geography | 12 municipalities | observed_niagara | IG05 | Descriptive geography; municipality breakdown. |
| 01 Background and Scope | CBC employer businesses in Niagara | 14,395 | observed_niagara | IG01 | Statistics Canada 33-10-1176-01, January 2026. |
| 01 Background and Scope | CBC businesses with 1–99 employees | 98.1% | observed_niagara | G02 | CBC employer businesses; size-band distribution. |
| 01 Background and Scope | NEI top-three sector share | 51.1% | observed_niagara | IG04 | NEI 2025; do not compare directly with CBC sector shares. |
| 01 Background and Scope | Research horizon | 5–10 years | context | table suffices | Research framing, not an observed or forecast result. |
| 01 Background and Scope | Research questions assessed | 10 questions | context | table suffices | Scope and answerability summary; not a data finding. |
| 02 Data Sources and Evidence Base | NEI observation period | 2022–2025 | observed_niagara | table suffices | Source coverage period; document in source inventory. |
| 02 Data Sources and Evidence Base | CBC reference period | January 2026 | observed_niagara | IG01 | Statistics Canada 33-10-1176-01. |
| 02 Data Sources and Evidence Base | Business Dynamics benchmark period | 2012–2023 | benchmark_not_niagara | G06 | Ontario employer-business benchmark, not Niagara. |
| 02 Data Sources and Evidence Base | Census population-age periods | 2016 and 2021 | context | IG03 | Population age is not business-owner age. |
| 02 Data Sources and Evidence Base | Census self-employment reference year | 2021 | context | G10 | Self-employment is not business ownership. |
| 02 Data Sources and Evidence Base | Succession-intentions benchmark reference | 2026 | benchmark_not_niagara | G05 | Statistics Canada Ontario benchmark; not a Niagara result. |
| 02 Data Sources and Evidence Base | CFIB succession benchmark reference | 2022 | benchmark_not_niagara | G05 | Canada-wide survey; not a Niagara or Ontario estimate. |
| 02 Data Sources and Evidence Base | CBC table metadata and challenge-brief table references differ | 33-10-1176-01; 33-10-0096-01; 33-10-0097-01 | observed_niagara | table suffices | Preserve the metadata discrepancy; do not silently reconcile it. |
| 02 Data Sources and Evidence Base | No public source provides Niagara owner age, succession intentions, successor information or closure reasons | Not available | no direct evidence | no graph possible | Explicit evidence gap; do not infer these variables from population age or business turnover. |
| 03 Methods and Reproducibility | Processed layer inventory | 17 CSV files | context | table suffices | 13 tables, one proxy register and three lookups; methodology detail, not a Niagara finding. |
| 03 Methods and Reproducibility | NEI source records | 98,065 | observed_niagara | table suffices | Data-processing audit count; not the final operating-business total. |
| 03 Methods and Reproducibility | Earlier NEI records removed | 45,281 | observed_niagara | table suffices | Processing history; retain in methods rather than a headline infographic. |
| 03 Methods and Reproducibility | Conflicting NEI IDs removed | 276 | observed_niagara | table suffices | Data-cleaning audit count. |
| 03 Methods and Reproducibility | Repeated NEI IDs dropped | 2 | observed_niagara | table suffices | Data-cleaning audit count. |
| 03 Methods and Reproducibility | CBC input rows | 10,462 | observed_niagara | table suffices | Processing count, not the final CBC business total. |
| 03 Methods and Reproducibility | CBC sector rows retained | 1,052 | observed_niagara | table suffices | Processing count. |
| 03 Methods and Reproducibility | CBC complete control groups matched | 51 | observed_niagara | table suffices | Reconciliation-method detail. |
| 03 Methods and Reproducibility | Fixed random seed | 42 | context | no graph possible | Reproducibility setting, not an analytical result. |
| 03 Methods and Reproducibility | Validation tests | 195 collected; 190 passed; 5 skipped; 0 failed | context | table suffices | Software validation results; not external validation of source publications. |
| 03 Methods and Reproducibility | Additional consistency checks | 78 | context | table suffices | Technical validation count. |
| 03 Methods and Reproducibility | Totals checks | 8 | context | table suffices | Technical validation count. |
| 03 Methods and Reproducibility | Spot checks | 5 | context | table suffices | Technical validation count. |
| 04 Findings: Niagara Business Landscape | NEI operating businesses | 9,759 | observed_niagara | IG01 | Niagara Employment Inventory, 2025; distinct from CBC population. |
| 04 Findings: Niagara Business Landscape | CBC employer businesses | 14,395 | observed_niagara | IG01 | Statistics Canada 33-10-1176-01, January 2026; distinct from NEI population. |
| 04 Findings: Niagara Business Landscape | NEI businesses with a size band | 9,098 | observed_niagara | table suffices | Reconciliation detail; 661 NEI records have no size band. |
| 04 Findings: Niagara Business Landscape | NEI businesses without a size band | 661 | observed_niagara | table suffices | Missing size classification is not zero. |
| 04 Findings: Niagara Business Landscape | Difference between sized NEI count and CBC count | -5,297 | observed_niagara | G04 | Different source populations; difference is not a net business gain or loss. |
| 04 Findings: Niagara Business Landscape | Municipality-sector cells assessed | 245 | observed_niagara | G03 | Cells with fewer than 10 businesses must not be interpreted. |
| 04 Findings: Niagara Business Landscape | Cells with both sources | 218 | observed_niagara | G03 | Descriptive source-coverage count. |
| 04 Findings: Niagara Business Landscape | Cells with NEI only | 4 | observed_niagara | G03 | Descriptive source-coverage count. |
| 04 Findings: Niagara Business Landscape | Cells with CBC only | 23 | observed_niagara | G03 | Descriptive source-coverage count. |
| 04 Findings: Niagara Business Landscape | Cell comparison flags | 83 similar; 82 CBC much higher; 46 small count; 27 one source only; 7 NEI much higher | observed_niagara | G04 | Flags describe source differences; they are not statistical tests or risk scores. |
| 04 Findings: Niagara Business Landscape | CBC employer businesses with 1–4 employees | 7,639; 53.1% | observed_niagara | G02 | January 2026 CBC; denominator 14,395. |
| 04 Findings: Niagara Business Landscape | CBC employer businesses with 5–99 employees | 6,482; 45.0% | observed_niagara | G02 | January 2026 CBC; denominator 14,395. |
| 04 Findings: Niagara Business Landscape | NEI businesses with 1–4 employees | 3,550 | observed_niagara | G02 | NEI size-band count; keep separate from CBC. |
| 04 Findings: Niagara Business Landscape | NEI businesses with 5–99 employees | 5,268 | observed_niagara | G02 | NEI size-band count; keep separate from CBC. |
| 04 Findings: Niagara Business Landscape | NEI businesses with 100–499 employees | 245 | observed_niagara | G02 | NEI size-band count. |
| 04 Findings: Niagara Business Landscape | CBC businesses with 100–499 employees | 252 | observed_niagara | G02 | CBC size-band count. |
| 04 Findings: Niagara Business Landscape | NEI businesses with 500+ employees | 35 | observed_niagara | G02 | NEI size-band count. |
| 04 Findings: Niagara Business Landscape | CBC businesses with 500+ employees | 22 | observed_niagara | G02 | CBC size-band count. |
| 04 Findings: Niagara Business Landscape | NEI top-three sector share | 51.1% | observed_niagara | IG04 | NEI sector distribution; not directly comparable with CBC share. |
| 04 Findings: Niagara Business Landscape | CBC top-three sector share | 36.9% | observed_niagara | IG04 | CBC sector distribution; not directly comparable with NEI share. |
| 04 Findings: Niagara Business Landscape | CBC top-four sector businesses | 6,582; 45.7% | observed_niagara | IG04 | CBC January 2026; sum of four leading sectors. |
| 04 Findings: Niagara Business Landscape | CBC top-six sector businesses | 9,008; 62.6% | observed_niagara | IG04 | CBC January 2026; sector concentration is descriptive, not succession risk. |
| 04 Findings: Niagara Business Landscape | Retail trade businesses | 1,873; 13.0% | observed_niagara | IG04 | CBC January 2026. |
| 04 Findings: Niagara Business Landscape | Construction businesses | 1,825; 12.7% | observed_niagara | IG04 | CBC January 2026. |
| 04 Findings: Niagara Business Landscape | Health care and social assistance businesses | 1,618; 11.2% | observed_niagara | IG04 | CBC January 2026. |
| 04 Findings: Niagara Business Landscape | Other services businesses | 1,266; 8.8% | observed_niagara | IG04 | CBC January 2026. |
| 04 Findings: Niagara Business Landscape | Top-three sector share by municipality | 39.7%–59.0% | observed_niagara | G01 | Municipal sector mix; descriptive only, not a risk ranking. |
| 04 Findings: Niagara Business Landscape | NEI/CBC Niagara-level sector gaps | 8 sectors CBC much higher; 1 sector NEI higher | observed_niagara | G04 | Source comparison, not evidence of growth, decline or succession failure. |
| 04 Findings: Niagara Business Landscape | Estimated employment, low scenario | 135,599 | proxy | IG06 | Estimated from employer size bands; not observed employment. |
| 04 Findings: Niagara Business Landscape | Estimated employment, midpoint scenario | 212,091 | proxy | IG06 | Estimated from employer size bands; not observed employment. |
| 04 Findings: Niagara Business Landscape | Estimated employment, high scenario | 288,582 | proxy | IG06 | Estimated from employer size bands; not observed employment. |
| 04 Findings: Niagara Business Landscape | Municipality-sector cells with open-ended 500+ size-band floor | 20 | proxy | table suffices | Estimation limitation; 500+ band is open-ended. |
| 04 Findings: Niagara Business Landscape | No direct Niagara owner-age, succession-intention or closure-reason finding | Not available | no direct evidence | no graph possible | Do not convert business counts or sector concentration into succession-risk estimates. |
| 05 Findings: Succession Context | Niagara population | 447,890 (2016); 477,940 (2021) | context | IG03 | Census population context; not business-owner population. |
| 05 Findings: Succession Context | Niagara residents aged 65+ | 95,845 (2016); 111,350 (2021) | context | IG03 | Population age, not owner age. |
| 05 Findings: Succession Context | Niagara population aged 65+ share | 21.4% (2016); 23.3% (2021); +1.9 percentage points | context | IG03 | Population age, not owner age. |
| 05 Findings: Succession Context | Niagara population aged 55–64 | 67,710 (2016); 73,410 (2021) | context | IG03 | Population age, not owner age. |
| 05 Findings: Succession Context | Niagara population aged 55–64 share | 15.12% (2016); 15.36% (2021); +0.24 percentage points | context | IG03 | Population age, not owner age. |
| 05 Findings: Succession Context | Niagara median age | 45.6 (2016); 46.0 (2021); +0.4 years | context | IG03 | Resident median age, not business-owner age. |
| 05 Findings: Succession Context | Self-employed people in Niagara | 29,055 | context | G10 | 2021 Census 25% sample; self-employment is not business ownership. |
| 05 Findings: Succession Context | Self-employed people aged 55+ | 12,015; 41.4% | context | G10 | Age and self-employment context; not the age of business owners. |
| 05 Findings: Succession Context | Self-employed age-group counts | 190; 710; 1,505; 2,530; 5,695; 6,410; 7,460; 3,610; 945 | context | G10 | Age groups 15–19 through 75+; people, not business ownership. |
| 05 Findings: Succession Context | Five largest self-employment sectors | 4,615; 4,020; 2,840; 2,505; 2,470 | context | G10 | Sector counts of self-employed people; not a succession-risk ranking. |
| 05 Findings: Succession Context | Five largest self-employment sectors' combined share | 56.6% | context | G10 | Share of all-industries self-employment total; not business ownership. |
| 05 Findings: Succession Context | Unavailable self-employment cells | 41 of 189 | context | table suffices | Missing cells remain unavailable; do not impute as zero. |
| 05 Findings: Succession Context | Self-employment sector-cell sum compared with total | 29,025 vs 29,055; difference 30 | context | table suffices | Preserve the reported difference; do not silently reconcile. |
| 05 Findings: Succession Context | Ontario average employer-business entry rate | 14.1%; range 12.4%–16.2% | benchmark_not_niagara | G06 | Ontario benchmark, 2012–2023; not a Niagara rate. |
| 05 Findings: Succession Context | Ontario average employer-business exit rate | 12.3%; range 11.6%–15.2% | benchmark_not_niagara | G06 | Ontario benchmark, 2012–2023; exit does not show why a business is no longer active as an employer. |
| 05 Findings: Succession Context | Highest Ontario entry rate | 16.2% (2019) | benchmark_not_niagara | G06 | Ontario benchmark, not a Niagara result. |
| 05 Findings: Succession Context | Highest Ontario exit rate | 15.2% (2020) | benchmark_not_niagara | G06 | Ontario benchmark, not a Niagara result. |
| 05 Findings: Succession Context | Ontario active employer businesses | 470,330 (2023) | benchmark_not_niagara | table suffices | Counts are in units of 10 in the source table. |
| 05 Findings: Succession Context | Ontario employer-business entries | 63,270 (2023) | benchmark_not_niagara | table suffices | Counts are in units of 10 in the source table. |
| 05 Findings: Succession Context | Ontario employer-business exits | 60,660 (2023) | benchmark_not_niagara | table suffices | Counts are in units of 10 in the source table; exit is not proof of closure or succession failure. |
| 05 Findings: Succession Context | Ontario entry and exit rates by business size | Entry: 17.6%, 2.7%, 0.9%, 0.4%; exit: 15.5%, 2.3%, 0.8%, 0.3% | benchmark_not_niagara | G08 | Ontario benchmark; Average Labour Units categories are not comparable to NEI/CBC size bands. |
| 05 Findings: Succession Context | Ontario succession intention: yes | 18.9% | benchmark_not_niagara | G05 | Statistics Canada 33-10-1196-01; Ontario benchmark, not a Niagara result. |
| 05 Findings: Succession Context | Ontario succession intention: no | 43.0% | benchmark_not_niagara | G05 | Ontario benchmark, not a Niagara result. |
| 05 Findings: Succession Context | Ontario succession intention: unknown | 38.1% | benchmark_not_niagara | G05 | Ontario benchmark, not a Niagara result. |
| 05 Findings: Succession Context | Timeline among Ontario businesses answering yes | 33.7%; 27.5%; 18.4%; 20.4% | benchmark_not_niagara | G05 | Within 2 years; 3–5 years; 6–10 years; unknown. Conditional on answering yes, not all Ontario businesses. |
| 05 Findings: Succession Context | Ontario succession intention by sector | 5.8%–38.9% | benchmark_not_niagara | G05 | Sector estimates have varying quality grades; not Niagara results. |
| 05 Findings: Succession Context | Ontario succession intention by business size | 14.6%; 27.8%; 18.2%; 12.5% | benchmark_not_niagara | G05 | Size groups 1–4, 5–19, 20–99 and 100+; Ontario benchmark. |
| 05 Findings: Succession Context | Ontario succession table quality and availability | 3,332 rows; 367 E; 592 F; 498 unavailable | benchmark_not_niagara | G05 | E: use with caution; F: too unreliable; suppressed and unavailable values are not zero. |
| 05 Findings: Succession Context | CFIB survey sample | 2,479 small-business owners | benchmark_not_niagara | G05 | Canada-wide 2022 survey, not Niagara or Ontario. |
| 05 Findings: Succession Context | CFIB owners planning exit within 10 years | 76% | benchmark_not_niagara | G05 | Canada-wide benchmark, not a Niagara result. |
| 05 Findings: Succession Context | CFIB reported exit methods | 49%; 24%; 23%; 21% | benchmark_not_niagara | G05 | Unrelated buyers; family; employees; transfer to family. Responses are not mutually exclusive. |
| 05 Findings: Succession Context | CFIB succession planning status | 9%; 45%; 46% | benchmark_not_niagara | G05 | Formal written plan; informal unwritten plan; no plan. Canada-wide benchmark. |
| 05 Findings: Succession Context | CFIB planning among owners intending exit within 12 months | 16%; 54% | benchmark_not_niagara | G05 | Formal and informal planning, respectively; Canada-wide benchmark. |
| 05 Findings: Succession Context | CFIB planning among owners intending exit in 6–10 years | 6%; 44% | benchmark_not_niagara | G05 | Formal and informal planning, respectively; Canada-wide benchmark. |
| 05 Findings: Succession Context | Proxies registered for succession context | 10 | proxy | table suffices | Proxy register; none directly measures Niagara succession. |
| 05 Findings: Succession Context | Evidence components cannot be combined into a Niagara succession estimate | Not calculable | no direct evidence | no graph possible | Different populations, years and questions; do not add or multiply these percentages. |
| 06 Limitations | NEI operating businesses | 9,759 (2025) | observed_niagara | IG01 | Distinct from CBC employer-business count. |
| 06 Limitations | CBC employer businesses | 14,395 (January 2026) | observed_niagara | IG01 | Distinct from NEI operating-business count. |
| 06 Limitations | NEI records missing usable opening year | 8,414 of 39,508 | observed_niagara | table suffices | Data-quality limitation; missing opening year is not evidence of closure. |
| 06 Limitations | Implausible NEI opening-year records | 13 | observed_niagara | table suffices | Data-quality limitation. |
| 06 Limitations | NEI records without size band | 661 | observed_niagara | table suffices | Missing classification remains missing. |
| 06 Limitations | CBC unclassified records | 772 | observed_niagara | table suffices | Unclassified values are not zero. |
| 06 Limitations | Municipality-sector cells with source comparison flags | 245 | observed_niagara | G03 | Small cells must not be interpreted. |
| 06 Limitations | CBC much-higher and NEI much-higher flags | 82; 7 | observed_niagara | G04 | Flags are descriptive comparisons, not risk or significance tests. |
| 06 Limitations | Niagara population aged 65+ | 23.3% (2021) | context | IG03 | Population age is not owner age. |
| 06 Limitations | Self-employment cells unavailable | 41 of 189 | context | table suffices | 2021 Census sample limitation. |
| 06 Limitations | Self-employment sector sum and total | 29,025 vs 29,055; difference 30 | context | table suffices | Reported difference; retain transparently. |
| 06 Limitations | Ontario succession table quality limitations | 367 E; 592 suppressed F; 498 unavailable | benchmark_not_niagara | G05 | Quality and suppression caveats must accompany benchmark figures. |
| 06 Limitations | CFIB survey sample | 2,479 | benchmark_not_niagara | G05 | Canada-wide survey; not Niagara. |
| 06 Limitations | Automated validation tests | 190 passed; 5 skipped; 0 failed | context | table suffices | Technical validation, not validation of the underlying external data. |
| 06 Limitations | Direct Niagara succession exposure, owner age, closure reasons and municipal entry/exit | Not available | no direct evidence | no graph possible | These limitations prevent direct succession-risk estimates and rankings. |
| 07 Recommendations | Current recommendations section contains no numerical data-layer findings | None | no direct evidence | no graph possible | Recommendations are proposed actions, not quantitative results. |
| 07 Recommendations | Deliverable references 4.5 and 4.7 | 4.5; 4.7 | context | table suffices | Deliverable identifiers, not measured results. |

## 2. Gaps and items to communicate

The following are evidence or visualization gaps. They should be communicated to the relevant report or figure owners; this map does not authorize inventing data or changing another author's figure.

1. **Direct Niagara succession evidence:** No local measure of owner age, intention to sell or transfer, successor availability, succession planning or reasons for business closure is available in the current public data. No graph can be produced for a direct Niagara succession-risk measure.
2. **Municipal business entry and exit:** Municipal entry/exit data are not available in the current layer. Ontario entry and exit rates can only be shown as an Ontario benchmark, not a municipal or Niagara trend.
3. **Business and job exposure to succession:** The report does not establish how many Niagara businesses or jobs will be affected by succession failure. Estimated jobs are a size-band proxy, not observed employment or jobs at risk.
4. **Municipal and sector risk ranking:** Counts and sector concentration describe business distribution, not succession risk. Do not rank municipalities or sectors by succession risk.
5. **Owner-age evidence:** Census population age and self-employment by age do not identify business owners or their ages. A population-age figure must carry this caveat.
6. **Self-employment data quality:** 41 of 189 cells are unavailable, and the sector-cell sum differs from the all-industries total by 30. These limitations should remain visible wherever the data are presented.
7. **Ontario succession benchmark reliability:** E values require a use-with-caution note; F values are too unreliable; suppressed and unavailable values must not be plotted as zero.
8. **CBC table metadata discrepancy:** The report notes a difference between the CBC table metadata reference and the table references in the challenge brief. This should be confirmed with the source owner; do not silently resolve it.
9. **NEI/CBC comparison:** The sources count different populations and reference periods. Their totals must not be added, averaged or subtracted as if they measured the same universe.
10. **Model and impact analysis:** Model diagnostics and impact analysis are pending later deliverables. Do not present them as findings until the relevant analysis is completed and validated.

## 3. Figure matching summary

| Figure ID | Planned subject | Claim groups it can support | Status in register at time of mapping |
|---|---|---|---|
| IG01 | Niagara at a glance | Separate source totals, CBC size distribution, municipality counts and leading sectors | built |
| IG02 | Where Niagara's businesses are (map) | Geographic distribution, if the figure is completed | planned |
| IG03 | Population age context | Census population-age context, with owner-age caveat | planned |
| IG04 | Sector breakdown | NEI/CBC sector distribution, keeping source populations separate | planned |
| IG05 | Municipal breakdown | CBC municipality counts | planned |
| IG06 | Estimated jobs | Estimated employment range; proxy caveat required | planned |
| IG07 | What the data can and cannot show | Mixed evidence and limitations, with each panel labelled | planned |
| IG08 | Risk map | No supported Niagara succession-risk score or ranking currently exists | not built, TO CONFIRM |
| G01 | Sector mix by municipality | Municipal sector distribution; not a risk ranking | planned |
| G02 | Size-band distribution | NEI and CBC size bands, clearly separated | planned |
| G03 | How thin the data is (cell sizes) | Municipality-sector cell sizes and coverage | planned |
| G04 | How far the two sources differ | NEI/CBC comparison flags and differences | planned |
| G05 | Reliability of benchmark numbers | Ontario and Canada benchmark quality and caveats | planned |
| G06 | Ontario entry and exit rates over time | Ontario business-dynamics trend only | planned |
| G07 | Ontario exit rates by sector | Ontario benchmark sector comparison only | planned |
| G08 | Ontario exit rates by firm size | Ontario benchmark size comparison only | planned |
| G09 | NEI turnover proxy | NEI turnover proxy, not confirmed closure or succession failure | planned |
| G10 | Age and business mix across municipalities | Population-age context and observed business mix, clearly distinguished | planned |
| G11 | Model diagnostics | Model diagnostics only after deliverable 4.5 is completed | not built, TO CONFIRM |

## 4. Evidence and interpretation rules applied

- `observed_niagara`: state the source and reference period beside the number.
- `proxy`: state what the proxy measures and what it does not measure.
- `context`: state plainly what the contextual number does not show.
- `benchmark_not_niagara`: identify it as an Ontario or Canada benchmark, not a Niagara result.
- Do not add, average or subtract NEI and CBC totals.
- Do not treat self-employment as business ownership.
- Do not treat population age as business-owner age.
- Do not treat employer-business exits as succession failures or confirmed closures.
- Do not interpret cells with fewer than 10 businesses.
- Do not convert missing, suppressed or unavailable values to zero.
- Do not use the available evidence to claim a Niagara succession-failure count, direct succession-risk ranking, or number of jobs at risk.
- Do not provide advice for a named or identifiable business.

## 5. Scope and status

This map links claims in the supplied report sections to figure IDs in `visuals/FIGURE_REGISTER.md`. It does not certify that planned figures have been built, does not change the report text, and does not replace the source-layer Number Trace tables.

Only the IG01 row in `visuals/FIGURE_REGISTER.md` was updated for this work. Other figure-register rows remain under their assigned authors.

**Items requiring confirmation:** the CBC table-reference discrepancy; the final status and scope of IG08; the availability and treatment of later model/impact-analysis outputs; and any report edits made after this map is prepared.


