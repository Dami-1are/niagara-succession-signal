# Figure Register (Deliverables 4.3 and 4.4)

One row per figure. Authors fill in their own rows. Pull `main` before you push, add rows in ID order, and do not edit another author's row.

Status values: `planned`, `built`, `released`, `not built, TO CONFIRM`.

| ID | Title | Deliverable | Author | Evidence label | Layer file(s) and column(s) | Period | Report claim it supports | Script | Data CSV | Status | Alt text |
|---|---|---|---|---|---|---|---|---|---|---|---|
| IG01 | Niagara at a glance | 4.3 | Stephen Olusoji Ayankoso | observed_niagara | | | | | | planned | |
| IG02 | Where Niagara's businesses are (map) | 4.3 | Adeleye Theophilus | observed_niagara | | | | | | planned | |
| IG03 | Population age context | 4.3 | Adeleye Theophilus | context | | | | | | planned | |
| IG04 | Sector breakdown | 4.3 | Ani Chinaecherem Emmanuella | observed_niagara | data/processed/layer/core_municipality_sector.csv: naics_sector_label, cbc_count, nei_count_sized, nei_count_no_size_band | CBC: January 2026; NEI: 2025 | Section 04, Table 2: sector counts and shares for CBC employer businesses and NEI operating businesses | visuals/scripts/fig_IG04_sector_breakdown.py | visuals/data/IG04_sector_breakdown.csv | built | Compares the distribution of Niagara businesses across sectors using separate CBC and NEI counts and shares. The two sources represent different business populations and should not be added or treated as directly equivalent. |
| IG05 | Municipal breakdown | 4.3 | Ani Chinaecherem Emmanuella | observed_niagara | data/processed/layer/core_municipality_sector.csv: geography, geography_level, cbc_count, nei_count_sized, nei_count_no_size_band | CBC: January 2026; NEI: 2025 | Section 04, Table 1: CBC employer businesses and NEI operating businesses by municipality | visuals/scripts/fig_IG05_municipal_breakdown.py | visuals/data/IG05_municipal_breakdown.csv | built | Shows the distribution of CBC employer businesses and NEI operating businesses across Niagara's 12 municipalities, with separate counts and shares for each source. The two datasets represent different business populations, and estimated jobs are not included. |
| IG06 | Estimated jobs | 4.3 | Pesilade Lucky | proxy | | | | | | planned | |
| IG07 | What the data can and cannot show | 4.3 | Precious Ubanwa | mixed (each panel labelled) | | | | | | planned | |
| IG08 | Risk map | 4.3 | none | none | none | none | none | none | none | not built, TO CONFIRM (Decision 1) | |
| G01 | Sector mix by municipality (heatmap) | 4.4 | Ani Chinaecherem Emmanuella | observed_niagara | data/processed/layer/core_municipality_sector.csv: geography, geography_level, naics_sector_code, naics_sector_label, cbc_count | CBC: January 2026 | Section 04: variation in the sector composition of CBC employer businesses across Niagara municipalities | visuals/scripts/fig_G01_sector_by_municipality_heatmap.py | visuals/data/G01_sector_by_municipality_heatmap.csv | built | Displays the six largest CBC sectors across Niagara's 12 municipalities, with cell shading representing each sector's share of the municipality's CBC businesses. Cell labels show business counts, while values below 10 are visually greyed out and not interpreted. |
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
