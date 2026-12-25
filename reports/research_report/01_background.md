# 01. Background and Scope

**Author:** Stephen Olusoji Ayankoso
**Date:** 2026-10-27
**Status:** in review

## 1.1 The problem

A business does not always close because it is failing. A viable business can also close because its owner retires or leaves and no successor or buyer takes over. In the data, the two look the same: the business is simply gone.

The two situations call for different responses. A failing business may need help with demand or finances. A healthy business without a successor needs a buyer or a transition plan, ideally well before the owner leaves.

This report looks at where small-business succession could matter in Niagara Region, Ontario. It asks what the available public data can and cannot show about this question.

Terms used in this report:

- **NAICS** (the North American Industry Classification System) groups businesses into industry sectors.
- **Size band** groups businesses by number of employees.
- **Proxy** is an indirect measure of something the data do not measure directly.
- **Benchmark** is a figure for a wider area, such as Ontario or Canada, used for comparison. It is not a Niagara result.

## 1.2 Why Niagara

Niagara Region has 12 local municipalities, so the analysis can look at differences between places. The 12 are Fort Erie, Grimsby, Lincoln, Niagara Falls, Niagara-on-the-Lake, Pelham, Port Colborne, St. Catharines, Thorold, Wainfleet, Welland and West Lincoln.

Small businesses dominate the region. Canadian Business Counts records 14,395 employer businesses in Niagara (January 2026), and 98.1% of them have between 1 and 99 employees (`observed_niagara`). In the Niagara Employment Inventory, retail trade, accommodation and food services, and other services together make up 51.1% of operating businesses (2025, `observed_niagara`).

The challenge brief also notes that Niagara Region added succession-planning questions to its 2026 inventory. Those responses are not part of the public data used in this report.

## 1.3 Core research question

> "Which parts of the Niagara small-business economy are most exposed to owner-succession risk over the next 5–10 years; how many businesses and jobs does that represent; where is the risk concentrated by sector and municipality; and what specific, evidence-based actions should government and the private sector take to prevent avoidable closures?"

Source: DataraFlow Founder Challenge 2026, brief section 2.2.

## 1.4 Research questions

The core question is broken into ten smaller questions. Under each, we say how far this report answers it. Several questions cannot be answered yet, because no public source measures succession in Niagara. The forecasting model (4.5) and the local-economy impact analysis (4.7) are not finished.

1. **How is Niagara's small-business population distributed across sectors and municipalities?**
   *Answered, with a caution.* Two sources count Niagara businesses and they count different things. See section 04.

2. **What historical patterns exist in business entries and exits?**
   *Partly answered.* Entry and exit rates exist for Ontario only (Ontario benchmark, not a Niagara result). Niagara and municipal entry and exit are not measured.

3. **What available indicators or proxies can help measure succession exposure?**
   *Partly answered.* The data layer holds proxies such as business age, inventory turnover and estimated jobs. None of them measures succession. See section 05.

4. **Which sectors appear most exposed to succession risk?**
   *Not yet answered.* The data layer has no risk scores. This needs the model (4.5).

5. **Which municipalities appear most exposed to succession risk?**
   *Not yet answered.* Same reason as question 4.

6. **How many businesses could potentially be affected over the next 5 to 10 years?**
   *Not yet answered.* This needs the model (4.5) and the impact analysis (4.7).

7. **How many jobs could potentially be exposed?**
   *Not yet answered.* The report gives estimated jobs from size bands (a proxy), not jobs exposed to succession.

8. **To what extent can the available data distinguish succession-related risk from ordinary business failure?**
*Answered: it cannot.* No source records why a Niagara business closed, so the data cannot separate the two. See section 06.

9. **What could estimated succession risk mean for Niagara's local economy?**
   *Not yet answered.* This needs the impact analysis (4.7).

10. **What evidence-based actions could government and private-sector stakeholders consider?**
    *Partly answered.* Recommendations about data collection rest on the findings now. Recommendations about targeting wait for 4.5 and 4.7. See section 07.

## 1.5 Scope

- **Geography:** Niagara Region, Ontario, Canada, and its 12 municipalities where the data allow.
- **Level:** aggregate only (municipality, sector and size band).
- **Horizon:** the next 5 to 10 years.

## 1.6 Out of scope

- No profiles of individual business owners, and no identification of owners who may retire.
- No prediction that a named business will close.
- No advice to any individual or identifiable business, and no brokering of sales.
- No conclusions that the available evidence does not support.

## Number trace

| Number in text | Value | Layer file | Column or measure | Evidence label | Source and period |
|---|---|---|---|---|---|
| Niagara municipalities | 12 | `cbc_municipality_sector.csv` | distinct `geography` values at municipality level | `observed_niagara` | Statistics Canada 33-10-1176-01, January 2026 |
| CBC employer businesses | 14,395 | `cbc_municipality_sector.csv` | `business_count`, municipalities summed | `observed_niagara` | Statistics Canada 33-10-1176-01, January 2026 |
| Share with 1 to 99 employees | 98.1% | `cbc_municipality_sector.csv` | `small_business_share_1_99` | `observed_niagara` | Statistics Canada 33-10-1176-01, January 2026 |
| Top three sectors, share of NEI businesses | 51.1% | `core_municipality_sector.csv` | `top3_sector_share_pct`, Niagara row | `observed_niagara` | NEI, 2025 |
| Forecast horizon | 5 to 10 years | not a layer value | `README.md`, scope | not applicable | Project scope |
| Number of research questions | 10 | not a layer value | `README.md`, research questions | not applicable | Project documentation |