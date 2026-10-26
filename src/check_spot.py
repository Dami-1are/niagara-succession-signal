"""Step 5 spot-checks: five headline numbers against the EDA notebooks.

Run:  python src/check_spot.py
"""
import sys
from pathlib import Path

import pandas as pd

L = Path(__file__).resolve().parents[1] / "data" / "processed" / "layer"
results = []


def check(label, got, expected):
    ok = abs(float(got) - expected) < 1e-9
    results.append(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {label}: got {got}, expected {expected}")


cbc = pd.read_csv(L / "cbc_municipality_sector.csv")
nei = pd.read_csv(L / "nei_municipality_sector.csv")
cen = pd.read_csv(L / "context_census_age_municipality.csv", dtype={"naics_sector_code": str})
suc = pd.read_csv(L / "benchmark_ontario_succession.csv", dtype={"naics_sector_code": str})

m = cbc[(cbc["measure"] == "business_count") & (cbc["geography_level"] == "municipality")]
check("1. Niagara employer businesses (CBC, 2026-01)", m["value"].sum(), 14395)

n = nei[(nei["measure"] == "operating_businesses") & (nei["year"] == 2025)]
check("2. Niagara operating NEI businesses, 2025", n["value"].sum(), 9759)

c = cen[(cen["geography_level"] == "niagara_cd") & (cen["year"] == 2021)
        & (cen["naics_sector_code"] == "ALL") & (cen["measure"] == "share_65_plus")]
check("3. Niagara share aged 65+, Census 2021 (%)", c["value"].iloc[0], 23.3)

pop = cen[(cen["geography_level"] == "niagara_cd") & (cen["year"] == 2021) & (cen["naics_sector_code"] == "ALL")]
p65 = pop.loc[pop["measure"] == "population_65_plus", "value"].iloc[0]
tot = pop.loc[pop["measure"] == "total_population", "value"].iloc[0]
check("4. 65+ share recomputed from counts (%, rounded 1 dp)", round(100 * p65 / tot, 1), 23.3)

s = suc[(suc["table_id"].astype(str).str.contains("1196"))
        & suc["business_characteristic"].str.contains("all industries", case=False, na=False)
        & suc["category"].str.startswith("Yes, business intends to sell or transfer ownership within the next 10")
        & ~suc["category"].str.contains("timeline")]
check("5. Ontario sale/transfer intention, 33-10-1196 (%)", s["value"].iloc[0], 18.9)

print(f"\nSUMMARY: {sum(results)} passed, {len(results) - sum(results)} failed")
sys.exit(0 if all(results) else 1)