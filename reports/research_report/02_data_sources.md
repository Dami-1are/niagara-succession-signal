# 02. Data Sources and Evidence Base

## 2.1 Overview and Evidence Classification
To evaluate business succession risk and economic vulnerability across Niagara’s 12 municipalities, this report synthesizes multi-tier administrative records, statistical counts, census context, and macroeconomic benchmarks. Because no single public dataset tracks business ownership transfers or retirement-driven closures directly at the local level, evidence is categorized using strict analytical labels to establish appropriate weight and boundaries for every finding.

## 2.2 Primary Data Sources Table

| Source | Provider | Table or dataset ID | Reference period | Geography | Licence | Role | Used for |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Niagara Employment Inventory (NEI)** | Niagara Region | N/A (Open Data Portal) | 2022–2025 | Niagara Region (12 Municipalities) | Open Government Licence 2.0 – Niagara Region | `observed_niagara` | Establishing local employer business counts, geographic distributions, sector profiles, and establishment duration proxies. |
| **Canadian Business Counts (CBC)** | Statistics Canada | 33-10-1176-01 | TO CONFIRM (Metadata: 2026-01 / Data Sources: June 2026) | Local / Municipal (Niagara Region & CMA) | Statistics Canada Open Licence | `observed_niagara` | Providing official active employer business counts by NAICS industry sector and employee size bands across census subdivisions. |
| **Business Dynamics** | Statistics Canada | 33-10-0087-01, 33-10-0088-01 | 2012–2023 | Ontario (Provincial) | Statistics Canada Open Licence | `benchmark_not_niagara` | Tracking long-term longitudinal entry, exit, and firm continuation rates across industry sectors and firm size bands. |
| **Census Age Structure** | Statistics Canada | 98-10-0022-01 | 2016, 2021 | Niagara Region & Municipalities | Statistics Canada Open Licence | `context` | Analyzing general population demographic aging trends, median age, and senior population ratios across local municipalities. |
| **Census Self-Employment** | Statistics Canada | 98-10-0592-01 | 2021 | Niagara Region | Statistics Canada Open Licence | `proxy` | Assessing self-employed worker demographics by age cohort, gender, and broad industry sector. |
| **StatCan Succession Tables** | Statistics Canada | 33-10-1196-01 to 33-10-1199-01 | 2022 | Ontario (Provincial) | Statistics Canada Open Licence | `benchmark_not_niagara` | Establishing provincial benchmarks on business succession plan adoption, exit timelines, and intended transfer mechanisms. |
| **CFIB Succession Tsunami Report** | Canadian Federation of Independent Business (CFIB) | N/A (Survey Report) | 2022 | Canada (National) | Custom / Citation (CFIB Copyright) | `benchmark_not_niagara` | Supplying national context on small business owner retirement timelines, plan readiness, and exit motivations. |

---

## 2.3 Detailed Description of Sources

### Niagara Employment Inventory (NEI)
The Consolidated Niagara Employment Inventory provides door-to-door municipal business registration and survey data across Niagara’s 12 municipalities. It contains local establishment details, municipal locations, North American Industry Classification System (NAICS) codes, and employee size categories. It can show high-resolution municipal business density and business duration proxies. It cannot show business owner demographics, financial solvency, or ownership transfer intent.

### Canadian Business Counts (CBC)
Statistics Canada Table 33-10-1176-01 offers semi-annual administrative counts of active employer establishments operating within Canadian census subdivisions. It can show official employer baseline counts categorized by NAICS sector and standardized employee size bands for Niagara's municipalities. It cannot show business age, owner identities, operational continuity, or specific causes of business termination.

### Business Dynamics by Industry and Firm Size
Statistics Canada Tables 33-10-0087-01 and 33-10-0088-01 provide annual longitudinal measures of active employer businesses, entrants, incumbents, and exits across Ontario. It can show structural firm entry and exit rates across industry sectors and size classes over a 10+ year horizon. It cannot isolate Niagara-specific figures, nor can employee-based exit metrics be interpreted as owner retirements or succession events.

### Census Age Structure
Statistics Canada Table 98-10-0022-01 provides population counts by single year of age, average age, and median age across Canada’s census divisions and subdivisions. It can show population aging patterns and demographic shifts across Niagara municipalities between 2016 and 2021. It cannot show the age profile of business owners or self-employed individuals.

### Census Class of Worker / Self-Employment
Statistics Canada Table 98-10-0592-01 provides cross-tabulated data on class of worker, self-employment status, age structure, gender, and industry. It can show demographic distributions of self-employed individuals operating in Niagara as operational proxies. It cannot distinguish between unincorporated sole proprietors, independent freelancers, and equity-holding small business employers.

### StatCan Succession Planning Benchmarks
Statistics Canada Tables 33-10-1196-01 through 33-10-1199-01 provide survey-based estimates on business succession planning across Ontario industries. It can show provincial proportions of businesses with formal or informal succession plans, planned exit horizons, and preferred transfer channels. It cannot provide localized estimates for Niagara or project individual firm behavior.

### CFIB Succession Tsunami Report
The 2022 Canadian Federation of Independent Business survey report measures small business ownership transition intentions nationwide. It can show national owner retirement horizons, primary drivers of ownership exit, and systemic barriers to succession. It cannot be treated as a statistically representative sample for Niagara local municipalities.

---

## 2.4 Definition of Evidence Labels
To prevent misinterpretation, all findings throughout this report carry explicit evidence labels as defined in `REPORT_STANDARDS.md`:

1. **`observed_niagara`**: Direct empirical observations collected within the 12 municipalities of Niagara Region (e.g., NEI municipal business counts, local CBC establishment totals).
2. **`proxy`**: Indirect operational indicators used to estimate unobserved phenomena within Niagara (e.g., using older self-employed workers as a proxy for aging business owners).
3. **`context`**: Broad background demographic or economic indicators that describe the local operating environment without directly measuring business operations (e.g., municipal population median age).
4. **`benchmark_not_niagara`**: External provincial or national statistical datasets used as comparative standards (e.g., Ontario Business Dynamics exit rates, CFIB national succession survey figures).

---

## 2.5 The Primary Data Gap
A central finding of this data architecture review is the complete absence of a public, integrated data source that links Niagara business establishments directly to owner age, retirement intentions, named successors, or reasons for closure. 

While Statistics Canada and CFIB surveys capture succession intentions at the provincial and national levels, these represent macro benchmarks, not local Niagara observations. Furthermore, administrative exits recorded in Business Dynamics measure employee payroll activity rather than ownership transfers. Consequently, local succession risk must be inferred by combining observed local business density with proxy and context indicators, rather than measured directly.

---

## 2.6 Raw Data Handling and Data Integrity
All raw datasets retrieved for this report are preserved without modification in `data/raw/` (or `data/raw/statcan/`). Cleaning, filtering, crosswalk harmonizations, and feature transformations are performed exclusively within isolated automated build scripts, depositing cleaned datasets into `data/interim/` and `data/processed/layer/`. Missing values, suppressed observations (marked with `x` or `..` in StatCan records), and unallocated entries were retained as missing to preserve analytical validity.

---

## 2.7 Number Trace Table

| Number / Value | Plain Language Description | Exact File Source Name |
| :--- | :--- | :--- |
| **12** | Number of lower-tier municipalities in Niagara Region | `README.md` / `docs/LAYER_DATA_DICTIONARY.md` |
| **33-10-1176-01** | Statistics Canada Canadian Business Counts table ID | `data/raw/DATA_SOURCES.md` |
| **33-10-0087-01** | Statistics Canada Business Dynamics by Industry table ID | `data/raw/DATA_SOURCES.md` |
| **33-10-0088-01** | Statistics Canada Business Dynamics by Size table ID | `data/raw/DATA_SOURCES.md` |
| **98-10-0022-01** | Statistics Canada Census Age Structure table ID | `data/raw/DATA_SOURCES.md` |
| **98-10-0592-01** | Statistics Canada Census Self-Employment table ID | `data/raw/DATA_SOURCES.md` |
| **33-10-1196-01 to 33-10-1199-01** | Statistics Canada Succession Planning benchmark tables | `data/raw/DATA_SOURCES.md` |
| **2022–2025** | Reference period for Consolidated NEI dataset | `data/raw/DATA_SOURCES.md` |
| **2012–2023** | Reference period for Business Dynamics benchmark dataset | `data/raw/DATA_SOURCES.md` |
| **2016, 2021** | Reference census years for demographic age comparisons | `data/raw/DATA_SOURCES.md` |
| **2022** | Reference year for StatCan and CFIB succession survey benchmarks | `data/raw/DATA_SOURCES.md` |