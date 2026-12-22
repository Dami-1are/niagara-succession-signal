# 09. Local Economy Impact Findings

**Status:** complete (summary of Deliverable 4.7)  
**Author:** Stephen Olusoji Ayankoso (for review by the Deliverable 4.7 impact owner)

## Business counts, sector concentration, and municipal composition

The local economy impact analysis examines Niagara's business structure across its 12 municipalities using the processed data layer (`data/processed/layer/`), keeping the two business counts strictly separate (see Figure IG01, Figure IG04, and Figure G01):
* **Niagara Employment Inventory (NEI):** **9,759** listed operating businesses in 2025 (`observed_niagara`; `core_municipality_sector.csv`, `reference_count`). The top three sectors—retail trade (2,134), accommodation and food services (1,542), and other services (1,312)—account for roughly 51.1% of listed businesses.
* **Canadian Business Counts (CBC):** **14,395** employer businesses in January 2026 (`observed_niagara`; `core_municipality_sector.csv` and `cbc_municipality_sector.csv`, `cbc_count` / `cbc_employer_businesses`), comprising 13,623 sector-classified and 772 unclassified businesses. Retail trade (1,873), construction (1,825), and health care and social assistance (1,618) are the three largest classified CBC sectors (roughly 36.9% of all 14,395 CBC businesses).

Across the 12 municipalities, top-three sector concentration ranges from 39.7% (Wainfleet) to 59.0% (Niagara Falls), with St. Catharines recording the largest NEI business count (3,204) and estimated employment midpoint (61,876.0). **There is no Niagara succession variable in the layer, so there is no risk map and no risk ranking.** Sector concentration describes composition, not succession risk.

**Source:** `notebooks/07_local_economy_impact/IMPACT_ANALYSIS.md`, `core_municipality_sector.csv` (`reference_count`, `cbc_count`, `top3_sector_share_pct`, `geography_total_jobs_mid`). **Evidence labels:** `observed_niagara` and `proxy`.

## Estimated jobs and ten-year what-if context

From CBC employee size bands, estimated jobs associated with Niagara employer businesses are **135,599** (low), **212,090.5** (midpoint), and **288,582** (high) (`proxy`: estimated from size bands, not observed employment; `core_municipality_sector.csv`, `jobs_low`, `jobs_mid`, `jobs_high`, January 2026; see Figure IG06 and Figure G02). Twenty municipality-sector cells touch the open-ended 500+ employee band, making the upper bound a floor rather than a confirmed maximum.

Applying external 10-year benchmark shares—18.9% (**Ontario benchmark, not a Niagara result**, Statistics Canada 33-10-1196-01, 2026) and 76.0% (**Canada benchmark, not a Niagara result**, CFIB *Succession Tsunami*, 2022), plus a 47.45% midpoint convention—to the 14,121 CBC employer businesses in size bands 1–4 and 5–99 gives a 10-year what-if business count of **2,668.9** (low), **6,700.4** (central), and **10,732.0** (high) (`models/outputs/scenario_niagara_5to10yr_whatif.csv`; see Figure G05). A jobs translation for Scenario B was not calculated.

## Knock-on effects and limits

Potential knock-on effects of business disruption—such as changes in employment, supplier demand, local spending, or service availability—are qualitative only. The layer provides no validated economic multiplier, and population age (2016/2021 Census) or self-employment (2021 Census) do not measure business-owner age or ownership transfer.

**Source:** `notebooks/07_local_economy_impact/IMPACT_ANALYSIS.md`, `context_census_age_municipality.csv`, `context_selfemployment_niagara.csv`. **Evidence labels:** `observed_niagara`, `proxy`, `context`, and `benchmark_not_niagara`.

## Number trace

| Claim / metric | Value | Source file and column / measure | Evidence label | Period |
|---|---|---|---|---|
| NEI listed operating businesses | 9,759 | `core_municipality_sector.csv`, `reference_count` | `observed_niagara` | 2025 |
| CBC employer businesses | 14,395 | `core_municipality_sector.csv`, `cbc_count` | `observed_niagara` | 2026-01 |
| Estimated jobs (low / midpoint / high) | 135,599 / 212,090.5 / 288,582 | `core_municipality_sector.csv`, `jobs_low`, `jobs_mid`, `jobs_high` | `proxy` | 2026-01 |
| Scenario B 10-year what-if businesses (base 14,121) | 2,668.9 / 6,700.4 / 10,732.0 | `models/outputs/scenario_niagara_5to10yr_whatif.csv` | `benchmark_not_niagara` | 10-yr / 2026-01 |