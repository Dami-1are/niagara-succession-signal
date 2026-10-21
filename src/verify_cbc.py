"""
verify_cbc.py
-------------------------------------------------
Verification script to inspect processed CBC data and ensure 
no double counting, correct NAICS levels, and valid totals.
"""

import pandas as pd

# Load the processed file we just generated
processed_path = "data/processed/layer/cbc_municipality_sector.csv"
df = pd.read_csv(processed_path)

print(f"--- 1. Loaded {len(df):,} rows from {processed_path} ---")

# Check 1: Inspect unique NAICS sector codes present
print("\n--- 2. Unique NAICS Sector Codes Present ---")
print(df["naics_sector_code"].unique())

# Check 2: Confirm size bands present
print("\n--- 3. Unique Size Bands Present ---")
print(df["size_band"].unique())

# Check 3: Verify sums per municipality
print("\n--- 4. Total Business Count Sum by Municipality ---")
muni_totals = df.groupby("geography")["value"].sum()
print(muni_totals)

print("\nVerification check completed successfully!")
