# Figure Register (Deliverables 4.3 and 4.4)

One row per figure. Authors fill in their own rows. Pull `main` before you push, add rows in ID order, and do not edit another author's row.

Status values: `planned`, `built`, `released`, `not built, TO CONFIRM`.

| ID | Title | Deliverable | Author | Evidence label | Layer file(s) and column(s) | Period | Report claim it supports | Script | Data CSV | Status | Alt text |
|---|---|---|---|---|---|---|---|---|---|---|---|
| IG01 | Niagara at a glance | 4.3 | Stephen Olusoji Ayankoso | observed_niagara | | | | | | planned | |
| IG02 | Where Niagara's businesses are (map) | 4.3 | Adeleye Theophilus | observed_niagara | | | | | | planned | |
| IG03 | Population age context | 4.3 | Adeleye Theophilus | context | | | | | | planned | |
| IG04 | Sector breakdown | 4.3 | Ani Chinaecherem Emmanuella | observed_niagara | | | | | | planned | |
| IG05 | Municipal breakdown | 4.3 | Ani Chinaecherem Emmanuella | observed_niagara | | | | | | planned | |
| IG06 | Estimated jobs | 4.3 | Pesilade Lucky | proxy | `core_municipality_sector.csv`: `jobs_low`, `jobs_mid`, `jobs_high`, `jobs_high_open`, `jobs_note` (Niagara rows for panels 1 and 3; municipality rows summed over sectors for panel 2) | Canadian Business Counts, January 2026 | Estimated jobs in Section 04 (Table 1 and Table 5): about 212,091 estimated jobs at the midpoint, range 135,599 to 288,582; the high estimate is a floor where the 500+ band applies. Proxy, not observed employment. The reserved panel "Jobs exposed to succession risk" is not included because it has not been confirmed. | `visuals/scripts/fig_IG06_estimated_jobs.py` | `visuals/data/IG06_estimated_jobs.csv` | built | Horizontal bar charts of estimated jobs in Niagara's small-business base, estimated from Canadian Business Counts size bands for January 2026: about 212,091 jobs in total at the midpoint, within a range of 135,599 to 288,582. Bars show the midpoint estimate for each of 12 municipalities and the 10 largest sectors with a line for the low-to-high range; St. Catharines (61,876) and Niagara Falls (45,800) are largest, and the high estimate is a floor where the open-ended 500+ band applies. |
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
