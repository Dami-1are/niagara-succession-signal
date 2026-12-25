# Research Report Outline and Style Guide (Deliverable 4.2)

**Status:** draft
**Owner:** Joyce Ebruphyo Etata

This file fixes the order of the report, the budget for each section and the writing rules. Every author follows it. Evidence labels and banned claims are in `REPORT_STANDARDS.md`. Copy `SECTION_TEMPLATE.md` to start a section.

Items marked `PROPOSED` were set by the team lead for planning and can be changed. Items marked `TO CONFIRM` need a decision.

## 1. Sections

| File | Section | Purpose | Word budget (PROPOSED) | Owner | Draws on | Deadline (PROPOSED) | Depends on unfinished work |
|---|---|---|---|---|---|---|---|
| `01_background.md` | Problem, research questions, scope | Explain the problem and what the report does and does not answer. | 800-1,000 | Stephen Olusoji Ayankoso | `README.md` | Friday | No |
| `02_data_sources.md` | Sources, licences, roles | Show where each source came from, its licence and its evidence role. | 700-900 plus table | Stephen Olusoji Ayankoso | `data/raw/DATA_SOURCES.md`, `references/DATA_LICENSES.md`, `docs/LAYER_DATA_DICTIONARY.md` | Friday | No |
| `03_methods.md` | Pipeline, decisions, reproducibility | Show how the layer was built and how to rebuild it. | 1,200-1,500 | Pesilade Lucky | `LAYER_RELEASE_NOTES.md`, `docs/layer_notes/`, `src/build_data_layer.py` | Friday | No |
| `04_findings_niagara.md` | Observed Niagara business landscape | Report what the layer counts for Niagara businesses. | 1,200-1,600 plus tables | Ani Chinaecherem Emmanuella | `core_municipality_sector.csv`, `nei_municipality_sector.csv`, `cbc_municipality_sector.csv` | Friday | No |
| `05_findings_succession_context.md` | Census, Ontario and Canada benchmarks | Report the succession context and benchmarks, each labelled. | 1,400-1,800 plus tables | Adeleye Theophilus | `context_*.csv`, `benchmark_*.csv`, `proxy_register.csv` | Friday | No |
| `06_limitations.md` | Known gaps and uncertainty | State what the data cannot show. | 1,200-1,600 | Precious Ubanwa | `LAYER_RELEASE_NOTES.md`, `RISK_REGISTER.md`, `docs/layer_notes/` | Friday (after 04 and 05 merge) | No |
| `07_recommendations.md` | Government and private-sector actions | Give recommendations tied to findings. | 1,000-1,400 plus table | Oluwadare Ayomide Babatunde | Sections 04 to 06 | Friday | **Yes: items needing the model (4.5) or impact analysis (4.7) are marked and left open** |
| `08_forecast.md` | Model, validation, uncertainty, and benchmark-applied scenario (`PROPOSED`) | Summarise what the model does, baseline comparison, uncertainty, limits, and the benchmark-applied scenario. | 500-700 | Stephen Olusoji Ayankoso (draft); model owner reviews | `models/MODEL_RESULTS.md` | Week 11 | No (released in PR #139) |
| `09_local_economy_impact.md` | Local economy impact findings (`PROPOSED`) | Summarise the local economy impact analysis findings and limits. | 500-700 | Stephen Olusoji Ayankoso (draft); impact owner reviews | `notebooks/07_local_economy_impact/IMPACT_ANALYSIS.md` | Week 11 | No (released in PR #136) |
| `00_executive_summary.md` | One-page summary | Summarise the report for a reader who reads nothing else. | 350-450 | Joyce Ebruphyo Etata | All sections | After all others | Yes, if recommendations are incomplete |

## 2. Style guide

**1. Audience.** Economic-development staff, not data scientists. Define each technical term the first time it appears.
Example: "NAICS (the North American Industry Classification System) groups businesses into sectors."

**2. Plain language.** Short sentences. No unexplained abbreviations.
Example: write "Canadian Business Counts (CBC)" first, then "CBC".

**3. Numbers.** Use thousands separators, percentages to one decimal place and the same rounding everywhere. State the reference period beside every figure.
Example: "14,395 employer businesses (January 2026)". Write 23.3%, not 23.30%.

**4. Tables and figures.** Number them, give each a title, and add a source line under it naming the layer file and column.
Example: "Source: cbc_municipality_sector.csv, measure business_count."

**5. Naming.** Use the 12 municipality names exactly as in the layer: Fort Erie, Grimsby, Lincoln, Niagara Falls, Niagara-on-the-Lake, Pelham, Port Colborne, St. Catharines, Thorold, Wainfleet, Welland, West Lincoln. Use sector labels from `naics_sector_list.csv`.

**6. Citations.** Every statistic cites its source and the layer file it came from.
Example: (Statistics Canada 33-10-1176-01, 2026-01; cbc_municipality_sector.csv, measure business_count).

**7. Two business counts.** NEI (9,759 operating businesses, 2025) and CBC (14,395 employer businesses, 2026-01) count different things. Always name the source beside the number. Never add, average or subtract them.

## 3. Open items

- Owners are the planned assignees. Confirm before the issues are sent. `TO CONFIRM`
- `DECISIONS.md` and `ASSUMPTIONS.md` do not exist yet. Project decisions are currently recorded in `docs/WEEK_6_LAYER_SPEC.md` and `docs/layer_notes/`. `TO CONFIRM`