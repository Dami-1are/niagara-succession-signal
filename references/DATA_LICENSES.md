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
| Succession Tsunami (2022) | CFIB | Succession Tsunami: Preparing for a Decade of Small Business Transitions in Canada (2022) | Copyrighted research; terms **To confirm** | 2026-10-02 | benchmark_canada_cfib |

Table IDs come from the layer files and `data/raw/DATA_SOURCES.md`; access dates are the download dates recorded there. Table titles and reference periods for the attribution wording: **To confirm** against each download record.

## 2. Statistics Canada

**Licence:** Statistics Canada Open Licence, subject to any third-party material. https://www.statcan.gc.ca/en/terms-conditions/open-licence

**Required attribution wording** (to be completed with the table title and reference period for each table used):

> Adapted from Statistics Canada, [table title], Table [ID], [reference period]. This does not constitute an endorsement by Statistics Canada of this product.

**Project rules:** acknowledge Statistics Canada, name the table and reference period, reproduce information accurately, do not imply endorsement, and do not misrepresent the data or its source.

## 3. Niagara Region Open Data (Consolidated NEI)

**Provider:** Niagara Region. **Licence:** Open Government Licence 2.0 - Niagara Region. Confirmed on the catalogue page https://niagaraopendata.ca/dataset/consolidated-nei-opendata on 2026-10-18. Licence text: https://niagaraopendata.ca/pages/open-government-license-2-0-niagara-region

**Required attribution wording:**

> Contains information licensed under the Open Government Licence - Niagara Region.

The licence does not cover personal information and does not allow use of Niagara Region's names or logos or any suggestion of endorsement. We publish aggregated results only.

**Project rules:** record the dataset name and source link, record the download date, keep the original file unchanged in `data/raw/`, and check the dataset page before use.

## 4. NEI redistribution check

- **Layer content:** the layer holds aggregated counts only. Tests confirm that no business name, address, postal code, website or `nei_id` appears in any layer file.
- **Partner-only material:** the NEI input is the open "Consolidated NEI Opendata" file. Its 20 columns (checked) contain no partner-only or restricted fields. **Sign-off from the project lead: To confirm.**
- **Raw file contains identifiers:** `data/raw/OpenData_Consolidated_NEI_Opendata_-482263215789080610.csv` (98,065 rows) holds business name, street address, postal code, website, map coordinates and NEI_ID as published by Niagara Region. It is kept unchanged. It is committed as a plain file, although `.gitattributes` lists it under Git LFS. Whether it should stay in the repository if the repository is public: **To confirm** with the project lead.
- **Interim copy:** `data/interim/nei_cleaned_deidentified.csv` removes names, addresses, postal codes, websites and coordinates. It keeps `nei_id` only, which never appears in the layer.
- Removing identifying columns does not by itself establish permission to redistribute the underlying data.

## 5. CFIB succession research

**Publisher:** Canadian Federation of Independent Business. **Report:** Succession Tsunami (2022); full citation details **To confirm**. **Terms:** copyrighted research; reproduction for research, private study and education subject to CFIB's terms (**To confirm** for the specific report).

**Attribution:** cite CFIB and the specific report. Paraphrase findings. Do not redistribute the full report. Do not present CFIB national findings as Niagara findings.

## 6. Niagara Economic Development (reference only)

Website content is supporting material, not an open dataset. Not used as a layer source. Cite the original page, do not copy whole pages, and do not assume images or media can be reused.

## 7. Adding a new source

Before adding any external dataset, record: source organisation, dataset or report name, official link, licence or terms, access date, attribution wording, and redistribution restrictions.
