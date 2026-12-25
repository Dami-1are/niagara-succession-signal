# Data Licences and Attribution

Licence and usage status of the sources used in the Niagara Succession Signal data layer. Anything not confirmed is marked **To confirm**. Nothing is guessed.

**Repository rule:** public availability does not automatically mean unrestricted reuse. If a licence cannot be identified, the data is not assumed to be redistributable. Every dataset must be traceable to its original source. Where we transform data, the result is our team's work and does not imply endorsement by the provider.

## 1. Source summary

| Source | Publisher | Dataset / table ID | Licence or terms | Access date | Used in |
|---|---|---|---|---|---|
| Consolidated NEI | Niagara Region (Niagara Open Data) | "Consolidated NEI Opendata" | Open Government Licence 2.0 - Niagara Region | Downloaded 2026-09-28; licence page checked 2026-10-18 | nei_*, core_* |
| Canadian Business Counts | Statistics Canada | 33-10-1176-01 | Statistics Canada Open Licence | 2026-10-01 | cbc_municipality_sector, core_* |
| Business Dynamics (industry) | Statistics Canada | 33-10-0087-01 | Statistics Canada Open Licence | 2026-10-01 | benchmark_ontario_dynamics_sector |
| Business Dynamics (firm size) | Statistics Canada | 33-10-0088-01 | Statistics Canada Open Licence | 2026-10-01 | benchmark_ontario_dynamics_size |
| Census age data | Statistics Canada | 98-10-0022-01 (source file `98100022.csv`) | Statistics Canada Open Licence | 2026-10-01 | context_census_age_municipality |
| Census self-employment | Statistics Canada | 98-10-0592-01 | Statistics Canada Open Licence | 2026-10-01 | context_selfemployment_niagara |
| Business succession statistics | Statistics Canada | 33-10-1196-01, 33-10-1197-01, 33-10-1198-01, 33-10-1199-01 | Statistics Canada Open Licence | 2026-10-02 | benchmark_ontario_succession |
| Succession Tsunami (2022) | CFIB | Succession Tsunami: Preparing for a Decade of Small Business Transitions in Canada (2022) | (c) CFIB; website terms apply (section 5) | 2026-10-02 | benchmark_canada_cfib |

Table IDs come from the layer files and `data/raw/DATA_SOURCES.md`; access dates are the download dates recorded there. Table titles come from the cube metadata files in `data/raw/`.

## 2. Statistics Canada

**Licence:** Statistics Canada Open Licence, subject to any third-party material. https://www.statcan.gc.ca/en/terms-conditions/open-licence

**Attribution wording** (use the line for each table you cite):

> Adapted from Statistics Canada, [title], Table [ID], [reference period]. This does not constitute an endorsement by Statistics Canada of this product.

| Table | Title (from cube metadata) | Reference period |
|---|---|---|
| 33-10-1176-01 | Canadian Business Counts, with employees, census metropolitan areas and census subdivisions, June 2026 | 2026-01 (REF_DATE; the cube title says June 2026) |
| 33-10-0087-01 | Business Dynamics measures, by industry, per province or territory | Annual, 2012-2023 as used |
| 33-10-0088-01 | Business Dynamics measures, by firm size, per province or territory | Annual, 2012-2023 as used |
| 98-10-0022-01 | Age (in single years), average age and median age and gender: Canada, provinces and territories, census divisions and census subdivisions | Census 2016 and 2021 |
| 98-10-0592-01 | Class of worker by industry groups, labour force status, age and gender: Canada, provinces and territories and census divisions | Census 2021 |
| 33-10-1196-01 | Intentions and timeline for businesses to sell or transfer ownership within the next 10 years, third quarter of 2026 | Third quarter of 2026 (cube title) |
| 33-10-1197-01 | Expectations related to selling or transferring of the business, third quarter of 2026 | Third quarter of 2026 (cube title) |
| 33-10-1198-01 | Considerations related to the sale or transfer of the business, third quarter of 2026 | Third quarter of 2026 (cube title) |
| 33-10-1199-01 | Likelihood of various scenarios if business is unable to find a suitable buyer or successor, third quarter of 2026 | Third quarter of 2026 (cube title) |

**Project rules:** acknowledge Statistics Canada, name the table and reference period, reproduce information accurately, do not imply endorsement, and do not misrepresent the data or its source.

## 3. Niagara Region Open Data (Consolidated NEI)

**Provider:** Niagara Region. **Licence:** Open Government Licence 2.0 - Niagara Region. Confirmed on the catalogue page https://niagaraopendata.ca/dataset/consolidated-nei-opendata on 2026-10-18. Licence text: https://niagaraopendata.ca/pages/open-government-license-2-0-niagara-region

**Required attribution wording:**

> Contains information licensed under the Open Government Licence - Niagara Region.

The licence does not cover personal information and does not allow use of Niagara Region's names or logos or any suggestion of endorsement. We publish aggregated results only.

**Project rules:** record the dataset name and source link, record the download date, keep the original file unchanged in `data/raw/`, and check the dataset page before use.

## 4. NEI redistribution check

- **Layer content:** the layer holds aggregated counts only. Tests confirm that no business name, address, postal code, website or `nei_id` appears in any layer file.
- **Partner-only material:** the NEI input is the open "Consolidated NEI Opendata" file, downloaded 2026-09-28. Its 20 columns (checked) contain no partner-only or restricted fields. Team lead confirmed (2026-10-25) that no partner-only extract was used.
- **Raw file contains identifiers:** `data/raw/OpenData_Consolidated_NEI_Opendata_-482263215789080610.csv` (98,065 rows) holds business name, street address, postal code, website, map coordinates and NEI_ID as published by Niagara Region. The repository is private now but will be made public when the project finishes. Team lead decision (2026-10-25): keep it unchanged in `data/raw/` during the project, because raw files are never edited and the NEI cleaning must be re-runnable from a clean clone. It is committed as a plain file although `.gitattributes` lists it under Git LFS; fixing that is a separate follow-up and is not part of this PR. Remove it before publication (see section 8).
- **Interim copy:** `data/interim/nei_cleaned_deidentified.csv` removes names, addresses, postal codes, websites and coordinates. It keeps `nei_id` only, which never appears in the layer.
- Removing identifying columns does not by itself establish permission to redistribute the underlying data.

## 5. CFIB succession research

**Publisher:** Canadian Federation of Independent Business. **Report:** Succession Tsunami: Preparing for a Decade of Small Business Transitions in Canada (2022); survey period June 27 to August 17, 2022. **Terms:** the report is marked (c) Canadian Federation of Independent Business and carries no separate licence text. CFIB's website terms (https://www.cfib-fcei.ca/en/terms-use, checked 2026-10-25) allow reproduction without charge or permission for research, private study, education, parody or satire, and prohibit reproduction, publication and commercial redistribution otherwise without CFIB's consent. Those terms cover website materials, so they are applied here to the report by analogy; get CFIB's consent before any commercial use.

**Attribution:** cite CFIB and the specific report. Paraphrase findings. Do not redistribute the full report. Do not present CFIB national findings as Niagara findings.

## 6. Niagara Economic Development (reference only)

Website content is supporting material, not an open dataset. Not used as a layer source. Cite the original page, do not copy whole pages, and do not assume images or media can be reused.

## 7. Adding a new source

Before adding any external dataset, record: source organisation, dataset or report name, official link, licence or terms, access date, attribution wording, and redistribution restrictions.

## 8. Before the repository is made public

Making a private repository public also exposes its full git history, so deleting a file in a new commit is not enough. Before publication the team lead should:

1. **Remove `data/raw/OpenData_Consolidated_NEI_Opendata_-482263215789080610.csv`** (business names, addresses, postal codes, websites, coordinates, NEI_ID) from the repository and its history. Keep the Niagara Open Data link and download date in `data/raw/DATA_SOURCES.md` so others can download it themselves.
2. **Remove `data/raw/cfib/succession/CFIB_Succession_Tsunami.pdf`.** CFIB's terms prohibit commercial redistribution, and section 5 says not to redistribute the full report. Keep the citation and link.
3. **Decide on `data/interim/nei_cleaned_deidentified.csv`.** It has no names, addresses, postal codes, websites or coordinates, but keeps `nei_id`. Remove the column or the file if `nei_id` must not be public.
4. **Publish from a cleaned history** (history rewritten with a tool such as `git filter-repo`, or a fresh repository with the final files). Do this on a copy, and keep a private backup.
5. **Check Git LFS files** (the Statistics Canada raw files) are covered by the Statistics Canada Open Licence and need the attribution in section 2.
6. **Re-run the tests** (`pytest tests/test_data_layer.py`) on the cleaned copy.
