# Week 9 — Local Economy Impact Plan

## 1. Purpose

This plan defines what the Niagara Succession Signal data layer can responsibly communicate about the Niagara economy in aggregate.

The analysis will describe business counts, sector concentration, municipal patterns and estimated employment associated with employer businesses. It will not claim to predict business closures, identify businesses at risk of succession, or quantify the economic impact of a succession failure.

## 2. Measurement principles

- Use Niagara-wide records (`geography_level = niagara_cd`) for regional metrics.
- Use municipality records (`geography_level = municipality`) only for municipal comparisons.
- Keep NEI and Canadian Business Counts (CBC) measures separate.
- Do not add, average or subtract NEI and CBC totals.
- Treat estimated jobs as proxies, not observed employment.
- Treat census age and self-employment as context, not evidence of business-owner age or ownership.
- Do not interpret cells containing fewer than 10 businesses.
- Preserve missing and suppressed values as missing, never as zero.
- Apply the project's evidence labels and source attribution requirements.
- Do not identify individual businesses, owners or locations.

## 3. Proposed metrics

| Metric | Layer file and column | Source | Period | Evidence label | What it supports |
| --- | --- | --- | --- | --- | --- |
| Niagara sector business counts | `core_municipality_sector.csv`: `reference_count` | NEI | 2025 | observed_niagara | Counts of listed operating businesses by sector in the NEI layer. |
| Niagara sector business shares | `core_municipality_sector.csv`: `share_of_businesses_pct` | NEI | 2025 | observed_niagara | Relative concentration of NEI businesses across sectors. |
| Top-three sector concentration | `core_municipality_sector.csv`: `top3_sector_share_pct`, `top3_sector_codes` | NEI | 2025 | observed_niagara | The combined share represented by the three largest NEI sectors. |
| CBC sector business counts | `core_municipality_sector.csv`: `cross_check_count` | CBC | 2026-01 | observed_niagara | Independent employer-business counts by sector. |
| Estimated jobs by sector | `core_municipality_sector.csv`: `jobs_low`, `jobs_mid`, `jobs_high`, `jobs_high_open` | CBC size bands | 2026-01 | proxy | Estimated employment ranges associated with employer businesses. These are not observed employment figures. |
| Estimated jobs share by sector | `core_municipality_sector.csv`: `share_of_jobs_mid_pct` | CBC size bands | 2026-01 | proxy | Distribution of estimated midpoint jobs across sectors. |
| Municipal business counts | `core_municipality_sector.csv`: `reference_count`, filtered to municipalities | NEI | 2025 | observed_niagara | Municipal distribution of NEI listed operating businesses. |
| Municipal sector concentration | `core_municipality_sector.csv`: `top3_sector_share_pct`, filtered to municipalities | NEI | 2025 | observed_niagara | Differences in the concentration of the three largest NEI sectors across municipalities. |
| Municipal estimated jobs | `core_municipality_sector.csv`: `geography_total_jobs_mid` | CBC size bands | 2026-01 | proxy | Estimated midpoint jobs associated with employer businesses in each municipality. |
| Municipal sector reliance | `core_municipality_sector.csv`: `share_of_businesses_pct` and `top3_sector_codes` | NEI | 2025 | observed_niagara | Describes municipal sector composition, including the presence of retail, accommodation and food services, and other services. It does not establish vulnerability. |
| Population age context | `context_census_age_municipality.csv`: `value` | Statistics Canada Census | 2016 | context | Describes population age patterns. It does not measure business-owner age. |
| Self-employment context | `context_selfemployment_niagara.csv`: `value` | Statistics Canada Census | 2021 | context | Provides labour-market context. Self-employment is not equivalent to business ownership. |
| NEI turnover proxy | `nei_turnover_proxy.csv`: `value`, `measure` | NEI | 2022-2023 | proxy | Describes changes in NEI listings. Closed or vacant records do not necessarily represent business closures, and this is not a succession measure. |

**Important:** The `core_municipality_sector.csv` file contains both NEI and CBC fields. Each metric above uses only the specified source-specific column. The two sources must not be combined into a single business total.

## 4. Assessment of the five impact questions

### 4.1 Jobs exposed

**What the layer supports:** Estimated employment ranges and midpoint estimates associated with CBC employer-business size bands, by sector and municipality.

**What it does not support:** The number of jobs that would be lost if businesses close or fail to transfer ownership. The estimates are not observed employment, and the 500+ employee size band is open-ended.

**Reporting decision:** Use the wording "estimated jobs associated with employer businesses" unless the approved wording in Visual Decision 2 is recovered.

**Status:** TO CONFIRM — Visual Decision 2 wording.

### 4.2 Sectoral concentration

**What the layer supports:** NEI business counts, sector shares and top-three sector concentration at Niagara and municipal levels.

**What it does not support:** Proof that concentrated sectors are more likely to experience succession problems or economic decline.

**Reporting decision:** Describe the distribution of listed businesses and identify the sectors with the largest shares. Do not describe concentration as succession risk.

### 4.3 Municipal vulnerability

**What the layer supports:** Municipal differences in NEI business counts, sector composition and top-three sector concentration.

**What it does not support:** A ranking of municipalities by succession risk, business failure or economic vulnerability.

**Reporting decision:** Describe municipal sector reliance and composition without assigning risk scores or high/low vulnerability rankings. Do not interpret small cells.

### 4.4 Knock-on effects

**What the layer supports:** Sector composition and estimated jobs associated with employer businesses can provide context for discussing possible economic connections.

**What it does not support:** Quantified indirect or induced employment effects, supply-chain multipliers, household-income effects or wider economic losses.

**Reporting decision:** Do not calculate or invent a multiplier. Any discussion of possible knock-on effects must be qualitative, clearly labelled as interpretation, and supported by an appropriate external source if quantified effects are later required.

**Status:** TO CONFIRM — Whether an externally sourced multiplier is required and permitted.

### 4.5 Segments that may benefit from early intervention

**What the layer supports:** Identifying sectors and municipal contexts that may warrant further research, based on business counts, sector concentration and estimated employment.

**What it does not support:** Demonstrating which segment will generate the greatest return from intervention or proving that a particular sector has greater succession risk.

**Reporting decision:** Present potential areas for further engagement or investigation, not a definitive intervention priority or return-on-investment ranking.

**Status:** TO CONFIRM — Intervention-priority criteria require stakeholder or mentor agreement.

## 5. Key limitations and cautions

1. NEI and CBC represent different business populations and reference periods. Their totals must remain separate.
2. CBC job estimates are derived from employee-size bands. They are not observed employment.
3. The CBC 500+ employee category is open-ended; its upper estimate is a floor rather than a true maximum.
4. Census population age does not establish business-owner age.
5. Self-employment does not establish business ownership.
6. NEI closed or vacant records do not necessarily represent closures.
7. Business exits are not necessarily succession failures.
8. Ontario succession-intention benchmarks must never be presented as Niagara findings.
9. Cells containing fewer than 10 businesses must not be interpreted.
10. Quality flag E results must be reported with caution.
11. The CBC reference period recorded in the layer is 2026-01. A discrepancy with the source table title has been identified and remains TO CONFIRM.

## 6. Reproducibility and validation

The current impact metrics are generated from `data/processed/layer/core_municipality_sector.csv`.

The notebook:

- Loads the core municipality-sector layer.
- Separates Niagara-wide and municipal records using explicit geography filters.
- Builds NEI and CBC metrics using their respective source-specific columns.
- Calculates sector counts, shares, concentration measures and estimated employment metrics.
- Preserves source, period, evidence label, layer file and layer column in the exported metrics.
- Exports the results to `impact_metrics.csv`.
- Checks geography levels and proxy evidence labels through assertions.

The generated CSV has been audited for duplicate rows, missing values, evidence labels and open-ended upper-estimate flags.

Spot check (recorded in review, 2026-12-12): for each of the seven sector-level metrics, three rows were drawn at random (numpy `default_rng(42)`) and compared with the same geography and sector cell in `core_municipality_sector.csv`, using the column named in `layer_column`. 21 of 21 rows matched. The two geography-level metrics (top-three concentration and total estimated midpoint jobs) were checked by hand against the layer: top-three NEI share is 4,988 of 9,759 (51.1%), and municipal midpoint jobs sum to 212,090.5.

Raw and processed source-layer files must not be modified during impact analysis.

Every reported number must be traceable to its source file, source column and any transformation applied.

## 7. Number traceability

The generated `impact_metrics.csv` includes `layer_file` and `layer_column` fields to identify the source of each metric.

| Output metric | Source layer file | Source column | Transformation or filter |
| --- | --- | --- | --- |
| NEI listed operating businesses | `core_municipality_sector.csv` | `reference_count` | Retained by geography and sector. |
| NEI sector share | `core_municipality_sector.csv` | `share_of_businesses_pct` | Retained by geography and sector. |
| Top-three NEI sector concentration | `core_municipality_sector.csv` | `top3_sector_share_pct` | One geography-level value per geography. |
| CBC employer businesses | `core_municipality_sector.csv` | `cross_check_count` | Retained by geography and sector. |
| Estimated jobs lower bound | `core_municipality_sector.csv` | `jobs_low` | Retained by geography and sector. |
| Estimated jobs midpoint | `core_municipality_sector.csv` | `jobs_mid` | Retained by geography and sector. |
| Estimated jobs upper estimate | `core_municipality_sector.csv` | `jobs_high` | Retained by geography and sector; interpreted alongside `jobs_high_open`. |
| Estimated jobs share | `core_municipality_sector.csv` | `share_of_jobs_mid_pct` | Retained by geography and sector. |
| Total estimated midpoint jobs | `core_municipality_sector.csv` | `geography_total_jobs_mid` | One geography-level value per geography. |

Municipal metrics are identified using municipality-level geography records. Niagara-wide metrics use the Niagara-wide geography record.

`impact_metrics.csv` holds the `Niagara` total rows and the 12 municipality rows together. Filter on `geography_level` before summing or ranking. Never add the `niagara_cd` rows to the municipality rows.

Population age context, self-employment context and the NEI turnover proxy are proposed in Section 3 but are not included in the current `impact_metrics.csv` export. They must not be described as completed output metrics.

## 8. Outstanding decisions

| Decision | Status |
|---|---|
| Approved wording for estimated jobs in Visual Decision 2 | TO CONFIRM |
| Whether an external economic multiplier is required | TO CONFIRM |
| Criteria for identifying segments for early intervention | TO CONFIRM |
| CBC reference-period discrepancy | TO CONFIRM |
| Whether the original-work declaration is required for this deliverable | TO CONFIRM |
| Source-row spot-check procedure and fixed random seed | Done in review: seed 42, 21 of 21 matched (section 6) |

## 9. Overall conclusion

The current layer can describe the structure and distribution of listed businesses across Niagara, compare NEI and CBC counts as separate sources, and provide estimated employment context based on CBC employer-business size bands.

It cannot establish how many businesses will fail to transfer ownership, how many jobs are at risk from succession failure, which municipality is most vulnerable, or the quantified knock-on effects of business closures.

The analysis will therefore distinguish observed counts, proxies, contextual evidence and external benchmarks throughout.
