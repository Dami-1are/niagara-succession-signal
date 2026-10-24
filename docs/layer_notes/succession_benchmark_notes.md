# Week 6 - Succession Benchmark Table and Proxy Register

## Purpose and scope

This layer keeps Ontario Statistics Canada succession survey estimates and Canadian Federation of Independent Business (CFIB) national survey evidence separate from Niagara-specific observations. Ontario and Canada values are benchmarks, not measured Niagara rates. The two benchmark tables are never merged.

## Reproducibility

Run `python src/build_succession_benchmarks.py`. The script reads the four cleaned Ontario StatCan tables, the structured 13-row CFIB table and the sector and size crosswalks. It does not edit `data/raw/`. It stops with an error if a check fails.

## Ontario StatCan benchmark (`benchmark_ontario_succession.csv`)

All 3,332 source rows are retained (476 + 476 + 1,360 + 1,020), for tables 33-10-1196 to 33-10-1199, Ontario, reference year 2026. Values are percentages of surveyed businesses.

**How a row is identified.** `business_characteristic` says which businesses; `measure` is the question (in tables 1198 and 1199 it also names the consideration or scenario); `category` is the response and timeline (1196, 1197), the level of importance (1198) or the likelihood (1199). The script checks that no two rows share all four labels.

**Groups of business characteristics** (`characteristic_group`):

- `sector`: 17 characteristics, 833 rows
- `size`: 5 characteristics, 245 rows
- `business age`: 5 characteristics, 245 rows
- `ownership`: 21 characteristics, 1,029 rows
- `other`: 20 characteristics, 980 rows

The group comes from the start of the characteristic label, never from a word fragment. `sector` includes the all-industries total, which is coded `ALL`.

**Overlapping categories must not be added together.** Ownership categories are not mutually exclusive (a business can be woman-owned and immigrant-owned), the visible-minority groups sit inside "all visible minorities", the non-profit sub-types sit inside "Non-profit organizations", and the timeline answers in table 1196 sit inside the "Yes" answer. Each total or parent row is kept next to its parts; none of them is a sum of the others.

**Sector codes.** `naics_sector_code` is filled only for sector rows: the 16 sectors in the StatCan tables (not 22, 55, 61, 91) through the sector crosswalk, and `ALL` for the all-industries total. It is empty for size, ownership, business age and other rows.

**Size groups.** The four source groups (1 to 4, 5 to 19, 20 to 99, 100 or more employees) cannot be rolled into the standard size bands. They carry `size_band = not_comparable` from the size crosswalk, with the original name in `size_band_detail`. All other rows have `size_band = no_size_band`.

**Missing values.** Every row is kept. Missing values stay empty; they are never imputed or turned into zero.

| value_status | rows | meaning |
|---|---|---|
| `ok` | 2,242 | published value |
| `suppressed` | 592 | StatCan quality letter `F`: too unreliable to be published |
| `not_available` | 498 | symbol `..`: not available for the reference period |

The original letter or symbol is kept in `quality_flag`. 593 values are published zeros (quality letter `A`), not missing values.

**Caution flag.** `caution = True` where `quality_flag` is `E` (StatCan: use with caution). This is 367 rows. `D` (acceptable, 185 rows) is kept visible in `quality_flag` but is not flagged. This rule is to be confirmed with the layer-specification author. An `E` value is published and not suppressed, but it should not be quoted as a precise estimate.

**Owner-age evidence.** The row "Majority ownership, person aged 65 or older" is a characteristic of Ontario businesses in a survey. It sits in the `ownership` group, is a benchmark only, and is not evidence about Niagara business owners.

## CFIB benchmark (`benchmark_canada_cfib.csv`)

All 13 CFIB rows are retained, with `population`, `source_page` and `notes` on every row. The evidence is from Canada in 2022, not Niagara or Ontario. Exit-method answers are not mutually exclusive and must not be summed to 100 percent. An intention to exit does not indicate a confirmed transfer or succession outcome.

## Proxy register (`proxy_register.csv`)

The register documents the ten proxies in the Week 6 specification (section 6), with the same evidence types: `proxy` (business age, micro-business share, sector, NEI turnover), `context` (population 65+, population 55-64, self-employment) and `benchmark_not_niagara` (Ontario intention, Ontario exit rate, CFIB gaps). The `table` column names the table in the data layer that holds each proxy.

## Check against the risk register

The register text was checked against R03, R04, R07, R17 and R19 in `RISK_REGISTER.md`. No proxy is described as direct evidence of succession risk, and the script stops if a proxy lacks a reference to R17.

- R03: business exits and inventory changes do not say why a business closed; the exit-rate and NEI turnover proxies say so.
- R04: CFIB is national, not Niagara; the CFIB rows are labelled `benchmark_not_niagara`.
- R07: self-employment is not business ownership.
- R17: every proxy states what it is not.
- R19: population age is not business-owner age.

## Limitations and decisions to confirm

1. There is no direct Niagara succession variable or Niagara business-owner age in this layer.
2. NEI inventory turnover is an indirect inventory-change signal, not a closure rate or succession measure.
3. Ontario survey results and national CFIB evidence must not be presented as Niagara rates. Scenario estimates that apply them to Niagara counts belong in later deliverables (4.5 and 4.7).
4. The `E` caution rule is described above; whether `D` is also flagged is to be confirmed.
5. NEI licensing and redistribution permission remain unresolved; do not redistribute NEI source records until licensing is confirmed.
6. Small-cell modelling rules remain open in the draft specification.

## Validation

The builder checks the row count of each StatCan input and the 3,332-row total, the 13-row CFIB total, that `F` and `..` stay missing and that nothing else is missing, that no two rows share the same labels, that every sector row has its code and no other row has one, that the four size groups carry the crosswalk band, that the owner-age row is not filed under business age, and that the proxy register has the ten proxies with the specified evidence types.
