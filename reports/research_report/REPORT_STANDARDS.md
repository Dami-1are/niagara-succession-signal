# Report Standards (Deliverable 4.2)

**Status:** draft
**Owner:** Joyce Ebruphyo Etata

Every section of the research report follows this file. It has four parts: the Section 6 checklist, the evidence labels, the banned claims and the project rules.

## 1. Section 6 checklist (brief requirements)

Source: DataraFlow Founder Challenge 2026, DF-FC-2026-001, Section 6 "Research, Data & Ethics Standards". Section 4.2 says the report "should stand on its own to an economic-development audience and follow the reproducibility and statistical-reporting standards in Section 6". Owners and locations are `PROPOSED`.

### 6.1 Reproducibility

- [ ] "Another analyst should be able to re-run the work." Owner: Pesilade Lucky. Where: `03_methods.md`
- [ ] "Submit code and clear instructions." Owner: Pesilade Lucky. Where: `03_methods.md`
- [ ] "fix random seeds" Owner: Pesilade Lucky. Where: `03_methods.md` (the build fixes seed 42, and no step uses randomness)
- [ ] "document every data source, version, and transformation" Owner: Stephen Olusoji Ayankoso (sources), Pesilade Lucky (transformations). Where: `02_data_sources.md`, `03_methods.md`
- [ ] "avoid manual, unrecorded steps." Owner: Pesilade Lucky. Where: `03_methods.md`

### 6.2 Statistical reporting

- [ ] "Report uncertainty, not just point estimates." Owner: all section authors, Precious Ubanwa for `06_limitations.md`. Where: sections 04, 05, 06 (small cells, quality flags, estimated job ranges)
- [ ] "State assumptions and limitations plainly." Owner: Precious Ubanwa. Where: `06_limitations.md`
- [ ] "Distinguish correlation from causation." Owner: all section authors. Where: sections 04, 05, 07
- [ ] "For any model, give baseline comparison and honest validation." Owner: `TO CONFIRM` (applies to 4.5, which is not finished). Where: model section, added after 4.5
- [ ] "Do not over-claim what the data can support." Owner: all section authors. Where: every section, checked in Issue 8

### 6.3 Data ethics & licensing

- [ ] "Use only open or properly licensed data. Respect each source's terms and attribute every source." Owner: Stephen Olusoji Ayankoso. Where: `02_data_sources.md`, reference list
- [ ] "Work at aggregate level. Do not attempt to identify, profile, or single out any individual business owner or named business." Owner: all section authors. Where: every section, ethics check in Issue 8
- [ ] "Where data is thin, say so; do not fabricate or silently impute without disclosure." Owner: Precious Ubanwa. Where: `06_limitations.md`

### 6.4 The regulatory line

- [ ] "Analysis and generic frameworks only — never transaction advice for a specific, identifiable business." Owner: all section authors, Oluwadare Ayomide Babatunde for `07_recommendations.md`. Where: every section, especially 07

### Submission requirements from Sections 9.1 and 9.2

- [ ] "Report and briefings as PDF" (9.2). Owner: Joyce Ebruphyo Etata. Where: Issue 8
- [ ] "A short declaration confirming original work, data sources used, and adherence to Section 6." (9.1). Owner: Joyce Ebruphyo Etata. Where: Issue 8 (`TO CONFIRM` format)

## 2. Evidence labels

Every statistic in the report carries one of these four labels, either in the sentence or in the table caption. The labels are the `evidence_type` values in the data layer.

| Label | Meaning | Required wording beside the number |
|---|---|---|
| `observed_niagara` | Counted for Niagara | State the source and year |
| `proxy` | Indirect signal | "Proxy: [what it is] is not [what it is not]" |
| `context` | Background that is not about owners | Say plainly what it does not show |
| `benchmark_not_niagara` | Ontario or Canada figure | "Ontario benchmark, not a Niagara result" |

Examples:

- observed_niagara: "14,395 employer businesses in Niagara (Statistics Canada 33-10-1176-01, January 2026)."
- proxy: "Estimated jobs are a proxy: they are estimated from size bands, not observed employment."
- context: "23.3% of Niagara's population was aged 65 or over (Census 2021). This is population age, not owner age."
- benchmark_not_niagara: "18.9% of Ontario businesses intend to sell or transfer within 10 years (Statistics Canada 33-10-1196-01). Ontario benchmark, not a Niagara result."

## 3. Banned claims

| Do not write | Write instead |
|---|---|
| "X businesses will close because of succession" | "X businesses are in the size and sector groups where succession matters" (only if supported) |
| "Niagara owners are aging" (from Census) | "Niagara's population aged 65+ is 23.3% (Census 2021). Population age is not owner age." |
| "18.9% of Niagara businesses plan to sell" | "18.9% of Ontario businesses intend to sell or transfer within 10 years (Statistics Canada 33-10-1196-01). This is an Ontario benchmark, not a Niagara result." |
| "Niagara employs 212,000 people in small business" | "Estimated from size bands, not observed employment, employer businesses only" |
| "Closed businesses are succession failures" | "A closed or vacant NEI record is not necessarily a closure, and no source shows why a business closed" |
| Any advice to a named or identifiable business | Not allowed anywhere in the report |
| "Niagara has 14,395 + 9,759 businesses", or averaging NEI and CBC | NEI (9,759 operating businesses, 2025) and CBC (14,395 employer businesses, 2026-01) count different things. Name the source every time. |
| "Self-employed people are business owners" | "Self-employment is not business ownership" |
| "Business exits show succession" | "An exit means an employer business is no longer active as an employer. It does not show why." |
| "18.9% of 14,395 businesses will sell" (applying a benchmark to Niagara counts) | Not allowed. Scenario estimates belong to 4.5 and 4.7. |
| "Wainfleet has the highest succession risk" (or any risk ranking) | Not allowed. The layer has no risk scores. |

## 4. Project rules

1. Never edit anything in `data/raw/`.
2. Missing and suppressed values stay missing. Never turn them into zero.
3. Ontario and Canada figures are benchmarks, never Niagara results.
4. Aggregate level only: no business names, addresses, postal codes, websites or `nei_id`.
5. No advice for an identifiable business.
6. Every source is attributed, with its licence (`references/DATA_LICENSES.md`).
7. Every number is pulled from a layer file with code and listed in the section's Number trace table.
8. Cells with fewer than 10 businesses are not interpreted.
9. Quality flag E values are shown with a "use with caution" note.
10. Anything uncertain is marked `TO CONFIRM`. Anything proposed without a source is marked `PROPOSED`.

## 5. Open items

- Section 6 requirements: copied from the brief. Owners and locations are `PROPOSED`.
- Model baseline and validation requirement (6.2): owner `TO CONFIRM`, because 4.5 is not finished.
- Declaration of original work (9.1): format `TO CONFIRM`.
- `DECISIONS.md` and `ASSUMPTIONS.md` do not exist. Decisions are recorded in `docs/WEEK_6_LAYER_SPEC.md` and `docs/layer_notes/`. `TO CONFIRM`