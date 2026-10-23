# Processed Data

This folder holds cleaned Week 4 outputs kept separate from the raw source files.

These files are NOT final analytical datasets. No integrated or modelling-ready table exists yet. Datasets at different geographic levels (Niagara, Ontario, Canada) must not be merged without a documented, valid join.

Current contents:
- statcan/business_dynamics/ : Business Dynamics by industry and by firm size, two separate files (Ontario, contextual evidence)
- cfib/ : structured CFIB succession survey evidence (Canada, contextual evidence)

Other cleaned Week 4 outputs are in data/interim/. See docs/WEEK4_HANDOVER.md for cleaning decisions and limitations.


# Processed Data Layer

# 1. What Is the Layer?

The processed data layer contains standardised datasets used by the Niagara Succession Signal project to analyse business composition and potential succession exposure across Niagara's 12 municipalities.

It brings together data from the Niagara Employment Inventory (NEI), Canadian Business Counts (CBC), Census sources and external research. It includes observed data, contextual information, proxy measures and external benchmarks.

The layer supports analysis of potential succession exposure. It does not directly measure whether a business owner intends to retire, sell or close a business.

## 2. Evidence Types

Each layer record must use one of these four evidence types:

| Evidence type | Meaning |
|---|---|
| `observed_niagara` | Data observed for Niagara or its municipalities, such as NEI and CBC business counts. |
| `proxy` | An indirect indicator used to explore potential business age, turnover or employment patterns. It is not a direct measure of succession or closure. |
| `context` | Demographic and self-employment data used to provide background about Niagara. |
| `benchmark_not_niagara` | External data from Ontario or Canada used for comparison, not as a measured Niagara result. |

## 3. Table Categories

### Niagara-Observed Tables

- `nei_municipality_sector` — NEI business counts by municipality, sector, size band and year.
- `cbc_municipality_sector` — Canadian Business Counts by municipality, sector and size band.

These tables provide observed Niagara data, subject to the limitations of their sources.

### Proxy Tables

- `nei_business_age_proxy` — uses NEI opening-year information as a proxy for business age.
- `nei_turnover_proxy` — compares NEI data across periods to identify possible changes.
- `proxy_register` — documents proxy definitions, assumptions and limitations.

### Core and Context Tables

- `core_municipality_sector` — combines selected NEI and CBC measures, sector composition, concentration indicators and estimated employment ranges.
- `context_census_age_municipality` — provides Census age information for municipalities.
- `context_selfemployment_niagara` — provides Niagara self-employment context by sector and age group.

The `core_municipality_sector` table may contain different evidence types for different measures. Check the `evidence_type` field.

### External Benchmark Tables

- `benchmark_ontario_dynamics` — Ontario business dynamics data.
- `benchmark_ontario_succession` — Ontario succession-related statistics.
- `benchmark_canada_cfib` — Canadian context from CFIB succession research.

These are external benchmarks, not measured Niagara results.

**Note:** This catalogue reflects the planned tables in the layer specification. Confirm which files have actually been generated before treating them as available outputs.

## 4. Standard Fields

Where applicable, tables use standard fields such as:

- `geography_level`
- `geography`
- `year`
- `naics_sector_code`
- `naics_sector_label`
- `size_band`
- `measure`
- `value`
- `unit`
- `value_status`
- `quality_flag`
- `evidence_type`
- `source`

Refer to `docs/LAYER_DATA_DICTIONARY.md` for detailed column definitions, allowed values, units, missing-value rules and limitations.

## 5. Important Data Limitations

1. **Do not present Ontario percentages as measured Niagara rates.** Ontario and Canada benchmarks provide context only.
2. **Do not treat proxies as confirmed outcomes.** Opening-year information and changes between inventory periods do not prove business closure, ownership change or succession.
3. **Do not treat estimated employment ranges as observed counts.** Interpret `jobs_low`, `jobs_mid` and `jobs_high` according to their documented methodology.
4. **Do not combine incompatible size bands without justification.** Different sources may define business-size categories differently.
5. **Do not add control totals to their component counts.** CBC totals must not be double-counted with their size-band categories.
6. **Do not convert suppressed or unavailable values to zero.** Preserve the value status and relevant quality flags.
7. **Do not include identifying business-level fields** in layer outputs, including business names, street addresses, postal codes, websites, map coordinates or `nei_id`.
8. **Do not assume public availability permits redistribution.** Follow `references/DATA_LICENSES.md` and resolve outstanding licence or permission questions.

## 6. Rebuilding the Layer

Run the layer build from the repository root after identifying the actual build script and required dependencies.

**Build command:** To confirm from the repository's build scripts or project instructions.

After running the build:

1. Confirm that the expected output files exist.
2. Check output columns against `docs/LAYER_DATA_DICTIONARY.md`.
3. Validate municipality coverage, duplicate keys, counts and evidence types.
4. Check that suppressed values have not been converted to zero.
5. Confirm that no prohibited identifying fields are present.
6. Run `tests/test_data_layer.py` when available.
7. Record the results in `docs/layer_notes/validation_report.md`.

## 7. Source Licences

Source licences, attribution requirements and redistribution limitations are documented in `references/DATA_LICENSES.md`.

Any unresolved licence or permission issue must be addressed before affected data is published or redistributed.