"""
verify_step7.py
-------------------------------------------------
Verification script to inspect ref_period and confirm Step 7.
"""

import pandas as pd

# Load the processed file
df = pd.read_csv("data/processed/layer/cbc_municipality_sector.csv")

# Check unique reference periods
print("Unique reference periods found:", df["ref_period"].unique())
print(f"Total rows with ref_period = '2026-01': {(df['ref_period'] == '2026-01').sum():,} out of {len(df):,}")