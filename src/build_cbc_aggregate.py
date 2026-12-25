"""Build the Canadian Business Counts (CBC) aggregate table for the Niagara data layer
(Week 6, Deliverable 4.1, issue #56).

Reads the cleaned CBC file and the two crosswalks, and writes one aggregate table:
municipality x sector x size band, plus sector, micro-business and small-business
shares. Every row carries ref_period = 2026-01. No business-level field exists in
the source, so none appears in the output.

Run from anywhere (paths are relative to the repository):
    python src/build_cbc_aggregate.py
"""
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CBC_FILE = ROOT / "data/interim/canadian_business_counts_niagara_cleaned.csv"
LAYER = ROOT / "data/processed/layer"
SECTOR_XWALK = LAYER / "crosswalk_naics_sector.csv"
SIZE_XWALK = LAYER / "crosswalk_size_band.csv"
OUT_FILE = LAYER / "cbc_municipality_sector.csv"

TOTAL = "Total, with employees"
REF_PERIOD = "2026-01"
YEAR = 2026
SOURCE = ("Statistics Canada Table 33-10-1176-01 (Canadian Business Counts, 2026-01); "
          "data/interim/canadian_business_counts_niagara_cleaned.csv")
NIAGARA_DENOMINATOR = 14395  # all employer businesses in Niagara, Week 5 notebook
MICRO_DETAIL = ["1 to 4 employees"]
SMALL_DETAIL = ["1 to 4 employees", "5 to 9 employees", "10 to 19 employees",
                "20 to 49 employees", "50 to 99 employees"]
BANNED_PART = ["dguid", "name", "address", "postal", "website", "nei_id", "objectid"]

problems = []

# ------------------------------------------------------------ Step 1: inputs
cbc = pd.read_csv(CBC_FILE, dtype={"naics_code": str})
print(f"Input: {CBC_FILE.relative_to(ROOT)} - {len(cbc):,} rows")
need = {"geo", "employment_size", "employment_size_type", "naics_code", "naics_label",
        "naics_level_name", "naics_category_type", "business_count"}
if not need <= set(cbc.columns):
    sys.exit(f"The cleaned CBC file is missing columns: {sorted(need - set(cbc.columns))}")
munis = sorted(cbc["geo"].unique())
print(f"Municipalities in the file: {len(munis)}")
if len(munis) != 12:
    problems.append("the file does not have 12 municipalities")

sector_x = pd.read_csv(SECTOR_XWALK, dtype=str)
sector_x = sector_x[sector_x["source"] == "CBC"]
sector_map = dict(zip(sector_x["source_code"], sector_x["naics_sector_code"]))
label_map = dict(zip(sector_x["naics_sector_code"], sector_x["naics_sector_label"]))
size_x = pd.read_csv(SIZE_XWALK, dtype=str)
size_x = size_x[size_x["source"] == "CBC"]
size_map = dict(zip(size_x["source_label"], size_x["size_band"]))

# -------------------------------------------------- Step 3: keep the right rows
print("\nStep 3 - selection rules (rows removed by each rule)")
is_sector = cbc["naics_level_name"].eq("sector")
is_unc = cbc["naics_category_type"].eq("unclassified")
is_total_row = cbc["employment_size"].eq(TOTAL)
is_all_ind = cbc["naics_category_type"].eq("aggregate_total")  # Total, all industries
is_subtotal = cbc["naics_category_type"].eq("aggregate_subtotal_classified")

rule_subsector = cbc["naics_level_name"].eq("subsector")
rule_group = cbc["naics_level_name"].eq("industry_group")
rule_aggregate = is_all_ind | is_subtotal
rule_total = (is_sector | is_unc) & is_total_row
print(f"  subsector rows (would double count): {int(rule_subsector.sum()):,}")
print(f"  industry-group rows (would double count): {int(rule_group.sum()):,}")
print(f"  aggregate rows (Total, all industries; Sub-total, classified): "
      f"{int(rule_aggregate.sum()):,}  (all-industries rows are used for control checks only)")
print(f"  'Total, with employees' rows for sectors and Unclassified: "
      f"{int(rule_total.sum()):,}  (control totals only, never added to the bands)")
keep = (is_sector | is_unc) & cbc["employment_size_type"].eq("size_band")
print(f"  rows kept: {int(keep.sum()):,}")
if int(keep.sum()) + int(rule_subsector.sum() + rule_group.sum() + rule_aggregate.sum()
                         + rule_total.sum()) != len(cbc):
    problems.append("rows kept plus removed do not add up to the input")

# ------------------------------------------------------ Step 4: sector and size
d = cbc[keep].copy()
d["sector_key"] = d["naics_code"].where(d["naics_level_name"].eq("sector"), d["naics_label"])
d["naics_sector_code"] = d["sector_key"].map(sector_map)
d["naics_sector_label"] = d["naics_sector_code"].map(label_map)
d["size_band"] = d["employment_size"].map(size_map)
d["size_band_detail"] = d["employment_size"]
if d["naics_sector_code"].isna().any():
    sys.exit(f"Sector codes not in the crosswalk: {sorted(d.loc[d['naics_sector_code'].isna(), 'sector_key'].unique())}")
if d["size_band"].isna().any() or d["size_band"].eq("control_total").any():
    sys.exit("A band row has no standard size band (or maps to the control total)")
print("\nStep 4 - mapping")
print(f"  sector codes kept: {d['naics_sector_code'].nunique()} "
      f"(UNCLASSIFIED rows: {int(d['naics_sector_code'].eq('UNCLASSIFIED').sum())})")
print("  size bands: " + ", ".join(f"{k} -> {v}" for k, v in size_map.items() if v != "control_total"))

# ------------------------------------------------------- Step 5: control checks
print("\nStep 5 - control checks (differences are reported, never fixed)")
sec_totals = cbc[(is_sector | is_unc) & is_total_row].groupby("geo")["business_count"].sum()
all_totals = cbc[is_all_ind & is_total_row].set_index("geo")["business_count"]
c1 = pd.DataFrame({"sectors_plus_unclassified": sec_totals, "total_all_industries": all_totals})
c1["difference"] = c1["sectors_plus_unclassified"] - c1["total_all_industries"]
print("  Check 1 - sector rows plus Unclassified vs 'Total, all industries':")
print(c1.to_string())
n_diff1 = int((c1["difference"] != 0).sum())

keyed = cbc[(is_sector | is_unc | is_all_ind)].copy()
keyed["cell"] = keyed["naics_code"]
bands_sum = (keyed[keyed["employment_size_type"].eq("size_band")]
             .groupby(["geo", "cell"])["business_count"].sum())
tot_cell = keyed[keyed["employment_size"].eq(TOTAL)].groupby(["geo", "cell"])["business_count"].sum()
c2 = pd.concat([bands_sum.rename("bands"), tot_cell.rename("total")], axis=1)
n_diff2 = int((c2["bands"].fillna(-1) != c2["total"].fillna(-2)).sum())
print(f"  Check 2 - sum of size bands vs 'Total, with employees': {len(c2):,} municipality x "
      f"sector cells (incl. Unclassified and all industries), {n_diff2} differ")
if n_diff1 or n_diff2:
    problems.append(f"control differences: check 1 = {n_diff1} municipalities, check 2 = {n_diff2} cells")

niagara_total = int(all_totals.sum())
print(f"  Niagara employer businesses (sum of municipality totals): {niagara_total:,} "
      f"(Week 5 denominator {NIAGARA_DENOMINATOR:,})")
if niagara_total != NIAGARA_DENOMINATOR:
    problems.append("Niagara total differs from the Week 5 denominator")

# ------------------------------------------------------------------ Step 6: shares
print("\nStep 6 - shares (denominator: all employer businesses, i.e. 'Total, all industries')")
sec_cell = (cbc[(is_sector | is_unc) & is_total_row]
            .assign(sector_key=lambda x: x["naics_code"].where(x["naics_level_name"].eq("sector"), x["naics_label"]))
            .assign(naics_sector_code=lambda x: x["sector_key"].map(sector_map))
            .groupby(["geo", "naics_sector_code"])["business_count"].sum().reset_index())
sec_cell["naics_sector_label"] = sec_cell["naics_sector_code"].map(label_map)
all_ind_bands = cbc[is_all_ind & cbc["employment_size_type"].eq("size_band")]
micro = all_ind_bands[all_ind_bands["employment_size"].isin(MICRO_DETAIL)].groupby("geo")["business_count"].sum()
small = all_ind_bands[all_ind_bands["employment_size"].isin(SMALL_DETAIL)].groupby("geo")["business_count"].sum()


def share_rows(df, level, geo_col, denom, measure, evidence):
    out = pd.DataFrame({
        "geography_level": level, "geography": df[geo_col],
        "naics_sector_code": df["naics_sector_code"], "naics_sector_label": df["naics_sector_label"],
        "measure": measure, "value": (100 * df["business_count"] / denom).round(2),
        "unit": "percent", "evidence_type": evidence})
    return out


s_muni = sec_cell.copy()
rows_sector = share_rows(s_muni, "municipality", "geo", s_muni["geo"].map(all_totals),
                         "sector_share_of_employer_businesses", "observed_niagara")
s_niag = sec_cell.groupby(["naics_sector_code", "naics_sector_label"])["business_count"].sum().reset_index()
s_niag["geo"] = "Niagara"
rows_sector_n = share_rows(s_niag, "niagara_cd", "geo", niagara_total,
                           "sector_share_of_employer_businesses", "observed_niagara")


def size_share(series, name):
    m = pd.DataFrame({"business_count": series}).reset_index()
    m["naics_sector_code"], m["naics_sector_label"] = "ALL", "All industries"
    a = share_rows(m, "municipality", "geo", m["geo"].map(all_totals), name, "proxy")
    n = pd.DataFrame({"geo": ["Niagara"], "business_count": [series.sum()],
                      "naics_sector_code": ["ALL"], "naics_sector_label": ["All industries"]})
    b = share_rows(n, "niagara_cd", "geo", niagara_total, name, "proxy")
    return pd.concat([a, b])


rows_micro = size_share(micro, "micro_business_share_1_4")
rows_small = size_share(small, "small_business_share_1_99")
print(f"  Niagara micro (1-4): {int(micro.sum()):,} of {niagara_total:,} = {100 * micro.sum() / niagara_total:.2f}%")
print(f"  Niagara small (1-99): {int(small.sum()):,} of {niagara_total:,} = {100 * small.sum() / niagara_total:.2f}% "
      "(micro is a subset of small; do not add them)")

# -------------------------------------------------------- Step 7/8: assemble
counts = pd.DataFrame({
    "geography_level": "municipality", "geography": d["geo"],
    "naics_sector_code": d["naics_sector_code"], "naics_sector_label": d["naics_sector_label"],
    "size_band": d["size_band"], "size_band_detail": d["size_band_detail"],
    "measure": "business_count", "value": d["business_count"], "unit": "count",
    "evidence_type": "observed_niagara"})
shares = pd.concat([rows_sector, rows_sector_n, rows_micro, rows_small], ignore_index=True)
out = pd.concat([counts, shares], ignore_index=True)
out["year"] = YEAR
out["ref_period"] = REF_PERIOD
out["value_status"] = out["value"].notna().map({True: "ok", False: "not_available"})
out["source"] = SOURCE
cols = ["geography_level", "geography", "year", "ref_period", "naics_sector_code",
        "naics_sector_label", "size_band", "size_band_detail", "measure", "value", "unit",
        "value_status", "evidence_type", "source"]
order = ["geography_level", "geography", "measure", "naics_sector_code", "size_band_detail"]
out = out[cols].sort_values(order, na_position="first").reset_index(drop=True)

# ------------------------------------------------------------- Step 9: validation
print("\nValidation")
cnt = out[(out["unit"] == "count") & out["geography_level"].eq("municipality")]
per_muni = cnt.groupby("geography")["value"].sum()
ok_tot = bool((per_muni.reindex(all_totals.index) == all_totals).all())
print(f"  band counts per municipality equal 'Total, all industries': {ok_tot}")
ok_n = int(per_muni.sum()) == NIAGARA_DENOMINATOR
print(f"  band counts sum to {int(per_muni.sum()):,} for Niagara: {ok_n}")
bad_counts = int(((cnt["value"] < 0) | (cnt["value"] != cnt["value"].round())).sum())
print(f"  negative or fractional counts: {bad_counts}")
print(f"  municipalities in the table: {out.loc[out['geography_level'].eq('municipality'), 'geography'].nunique()}")
sh = out[out["measure"].eq("sector_share_of_employer_businesses")].groupby("geography")["value"].sum()
print(f"  sector shares sum per geography: {sh.min():.1f} to {sh.max():.1f}")
bad_cols = [c for c in out.columns if any(p in c.lower() for p in BANNED_PART)]
print(f"  identifying columns: {bad_cols or 'none'}; ref_period values: {sorted(out['ref_period'].unique())}")
if not (ok_tot and ok_n) or bad_counts or bad_cols or out["geography"].isna().any():
    problems.append("a validation check failed")
if not sh.between(99.8, 100.2).all():
    problems.append("sector shares do not sum to 100")

LAYER.mkdir(parents=True, exist_ok=True)
out.to_csv(OUT_FILE, index=False, lineterminator="\n")
print(f"\nSaved: {OUT_FILE.relative_to(ROOT)} ({len(out):,} rows: {len(counts):,} counts, {len(shares):,} shares)")

if problems:
    print("\nPROBLEMS:", problems)
    sys.exit(1)
print("\nAll checks passed.")