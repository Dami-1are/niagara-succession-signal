"""Create a de-identified copy of the cleaned NEI file.

Removes business names, street addresses, postal codes, websites and map
coordinates, then checks that none remain. Keeps `nei_id` so businesses can be
followed across years for the turnover table. `nei_id` is an inventory ID, not
a name, but it must never appear in any aggregated Deliverable 4.1 table.

Run from the repository root:
    python src/make_nei_deidentified.py
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data/interim/nei_cleaned.csv"
OUTPUT = ROOT / "data/interim/nei_cleaned_deidentified.csv"

IDENTIFYING = [
    "business_name",
    "business_street_number",
    "business_street_name",
    "business_unit",
    "business_po_box",
    "business_postal_code",
    "business_website",
    "x",
    "y",
]

nei = pd.read_csv(SOURCE)
missing = [c for c in IDENTIFYING if c not in nei.columns]
assert not missing, f"Expected identifying columns not found: {missing}"

deidentified = nei.drop(columns=IDENTIFYING)

# Safety check: no leftover column should look identifying.
suspect = [
    c for c in deidentified.columns
    if any(k in c.lower() for k in ["name", "street", "address", "website", "email", "phone"])
    or c.lower() in ("x", "y", "lat", "lon", "latitude", "longitude")
    or ("postal" in c.lower() and c.lower() != "postal_code_status")
]
assert not suspect, f"Possible identifying columns remain: {suspect}"
assert len(deidentified) == len(nei), "Row count changed"

deidentified.to_csv(OUTPUT, index=False)

print("Source rows:", len(nei), "| columns:", nei.shape[1])
print("Output rows:", len(deidentified), "| columns:", deidentified.shape[1])
print("Removed columns:", IDENTIFYING)
print("Kept columns:", deidentified.columns.tolist())
print("Saved:", OUTPUT.relative_to(ROOT))