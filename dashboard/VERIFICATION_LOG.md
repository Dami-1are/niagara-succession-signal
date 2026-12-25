# Dashboard Ten-Combination Verification Log

Layer file checked: data/processed/layer/core_municipality_sector.csv (geography_level == municipality).
NEI and CBC are checked separately and never summed.

| Test ID | Source | Municipality | Sector | Expected Layer Count | Embedded Dashboard Count | Match |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| **TC-01** | NEI | St. Catharines | Retail trade | 749 | 749 | PASS |
| **TC-02** | NEI | St. Catharines | Accommodation and food services | 418 | 418 | PASS |
| **TC-03** | NEI | Niagara Falls | Retail trade | 444 | 444 | PASS |
| **TC-04** | NEI | Niagara Falls | Accommodation and food services | 528 | 528 | PASS |
| **TC-05** | NEI | Welland | Other services (except public administration) | 134 | 134 | PASS |
| **TC-06** | CBC | St. Catharines | Retail trade | 605 | 605 | PASS |
| **TC-07** | CBC | Niagara Falls | Retail trade | 406 | 406 | PASS |
| **TC-08** | CBC | Welland | Construction | 160 | 160 | PASS |
| **TC-09** | NEI | All Niagara Municipalities (12) | All NAICS Sectors | 9,759 | 9,759 | PASS |
| **TC-10** | CBC | All Niagara Municipalities (12) | All NAICS Sectors | 14,395 | 14,395 | PASS |

## Offline Two-Browser Manual Verification Log (Deliverable 4.9)

- **Date:** 2026-12-17
- **Commit Tested:** `005a9d4` (`week10-dashboard`)
- **File Tested:** `dashboard/niagara_dashboard.html` (self-contained, offline `file://`, zero external network dependencies)

### 1. Environment & Browsers Tested
- **Browser 1:** Microsoft Edge - *Offline (Wi-Fi / network disconnected)*
- **Browser 2:** Google Chrome - *Offline (Wi-Fi / network disconnected)*
- **Login / Network:** Loaded directly via `file:///` with no login prompt and no external network requests.

### 2. Test Checklist Results
| Check | What Was Verified | Browser 1 (Edge) | Browser 2 (Chrome) |
| :--- | :--- | :---: | :---: |
| **Source separation** | `NEI` (2025) = `9,759` and `CBC` (2026-01) = `14,395`; never summed or averaged | PASS | PASS |
| **TC-01 to TC-10** | Source, Municipality, and NAICS Sector filter combinations match embedded JSON counts | PASS | PASS |
| **Dynamic chart grouping** | Switches from municipality bars (All) to NAICS sector bars (single municipality) | PASS | PASS |
| **Keyboard accessibility** | `Tab`, `Shift + Tab`, and arrow keys operate all three dropdowns with visible focus | PASS | PASS |
| **Greyscale & thin cells (`< 10`)** | Legible contrast; dashed border/grey styling on thin cells (`< 10`) | PASS | PASS |
| **Evidence & attribution** | Ontario benchmarks styled grey & tagged `benchmark_not_niagara`; `observed_niagara` shown; source/licence lines and Limits Box visible | PASS | PASS |
| **Compliance & PII** | Aggregate-only (490 records); zero `nei_id`/PII, no risk maps/rankings, no banned succession terms | PASS | PASS |

### 3. Open `TO CONFIRM` Items (Before Merge to `main`)
1. **Drive-link sharing protocol:** Confirm with Joyce for unauthenticated viewing given the private repo.
2. **NEI onboarding terms:** Confirm with Joyce regarding public aggregates before merging to `main`.

## Review fixes after commit 98b26a9 (2026-12-18)

- **Missing cells.** Four CBC municipality-sector cells (Lincoln 22, Port Colborne 22, West Lincoln 22, Wainfleet 21) have no record in the layer. The build script had turned them into 0. They are now kept empty, flagged `no_record`, and shown as "no record". NEI and CBC totals are unchanged (9,759 and 14,395). Records differing from the layer: 0 of 490 (was 4).
- **Redraw bug.** In the earlier version the chart stopped redrawing after the first filter change (console error in `renderBarChart`, because the chart title and description were removed when the chart was cleared). Fixed by clearing only the bars and labels.
- **Rechecked in Chrome only, offline (file://):** CBC / Lincoln / Utilities shows "no record" with no bar; the chart updates on each filter change. Edge and Firefox were not rechecked after this change.
