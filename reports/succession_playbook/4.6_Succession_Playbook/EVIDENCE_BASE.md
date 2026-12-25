# Succession Playbook — Evidence Base



## 1. Purpose



This document records the evidence that may support the generic Niagara small-business succession and acquisition playbook.



The evidence is grouped into three categories:



- **Niagara layer:** Local business data and indirect indicators.

- **Canadian benchmark:** National evidence used for background and context.

- **External/provincial benchmark:** Ontario-level statistics and external research.



The evidence supports a general framework for understanding business continuity and ownership transitions. It does not identify individual businesses that need successors or establish their succession risk.



## 2. Niagara layer evidence



### 2.1 Operating businesses by municipality and sector



- **Source:** Niagara Region, Consolidated NEI Open Data.

- **Project file:** `data/processed/layer/nei_municipality_sector.csv`

- **Source field:** `data/interim/nei_cleaned_deidentified.csv`

- **Period:** 2022 to 2025 (four yearly NEI snapshots).

- **Licence:** Open Government Licence – Niagara Region.

- **Evidence label:** `observed_niagara`

- **Potential use:** Describe the distribution of operating businesses across Niagara municipalities and industry sectors.

- **Limitations:** The data is an administrative business inventory, not a succession register. Small cells must not be interpreted. A business record does not establish owner age, retirement intentions or a need for a successor.



### 2.2 Canadian Business Counts by municipality and sector



- **Source:** Statistics Canada, Table 33-10-1176-01, Canadian Business Counts.

- **Project file:** `data/processed/layer/cbc_municipality_sector.csv`

- **Source file:** `data/interim/canadian_business_counts_niagara_cleaned.csv`

- **Reference period:** 2026-01.

- **Licence:** Statistics Canada Open Licence.

- **Evidence label:** `observed_niagara`

- **Potential use:** Describe employer-business counts by municipality, industry and employee-size band.

- **Limitations:** These are employer-business counts. They do not include non-employer businesses and do not identify ownership or succession intentions. Keep CBC counts separate from NEI counts because the sources use different definitions and coverage.



### 2.3 Business age proxy



- **Source:** Niagara Region NEI, `opening_year`.

- **Project file:** `data/processed/layer/nei_business_age_proxy.csv`

- **Period:** 2022 to 2025 (four yearly NEI snapshots), where an opening year is recorded.

- **Licence:** Open Government Licence – Niagara Region.

- **Evidence label:** `proxy`

- **Potential use:** Describe business maturity using years since the recorded opening year.

- **Limitations:** Business age is not owner age. Opening years may be missing or inaccurate. Age alone does not establish succession risk (risk register R17).



### 2.4 NEI inventory turnover proxy



- **Source:** Niagara Region NEI inventory snapshots.

- **Project file:** `data/processed/layer/nei_turnover_proxy.csv`

- **Period:** Three year-pairs (2022 to 2023, 2023 to 2024, 2024 to 2025). There is no NEI data for 2020 and 2021.

- **Licence:** Open Government Licence – Niagara Region.

- **Evidence label:** `proxy`

- **Potential use:** Describe changes in the recorded business inventory.

- **Limitations:** A record becoming closed or vacant is not necessarily a business closure. A new listing is not necessarily a new business. Changes may reflect data coverage, listing updates, relocation or status changes. The reason for a change is unknown. This is not a succession measure (R03, R17).



### 2.5 Micro-business share



- **Source:** Statistics Canada, Table 33-10-1176-01, Canadian Business Counts; size-band crosswalk.

- **Project file:** `data/processed/layer/cbc_municipality_sector.csv`

- **Reference period:** 2026-01.

- **Licence:** Statistics Canada Open Licence.

- **Evidence label:** `proxy`

- **Potential use:** Describe the share of employer businesses with 1–4 employees.

- **Limitations:** This excludes non-employer businesses and does not measure owner-operators, owner age or succession plans (R17).



### 2.6 Sector composition



- **Sources:** Niagara Region NEI and Statistics Canada Canadian Business Counts.

- **Project files:** `data/processed/layer/nei_municipality_sector.csv` and `data/processed/layer/cbc_municipality_sector.csv`

- **Periods:** NEI 2022 to 2025 (four yearly snapshots); CBC reference period 2026-01.

- **Licences:** Open Government Licence – Niagara Region; Statistics Canada Open Licence.

- **Evidence label:** `observed_niagara`

- **Potential use:** Describe the distribution of businesses across industry sectors. NEI and CBC counts are shown separately and are never added, averaged or merged.

- **Limitations:** Sector composition provides context; it does not prove that a business will close, transfer or face succession difficulties (R17).



### 2.7 Population age context



- **Source:** Statistics Canada Census age data, Table 98-10-0022-01.

- **Project file:** `data/processed/layer/context_census_age_municipality.csv`

- **Reference periods:** 2016 and 2021.

- **Licence:** Statistics Canada Open Licence.

- **Evidence label:** `context`

- **Potential use:** Describe the age composition of Niagara communities, including residents aged 55–64 and 65 or older.

- **Limitations:** Resident age is not business-owner age. Population age cannot establish owners' retirement intentions or business succession risk (R19, R17).



### 2.8 Self-employment context



- **Source:** Statistics Canada Census self-employment data, Table 98-10-0592-01.

- **Project file:** `data/processed/layer/context_selfemployment_niagara.csv`

- **Reference period:** Census 2021.

- **Licence:** Statistics Canada Open Licence.

- **Evidence label:** `context`

- **Potential use:** Describe age patterns among self-employed people by sector at Niagara-wide level.

- **Limitations:** Self-employment is not the same as business ownership. This is Niagara-wide, not municipal-level evidence. It uses a 25% sample with random rounding (R07, R17).



## 3. Ontario benchmark evidence



### 3.1 Intention to sell or transfer ownership



- **Source:** Statistics Canada, Table 33-10-1196-01, *Intentions for businesses to sell or transfer ownership within the next 10 years*.

- **Project file:** `data/processed/layer/benchmark_ontario_succession.csv`

- **Reference period:** Q3 2026.

- **Finding:** 18.9% for Ontario, all industries, all size groups.

- **Licence:** Statistics Canada Open Licence.

- **Evidence label:** `benchmark_not_niagara`

- **Potential use:** Provide provincial context on reported intentions to sell or transfer ownership.

- **Limitations:** This is an Ontario benchmark, not a Niagara result. It measures reported intentions, not completed transfers. It must not be presented as the percentage of Niagara businesses planning to sell.



### 3.2 Ontario business dynamics by firm size



- **Source:** Statistics Canada, Table 33-10-0088-01, Business Dynamics by firm size.

- **Project file:** `data/processed/layer/benchmark_ontario_dynamics_size.csv`

- **Reference period:** 2012–2023, subject to available records.

- **Licence:** Statistics Canada Open Licence.

- **Evidence label:** `benchmark_not_niagara`

- **Potential use:** Provide context on employer-business entry and exit patterns by size.

- **Limitations:** An exit means an employer business is no longer active as an employer. It does not necessarily mean closure or succession. Derived exit rates must retain their calculation method and size-group definition. The `Less than 5 employees` group is marked `not_comparable` and must not be treated as directly comparable to other size bands.



### 3.3 Ontario business dynamics by sector



- **Source:** Statistics Canada, Table 33-10-0087-01, Business Dynamics by industry.

- **Project file:** `data/processed/layer/benchmark_ontario_dynamics_sector.csv`

- **Reference period:** 2012–2023.

- **Licence:** Statistics Canada Open Licence.

- **Evidence label:** `benchmark_not_niagara`

- **Potential use:** Provide Ontario-wide context on employer-business activity and exit patterns by sector.

- **Limitations:** Ontario-wide benchmark, not a Niagara result. An employer-business exit does not establish why a business stopped being active and is not a succession-related closure rate.



### 3.4 Ontario sale and transfer expectations, considerations and scenarios

- **Sources:** Statistics Canada, Canadian Survey on Business Conditions, third quarter of 2026: Table 33-10-1197-01 (expectations related to selling or transferring the business), Table 33-10-1198-01 (considerations related to the sale or transfer of the business) and Table 33-10-1199-01 (likelihood of various scenarios if a business is unable to find a suitable buyer or successor).

- **Project file:** `data/processed/layer/benchmark_ontario_succession.csv` (the table is named in `table_id`).

- **Reference period:** Q3 2026.

- **Licence:** Statistics Canada Open Licence.

- **Evidence label:** `benchmark_not_niagara`

- **Potential use:** Provide Ontario context on what businesses expect, consider and anticipate when selling or transferring, including what they expect if no buyer or successor is found.

- **Limitations:** Ontario benchmarks, not Niagara results. They record reported expectations and considerations, not completed transfers or closures. Many values carry quality flags D, E or F and must be shown with a "use with caution" note. Suppressed values stay missing, not zero. Check whether the categories in a table are mutually exclusive before adding any together. Verify each figure's category, quality flag and reference period before quoting it.

## 4. Canadian benchmark evidence



### 4.1 CFIB succession evidence



- **Source:** Canadian Federation of Independent Business (CFIB), *Succession Tsunami* (2022).

- **Project file:** `data/processed/layer/benchmark_canada_cfib.csv`

- **Supporting evidence notes:** `docs/data_audits/CFIB_SUCCESSION_EVIDENCE_NOTES.md`

- **Survey period:** 27 June–17 August 2022.

- **Population:** 2,479 Canadian small-business owners.

- **Source access date:** 2 October 2026.

- **Licence/copyright:** CFIB copyright; website terms apply. Attribute the report, paraphrase findings and do not redistribute the report. Obtain permission before commercial redistribution.

- **Evidence label:** `benchmark_not_niagara`



**Recorded findings**



| Topic | Finding | Value | Source page |
|---|---|---:|---:|
| Exit intention | Owners planning to exit within 10 years | 76% | 4 |
| Exit method | Unrelated buyer(s) | 49% | 8 |
| Exit method | Family member(s) | 24% | 8 |
| Exit method | Employee(s) | 23% | 8 |
| Exit method | Transfer to family by inheritance | 21% | 8 |
| Exit method | Wind down (close) the business | 17% | 8 |
| Succession planning | Formal written plan | 9% | 11 |
| Succession planning | Informal unwritten plan | 45% | 11 |
| Succession planning | No succession plan | 46% | 11 |
| Planning by timeline | Formal plan, intending to exit within 12 months | 16% | 12 |
| Planning by timeline | Informal plan, intending to exit within 12 months | 54% | 12 |
| Planning by timeline | Formal plan, intending to exit in 6–10 years | 6% | 12 |
| Planning by timeline | Informal plan, intending to exit in 6–10 years | 44% | 12 |
| Succession barriers | Finding a buyer or suitable successor | 54% | 14 |



**Interpretation limits**



- These are Canadian survey findings, not Niagara or Ontario estimates.

- Exit intention does not mean a confirmed business transfer or succession outcome.

- The exit-method percentages are not mutually exclusive and must not be added together.

- Planning-by-timeline percentages apply only to the respective timeline groups, not all respondents.

- The 54% finding relates to a reported obstacle; it is not a probability of business failure or closure.

- The report's approximate ±2.0 percentage-point margin-of-error note refers to a hypothetical probability sample of the same size. It is not the CFIB survey's own margin of error.

- Keep exit intention, exit method, planning status, planning by timeline and reported barriers as separate concepts.



## 5. Evidence framing for the playbook



The evidence may support a generic discussion of:



1. Why business continuity and succession planning deserve attention.

2. The importance of preparing early and considering different potential successor routes.

3. The need to understand business operations, records, dependencies and continuity requirements.

4. Common challenges such as finding a suitable buyer or successor and the absence of a written plan.

5. Why local business data, provincial benchmarks and national survey evidence must be distinguished.



**12–18 month lead-time idea:** This is a proposed brief-framing idea, not an established finding from the evidence reviewed here. Do not present it as a research-backed universal timeline unless an appropriate source is identified.



## 6. Evidence and reporting rules



- Label local observed evidence `observed_niagara`, indirect indicators `proxy`, background information `context`, and external/provincial figures `benchmark_not_niagara`.

- For every proxy, state what it measures and what it does not measure.

- Describe Ontario figures as an Ontario benchmark, not a Niagara result. Describe CFIB findings as Canadian benchmarks.

- Do not combine or average NEI and CBC business counts. They have different coverage and definitions.

- Do not interpret small cells; retain missing or suppressed values as missing, not zero.

- Do not use resident age as business-owner age or self-employment as a direct count of business owners.

- Do not describe NEI inventory changes or employer-business exits as succession-related closures.

- Do not identify or rank individual businesses or owners. Use aggregate evidence only.

- Do not imply correlation proves causation.

- Preserve source attribution, reference periods, licence conditions, definitions and calculation methods.

- Do not silently impute missing values. Record uncertainty and assumptions.

- Any claim not yet supported by a verified source must be marked `TO CONFIRM` or `PROPOSED`.



## 7. Source licences and attribution



**Niagara Region NEI**



Contains information licensed under the Open Government Licence – Niagara Region. The source data was downloaded on 28 September 2026; the licence page was checked on 18 October 2026. The licence does not cover personal information. Do not use Niagara Region names or logos or imply endorsement. Use aggregate, de-identified outputs only.



**Statistics Canada**



Statistics Canada datasets used in this evidence base are under the Statistics Canada Open Licence. Required attribution:



> Adapted from Statistics Canada, [title], Table [ID], [reference period]. This does not constitute an endorsement by Statistics Canada of this product.



**CFIB**



CFIB's *Succession Tsunami* (2022) is copyrighted material. Attribute the report and paraphrase its findings. Do not redistribute the report. Obtain consent before commercial redistribution.



## 8. Outstanding verification



- Confirm the final source periods and any quality or suppression flags for the specific records selected for publication.

- Verify the current federal capital-gains rules and legislative status before mentioning any 2026 capital-gains change in the playbook. Record the official source and date checked in `OUTLINE.md`.

- Do not include tax rates, valuation guidance or transaction-specific recommendations in this generic playbook.

## 9. Row index for the playbook (added Week 10, branch `week10-playbook-draft`)

This section was added so that each claim in `reports/succession_playbook/PLAYBOOK.md` can cite a stable row. Sections 1 to 8 are unchanged. IDs: `EB-` plus the section number for entries in Sections 2 and 3; `EB-CF01` to `EB-CF14` for the rows of the CFIB table in Section 4.1, in table order; `EB-5.1`, `EB-6` and `EB-8` for Sections 5, 6 and 8; `EB-F1` for statements without a verified evidence source (marked PROPOSED) and `EB-R1` for the capital-gains policy record.

| Row | Source section | What the row supports | Label | Register ID | Layer file |
|---|---|---|---|---|---|
| EB-1 | 1 | Evidence supports a general framework; it does not identify businesses that need successors | context | F13 | - |
| EB-2.1 | 2.1 | NEI operating businesses by municipality and sector (9,759 operating businesses, 2025; 661 records without size band) | observed_niagara | F01, F02, F04 | nei_municipality_sector.csv; core_reconciliation_summary.csv |
| EB-2.2 | 2.2 | CBC employer businesses by municipality and sector (14,395, 2026-01) | observed_niagara | F01, F02 | cbc_municipality_sector.csv |
| EB-2.3 | 2.3 | Business age proxy from NEI opening year | proxy | F11 | nei_business_age_proxy.csv |
| EB-2.4 | 2.4 | NEI inventory turnover proxy (three year-pairs) | proxy | F12 | nei_turnover_proxy.csv |
| EB-2.5 | 2.5 | Micro-business share (1-4 employees, CBC) | proxy | - | cbc_municipality_sector.csv |
| EB-2.6 | 2.6 | Sector composition (not used in PLAYBOOK.md) | observed_niagara | F03 | nei_municipality_sector.csv; cbc_municipality_sector.csv |
| EB-2.7 | 2.7 | Population age context (23.3% aged 65+, Census 2021) | context | F06 | context_census_age_municipality.csv |
| EB-2.8 | 2.8 | Self-employment context (Census 2021) | context | F07 | context_selfemployment_niagara.csv |
| EB-3.1 | 3.1 | Ontario intention to sell or transfer within 10 years (18.9%, Q3 2026) | benchmark_not_niagara | F09 | benchmark_ontario_succession.csv |
| EB-3.2 | 3.2 | Ontario business dynamics by firm size (not used in PLAYBOOK.md) | benchmark_not_niagara | - | benchmark_ontario_dynamics_size.csv |
| EB-3.3 | 3.3 | Ontario business dynamics by sector (not used in PLAYBOOK.md) | benchmark_not_niagara | F08 | benchmark_ontario_dynamics_sector.csv |
| EB-3.4 | 3.4 | Ontario expectations, considerations and scenarios (Tables 33-10-1197-01 to 1199-01); no figures quoted because of quality flags | benchmark_not_niagara | - | benchmark_ontario_succession.csv |
| EB-4.1 | 4.1 | CFIB, Succession Tsunami (2022): source, survey period, population of 2,479 owners, licence limits | benchmark_not_niagara | F10 | benchmark_canada_cfib.csv |
| EB-CF01 | 4.1 table | Exit intention: owners planning to exit within 10 years, 76% (p. 4) | benchmark_not_niagara | - | benchmark_canada_cfib.csv |
| EB-CF02 | 4.1 table | Exit method: unrelated buyer(s), 49% (p. 8) | benchmark_not_niagara | - | benchmark_canada_cfib.csv |
| EB-CF03 | 4.1 table | Exit method: family member(s), 24% (p. 8) | benchmark_not_niagara | - | benchmark_canada_cfib.csv |
| EB-CF04 | 4.1 table | Exit method: employee(s), 23% (p. 8) | benchmark_not_niagara | - | benchmark_canada_cfib.csv |
| EB-CF05 | 4.1 table | Exit method: transfer to family by inheritance, 21% (p. 8) | benchmark_not_niagara | - | benchmark_canada_cfib.csv |
| EB-CF06 | 4.1 table | Exit method: wind down (close) the business, 17% (p. 8) | benchmark_not_niagara | - | benchmark_canada_cfib.csv |
| EB-CF07 | 4.1 table | Succession planning: formal written plan, 9% (p. 11) | benchmark_not_niagara | - | benchmark_canada_cfib.csv |
| EB-CF08 | 4.1 table | Succession planning: informal unwritten plan, 45% (p. 11) | benchmark_not_niagara | - | benchmark_canada_cfib.csv |
| EB-CF09 | 4.1 table | Succession planning: no succession plan, 46% (p. 11) | benchmark_not_niagara | F10 | benchmark_canada_cfib.csv |
| EB-CF10 | 4.1 table | Planning by timeline: formal plan, exit within 12 months, 16% (p. 12) | benchmark_not_niagara | - | benchmark_canada_cfib.csv |
| EB-CF11 | 4.1 table | Planning by timeline: informal plan, exit within 12 months, 54% (p. 12) | benchmark_not_niagara | - | benchmark_canada_cfib.csv |
| EB-CF12 | 4.1 table | Planning by timeline: formal plan, exit in 6-10 years, 6% (p. 12) | benchmark_not_niagara | - | benchmark_canada_cfib.csv |
| EB-CF13 | 4.1 table | Planning by timeline: informal plan, exit in 6-10 years, 44% (p. 12) | benchmark_not_niagara | - | benchmark_canada_cfib.csv |
| EB-CF14 | 4.1 table | Succession barrier: finding a buyer or suitable successor, 54% (p. 14) | benchmark_not_niagara | - | benchmark_canada_cfib.csv |
| EB-5.1 | 5 | 12-18 month lead-time idea: proposed brief framing, not an established finding | PROPOSED | - | - |
| EB-6 | 6 | Evidence and reporting rules (aggregate only, small cells, no resident-age or self-employment inference, no exits as succession) | rule | - | - |
| EB-8 | 8 | No tax rates, valuation guidance or transaction-specific recommendations in the generic playbook | rule | - | - |
| EB-F1 | OUTLINE 2.2-2.3, 3, 4 | Generic framework statements (stages, considerations, questions). PROPOSED: no external literature has been verified, so none is used. These are not evidence. | PROPOSED | - | - |
| EB-R1 | OUTLINE 6.1; 8 | Capital-gains verification record: Finance Canada deferral announced 31 January 2025; CRA administers the currently enacted inclusion rate (CRA tax tip, 31 January 2025); Prime Minister's Office news release of 21 March 2025 announcing cancellation of the proposed increase (confirmed 19 December 2026); review record of 12 December 2026 notes no 2026 change took effect. The Budget 2025 statement is not verified and is not relied on or cited. | context | - | - |


## 10. Playbook use log (added Week 10)

Sections of `PLAYBOOK.md` that cite each row. Checked by script: every tag in the playbook names a row in the index above, and its label matches the row's label.

| Row | Cited in PLAYBOOK.md sections |
|---|---|
| EB-1 | 2, 2.1, 2.2, 4, 5 |
| EB-2.1 | 2.1, 4.3 |
| EB-2.2 | 2.1 |
| EB-2.3 | 2.1, 4.3 |
| EB-2.4 | 2.1 |
| EB-2.5 | 2.1 |
| EB-2.6 | not used |
| EB-2.7 | 2.1 |
| EB-2.8 | 2.1 |
| EB-3.1 | 2.2 |
| EB-3.2 | not used |
| EB-3.3 | not used |
| EB-3.4 | 2.2, 3.2 |
| EB-4.1 | 2.2 |
| EB-CF01 | 2.2 |
| EB-CF02 | 3.2 |
| EB-CF03 | 3.2 |
| EB-CF04 | 3.2 |
| EB-CF05 | 3.2 |
| EB-CF06 | 3.2 |
| EB-CF07 | 3.1 |
| EB-CF08 | 3.1 |
| EB-CF09 | 3.1, 4.1 |
| EB-CF10 | 3.1, 4.1 |
| EB-CF11 | 3.1, 4.1 |
| EB-CF12 | 3.1 |
| EB-CF13 | 3.1 |
| EB-CF14 | 4.2 |
| EB-5.1 | 3.1 |
| EB-6 | 2.1, 4.6, 5 |
| EB-8 | 6 |
| EB-F1 | 2.2, 2.3, 3, 3.1, 3.2, 3.3, 3.4, 3.5, 4.1, 4.2, 4.3, 4.4, 4.5, 4.6 |
| EB-R1 | 6 |

**Open items carried forward**

- Closed 19 December 2026 (EB-R1): the cancellation of the proposed capital-gains increase is cited to the Prime Minister's Office news release of 21 March 2025. The Budget 2025 statement is not verified and is not cited.
- PROPOSED (EB-5.1): the 12 to 18 month lead-time idea remains proposed brief framing.
- PROPOSED (EB-F1): no external literature has been verified, so Parts Two and Three use only CFIB and Statistics Canada evidence plus generic framework statements.
