"""Build data/processed/layer/crosswalk_naics_sector.csv.

Each source adds its own rows. Run from the repository root:
    python src/build_sector_crosswalk.py
"""
from pathlib import Path
import re

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
LAYER = ROOT / "data/processed/layer"
sectors = pd.read_csv(LAYER / "naics_sector_list.csv", dtype=str)
LABEL = dict(zip(sectors.naics_sector_code, sectors.naics_sector_label))

rows = []


def add(source, source_code, source_label, sector_code, n_records, rule):
    rows.append({
        "source": source,
        "source_code": source_code,
        "source_label": source_label,
        "naics_sector_code": sector_code,
        "naics_sector_label": LABEL[sector_code],
        "n_records_in_source": n_records,
        "rule": rule,
    })


# ---------------------------------------------------------------- NEI
nei = pd.read_csv(ROOT / "data/interim/nei_cleaned_deidentified.csv")
prefix = nei["primary_naics"].dropna().astype(int).astype(str).str[:2]
counts = prefix.value_counts().to_dict()

NEI_MAP = {
    "11": "11", "21": "21", "22": "22", "23": "23",
    "31": "31-33", "32": "31-33", "33": "31-33",
    "41": "41", "42": "41",
    "44": "44-45", "45": "44-45",
    "48": "48-49", "49": "48-49",
    "51": "51", "52": "52", "53": "53", "54": "54", "55": "55", "56": "56",
    "61": "61", "62": "62", "71": "71", "72": "72", "81": "81",
    "91": "91", "92": "91", "93": "91",
}
NEI_RULES = {
    "42": "US-style wholesale code; treated as sector 41",
    "92": "treated as public administration (91)",
    "93": "treated as public administration (91)",
}
for code in sorted(counts):
    if code in NEI_MAP:
        add("NEI", code, f"primary_naics prefix {code}", NEI_MAP[code],
            counts[code], NEI_RULES.get(code, "first two digits of primary_naics"))
    else:
        add("NEI", code, f"primary_naics prefix {code}", "UNCLASSIFIED",
            counts[code], "invalid two-digit prefix")
add("NEI", "(blank)", "primary_naics missing", "UNCLASSIFIED",
    int(nei["primary_naics"].isna().sum()), "blank code")

# ---------------------------------------------------------------- CBC
cbc = pd.read_csv(ROOT / "data/interim/canadian_business_counts_niagara_cleaned.csv",
                  dtype={"naics_code": str})
cbc_sector = cbc[cbc["naics_level_name"] == "sector"]
for (code, label), g in cbc_sector.groupby(["naics_code", "naics_label"]):
    assert code in LABEL, f"CBC sector code not in sector list: {code}"
    add("CBC", code, label, code, len(g), "sector-level rows only")
unclassified = cbc[cbc["naics_label"] == "Unclassified"]
add("CBC", "Unclassified", "Unclassified", "UNCLASSIFIED", len(unclassified),
    "CBC unclassified businesses")
# 'Total, all industries' and 'Sub-total, classified' are control totals,
# not sectors, so they are not mapped here.

# ---------------------------------------------------------------- Business Dynamics
bd = pd.read_csv(ROOT / "data/processed/statcan/business_dynamics/"
                 "business_dynamics_industry_ontario_cleaned.csv",
                 dtype={"naics_code": str})
# Analysis window: 2012 NAICS edition (2012-2023) only.
bd = bd[bd["naics_version"] == "2012 NAICS"]
for label, g in bd.groupby("industry_label"):
    code = g["naics_code"].iloc[0]
    if label == "Private sector":
        continue  # all-industries total, not a sector
    if label == "Unclassified businesses":
        add("Business Dynamics", label, label, "UNCLASSIFIED", len(g),
            "unclassified businesses; 2012 NAICS rows")
    else:
        assert code in LABEL, f"Business Dynamics code not in sector list: {code}"
        add("Business Dynamics", code, label, code, len(g),
            "same code as sector list; 2012 NAICS rows")
# 'Private sector' is the all-industries total and is not mapped.
# This source has no Health care and social assistance (62).

# ---------------------------------------------------------------- Census self-employment
census = pd.read_csv(ROOT / "data/interim/census_self_employment_niagara_cleaned.csv")
CENSUS_COL = ("Industry - Groups - North American Industry Classification "
              "System (NAICS) 2017 (428A)")
token = re.compile(r"^(\d{2,6})(?:-(\d{2,6}))?\s")
census_counts = census[CENSUS_COL].value_counts()
for label, n in census_counts.items():
    m = token.match(label)
    if not m:
        continue  # 'Total', 'All industries', 'Industry - not applicable'
    two_digit = m.group(1)[:2]
    assert two_digit in NEI_MAP, f"Census prefix not mapped: {two_digit} ({label})"
    add("Census self-employment", label.split(" ")[0], label, NEI_MAP[two_digit],
        int(n), "first two digits of the NAICS 2017 code roll up to the sector")
# Totals ('Total - Industry...', 'All industries', 'Industry - not applicable')
# are not mapped. Use only one level when summing (never add sector + sub-levels).

# ---------------------------------------------------------------- StatCan succession
succ = pd.read_csv(ROOT / "data/interim/statcan_33101196_ontario_cleaned.csv")
bracket = re.compile(r"\[(.+)\]$")
for label, g in succ[succ["Business characteristics"].str.endswith("]")].groupby(
        "Business characteristics"):
    code = bracket.search(label).group(1)
    assert code in LABEL, f"StatCan succession code not in sector list: {code}"
    add("StatCan succession", code, label, code, len(g),
        "code in square brackets; same 16 sectors in tables 1196-1199")
# Not covered by StatCan succession: 22, 55, 61, 91. Leave them empty.

out = pd.DataFrame(rows)
out.to_csv(LAYER / "crosswalk_naics_sector.csv", index=False)
print("Crosswalk rows per source:")
print(out.groupby("source").size())
print("\nRecords covered per source:")
print(out.groupby("source").n_records_in_source.sum())
print("\nRows mapped to UNCLASSIFIED:")
print(out[out.naics_sector_code == "UNCLASSIFIED"][["source", "source_code", "n_records_in_source"]].to_string(index=False))