# Data availability for the forecasting model (Deliverable 4.5)

**Author:** Adeleye Theophilus
**Date:** 2026-11-21
**Status:** draft

## Purpose

This file records what data exists for each candidate model input before any model is fitted: geography, number of years, sector or size detail, and evidence label. The counts were read from the layer files with a read-only check on 2026-11-21 and are confirmed again by the availability cell in `notebooks/05_modelling/01_model_table.ipynb`. That cell stops with an error if a modelled sector does not have the number of annual points stated below. If it does, correct this file.

## Plain answers to the two questions in the issue

**How many annual points per sector does the Ontario dynamics benchmark have?**
Twelve: one for each year from 2012 to 2023. This holds for the all-sector series and for each of the 16 NAICS sectors that the source publishes, for each of the five yearly measures (`active_businesses`, `entrants`, `exits`, `entry_rate`, `exit_rate`). The firm-size file also has twelve annual points for each of its four size groups, but only for all sectors together. The Ontario series ends in 2023, so the layer holds no Ontario actuals for 2024 or later.

**Is there any multi-year Niagara series?**
There is no Niagara exit series. The only multi-year Niagara data are short NEI inventory series: four yearly snapshots (2022, 2023, 2024, 2025), which give three year-pairs (2022-2023, 2023-2024, 2024-2025) in `nei_turnover_proxy.csv`. They count records that were newly listed or became closed or vacant. A record that became closed or vacant is not necessarily a closure, and a new listing is not necessarily a new business. There is no NEI data for 2020 and 2021. Three year-pairs are too few to fit or validate a model, and the series is a `proxy`, not an exit measure. CBC is a single snapshot (2026-01) and is not a time series (risk register R20).

## Candidate model inputs

| Input | Layer file and measure | Geography | Years | Detail | Label | Planned role |
|---|---|---|---|---|---|---|
| Ontario exit rate by sector | `benchmark_ontario_dynamics_sector.csv`, `exit_rate` (yearly rows) | Ontario | 12 (2012 to 2023) | All sectors plus 16 NAICS sectors | benchmark_not_niagara | Target series |
| Ontario entry rate, entrants, exits, active businesses | same file, yearly rows | Ontario | 12 (2012 to 2023) | Same sectors | benchmark_not_niagara | Context and denominators |
| Ontario average, lowest and highest yearly rate | same file, summary rows (`exit_rate_avg/min/max_2012_2023`) | Ontario | Summary of 12 years | Same sectors | benchmark_not_niagara | Scenario A range |
| Ontario exit and entry rate by firm size (derived) | `benchmark_ontario_dynamics_size.csv`, `exit_rate_derived` | Ontario | 12 (2012 to 2023) | 4 size groups, all sectors only | benchmark_not_niagara | Context only |
| Niagara employer businesses | `cbc_municipality_sector.csv`, `business_count` | 12 municipalities (total row excluded) | 1 (2026-01) | 21 sector codes, size bands | observed_niagara | Scenario base counts |
| Niagara estimated jobs | `core_municipality_sector.csv`, `jobs_low`, `jobs_mid`, `jobs_high` | 12 municipalities | 1 (CBC 2026-01 size bands) | Sector | proxy | Scenario B jobs |
| NEI operating businesses and closed or vacant records | `nei_municipality_sector.csv` | 12 municipalities | 4 (2022 to 2025) | Sector, size band | observed_niagara | Corroboration only |
| NEI turnover | `nei_turnover_proxy.csv` | 12 municipalities | 3 year-pairs | 20 sectors | proxy | Corroboration only |
| NEI business age | `nei_business_age_proxy.csv` | 12 municipalities | 4 (2022 to 2025) | 20 sectors | proxy | Context |
| Population age | `context_census_age_municipality.csv` | 12 municipalities and Niagara | 2 (2016, 2021) | All sectors | context | Context (population age is not owner age) |
| Self-employed by age and sector | `context_selfemployment_niagara.csv` | Niagara only | 1 (2021) | 9 age groups, 20 sectors plus all industries | context | Context (self-employment is not business ownership) |
| Ontario intention to sell or transfer | `benchmark_ontario_succession.csv` | Ontario | 1 (2026) | Sector, size and other groups, with quality letters | benchmark_not_niagara | Scenario B low case |
| CFIB succession survey | `benchmark_canada_cfib.csv` | Canada | 1 (2022) | 13 findings, one exit-intention figure | benchmark_not_niagara | Scenario B high case |

## Sector coverage of the Ontario series

The source publishes the all-sector series, an `UNCLASSIFIED` series and 16 NAICS sectors: 11, 21, 23, 31-33, 41, 44-45, 48-49, 51, 52, 53, 54, 55, 56, 71, 72 and 81. Each has 12 annual points. The source does not contain four sectors that appear in the Niagara data: Utilities (22), Educational services (61), Health care and social assistance (62) and Public administration (91). These four have no benchmark, and none is filled in. `UNCLASSIFIED` is kept in the table but is not modelled. In the notebook's check, 82.2% of CBC employer businesses (Statistics Canada 33-10-1176-01, January 2026) are in sectors that have an Ontario series.

## What is missing

- No Niagara succession variable: no owner age, no retirement intention, no named successor, no reason for any closure.
- No multi-year Niagara exit series. NEI turnover covers three year-pairs and is a proxy.
- No Ontario actuals after 2023, so a forecast for 2024 onward cannot be checked against Ontario data in the layer.
- The CFIB file holds one exit-intention figure (76.0% within the next 10 years, 2,479 small-business owners), not a range.
- No 5-year share of owners intending to exit. The Ontario survey gives timeline shares only among businesses that said yes.

## Notes on precision

- Ontario counts are reported in units of 10, so rates for small sectors are noisy.
- The Ontario dynamics tables use the 2012 edition of NAICS. The CBC sector codes are assumed to match at the sector level (risk register R11, TO CONFIRM).
- NEI (operating businesses, 2025) and CBC (employer businesses, 2026-01) count different things. They are never added, averaged or subtracted, in this file or in the model table.
- Missing values stay missing. Nothing is imputed.

## Number trace

| Number in text | Value | Layer file | Column or measure | Evidence label | Source and period |
|---|---|---|---|---|---|
| Annual points per Ontario sector | 12 (2012 to 2023) | `benchmark_ontario_dynamics_sector.csv` | distinct `year` where `measure = exit_rate`, `row_type = yearly`, by `naics_sector_code` (counted in the notebook) | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 |
| Annual points per size group; number of groups | 12; 4 | `benchmark_ontario_dynamics_size.csv` | distinct `year` where `measure = exit_rate_derived`, by `size_band_detail` | benchmark_not_niagara | Statistics Canada 33-10-0088-01, Ontario, 2012 to 2023 |
| NEI yearly snapshots; turnover year-pairs | 4 (2022 to 2025); 3 | `nei_municipality_sector.csv`; `nei_turnover_proxy.csv` | `year`; `year_pair` | observed_niagara; proxy | NEI (Niagara Region Open Data), 2022 to 2025 |
| CBC reference period | 2026-01 | `cbc_municipality_sector.csv` | `ref_period` | observed_niagara | Statistics Canada 33-10-1176-01, January 2026 |
| Census years; self-employment year | 2016 and 2021; 2021 | `context_census_age_municipality.csv`; `context_selfemployment_niagara.csv` | `year` | context | Statistics Canada Census |
| CFIB figure, sample, findings | 76.0%; 2,479; 13 | `benchmark_canada_cfib.csv` | `value`; `population`; rows | benchmark_not_niagara | CFIB Succession Tsunami, 2022, page 4 |
| Sectors with no Ontario series | four (22, 61, 62, 91) | `cbc_municipality_sector.csv`; `benchmark_ontario_dynamics_sector.csv` | `naics_sector_code` (CBC codes not found in the Ontario file; calculated) | observed_niagara; benchmark_not_niagara | CBC January 2026; Statistics Canada 33-10-0087-01 |
| Share of CBC businesses in sectors with a benchmark | 82.2% | `cbc_municipality_sector.csv`; `benchmark_ontario_dynamics_sector.csv` | `business_count` summed by sector (calculated in the notebook) | observed_niagara | Statistics Canada 33-10-1176-01, January 2026 |
