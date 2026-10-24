"""Build data/processed/layer/crosswalk_size_band.csv.

Run from the repository root:
    python src/build_size_crosswalk.py

Standard size bands (used to join NEI and Canadian Business Counts):
    1-4, 5-99, 100-499, 500+, no_size_band
Benchmark sources use different groups and are NOT joined to these.
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
LAYER = ROOT / "data/processed/layer"

rows = []


def add(source, source_label, size_band, n, min_emp, max_emp, rule):
    rows.append({
        "source": source,
        "source_label": source_label,
        "size_band": size_band,
        "n_records_in_source": n,
        "min_employees": min_emp,
        "max_employees": max_emp,
        "rule": rule,
    })


# ---------------------------------------------------------------- NEI
nei = pd.read_csv(ROOT / "data/interim/nei_cleaned_deidentified.csv")
NEI_MAP = {
    "Micro (1-4 Employees)": ("1-4", 1, 4, ""),
    "Micro": ("1-4", 1, 4, "short label"),
    "Small (5-99 Employees)": ("5-99", 5, 99, ""),
    "Small": ("5-99", 5, 99, "short label"),
    "Medium (100-499 Employees)": ("100-499", 100, 499, ""),
    "Medium": ("100-499", 100, 499, "short label"),
    "Large (500 + Employees)": ("500+", 500, None, "no upper limit"),
    "Large": ("500+", 500, None, "short label; no upper limit"),
    "Permanently Closed or Vacant": ("no_size_band", None, None,
                                     "not an operating business; counted separately"),
    "Undetermined": ("no_size_band", None, None, "size not determined"),
    "Zero Employees": ("no_size_band", None, None, "no employees"),
    "Aggregate": ("no_size_band", None, None, "aggregate record"),
}
for label, n in nei["size_range_of_employees"].value_counts(dropna=False).items():
    assert label in NEI_MAP, f"NEI size label not mapped: {label}"
    band, lo, hi, note = NEI_MAP[label]
    add("NEI", label, band, int(n), lo, hi, note or "direct")

# ---------------------------------------------------------------- CBC
cbc = pd.read_csv(ROOT / "data/interim/canadian_business_counts_niagara_cleaned.csv")
CBC_MAP = {
    "1 to 4 employees": ("1-4", 1, 4),
    "5 to 9 employees": ("5-99", 5, 9),
    "10 to 19 employees": ("5-99", 10, 19),
    "20 to 49 employees": ("5-99", 20, 49),
    "50 to 99 employees": ("5-99", 50, 99),
    "100 to 199 employees": ("100-499", 100, 199),
    "200 to 499 employees": ("100-499", 200, 499),
    "500 plus employees": ("500+", 500, None),
}
bands = cbc[cbc["employment_size_type"] == "size_band"]
for label, n in bands["employment_size"].value_counts().items():
    assert label in CBC_MAP, f"CBC size label not mapped: {label}"
    band, lo, hi = CBC_MAP[label]
    add("CBC", label, band, int(n), lo, hi,
        "finer band rolled up; keep original in size_band_detail")
total = cbc[cbc["employment_size_type"] == "aggregate_total"]
add("CBC", "Total, with employees", "control_total", len(total), None, None,
    "control total only; never add to the bands")

# -------------------------------------------- Benchmarks (kept separate)
succ = pd.read_csv(ROOT / "data/interim/statcan_33101196_ontario_cleaned.csv")
for label in ["1 to 4 employees", "5 to 19 employees",
              "20 to 99 employees", "100 or more employees"]:
    n = int((succ["Business characteristics"] == label).sum())
    add("StatCan succession", label, "not_comparable", n, None, None,
        "different groups; keep as a separate Ontario benchmark")

bd = pd.read_csv(ROOT / "data/processed/statcan/business_dynamics/"
                 "business_dynamics_firm_size_ontario_cleaned.csv")
BD_KEEP = ["Less than 5 employees", "5 to less than 20 employees",
           "20 to less than 50 employees", "50 employees or more"]
for label, n in bd["firm_size"].value_counts().items():
    if label in BD_KEEP:
        add("Business Dynamics", label, "not_comparable", int(n), None, None,
            "non-overlapping group; separate Ontario benchmark")
    elif label == "Private sector":
        add("Business Dynamics", label, "control_total", int(n), None, None,
            "all-sizes total")
    else:
        add("Business Dynamics", label, "not_comparable", int(n), None, None,
            "OVERLAPS the four main groups; do not add to them")

out = pd.DataFrame(rows)
out.to_csv(LAYER / "crosswalk_size_band.csv", index=False)
print("Rows per source:")
print(out.groupby("source").size())
print("\nNEI records by standard size band:")
print(out[out.source == "NEI"].groupby("size_band").n_records_in_source.sum())
print("\nCBC rows by standard size band:")
print(out[out.source == "CBC"].groupby("size_band").n_records_in_source.sum())