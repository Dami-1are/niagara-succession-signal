# Data refresh instructions

## Rules for any refresh

1. Never edit anything in `data/raw/`. Save the new download beside the old one and keep the original file name.
2. Record the new reference period, download date and licence in `data/raw/DATA_SOURCES.md` straight away.
3. Re-run the cleaning step for that source, then `run_all`. Do not change a layer file, build script or layer test to make a number fit.
4. Several scripts check their results against figures fixed in the code, for example the Niagara Canadian Business Counts total in `build_cbc_aggregate.py` and the yearly NEI record counts in `build_nei_aggregate.py`. A real refresh makes those checks fail until the code owners update them and record why. This package does not change them.
5. Update the source's audit in `docs/data_audits/` or its cleaning report. The Business Dynamics build also stops if the cleaned files no longer match the row counts in its cleaning report.

## Sources

| Source | Where it comes from | How often it updates | Licence | Refresh steps |
|---|---|---|---|---|
| NEI | Niagara Open Data, dataset "Consolidated NEI Opendata" (`https://niagaraopendata.ca/dataset/consolidated-nei-opendata`) | Yearly | Open Government Licence 2.0, Niagara Region | Download the CSV to `data/raw/`; produce the de-identified file `data/interim/nei_cleaned_deidentified.csv` as for the current version (`src/make_nei_deidentified.py`); rebuild |
| Canadian Business Counts | Statistics Canada table 33-10-1176-01 | Twice a year (semi-annual, from the downloaded metadata) | Statistics Canada Open Licence | Download the CSV and the cube metadata (the raw files use Git LFS: run `git lfs pull`); clean it with the cleaning step used for the current file (the source is audited in `docs/data_audits/CANADIAN_BUSINESS_COUNTS_AUDIT.md`); rebuild. A new release replaces the single January 2026 snapshot (risk register R20), so two releases are not treated as a time series without a recorded decision |
| Business Dynamics, industry and firm size | Statistics Canada tables 33-10-0087-01 and 33-10-0088-01 | About yearly | Statistics Canada Open Licence | Download both zips; run `scripts/02_business_dynamics_cleaning.py`; check the counts in `BUSINESS_DYNAMICS_CLEANING_REPORT.md`; rebuild. The benchmark script stops if its analysis window mixes NAICS editions |
| Census age | Statistics Canada table 98-10-0022-01 | When Statistics Canada publishes a new Census release of this table | Statistics Canada Open Licence | Save the full-table CSV as `data/raw/98100022.csv` (do not commit it); run notebook `02_census_age_cleaning`; rebuild |
| Census self-employment | Statistics Canada table 98-10-0592-01 | When Statistics Canada publishes a new Census release of this table | Statistics Canada Open Licence | Save the database-loading CSV as `data/raw/9810059201_databaseLoadingData.csv` (do not commit it); run notebook `02_census_self_employment_cleaning`; rebuild |
| Sale and transfer intentions | Statistics Canada tables 33-10-1196-01 to 33-10-1199-01 | When Statistics Canada publishes a new release of the tables (check each table page) | Statistics Canada Open Licence | Download the four zips; clean them with the cleaning step used for the current files (the tables are audited in `docs/data_audits/SUCCESSION_DATA_AUDIT.md`); rebuild |
| CFIB Succession Tsunami | CFIB report, survey of 27 June to 17 August 2022 | A one-time report; refresh only if CFIB publishes a new one | See the CFIB row of `references/DATA_LICENSES.md` | Re-extract the findings into `data/processed/cfib/cfib_succession_evidence_structured.csv`, citing the report page of each row in `source_page`; rebuild |
| NAICS sector list | Maintained by hand | When the NAICS edition changes | Project file | Edit `data/processed/layer/naics_sector_list.csv`, review it by hand, then rebuild so the crosswalks regenerate |

## What the team cannot re-download or republish

- **Partner-only NEI material**, for example the 2026 NEI succession survey responses, which are not part of the layer. It is not republished and is not in the package.
- **`nei_cleaned.csv`**, which contains business names and addresses, is no longer tracked, and is never redistributed.
- **Raw files in general.** The package does not include `data/raw/`. Anyone refreshing downloads from the sources above, and the CFIB PDF is covered by its own licence terms.
