"""Check 2: core table totals equal the NEI and CBC aggregates they come from.

Run:  python src/check_totals.py
"""
import sys
from pathlib import Path

import pandas as pd

LAYER = Path(__file__).resolve().parents[1] / "data" / "processed" / "layer"
NEI_YEAR = 2025
results = []


def read(name):
    return pd.read_csv(LAYER / f"{name}.csv", dtype={"naics_sector_code": str})


def check(label, ok, detail=""):
    results.append(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {label}" + (f"  -> {detail}" if detail else ""))


core = read("core_municipality_sector")
nei = read("nei_municipality_sector")
cbc = read("cbc_municipality_sector")
key = ["geography", "naics_sector_code"]

core_m = core[core["geography_level"] == "municipality"].copy()

# NEI operating businesses, 2025, summed over size bands (incl. no_size_band)
nei_cells = (nei[(nei["measure"] == "operating_businesses") & (nei["year"] == NEI_YEAR)
                 & (nei["geography_level"] == "municipality")]
             .groupby(key)["value"].sum().rename("nei_total"))
# CBC business counts, summed over size bands
cbc_cells = (cbc[(cbc["measure"] == "business_count") & (cbc["geography_level"] == "municipality")]
             .groupby(key)["value"].sum().rename("cbc_total"))

core_m["core_nei"] = core_m["nei_count_sized"].fillna(0) + core_m["nei_count_no_size_band"].fillna(0)
m = (core_m.set_index(key)[["core_nei", "cbc_count"]]
     .join(nei_cells, how="outer").join(cbc_cells, how="outer").fillna(0))

bad_nei = m[m["core_nei"] != m["nei_total"]]
bad_cbc = m[m["cbc_count"] != m["cbc_total"]]
print(f"{len(m)} municipality x sector cells compared\n")
check("core NEI (sized + no size band) = NEI operating_businesses 2025, every cell",
      bad_nei.empty, f"{len(bad_nei)} differ")
if len(bad_nei):
    print(bad_nei.head(10).to_string())
check("core cbc_count = CBC business_count, every cell", bad_cbc.empty, f"{len(bad_cbc)} differ")
if len(bad_cbc):
    print(bad_cbc.head(10).to_string())

check("NEI 2025 operating total (core) = 9,759", int(m["core_nei"].sum()) == 9759, f"{int(m['core_nei'].sum()):,}")
check("NEI 2025 operating total (NEI table) = 9,759", int(m["nei_total"].sum()) == 9759, f"{int(m['nei_total'].sum()):,}")
check("CBC total (core) = 14,395", int(m["cbc_count"].sum()) == 14395, f"{int(m['cbc_count'].sum()):,}")
check("CBC total (CBC table) = 14,395", int(m["cbc_total"].sum()) == 14395, f"{int(m['cbc_total'].sum()):,}")

# Niagara rows = sum of the 12 municipalities
niag = core[core["geography_level"] == "niagara_cd"].set_index("naics_sector_code")
muni_sum = core_m.groupby("naics_sector_code")[["nei_count_sized", "nei_count_no_size_band", "cbc_count"]].sum(min_count=1)
niag_nei = (niag["nei_count_sized"].fillna(0) + niag["nei_count_no_size_band"].fillna(0))
muni_nei = (muni_sum["nei_count_sized"].fillna(0) + muni_sum["nei_count_no_size_band"].fillna(0))
d_nei = (niag_nei.reindex(muni_nei.index).fillna(0) - muni_nei).abs()
d_cbc = (niag["cbc_count"].reindex(muni_sum.index).fillna(0) - muni_sum["cbc_count"].fillna(0)).abs()
check("Niagara rows: NEI = sum of municipalities, every sector", (d_nei == 0).all(), f"max gap {d_nei.max()}")
check("Niagara rows: CBC = sum of municipalities, every sector", (d_cbc == 0).all(), f"max gap {d_cbc.max()}")

print(f"\nSUMMARY: {sum(results)} passed, {len(results) - sum(results)} failed")
sys.exit(0 if all(results) else 1)