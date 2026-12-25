"""Cross-table consistency checks for the data layer (issue Step 5).

Run:  python src/check_consistency.py
Exit code is 1 if any check fails.
"""
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
LAYER = ROOT / "data" / "processed" / "layer"

LOOKUPS = ["crosswalk_naics_sector", "crosswalk_size_band", "naics_sector_list"]
REGISTER = ["proxy_register"]
ALLOWED_EVIDENCE = {"observed_niagara", "proxy", "context", "benchmark_not_niagara"}
OUTSIDE_NIAGARA = {"ontario", "canada"}

results = []


def load(name):
    return pd.read_csv(LAYER / f"{name}.csv", dtype=str, keep_default_na=False)


def check(label, ok, detail=""):
    results.append(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {label}" + (f"  -> {detail}" if detail else ""))


names = sorted(p.stem for p in LAYER.glob("*.csv"))
data_tables = [n for n in names if n not in LOOKUPS + REGISTER]
tables = {n: load(n) for n in names}
print(f"{len(names)} layer files, {len(data_tables)} data tables\n")

# ---- Check 1a: municipality names identical in every table ------------------
print("CHECK 1a - municipality names")
ref_munis = set(tables["cbc_municipality_sector"].query("geography_level == 'municipality'")["geography"])
check("CBC has 12 municipalities", len(ref_munis) == 12, f"{len(ref_munis)} found")
for n in data_tables:
    df = tables[n]
    if "geography_level" not in df.columns:
        continue
    levels = sorted(set(df["geography_level"]))
    munis = set(df.loc[df["geography_level"] == "municipality", "geography"])
    print(f"      {n}: geography_level = {levels}")
    if munis:
        check(f"{n}: municipality names match CBC", munis == ref_munis,
              f"missing {sorted(ref_munis - munis)} extra {sorted(munis - ref_munis)}")

# ---- Check 1b: sector codes and labels identical in every table -------------
print("\nCHECK 1b - sector codes and labels")
sector_list = load("naics_sector_list")
label_of = dict(zip(sector_list["naics_sector_code"], sector_list["naics_sector_label"]))
allowed_codes = set(label_of) | {"ALL"}
print(f"      naics_sector_list has {len(label_of)} codes")
for n in data_tables:
    df = tables[n]
    if "naics_sector_code" not in df.columns:
        continue
    codes = set(df["naics_sector_code"]) - {""}
    check(f"{n}: sector codes all in naics_sector_list (+ALL)", codes <= allowed_codes,
          f"unexpected {sorted(codes - allowed_codes)}")
    if "naics_sector_label" in df.columns:
        pairs = df[df["naics_sector_code"].isin(label_of)][["naics_sector_code", "naics_sector_label"]].drop_duplicates()
        bad = pairs[pairs["naics_sector_code"].map(label_of) != pairs["naics_sector_label"]]
        check(f"{n}: sector labels match naics_sector_list", bad.empty, bad.head(3).to_dict("records") if len(bad) else "")

# ---- Check 3: evidence_type ---------------------------------------------------
print("\nCHECK 3 - evidence_type and benchmark labels")
for n in data_tables:
    df = tables[n]
    if "evidence_type" not in df.columns:
        check(f"{n}: has evidence_type", False, "column missing")
        continue
    found = set(df["evidence_type"])
    check(f"{n}: evidence_type filled and allowed", "" not in found and found <= ALLOWED_EVIDENCE, str(sorted(found)))
    if "geography_level" in df.columns:
        outside = df["geography_level"].str.lower().isin(OUTSIDE_NIAGARA)
        wrong = set(df.loc[outside, "evidence_type"]) - {"benchmark_not_niagara"}
        check(f"{n}: every Ontario/Canada row is benchmark_not_niagara", not wrong, f"{int(outside.sum())} such rows")
        mislabelled = (df["evidence_type"] == "benchmark_not_niagara") & ~outside
        check(f"{n}: benchmark_not_niagara only on Ontario/Canada rows", not mislabelled.any(), f"{int(mislabelled.sum())} rows")
for n in names:
    if n.startswith("benchmark_"):
        check(f"{n}: whole file is benchmark_not_niagara", set(tables[n]["evidence_type"]) == {"benchmark_not_niagara"})
print(f"\nLookup tables without evidence_type (by design): {LOOKUPS}")

print(f"\nSUMMARY: {sum(results)} passed, {len(results) - sum(results)} failed")
sys.exit(0 if all(results) else 1)