# 02. Data Sources and Evidence Base

**Author:** Stephen Olusoji Ayankoso
**Date:** 2026-10-27
**Status:** in review

## 2.1 Overview

This report uses open or properly licensed data only. No single public source measures succession for Niagara businesses. The sources therefore play different roles, and every statistic in the report carries one of four evidence labels (section 2.4). Licences are taken from `references/DATA_LICENSES.md`, and every source is attributed.

## 2.2 Source table

| Source | Provider | Table or dataset | Reference period | Geography | Licence | Role | Used for |
|---|---|---|---|---|---|---|---|
| Consolidated Niagara Employment Inventory (NEI) | Niagara Region (Niagara Open Data) | "Consolidated NEI Opendata" | 2022 to 2025 | 12 municipalities | Open Government Licence 2.0 - Niagara Region | `observed_niagara` (counts); `proxy` (business age, turnover) | Counting Niagara business records by municipality, sector and size |
| Canadian Business Counts (CBC) | Statistics Canada | 33-10-1176-01 | January 2026 | 12 municipalities | Statistics Canada Open Licence | `observed_niagara` | Counting employer businesses by sector and size band |
| Business Dynamics | Statistics Canada | 33-10-0087-01 (industry), 33-10-0088-01 (firm size) | 2012 to 2023 | Ontario | Statistics Canada Open Licence | `benchmark_not_niagara` | Ontario business entry and exit rates |
| Census age | Statistics Canada | 98-10-0022-01 | 2016 and 2021 | 12 municipalities and Niagara | Statistics Canada Open Licence | `context` | Population age structure |
| Census self-employment | Statistics Canada | 98-10-0592-01 | 2021 | Niagara (whole region) | Statistics Canada Open Licence | `context` | Self-employment by age and sector |
| Business succession statistics | Statistics Canada | 33-10-1196-01 to 33-10-1199-01 | 2026 | Ontario | Statistics Canada Open Licence | `benchmark_not_niagara` | Ontario succession intentions and related measures |
| Succession Tsunami (CFIB) | Canadian Federation of Independent Business | Report (2022); survey 27 June to 17 August 2022 | 2022 | Canada | Report marked (c) CFIB, no separate licence text. CFIB website terms allow reproduction for research without charge. Consent is needed for commercial use. | `benchmark_not_niagara` | National succession findings |

The CBC reference period is January 2026, as recorded in the table metadata. The table title reads June 2026. Statistics Canada advises against using these data as a time series. The challenge brief lists Canadian Business Counts as tables 33-10-0096-01 and 33-10-0097-01. This report uses 33-10-1176-01, the table recorded in the project's raw data and licence files.

## 2.3 What each source can and cannot show

**NEI.** An inventory of public-facing business records of all sizes, including businesses with no employees. It can show where businesses are by municipality, sector and size band. It cannot show who owns a business, the owner's age, financial health or plans to sell. A record marked closed or vacant is not necessarily a closure.

**Canadian Business Counts.** A semi-annual Statistics Canada count of employer businesses (businesses with at least one employee). It can show employer business counts by sector and size band for each municipality. It cannot show business age, owners or why a business stops operating.

**Business Dynamics.** Statistics Canada measures of entering, continuing and exiting employer businesses, for Ontario only. It can show how entry and exit rates vary by sector and firm size. An exit means an employer business is no longer active as an employer. It does not show a closure or why it happened, and it is not a Niagara result.

**Census age.** Population counts by age for 2016 and 2021. It can show how old Niagara's population is. Population age is not owner age, and the table says nothing about business owners.

**Census self-employment.** Self-employed workers by age and sector, for Niagara as a whole (a 25% sample with random rounding). It can show who is self-employed. Self-employment is not business ownership, and the table has no municipal split.

**Business succession statistics.** Statistics Canada survey estimates for Ontario businesses, including intentions to sell or transfer. They can show Ontario patterns. They cannot show what Niagara owners plan, and some values are suppressed, not available or flagged for caution.

**Succession Tsunami (CFIB).** A national survey report by CFIB. It can give national context on succession planning. It is not a Niagara or Ontario result, and it does not come with a stated sampling design for Niagara.

## 2.4 Evidence labels

These are the `evidence_type` values in the data layer, as defined in `REPORT_STANDARDS.md`.

- **`observed_niagara`:** counted for Niagara, for example 14,395 employer businesses (CBC, January 2026).
- **`proxy`:** an indirect signal. Estimated jobs are a proxy: they are estimated from size bands, not observed employment.
- **`context`:** background that is not about owners, for example the share of Niagara's population aged 65 or over. This is population age, not owner age.
- **`benchmark_not_niagara`:** an Ontario or Canada figure, used for comparison only. It is never a Niagara result.

## 2.5 The data gap

No public source gives Niagara owner age, retirement intentions, a named successor or the reason a business closed. Ontario and Canada sources report succession intentions for wider areas, and these are not Niagara results. The data layer therefore describes Niagara's businesses and the surrounding context. It does not measure succession risk in Niagara. Section 06 sets out the limits in full.

## 2.6 How the data were handled

Raw files are kept unchanged in `data/raw/`. Cleaned files are stored separately in `data/interim/`, and the aggregated data layer is built from them in `data/processed/layer/`. Missing and suppressed values stay missing and are never turned into zero. The build process is described in `03_methods.md`.

## Number trace

| Number in text | Value | Layer file | Column or measure | Evidence label | Source and period |
|---|---|---|---|---|---|
| Niagara municipalities | 12 | `cbc_municipality_sector.csv` | distinct `geography` values at municipality level | `observed_niagara` | Statistics Canada 33-10-1176-01, January 2026 |
| NEI reference period | 2022 to 2025 | `nei_municipality_sector.csv` | `year` | `observed_niagara` | NEI |
| CBC table ID and period | 33-10-1176-01; January 2026 | `cbc_municipality_sector.csv` | `source`, `ref_period` | `observed_niagara` | Statistics Canada |
| CBC table IDs in the brief | 33-10-0096-01; 33-10-0097-01 | not a layer value | challenge brief, section 8.1 | not applicable | Challenge brief |
| Business Dynamics tables and period | 33-10-0087-01; 33-10-0088-01; 2012 to 2023 | `benchmark_ontario_dynamics_sector.csv`; `benchmark_ontario_dynamics_size.csv` | `source`, `year` | `benchmark_not_niagara` | Statistics Canada |
| Census age tables and years | 98-10-0022-01; 2016 and 2021 | `context_census_age_municipality.csv` | `source`, `year` | `context` | Statistics Canada |
| Census self-employment table and year | 98-10-0592-01; 2021 | `context_selfemployment_niagara.csv` | `source`, `year` | `context` | Statistics Canada |
| Succession tables and period | 33-10-1196-01 to 33-10-1199-01; 2026 | `benchmark_ontario_succession.csv` | `source`, `year` | `benchmark_not_niagara` | Statistics Canada |
| CFIB report year and survey dates | 2022; 27 June to 17 August 2022 | `benchmark_canada_cfib.csv` | `year`, `source` | `benchmark_not_niagara` | CFIB, Succession Tsunami (2022) |
| Census self-employment sample | 25% | `context_selfemployment_niagara.csv` | `source` note | `context` | Statistics Canada Census 2021 |