# Figure Register (Deliverables 4.3 and 4.4)

One row per figure. Authors fill in their own rows. Pull `main` before you push, add rows in ID order, and do not edit another author's row.

Status values: `planned`, `built`, `released`, `not built, TO CONFIRM`.

| ID | Title | Deliverable | Author | Evidence label | Layer file(s) and column(s) | Period | Report claim it supports | Script | Data CSV | Status | Alt text |
|---|---|---|---|---|---|---|---|---|---|---|---|
| IG01 | Niagara at a glance | 4.3 | Stephen Olusoji Ayankoso | observed_niagara | core_reconciliation_summary.csv; core_municipality_sector.csv; cbc_municipality_sector.csv | CBC: January 2026; NEI: 2025 | Separate CBC and NEI totals; CBC employee-size, municipality and leading-sector distributions | visuals/scripts/fig_IG01_niagara_at_a_glance.py | visuals/data/IG01_niagara_at_a_glance.csv | built | One-page infographic showing separate CBC and NEI totals, CBC size distribution, 12 municipalities and four leading sectors; notes that the sources differ and do not measure succession intentions or owner age. |
| IG02 | Where Niagara's businesses are (counts, two sources) | 4.3 | Adeleye Theophilus | observed_niagara | cbc_municipality_sector.csv (value, business_count); nei_municipality_sector.csv (value, operating_businesses) | CBC January 2026; NEI 2025 | 04_findings_niagara.md Table 1: NEI and CBC counts by municipality | visuals/scripts/fig_IG02_business_map.py | visuals/data/IG02_business_map.csv; visuals/data/IG02_tile_grid_layout.csv | built | Two side-by-side schematic tile maps of Niagara's 12 municipalities, shaded by business counts from Canadian Business Counts (January 2026, total 14,395) and the Niagara Employment Inventory (2025, total 9,759). St. Catharines has the largest count in both sources and Wainfleet the smallest. |
| IG03 | Population age context | 4.3 | Adeleye Theophilus | context | context_census_age_municipality.csv (share_65_plus, change_share_65_plus_pp) | Census 2016 and 2021 | 05_findings_succession_context.md, Niagara context: population age (23.3% aged 65 or over in 2021, 21.4% in 2016, +1.9 percentage points) | visuals/scripts/fig_IG03_population_age_context.py | visuals/data/IG03_population_age_context.csv | built | Context infographic from the Census: 23.3% of Niagara's population was aged 65 or over in 2021, with ranked bars for the 12 municipalities and an arrow chart of the change since 2016. A box states that population age is not owner age and that the chart does not say which businesses will be sold or will close. |
| IG04 | Sector breakdown | 4.3 | Ani Chinaecherem Emmanuella | observed_niagara | | | | | | planned | |
| IG05 | Municipal breakdown | 4.3 | Ani Chinaecherem Emmanuella | observed_niagara | | | | | | planned | |
| IG06 | Estimated jobs | 4.3 | Pesilade Lucky | proxy | | | | | | planned | |
| IG07 | What the data can and cannot show | 4.3 | Precious Ubanwa | mixed (each panel labelled) | | | | | | planned | |
| IG08 | Risk map | 4.3 | none | none | none | none | none | none | none | not built, TO CONFIRM (Decision 1) | |
| G01 | Sector mix by municipality (heatmap) | 4.4 | Ani Chinaecherem Emmanuella | observed_niagara | | | | | | planned | |
| G02 | Size-band distribution | 4.4 | Precious Ubanwa | observed_niagara | | | | | | planned | |
| G03 | How thin the data is (cell sizes) | 4.4 | Precious Ubanwa | observed_niagara | | | | | | planned | |
| G04 | How far the two sources differ | 4.4 | Precious Ubanwa | observed_niagara | | | | | | planned | |
| G05 | Reliability of benchmark numbers | 4.4 | Precious Ubanwa | benchmark_not_niagara | | | | | | planned | |
| G06 | Ontario entry and exit rates over time | 4.4 | Oluwadare Ayomide Babatunde | benchmark_not_niagara | | | | | | planned | |
| G07 | Ontario exit rates by sector | 4.4 | Oluwadare Ayomide Babatunde | benchmark_not_niagara | | | | | | planned | |
| G08 | Ontario exit rates by firm size | 4.4 | Oluwadare Ayomide Babatunde | benchmark_not_niagara | | | | | | planned | |
| G09 | NEI turnover proxy | 4.4 | Oluwadare Ayomide Babatunde | proxy | | | | | | planned | |
| G10 | Age and business mix across municipalities | 4.4 | Oluwadare Ayomide Babatunde | context and observed_niagara | | | | | | planned | |
| G11 | Model diagnostics | 4.4 | none | none | none | none | none | none | none | not built, TO CONFIRM (Decision 3, depends on 4.5) | |