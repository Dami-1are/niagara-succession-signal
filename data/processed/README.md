# Processed Data Layer

## 1. What is the layer?

`data/processed/layer/` holds 17 standardised, aggregated tables used by the Niagara Succession Signal project to describe business composition and possible succession exposure across Niagara's 12 municipalities.

It combines the Niagara Employment Inventory (NEI), Canadian Business Counts (CBC), Census data and Ontario and Canada benchmarks. It supports analysis of potential succession exposure. It does **not** measure whether any owner plans to retire, sell or close a business.

The layer contains no business names, addresses, postal codes, websites, map coordinates or `nei_id`.

Older cleaned Week 4 files remain in `data/processed/statcan/` and `data/processed/cfib/`. They are inputs to the layer, not layer tables. See `docs/WEEK4_HANDOVER.md`.

Column-level detail, the table catalogue, allowed values and missing-value rules: `docs/LAYER_DATA_DICTIONARY.md`.

## 2. The four evidence types

| Evidence type | Meaning |
|---|---|
| `observed_niagara` | Counts observed for Niagara or its municipalities (NEI, CBC). |
| `proxy` | Indirect indicator (business age, turnover, employment estimates). Not a direct measure of succession or closure. |
| `context` | Demographic and self-employment background for Niagara. |
| `benchmark_not_niagara` | Ontario or Canada data for comparison. Not a measured Niagara result. |

## 3. Tables

**Niagara-observed**
- `nei_municipality_sector` - NEI operating businesses and closed/vacant records by municipality, sector and size band, 2022-2025.
- `cbc_municipality_sector` - Canadian Business Counts, 2026-01. Includes some `proxy` share measures; check `evidence_type`.
- `core_municipality_sector`, `core_municipality_sector_size_band`, `core_reconciliation_summary` - NEI 2025 joined to CBC 2026-01, with gaps and ratios. In `core_municipality_sector` the `jobs_*` columns are proxy estimates (see `jobs_evidence_type`).

**Proxy**
- `nei_business_age_proxy` - years since opening.
- `nei_turnover_proxy` - year-to-year changes in NEI listings.
- `proxy_register` - what each proxy is and is not.

**Context (Niagara)**
- `context_census_age_municipality` - Census age structure, 2016 and 2021.
- `context_selfemployment_niagara` - self-employed by sector and age group, 2021.

**Benchmarks (not Niagara)**
- `benchmark_ontario_dynamics_sector`, `benchmark_ontario_dynamics_size` - Ontario business entry and exit.
- `benchmark_ontario_succession` - Ontario sale/transfer intentions.
- `benchmark_canada_cfib` - CFIB national survey.

**Reference**
- `naics_sector_list`, `crosswalk_naics_sector`, `crosswalk_size_band`.

## 4. Standard fields

`geography_level`, `geography`, `year`, `naics_sector_code`, `naics_sector_label`, `size_band`, `measure`, `value`, `unit`, `value_status`, `quality_flag`, `evidence_type`, `source`. Not every table has every field; see the dictionary.

## 5. Rebuilding the layer

From a clean clone, in the repository root:

```bash
git lfs install
git clone <repo-url>
cd <repo>
pip install -r requirements.txt
```

Run the build scripts in this order (the core table reads the NEI and CBC layer tables, so it goes last):

```bash
python src/build_sector_crosswalk.py
python src/build_size_crosswalk.py
python src/build_nei_aggregate.py
python src/build_cbc_aggregate.py
python src/build_census_context.py
python src/build_dynamics_benchmark.py
python src/build_succession_benchmarks.py
python src/build_core_table.py
```

Inputs: the scripts read the tracked cleaned files in `data/interim/` (for example `nei_cleaned_deidentified.csv`) and `naics_sector_list.csv` in the layer folder. Raw files in `data/raw/` are only needed to repeat the Week 4 cleaning, and some use Git LFS, which is why `git lfs install` comes first. `src/build_succession_benchmarks.py` writes `benchmark_ontario_succession`, `benchmark_canada_cfib` and `proxy_register`.

Then validate:

```bash
pytest tests/test_data_layer.py -v
```

Results are recorded in `docs/layer_notes/validation_report.md`. Never edit anything in `data/raw/`.

## 6. What must not be done with the data

1. **Do not present Ontario or Canada percentages as measured Niagara rates.** Benchmarks give context only. Scenario estimates that apply them to Niagara counts belong in later deliverables (4.5 and 4.7).
2. **Do not treat proxies as outcomes.** Business age, listing changes and closed/vacant records do not prove closure, sale or succession.
3. **Do not treat `jobs_low`, `jobs_mid`, `jobs_high` as observed employment.** They are assumption-based estimates from size bands.
4. **Do not treat resident or self-employed age as business-owner age.**
5. **Do not combine size bands across sources without the crosswalk.** Do not add `control_total` rows to size-band counts.
6. **Do not turn suppressed or not-available values into zero.** Missing stays missing. A combination absent from a count table means no record, not a recorded zero.
7. **Do not add business-identifying fields** (names, addresses, postal codes, websites, coordinates, `nei_id`).
8. **Do not assume public availability allows redistribution.** Follow `references/DATA_LICENSES.md`.

## 7. Source licences

See `references/DATA_LICENSES.md` for publishers, table IDs, licences, access dates and attribution wording.
