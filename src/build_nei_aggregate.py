"""Build the NEI aggregate tables for the Niagara data layer (Week 6, Deliverable 4.1).

Reads the de-identified NEI file and writes three aggregate tables. No business
name, address, postal code, website, coordinate, objectid or nei_id is written.
nei_id is used only inside this script to follow businesses across years.

Run from anywhere (paths are relative to the repository):
    python src/build_nei_aggregate.py
"""
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
NEI_FILE = ROOT / "data/interim/nei_cleaned_deidentified.csv"
LAYER = ROOT / "data/processed/layer"
SECTOR_XWALK = LAYER / "crosswalk_naics_sector.csv"
SIZE_XWALK = LAYER / "crosswalk_size_band.csv"
SECTOR_LIST = LAYER / "naics_sector_list.csv"

YEARS = [2022, 2023, 2024, 2025]  # 2016-2019 are optional (issue Step 5); add them here to include them
PAIRS = [(y, y + 1) for y in YEARS if y + 1 in YEARS]
CLOSED = "Permanently Closed or Vacant"
AGGREGATE = "Aggregate"
AGE_GROUPS = ["under_10", "10_to_19", "20_plus"]
SOURCE = "NEI (Niagara Region Open Data); data/interim/nei_cleaned_deidentified.csv"
AGE_NOTE = "Proxy: business age (years since opening_year). It is business age, not owner age."
TURNOVER_NOTE = ("NEI turnover. Closed or vacant is not necessarily a closure, and a new listing "
                 "is not necessarily a new business. No data for 2020 and 2021. Not a succession measure.")
SPEC = {2022: (13033, 9710), 2023: (12692, 10179), 2024: (13335, 10086), 2025: (13724, 9759)}
BANNED_EXACT = {"x", "y", "lat", "lon", "latitude", "longitude", "nei_id", "objectid"}
BANNED_PART = ["name", "street", "address", "postal", "website", "email", "phone"]

problems = []

# ---------------------------------------------------------------- Step 1: inputs
use = ["objectid", "nei_id", "year", "municipality", "primary_naics",
       "opening_year", "size_range_of_employees", "nei_id_conflict"]
nei = pd.read_csv(NEI_FILE, usecols=use, dtype={"primary_naics": "string"})
nei["nei_id_conflict"] = nei["nei_id_conflict"].astype(str).str.lower().eq("true")
print(f"Input: {NEI_FILE.relative_to(ROOT)} - {len(nei):,} rows")

sector_x = pd.read_csv(SECTOR_XWALK, dtype=str)
sector_x = sector_x[sector_x["source"] == "NEI"]
sector_map = dict(zip(sector_x["source_code"], sector_x["naics_sector_code"]))
sector_list = pd.read_csv(SECTOR_LIST, dtype=str)
label_map = dict(zip(sector_list["naics_sector_code"], sector_list["naics_sector_label"]))
size_x = pd.read_csv(SIZE_XWALK, dtype=str)
size_x = size_x[size_x["source"] == "NEI"]
size_map = dict(zip(size_x["source_label"], size_x["size_band"]))


def to_sector(naics):
    codes = naics.str.strip().str.replace(r"\.0$", "", regex=True)
    return codes.str[:2].map(sector_map).fillna("UNCLASSIFIED")


full_unclassified = int((to_sector(nei["primary_naics"]) == "UNCLASSIFIED").sum())
print(f"UNCLASSIFIED sector in the full file: {full_unclassified} (spec: 58 = 5 coded + 53 blank)")
expected_munis = set(nei["municipality"].dropna().unique())
print(f"Municipalities in the file: {len(expected_munis)}")
if len(expected_munis) != 12:
    problems.append("the file does not have 12 municipalities")

# ---------------------------------------------------------------- Step 3: selection rules
print("\nStep 3 - selection rules")
in_scope = nei[nei["year"].isin(YEARS)]
print(f"Rule 1 (years {YEARS[0]}-{YEARS[-1]}): removes {len(nei) - len(in_scope):,} rows from other years")
conflict_ids = {y: set(g.loc[g["nei_id_conflict"], "nei_id"]) for y, g in in_scope.groupby("year")}
no_conflict = in_scope[~in_scope["nei_id_conflict"]]
deduped = (no_conflict.sort_values(["year", "nei_id", "objectid"])
           .drop_duplicates(subset=["year", "nei_id"], keep="first"))


def n_by_year(df):
    return df.groupby("year").size().reindex(YEARS).fillna(0).astype(int)


stats = pd.DataFrame({
    "records": n_by_year(in_scope),
    "removed_conflict": n_by_year(in_scope) - n_by_year(no_conflict),
    "removed_duplicate": n_by_year(no_conflict) - n_by_year(deduped),
    "kept": n_by_year(deduped),
})
print("Rule 2 (nei_id_conflict = True rows) and Rule 3 (repeated nei_id within a year):")
print(stats.to_string())
print(f"Total removed: conflict {int(stats['removed_conflict'].sum()):,}, duplicate {int(stats['removed_duplicate'].sum()):,}")

print("\nCheck against the spec, before the rules (records, operating):")
closed_in = in_scope["size_range_of_employees"].eq(CLOSED)
for y in YEARS:
    rec = int((in_scope["year"] == y).sum())
    opn = int(((in_scope["year"] == y) & ~closed_in).sum())
    ok = (rec, opn) == SPEC[y]
    print(f"  {y}: {rec:,} and {opn:,} - spec {SPEC[y]} - {'match' if ok else 'DIFFERENT'}")
    if not ok:
        problems.append(f"{y} counts differ from the spec")

# ---------------------------------------------------------------- Step 4: map sector and size
d = deduped.copy()
d["naics_sector_code"] = to_sector(d["primary_naics"])
d["naics_sector_label"] = d["naics_sector_code"].map(label_map)
d["size_band"] = d["size_range_of_employees"].map(size_map)
bad = d.loc[d["size_band"].isna(), "size_range_of_employees"].unique()
if len(bad):
    sys.exit(f"Size labels not in the crosswalk: {list(bad)}")
if d["naics_sector_label"].isna().any():
    sys.exit("A sector code has no label in naics_sector_list.csv")
d["is_closed"] = d["size_range_of_employees"].eq(CLOSED)
d["size_reported_as_aggregate"] = d["size_range_of_employees"].eq(AGGREGATE)
operating = d[~d["is_closed"]]
closed = d[d["is_closed"]]

print("\nStep 4 - mapping (kept records, all years)")
print(f"  UNCLASSIFIED sector: {int((d['naics_sector_code'] == 'UNCLASSIFIED').sum()):,}")
print("  operating records with no_size_band, by source label:")
print(operating.loc[operating["size_band"] == "no_size_band", "size_range_of_employees"]
      .value_counts().to_string())
print(f"  closed or vacant (counted separately): {len(closed):,}")

# ---------------------------------------------------------------- Step 5: aggregate
GROUP = ["municipality", "naics_sector_code", "naics_sector_label", "size_band",
         "size_reported_as_aggregate", "year"]
open_cells = operating.groupby(GROUP).size().reset_index(name="value")
open_cells["measure"] = "operating_businesses"
closed_cells = closed.groupby(GROUP).size().reset_index(name="value")
closed_cells["measure"] = "closed_or_vacant_records"
t1 = pd.concat([open_cells, closed_cells], ignore_index=True)
t1["unit"] = "count"
t1["small_cell"] = t1["value"] < 5


def standardise(df, evidence_type, note=None):
    df = df.rename(columns={"municipality": "geography"}).copy()
    df["geography_level"] = "municipality"
    df["value_status"] = df["value"].notna().map({True: "ok", False: "not_available"})
    df["evidence_type"] = evidence_type
    df["source"] = SOURCE
    if note is not None:
        df["note"] = note
    return df


t1 = standardise(t1, "observed_niagara")

# ---------------------------------------------------------------- Step 6: business-age proxy
op = operating.copy()
op["opening_year"] = pd.to_numeric(op["opening_year"], errors="coerce")
op["age"] = op["year"] - op["opening_year"]
miss = op["opening_year"].isna()
placeholder = op["opening_year"] <= 1800
future = op["opening_year"] > op["year"]
valid = ~(miss | placeholder | future)
print("\nStep 6 - opening_year (operating records, all kept years)")
print(f"  no opening_year (missing): {int(miss.sum()):,}")
print(f"  opening_year 1800 or earlier: {int(placeholder.sum()):,}")
print(f"  opening_year after the survey year: {int(future.sum()):,}")
print(f"  usable: {int(valid.sum()):,} of {len(op):,}")
print("  missing by year:", miss.groupby(op["year"]).sum().astype(int).to_dict())

KEY = ["municipality", "naics_sector_code", "naics_sector_label", "year"]
v = op[valid].copy()
v["age_group"] = pd.cut(v["age"], bins=[-1, 9, 19, 10000], labels=AGE_GROUPS)
cells = op.groupby(KEY).size().rename("operating").to_frame()
cells["with_year"] = v.groupby(KEY).size()
cells["with_year"] = cells["with_year"].fillna(0).astype(int)
by_age = v.groupby(KEY + ["age_group"], observed=True).size().unstack("age_group", fill_value=0)
by_age.columns = by_age.columns.astype(str)
by_age = by_age.reindex(columns=AGE_GROUPS, fill_value=0)
cells = cells.join(by_age)
cells["without_year"] = cells["operating"] - cells["with_year"]
for g in AGE_GROUPS:
    cells[f"share_{g}"] = (cells[g] / cells["with_year"].where(cells["with_year"] > 0) * 100).round(2)
cells = cells.reset_index()
meas2 = [("businesses_with_opening_year", "with_year", "count"),
         ("businesses_without_opening_year", "without_year", "count")]
meas2 += [(f"share_age_{g}_pct", f"share_{g}", "percent") for g in AGE_GROUPS]
frames = []
for measure, col, unit in meas2:
    f = cells[KEY + ["with_year"]].copy()
    f["measure"] = measure
    f["value"] = cells[col]
    f["unit"] = unit
    frames.append(f)
t2 = pd.concat(frames, ignore_index=True)
t2["small_cell"] = t2["with_year"] < 5
t2 = standardise(t2.drop(columns="with_year"), "proxy", AGE_NOTE)

# ---------------------------------------------------------------- Step 7: turnover proxy
K3 = ["municipality", "naics_sector_code", "naics_sector_label"]
rows, check = [], []
for y1, y2 in PAIRS:
    excl = conflict_ids.get(y1, set()) | conflict_ids.get(y2, set())
    a_all = d[(d["year"] == y1) & ~d["nei_id"].isin(excl)]
    b_all = d[(d["year"] == y2) & ~d["nei_id"].isin(excl)]
    a = a_all[~a_all["is_closed"]]
    m = a.merge(b_all[["nei_id", "is_closed"]].rename(columns={"is_closed": "closed_next"}),
                on="nei_id", how="left", indicator=True)
    listed = m["_merge"].eq("both")
    closed_next = m["closed_next"].eq(True)
    m["operating_start"] = 1
    m["still_operating"] = listed & ~closed_next
    m["became_closed_or_vacant"] = listed & closed_next
    m["not_listed_next_year"] = ~listed
    new = b_all[~b_all["nei_id"].isin(a_all["nei_id"])]
    g = m.groupby(K3)[["operating_start", "still_operating",
                       "became_closed_or_vacant", "not_listed_next_year"]].sum()
    n = new.groupby(K3).size().rename("newly_listed")
    cell = g.join(n, how="outer").fillna(0).astype(int).reset_index()
    cell["year"] = y1
    cell["year_pair"] = f"{y1}-{y2}"
    rows.append(cell)
    start = len(a)
    op_excluded = int(((d["year"] == y1) & ~d["is_closed"] & d["nei_id"].isin(excl)).sum())
    check.append({"pair": f"{y1}-{y2}", "operating_start": start,
                  "still_listed": int(listed.sum()), "pct_still_listed": round(100 * listed.sum() / start, 1), "still_operating": int(m["still_operating"].sum()),
                  "pct_still_operating": round(100 * m["still_operating"].sum() / start, 1),
                  "newly_listed": len(new),
                  "ids_excluded_for_conflict": len(excl),
                  "operating_excluded": op_excluded})
print("\nStep 7 - nei_id stability (issue expects about 97-99.7% listed, about 90% operating)")
print(pd.DataFrame(check).to_string(index=False))

t3_wide = pd.concat(rows, ignore_index=True)
meas3 = ["operating_start", "still_operating", "became_closed_or_vacant",
         "not_listed_next_year", "newly_listed"]
frames = []
for meas in meas3:
    f = t3_wide[K3 + ["year", "year_pair"]].copy()
    f["measure"] = meas
    f["value"] = t3_wide[meas]
    base = t3_wide["newly_listed"] if meas == "newly_listed" else t3_wide["operating_start"]
    f["small_cell"] = base < 5
    frames.append(f)
t3 = pd.concat(frames, ignore_index=True)
t3["unit"] = "count"
t3 = standardise(t3, "proxy", TURNOVER_NOTE)

# ---------------------------------------------------------------- Step 9: validation
print("\nStep 9 - validation")
for y in YEARS:
    k = int(stats.loc[y, "kept"])
    got_op = int(t1[(t1["year"] == y) & (t1["measure"] == "operating_businesses")]["value"].sum())
    got_cl = int(t1[(t1["year"] == y) & (t1["measure"] == "closed_or_vacant_records")]["value"].sum())
    exp_op = int(((d["year"] == y) & ~d["is_closed"]).sum())
    exp_cl = int(((d["year"] == y) & d["is_closed"]).sum())
    ok = got_op == exp_op and got_cl == exp_cl and got_op + got_cl == k
    print(f"  {y}: operating {got_op:,} + closed or vacant {got_cl:,} = {got_op + got_cl:,}; kept {k:,} - {'OK' if ok else 'FAIL'}")
    if not ok:
        problems.append(f"{y} totals do not reconcile")

arith = t3_wide["operating_start"] - (t3_wide["still_operating"] + t3_wide["became_closed_or_vacant"]
                                      + t3_wide["not_listed_next_year"])
print(f"  turnover cells where start != still + closed + not listed: {int((arith != 0).sum())}")
if (arith != 0).any():
    problems.append("turnover arithmetic fails")

for name, df in [("nei_municipality_sector", t1), ("nei_business_age_proxy", t2), ("nei_turnover_proxy", t3)]:
    counts = df.loc[df["unit"] == "count", "value"].dropna()
    bad_counts = int(((counts < 0) | (counts != counts.round())).sum())
    munis_ok = all(set(df.loc[df["year"] == y, "geography"]) == expected_munis for y in YEARS if (df["year"] == y).any())
    cols_bad = [c for c in df.columns if c.lower() in BANNED_EXACT or any(p in c.lower() for p in BANNED_PART)]
    print(f"  {name}: {len(df):,} rows; negative or fractional counts {bad_counts}; "
          f"12 municipalities every year: {munis_ok}; identifying columns: {cols_bad or 'none'}")
    if bad_counts or not munis_ok or cols_bad:
        problems.append(f"{name} failed a check")

# ---------------------------------------------------------------- write
LAYER.mkdir(parents=True, exist_ok=True)
cols1 = ["geography_level", "geography", "year", "naics_sector_code", "naics_sector_label", "size_band",
         "measure", "value", "unit", "value_status", "evidence_type", "source",
         "size_reported_as_aggregate", "small_cell"]
cols2 = ["geography_level", "geography", "year", "naics_sector_code", "naics_sector_label",
         "measure", "value", "unit", "value_status", "evidence_type", "source", "small_cell", "note"]
cols3 = ["geography_level", "geography", "year", "year_pair", "naics_sector_code", "naics_sector_label",
         "measure", "value", "unit", "value_status", "evidence_type", "source", "small_cell", "note"]
outputs = [("nei_municipality_sector.csv", t1, cols1,
            ["geography", "year", "naics_sector_code", "size_band", "size_reported_as_aggregate", "measure"]),
           ("nei_business_age_proxy.csv", t2, cols2, ["geography", "year", "naics_sector_code", "measure"]),
           ("nei_turnover_proxy.csv", t3, cols3, ["geography", "year", "naics_sector_code", "measure"])]
for fname, df, cols, order in outputs:
    df.sort_values(order)[cols].to_csv(LAYER / fname, index=False)
    print("Saved:", (LAYER / fname).relative_to(ROOT))

if problems:
    print("\nPROBLEMS:", problems)
    sys.exit(1)
print("\nAll checks passed.")