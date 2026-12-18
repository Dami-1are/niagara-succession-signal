# Niagara Region Business Counts Explorer (dashboard/)

Self-contained offline interactive explorer for Niagara Region aggregate business counts (Deliverable 4.9).

## How to Run (Offline, No Login Required)
- Open dashboard/niagara_dashboard.html directly in a browser (rechecked in Chrome after the latest fix; earlier version tested in Edge; Firefox not tested) via file:// without internet or login.
- Rebuild embedded data from the layer: python dashboard/build_dashboard_data.py

## Filters
- Source: NEI (2025 operating businesses, 9,759) or CBC (2026-01 employer businesses, 14,395) - never summed or averaged.
- Municipality: All 12 Niagara municipalities or one municipality.
- NAICS Sector: All sectors or one NAICS sector.

## Limitations & Licences
- No succession variable, owner age, retirement intent, closure/exit claims, rankings, or risk maps.
- Thin cells (< 10) are shaded grey and flagged; do not interpret in isolation.
- Four CBC municipality-sector cells have no record in the layer (Lincoln, Port Colborne and West Lincoln in Utilities; Wainfleet in Mining). They are shown as "no record", not as 0, and are left out of totals.
- Ontario figures are grey benchmarks tagged benchmark_not_niagara, not Niagara results.
- Aggregate data only; no business names, addresses, or nei_id records; non-advisory only.
- Licences: Open Government Licence - Niagara Region (NEI 2025); Statistics Canada Open Licence, Tables 33-10-1176-01 and 33-10-1196-01 (no endorsement implied).
