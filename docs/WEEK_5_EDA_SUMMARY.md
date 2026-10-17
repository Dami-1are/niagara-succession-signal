# Week 5 — EDA Summary

**Issue:** Week 5: EDA Coordination, Data Integration Readiness, and Quality Review  
**Branch:** `week5-eda-integration-review`  
**Related deliverables:** 4.1, 4.2, 4.4

All numbers below are taken from the team's notebooks in `notebooks/03_eda/`. Each finding says whether it is **Niagara observed**, **Ontario/Canada benchmark** or **context**.

---

## 1. The six analyses

| # | Notebook | Dataset | Level | Type |
|---|---|---|---|---|
| 1 | `03_nei_business_distribution.ipynb` | NEI | Niagara, 12 municipalities | Observed |
| 2 | `03_business_counts_eda.ipynb` | Canadian Business Counts (2026-01) | Niagara, 12 municipalities | Observed |
| 3 | `03_business_dynamics_eda.ipynb` | Business Dynamics | Ontario | Benchmark |
| 4 | `03_census_age_eda.ipynb` | Census age (2016, 2021) | Niagara + 12 municipalities | Context |
| 5 | `03_census_self_employment_eda.ipynb` | Census self-employment (2021) | Niagara CD | Context |
| 6 | `03_succession_benchmarks_eda.ipynb` | StatCan 33-10-1196 to 1199, CFIB | Ontario / Canada | Benchmark |

---

## 2. Findings by theme

### A. Business concentration (Niagara observed)
- **By municipality.** St. Catharines (32,885) and Niagara Falls (22,430) hold about 56% of the 98,065 NEI records; with Welland the top three hold about two-thirds. Wainfleet (537) and West Lincoln (1,600) have the fewest records. *(NEI notebook; records summed over survey years, not unique businesses.)*
- **By sector.** Retail trade (21,960 records), Accommodation and food services (14,252), Other services (13,272) and Health care and social assistance (10,453) hold about 61% of records; the top 10 sectors about 87%. *(NEI notebook.)*
- **Why it matters.** Regional results will be driven by a few municipalities and sectors, and small municipalities will have very thin samples.

### B. Small-business structure (Niagara observed)
- **Micro-businesses (1–4 employees) are 53.07%** of Niagara employer businesses (7,639 of 14,395), and **small businesses (1–99) are 98.10%**. The micro share is 51.46% among classified businesses. *(Canadian Business Counts, 2026-01; micro is a subset of small, so the shares are not added.)*
- In NEI, Small (5–99) and Micro together are about 97% of records that have a size band. About a third of records have no size band (closed/vacant or undetermined). *(NEI notebook.)*
- **Why it matters.** Niagara is overwhelmingly a micro and small business economy, which matches the profile where succession is hardest.

### C. Demographic patterns (context, not owner age)
- **Niagara population 65+ grew 16.2%** (95,845 to 111,350) between 2016 and 2021, faster than total population (+6.7%, 447,890 to 477,940). The 65+ share rose from 21.4% to 23.3%. *(Census age notebook.)*
- **Large municipal variation in 2021:** from 15.7% (Thorold) to 36.2% (Niagara-on-the-Lake); Fort Erie and Pelham (27.3%) and Port Colborne (26.8%) are above the regional 23.3%. The 65+ share rose in 11 of 12 municipalities. *(Census age notebook.)*
- **Self-employment (Niagara CD, 2021):** the 55–64 group has the highest count (7,460) and 65+ has 4,560; Construction has the highest industry count (4,605). Men+ are about 61.7% and Women+ about 38.3% of the combined count. *(Self-employment notebook.)*
- **Caveat.** Population age is not owner age and self-employment is not business ownership (R07, R19). These are demographic context only.

### D. Business turnover (Ontario benchmark, not Niagara)
- **Exits are a micro-business event.** 2012–2023 average annual exit rates were 15.3% for businesses with under 5 employees, 2.3% for 5–19, 0.8% for 20–49 and 0.3% for 50+. Businesses under 5 employees are about 77% of active businesses but about 97% of exits. *(Business Dynamics notebook.)*
- **No survival analysis is possible:** neither file has business age or entry cohorts. A "100 minus exit rate" continuation proxy is the most that can be shown. *(Business Dynamics notebook.)*
- **An exit is not a failure or a succession closure**: it includes sales, mergers and businesses that drop to zero employees (R03).

### E. Succession evidence (Ontario / Canada benchmark, not Niagara)
- About **18.9% of Ontario businesses intend to sell or transfer within 10 years**, 43.0% do not, and **38.1% are unsure**. Of those intending to, 33.7% say within 2 years, 27.5% in 3 to 5, 18.4% in 6 to 10 and 20.4% unknown. *(StatCan 33-10-1196.)*
- **Intent varies by sector:** Accommodation and food services 38.9%, Other services 30.8%, Retail trade 23.0%, down to Health care 9.6% and Information and cultural 5.8%; it is highest (32.2%) where the majority owner is 65+. Several of these cells are quality D. *(StatCan 1196.)*
- **Readiness is weak:** CFIB (Canada, 2022): 9% have a written plan, 45% an informal plan, 46% no plan; 54% name finding a buyer or successor as their top obstacle. In Ontario, 52.7% expect qualified buyers but only 17.4% have enough time and resources, and 1.5% would use government programs. About 37.5% rate scaling down or closing as very or somewhat likely if no buyer is found. *(CFIB p. 11, 14; StatCan 1197, 1199.)*
- **CFIB and StatCan are not combined.** The 76% (CFIB owners planning to exit) and 18.9% (StatCan businesses intending to sell/transfer) answer different questions about different populations.

---

## 3. Review of the team EDA contributions

Checks made while preparing this summary: each notebook was opened, its inputs, saved outputs and stated limitations were read, and key figures were compared with the cleaned files where possible. The succession notebook (6) was written and executed during this work.

| Notebook | Cleaned input used | Double-counting handled | Limitations documented | Outputs saved | Reviewer note |
|---|---|---|---|---|---|
| 1 NEI | Yes | Notes records vs unique `nei_id`; excludes aggregate rows from interpretation | Yes | Yes | Counts are records over eight years; for 4.1, one year and operating-only should be chosen |
| 2 CBC | Yes | Uses 2-digit NAICS and size bands only; `Total, with employees` as control, not added | Yes | Yes | NEI comparison items marked "to be confirmed" must be verified before numeric comparison |
| 3 Business Dynamics | Yes | Uses 4 non-overlapping size groups; 2012–23 for one NAICS edition | Yes | Yes (9 figures) | Strong notebook; clear Ontario-only warning |
| 4 Census age | Yes | Single-year ages summed into non-overlapping groups; regional total excluded from rankings | Yes | Yes | Cells run out of order and one leftover debug cell errors; restart and re-run before merge. Notes small discrepancies (−25, +30) likely from random rounding; unadjusted |
| 5 Self-employment | Yes | Seven non-overlapping age groups | Yes | Yes | Cells run out of order; re-run. Niagara CD only, cannot go to municipal level |
| 6 Succession benchmarks | Yes (merged) | Does not add scenarios or sum across surveys; CFIB multi-response percentages not summed | Yes | Yes (3 figures) | CFIB exit-method labels corrected before merge. One fix remains: "Q1 2026" appears in two chart titles, a comparison table and the text. The StatCan metadata for tables 33-10-1196 to 1199 says "third quarter of 2026" (Canadian Survey on Business Conditions, collected 2 July to 6 August 2026), so it should read Q3 2026 and the charts need regenerating. The structured CFIB file also omits the report's "wind down (close) the business" figure (17%) and "don't know" (9%) |

**Items for owners to confirm (not verified by recalculation):**
- Succession notebook (6): correct "Q1 2026" to "Q3 2026" in the notebook and regenerate the three charts.
- Notebooks 1–5 were reviewed by reading their saved outputs and text; they were **not all re-executed** here. A clean re-run of each from the cleaned files should be done before the PR is merged.
- Confirm that the NEI notebook's "records" language is carried into any report wording (records are not businesses).

---

## 4. Findings that feed later work

| Need | What the EDA supports | Status |
|---|---|---|
| Where businesses are concentrated | Municipality and sector concentration in NEI | Ready |
| Size structure | CBC and NEI agree that micro and small dominate | Ready |
| Sector prioritisation for playbook (4.6) | Retail, Accommodation and food, Other services | Ready, with Ontario benchmark caveat |
| Municipal context (4.7) | 65+ share varies from 15.7% to 36.2% | Context only |
| Forecast design (4.5) | Size is the sharpest dividing line for exits; no municipal exit data | Design input only |
| Jobs exposed | **Not supported yet**: no exact employment in NEI | Gap |
| Succession risk score or municipal estimate | **Not supported**: no Niagara succession variable | Gap, deliberately not attempted |

## 5. Remaining gaps
See section 6 of `docs/WEEK_5_INTEGRATION_READINESS.md`.
