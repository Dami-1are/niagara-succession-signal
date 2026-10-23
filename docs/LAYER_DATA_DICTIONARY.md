# Niagara Succession Signal — Layer Data Dictionary

## Purpose

This document describes the aggregated data layer for the Niagara Succession Signal project. It records the variables in each layer table and supporting crosswalk file, including their descriptions, data types, units, allowed values, sources, evidence types, missing-value rules, transformations and limitations.

The dictionary follows the structure of `docs/DATA_DICTIONARY.md` where appropriate and uses the Week 6 Data Layer Specification (`docs/WEEK_6_LAYER_SPEC.md`) to identify the expected layer tables.

Only columns confirmed in actual files are documented as present. The specification describes 11 expected layer tables, but these output tables have not been verified in the `data/processed/layer/` folder during this documentation step. Their actual column names, data types, missing values and row counts must be confirmed from the files when available. Details that cannot yet be verified are marked **To confirm**.

No layer table may contain business names, street addresses, postal codes, websites, map coordinates or `nei_id`.

---

# 1. Data Dictionary Status

**Current stage:** Week 6 — Data Layer Documentation and Validation.

**Specification:** `docs/WEEK_6_LAYER_SPEC.md`.

**Existing supporting files reviewed:**
- `data/processed/layer/crosswalk_size_band.csv`
- `data/processed/layer/naics_sector_list.csv`
- `data/processed/layer/crosswalk_naics_sector.csv`

The supporting files document the standard sector list and the mapping rules for sector and business-size categories. They are not substitutes for the 11 expected layer tables.

The table catalogue, actual layer column structures, data types, missing-value counts and validation results remain **To confirm** until the relevant output files and build process have been checked.

---

# 2. Variable Documentation Template

For every confirmed column in a layer table, record the following fields in this order.

| Field | Description |
|---|---|
| Table | Layer table or supporting file containing the column |
| Original Column Name | Exact name used in the source file, where applicable |
| Standardised Name | Name used in the layer output |
| Description | What the variable represents |
| Data Type | Text, integer, decimal, Boolean, date or other confirmed type |
| Unit | Unit of measurement, where applicable |
| Example | Example value confirmed from the file, or To confirm |
| Geographic Level | Municipality, Niagara census division, Ontario, Canada or other applicable level |
| Reference Period | Year, date or period represented |
| Allowed Values | Confirmed categories, codes or permitted values |
| Missing Values | Missingness, suppression and unavailable-value treatment |
| Source | Original organisation, dataset, table or file |
| Evidence Type | `observed_niagara`, `proxy`, `context` or `benchmark_not_niagara`, where applicable |
| Transformation | Cleaning, mapping or calculation applied |
| Notes / Limitations | Interpretation cautions, comparability issues and unresolved questions |

The layer-specific fields `evidence_type` and `value_status` must be documented where they occur. The actual column structure of each table must be verified rather than inferred solely from the specification.

---

# 3. General Layer Rules

1. Do not document an expected column as verified until it has been confirmed in an actual output file or its reproducible build definition.
2. Preserve suppressed and unavailable values as missing; never convert them to zero.
3. Do not interpret an absent source record as a confirmed zero.
4. Keep Niagara observations distinct from proxies, contextual variables and Ontario or Canada benchmarks.
5. Do not present Ontario or Canada benchmark values as measured Niagara rates.
6. Treat employment estimates derived from business-size bands as proxies, not observed job counts.
7. Do not interpret population age as business-owner age or NEI turnover as a confirmed closure or succession rate.
8. Keep tables at their documented geographic and industry levels. Do not create a flat join without verified join keys and compatible definitions.
9. Exclude business names, addresses, postal codes, websites, map coordinates and `nei_id` from every layer output.
10. Mark unresolved source definitions, data types, missing-value rules and licensing questions **To confirm** rather than guessing.


## Table Catalogue

The catalogue records the layer files currently available and the expected layer tables specified in `docs/WEEK_6_LAYER_SPEC.md`. Unverified details are marked **To confirm**.

| File Path | Level | Number of Rows | Number of Columns | Period | Sources | Evidence Type | Built By |
|---|---|---:|---:|---|---|---|---|
| `data/processed/layer/crosswalk_size_band.csv` | Size-category mapping | To confirm | 7 | To confirm | NEI, Canadian Business Counts and other documented size classifications | Supporting file; not applicable | To confirm |
| `data/processed/layer/naics_sector_list.csv` | NAICS sector classification | To confirm | To confirm | To confirm | Standard NAICS sector list | Supporting file; not applicable | To confirm |
| `data/processed/layer/crosswalk_naics_sector.csv` | Industry-sector mapping | To confirm | 7 | To confirm | NEI, Canadian Business Counts, Business Dynamics, Census self-employment and Statistics Canada succession sources | Supporting file; not applicable | To confirm |
| `data/processed/layer/nei_municipality_sector.csv` | Municipality × sector × size band × year | To confirm | To confirm | To confirm | NEI | `observed_niagara` | To confirm |
| `data/processed/layer/nei_business_age_proxy.csv` | Municipality × sector × year | To confirm | To confirm | To confirm | NEI | `proxy` | To confirm |
| `data/processed/layer/nei_turnover_proxy.csv` | Municipality × sector × year pair | To confirm | To confirm | To confirm | NEI | `proxy` | To confirm |
| `data/processed/layer/cbc_municipality_sector.csv` | Municipality × sector × size band | To confirm | To confirm | `2026-01` per specification; verify file | Canadian Business Counts | `observed_niagara` | To confirm |
| `data/processed/layer/core_municipality_sector.csv` | Municipality × sector | To confirm | To confirm | To confirm | NEI and Canadian Business Counts | `observed_niagara` and `proxy`, depending on measure | To confirm |
| `data/processed/layer/context_census_age_municipality.csv` | Municipality × census year | To confirm | To confirm | 2016, 2021 per specification; verify file | Census age data | `context` | To confirm |
| `data/processed/layer/context_selfemployment_niagara.csv` | Niagara × sector × age group | To confirm | To confirm | 2021 per specification; verify file | Census self-employment | `context` | To confirm |
| `data/processed/layer/benchmark_ontario_dynamics.csv` | Ontario × sector × year and size group | To confirm | To confirm | 2012–2023 per specification; verify file | Business Dynamics | `benchmark_not_niagara` | To confirm |
| `data/processed/layer/benchmark_ontario_succession.csv` | Ontario × business characteristic × measure | To confirm | To confirm | To confirm | Statistics Canada tables 33-10-1196 to 1199 | `benchmark_not_niagara` | To confirm |
| `data/processed/layer/benchmark_canada_cfib.csv` | Canada | To confirm | To confirm | 2022 per specification; verify file | CFIB, *Succession Tsunami* | `benchmark_not_niagara` | To confirm |
| `data/processed/layer/proxy_register.csv` | One row per proxy | To confirm | To confirm | To confirm | Relevant proxy source documentation | `proxy` or as specified per record | To confirm |

**Note:** The 11 layer-table paths are expected paths from the specification, not confirmation that the files currently exist. Row counts, column counts, periods and authorship must be verified against the actual files and project history.
