"""Print the facts used to choose the NEI selection rules (Week 6 spec, Step 5).

Run from the repository root:
    python src/nei_selection_check.py
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
nei = pd.read_csv(ROOT / "data/interim/nei_cleaned_deidentified.csv")
nei["closed_or_vacant"] = nei["size_range_of_employees"].eq("Permanently Closed or Vacant")

rows = []
for year, d in nei.groupby("year"):
    rows.append({
        "year": year,
        "records": len(d),
        "unique_nei_id": d["nei_id"].nunique(),
        "rows_with_repeated_nei_id": int(d["nei_id"].duplicated(keep=False).sum()),
        "nei_id_conflict_true": int(d["nei_id_conflict"].sum()),
        "closed_or_vacant": int(d["closed_or_vacant"].sum()),
        "closed_or_vacant_pct": round(100 * d["closed_or_vacant"].mean(), 1),
        "operating_records": int((~d["closed_or_vacant"]).sum()),
    })
summary = pd.DataFrame(rows)
print(summary.to_string(index=False))
print("\nTotal nei_id_conflict = True:", int(nei["nei_id_conflict"].sum()))

d25 = nei[nei["year"] == 2025]
print("\n2025 size labels:")
print(d25["size_range_of_employees"].value_counts().to_string())
print("\n2025 operating records by municipality:")
print(d25[~d25["closed_or_vacant"]]["municipality"].value_counts().to_string())