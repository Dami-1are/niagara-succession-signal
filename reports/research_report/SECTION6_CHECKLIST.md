# Section 6 compliance checklist (brief sections 6.1 to 6.4)

**Checked:** 2026-12-12 against report sections 01 to 07 as merged. Section 00 (executive summary) is not merged yet.
**Used by:** section 11.1 (final check). Run again after sections 04 to 07 change and before release.

**Status key:** MET = the report meets it, with the place named. PARTIAL = met in part, the gap is stated. NOT YET = depends on work not delivered. TO CONFIRM = no evidence found; an author must confirm or add it.

Evidence is given as section and heading, not line number, so it survives edits. "Lint" means `python reports/research_report/check_report.py`.

| # | Brief | Requirement | Status | Where the report meets it | Gap and who closes it |
|---|---|---|---|---|---|
| 1 | 6.1 | Fixed random seeds | MET | Section 03, Number trace: seed 42 (`SEED` in `src/build_data_layer.py`). | The model (4.5) will need its own seeds; not built yet. |
| 2 | 6.1 | Another analyst can re-run the work | PARTIAL | Section 03 (Pipeline, rebuild steps). `requirements.txt` pins pandas, numpy and pytest. | Python is not pinned (built on 3.12.10). The Census raw files are not in the repository; section 03 gives the download steps. Section 03 author. |
| 3 | 6.1 | The report itself can be rebuilt | MET | `build_report.py` builds the PDF from one command; `requirements_report.txt` pins its libraries; output is identical for the same inputs and date. | None. |
| 4 | 6.1 | Every source, version and transformation documented | MET | Section 02, Source table (provider, table ID, period, licence). Section 03, Pipeline and Key decisions. `REFERENCES.md`. | None. |
| 5 | 6.1 | No manual, unrecorded steps | PARTIAL | Section 03 records every script step. | `naics_sector_list.csv` is a hand-maintained input that no script generates. It is recorded as an open item in section 03 and in `docs/LAYER_DATA_DICTIONARY.md`. Section 03 author. |
| 6 | 6.2 | Uncertainty reported, not just point estimates | PARTIAL | Employment is a low, midpoint and high range (section 03, Employment estimate; section 04, Estimated jobs). Quality flags are explained (section 02, Evidence labels). | Counts have no sampling interval. No forecast exists yet, so forecast uncertainty is NOT YET (4.5). |
| 7 | 6.2 | Assumptions and limitations stated plainly | MET | Section 06 (four known gaps; employment-estimate assumptions). Section 02, What each source can and cannot show. | None. |
| 8 | 6.2 | Correlation is not causation | TO CONFIRM | The report makes no causal claim. | No sentence in sections 01 to 07 says it in words. Add one where figure G10 (population age against micro-business share) is referred to. Section 05 author. |
| 9 | 6.2 | No over-claiming | MET | Lint: no banned claims in sections 01 to 07 (four sentences that deny a claim are listed as REVIEWED). Section 06, The evidence cannot support. | None. |
| 10 | 6.2 | Baseline comparison and honest validation for any model | NOT YET | No model appears in the report. | Depends on 4.5. Section 07 marks the items that wait for it. |
| 11 | 6.3 | Open or licensed data only, every source attributed | MET | Section 02, Source table (licence column). `REFERENCES.md` (attribution wording). `references/DATA_LICENSES.md`. CFIB findings are paraphrased, as its terms require. | None. |
| 12 | 6.3 | Aggregate level only | MET | Section 01, Scope (aggregate only). Layer tests confirm no business name, address or `nei_id` in any layer file. | The raw NEI file in `data/raw/` holds identifiers. The repository is private; `references/DATA_LICENSES.md`, section 8, sets what must be done before it is made public. Team lead. |
| 13 | 6.3 | Where data is thin, say so | MET | Section 04, Concentration (sectors with fewer than 10 businesses in each municipality). Section 06. | None. |
| 14 | 6.3 | No silent imputation; missing stays missing | TO CONFIRM | Project rule 2 in `REPORT_STANDARDS.md`. Section 04 shows "n/a" for the NEI Unclassified count. | No sentence in sections 01 to 07 states the rule. Add one to section 03. Section 03 author. |
| 15 | 6.4 | Analysis and generic frameworks only; no advice for an identifiable business | MET | Section 01, Scope and Out of scope. Section 07 recommendations are generic and addressed to bodies, not to named businesses. | None. |
| 16 | 9.2 | Report available as PDF | MET | `build_report.py` writes `build/research_report_draft.pdf`. | The release PDF is built in Week 11. |

## Items for section authors (from the lint and the build; no section was edited)

| Section | Item | What to change |
|---|---|---|
| 03, 05 and 07 | The authoring template's "Self-check before opening the pull request" checklist is still in the section and appears in the PDF. | Remove it before release. |
| 04 | "The difference is −5,297" subtracts the NEI size-classified count (9,098) from the CBC count (14,395). The standards say never subtract the two. | Describe the gap between the sources in words, naming each count, or ask the team lead to approve the reconciliation wording. |
| 04, 06, 07 | Lint warnings: some tables have no "Source:" line under them (04 comparison table; 06 two tables; 07 one table). | Add a source line naming the layer file and column, as the style guide requires. |
| 03, 04, 05, 06 | Sub-headings are numbered in different ways (for example "1.1", "Purpose", "How many businesses"). | Agree one heading style before release. |
| 03 | Two sentences appear twice: "Rates are derived as a count divided by the average number..." (Pipeline, step 5) and "The band limits are written into build_core_table.py..." (Key decisions, Employment estimate). The row "Tolerance for derived entry and exit rates" appears twice in the Number trace. | Delete the repeats. |
| 07 | A stray `**` ends the Conclusion ("...depend on them.]**"). In the first recommendations the fields (Audience, Evidence, Why it matters, Action, Status) run together on one line. | Remove the `**`. Put each field on its own line, as in "Provide broad access to succession-planning support". |
