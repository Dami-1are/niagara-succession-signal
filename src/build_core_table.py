"""Build the core municipality x sector table (Deliverable 4.1).

Joins NEI (2025, operating businesses) with Canadian Business Counts (2026-01),
reconciles them, adds an assumption-based employment range, sector composition
and simple concentration indicators.

Run from the repo root:  python src/build_core_table.py
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
LAYER = ROOT / "data" / "processed" / "layer"

NEI_YEAR = 2025
CBC_REF_PERIOD = "2026-01"

# CBC detail band -> (standard band, min employees, max employees; None = open ended)
# Source: data/processed/layer/crosswalk_size_band.csv
CBC_BANDS = {
    "1 to 4 employees": ("1-4", 1, 4),
    "5 to 9 employees": ("5-99", 5, 9),
    "10 to 19 employees": ("5-99", 10, 19),
    "20 to 49 employees": ("5-99", 20, 49),
    "50 to 99 employees": ("5-99", 50, 99),
    "100 to 199 employees": ("100-499", 100, 199),
    "200 to 499 employees": ("100-499", 200, 499),
    "500 plus employees": ("500+", 500, None),
}

OUT_CORE = LAYER / "core_municipality_sector.csv"
OUT_BAND = LAYER / "core_municipality_sector_size_band.csv"
OUT_RECON = LAYER / "core_reconciliation_summary.csv"

RATIO_LOW = 0.5            # NEI/CBC below this -> "cbc_much_higher"
RATIO_HIGH = 2.0           # NEI/CBC above this -> "nei_much_higher"
MIN_COUNT_FOR_FLAG = 10    # smaller cells are flagged "small_count", not judged

NEI_SOURCE = "NEI (Niagara Region Open Data); data/processed/layer/nei_municipality_sector.csv"
CBC_SOURCE = ("Statistics Canada Table 33-10-1176-01 (Canadian Business Counts, 2026-01); "
              "data/processed/layer/cbc_municipality_sector.csv")
SOURCE = f"{NEI_SOURCE} + {CBC_SOURCE}"

JOBS_NOTE = "Estimated from size bands. Not observed employment. Employer businesses only."

KEYS_BAND = ["geography", "naics_sector_code", "size_band"]
KEYS_CELL = ["geography", "naics_sector_code"]


# ----------------------------------------------------------------------------
# Loading
# ----------------------------------------------------------------------------
def load_nei() -> pd.DataFrame:
    """NEI operating businesses for the core year, by municipality x sector x size band."""
    df = pd.read_csv(LAYER / "nei_municipality_sector.csv", dtype={"naics_sector_code": str})
    df = df[(df["year"] == NEI_YEAR) & (df["measure"] == "operating_businesses")]
    df = df[df["geography_level"] == "municipality"]
    out = (
        df.groupby(["geography", "naics_sector_code", "naics_sector_label", "size_band"], as_index=False)
        .agg(nei_count=("value", "sum"))
    )
    return out


def load_cbc_detail() -> pd.DataFrame:
    """CBC employer business counts for municipalities, one row per detail size band."""
    df = pd.read_csv(LAYER / "cbc_municipality_sector.csv", dtype={"naics_sector_code": str})
    df = df[
        (df["measure"] == "business_count")
        & (df["geography_level"] == "municipality")
        & (df["ref_period"] == CBC_REF_PERIOD)
        & (df["value_status"] == "ok")
        & (df["naics_sector_code"] != "ALL")
    ].copy()
    unknown = set(df["size_band_detail"]) - set(CBC_BANDS)
    if unknown:
        raise ValueError(f"Unmapped CBC size bands: {unknown}")
    df["cbc_count"] = df["value"].round().astype(int)
    return df[["geography", "naics_sector_code", "naics_sector_label",
               "size_band", "size_band_detail", "cbc_count"]]


def sector_label_map(nei: pd.DataFrame, cbc: pd.DataFrame) -> pd.Series:
    both = pd.concat([nei[["naics_sector_code", "naics_sector_label"]],
                      cbc[["naics_sector_code", "naics_sector_label"]]])
    return both.drop_duplicates("naics_sector_code").set_index("naics_sector_code")["naics_sector_label"]


# ----------------------------------------------------------------------------
# Joins
# ----------------------------------------------------------------------------
def finish_join(m: pd.DataFrame, labels: pd.Series) -> pd.DataFrame:
    """Add presence flags, difference and ratio. Missing stays missing (never 0)."""
    m["in_nei"] = m["_merge"].isin(["both", "left_only"])
    m["in_cbc"] = m["_merge"].isin(["both", "right_only"])
    m = m.drop(columns="_merge")
    m["naics_sector_label"] = m["naics_sector_code"].map(labels)
    m["difference"] = m["nei_count"] - m["cbc_count"]                      # NaN if either side missing
    m["ratio_nei_to_cbc"] = m["nei_count"] / m["cbc_count"].where(m["cbc_count"] > 0)
    return m


def join_by_size_band(nei: pd.DataFrame, cbc_detail: pd.DataFrame, labels: pd.Series) -> pd.DataFrame:
    """Municipality x sector x standard size band."""
    cbc_band = cbc_detail.groupby(KEYS_BAND, as_index=False).agg(cbc_count=("cbc_count", "sum"))
    nei_band = nei[KEYS_BAND + ["nei_count"]]
    m = nei_band.merge(cbc_band, on=KEYS_BAND, how="outer", indicator=True)
    return finish_join(m, labels)


def join_by_cell(nei: pd.DataFrame, cbc_detail: pd.DataFrame, labels: pd.Series) -> pd.DataFrame:
    """Municipality x sector. NEI is compared on records WITH a size band, because
    CBC has employer businesses only. NEI records without a size band are kept in
    nei_count_no_size_band for information."""
    nei_cell = (
        nei.assign(is_sized=nei["size_band"] != "no_size_band")
        .groupby(KEYS_CELL)
        .apply(lambda g: pd.Series({
            "nei_count": g.loc[g["is_sized"], "nei_count"].sum(),
            "nei_count_no_size_band": g.loc[~g["is_sized"], "nei_count"].sum(),
            "nei_count_all": g["nei_count"].sum(),
        }), include_groups=False)
        .reset_index()
    )
    cbc_cell = cbc_detail.groupby(KEYS_CELL, as_index=False).agg(cbc_count=("cbc_count", "sum"))
    m = nei_cell.merge(cbc_cell, on=KEYS_CELL, how="outer", indicator=True)
    return finish_join(m, labels)


# ----------------------------------------------------------------------------
# Output tables
# ----------------------------------------------------------------------------
def gap_flag(row) -> str:
    if not (row["in_nei"] and row["in_cbc"]):
        return "one_source_only"
    if max(row["nei_count"], row["cbc_count"]) < MIN_COUNT_FOR_FLAG:
        return "small_count"
    if row["ratio_nei_to_cbc"] < RATIO_LOW:
        return "cbc_much_higher"
    if row["ratio_nei_to_cbc"] > RATIO_HIGH:
        return "nei_much_higher"
    return "similar"


def to_int_columns(df: pd.DataFrame, cols: list) -> pd.DataFrame:
    for c in cols:
        if c in df.columns:
            df[c] = df[c].round().astype("Int64")   # keeps missing as missing
    return df


def build_core(by_cell: pd.DataFrame) -> pd.DataFrame:
    c = by_cell.rename(columns={"nei_count": "nei_count_sized"}).copy()
    c["nei_count"] = c["nei_count_sized"]            # used by gap_flag
    c["geography_level"] = "municipality"
    c["year"] = NEI_YEAR
    c["ref_period"] = CBC_REF_PERIOD
    # Reference rule: NEI is the main count. No averaging. No silent fallback to CBC.
    c["reference_count"] = c["nei_count_all"]
    c["reference_source"] = c["in_nei"].map({True: "NEI", False: "none (CBC only)"})
    c["cross_check_count"] = c["cbc_count"]
    c["cross_check_source"] = c["in_cbc"].map({True: "CBC", False: "none (NEI only)"})
    c["gap_flag"] = c.apply(gap_flag, axis=1)
    c["evidence_type"] = "observed_niagara"
    c["source"] = SOURCE
    cols = ["geography_level", "geography", "year", "ref_period",
            "naics_sector_code", "naics_sector_label",
            "reference_count", "reference_source", "cross_check_count", "cross_check_source",
            "nei_count_sized", "nei_count_no_size_band", "cbc_count",
            "difference", "ratio_nei_to_cbc", "gap_flag", "in_nei", "in_cbc",
            "evidence_type", "source"]
    c = c[cols].sort_values(["geography", "naics_sector_code"]).reset_index(drop=True)
    c["ratio_nei_to_cbc"] = c["ratio_nei_to_cbc"].round(3)
    return to_int_columns(c, ["reference_count", "cross_check_count", "nei_count_sized",
                              "nei_count_no_size_band", "cbc_count", "difference"])


def build_band_output(by_band: pd.DataFrame) -> pd.DataFrame:
    b = by_band.copy()
    b["geography_level"] = "municipality"
    b["year"] = NEI_YEAR
    b["ref_period"] = CBC_REF_PERIOD
    b["evidence_type"] = "observed_niagara"
    b["source"] = SOURCE
    cols = ["geography_level", "geography", "year", "ref_period", "naics_sector_code",
            "naics_sector_label", "size_band", "nei_count", "cbc_count", "difference",
            "ratio_nei_to_cbc", "in_nei", "in_cbc", "evidence_type", "source"]
    b = b[cols].sort_values(["geography", "naics_sector_code", "size_band"]).reset_index(drop=True)
    b["ratio_nei_to_cbc"] = b["ratio_nei_to_cbc"].round(3)
    return to_int_columns(b, ["nei_count", "cbc_count", "difference"])


def build_employment_range(cbc_detail: pd.DataFrame) -> pd.DataFrame:
    """jobs_low / jobs_mid / jobs_high per municipality x sector from CBC detail bands.
    Midpoint rule: (min + max) / 2. The open 500+ band uses its minimum (500)
    for all three estimates and sets jobs_high_open = True."""
    d = cbc_detail.copy()
    d["band_min"] = pd.to_numeric(d["size_band_detail"].map(lambda x: CBC_BANDS[x][1]))
    d["band_max"] = pd.to_numeric(d["size_band_detail"].map(lambda x: CBC_BANDS[x][2]))
    d["is_open"] = d["band_max"].isna() & (d["cbc_count"] > 0)
    d["band_max_used"] = d["band_max"].fillna(d["band_min"])
    d["band_mid"] = (d["band_min"] + d["band_max_used"]) / 2
    d["jobs_low"] = d["cbc_count"] * d["band_min"]
    d["jobs_mid"] = d["cbc_count"] * d["band_mid"]
    d["jobs_high"] = d["cbc_count"] * d["band_max_used"]
    emp = d.groupby(KEYS_CELL, as_index=False).agg(
        jobs_low=("jobs_low", "sum"),
        jobs_mid=("jobs_mid", "sum"),
        jobs_high=("jobs_high", "sum"),
        jobs_high_open=("is_open", "any"),
    )
    emp["jobs_mid"] = emp["jobs_mid"].round(1)
    emp["jobs_evidence_type"] = "proxy"
    emp["jobs_note"] = JOBS_NOTE
    return emp


def summarise(df: pd.DataFrame, by: list, summary_type: str, labels: pd.Series) -> pd.DataFrame:
    """Sum counts over the group. A sum with no cells in that source stays missing."""
    d = df.copy()
    d["nei_only"] = d["in_nei"] & ~d["in_cbc"]
    d["cbc_only"] = ~d["in_nei"] & d["in_cbc"]
    d["both"] = d["in_nei"] & d["in_cbc"]
    d["nei_count_in_nei_only_cells"] = d["nei_count"].where(d["nei_only"])
    d["cbc_count_in_cbc_only_cells"] = d["cbc_count"].where(d["cbc_only"])
    d["nei_count_no_size_band"] = d.get("nei_count_no_size_band", float("nan"))
    keys = by if by else ["_all"]
    if not by:
        d["_all"] = 1
    msum = lambda x: x.sum(min_count=1)
    s = d.groupby(keys).agg(
        nei_count=("nei_count", msum),
        cbc_count=("cbc_count", msum),
        nei_count_no_size_band=("nei_count_no_size_band", msum),
        nei_count_in_nei_only_cells=("nei_count_in_nei_only_cells", msum),
        cbc_count_in_cbc_only_cells=("cbc_count_in_cbc_only_cells", msum),
        cells_both=("both", "sum"),
        cells_nei_only=("nei_only", "sum"),
        cells_cbc_only=("cbc_only", "sum"),
    ).reset_index().drop(columns="_all", errors="ignore")
    s["difference"] = s["nei_count"] - s["cbc_count"]
    s["ratio_nei_to_cbc"] = (s["nei_count"] / s["cbc_count"].where(s["cbc_count"] > 0)).round(3)
    s.insert(0, "summary_type", summary_type)
    return s


def build_reconciliation(by_band: pd.DataFrame, by_cell: pd.DataFrame, labels: pd.Series) -> pd.DataFrame:
    overall = summarise(by_cell, [], "overall", labels)
    parts = [
        overall,
        summarise(by_band, ["size_band"], "size_band", labels),
        summarise(by_cell, ["naics_sector_code"], "sector", labels),
        summarise(by_cell, ["geography"], "municipality", labels),
    ]
    # Largest absolute gaps among municipality x sector cells present in both sources
    both = by_cell[by_cell["in_nei"] & by_cell["in_cbc"]].copy()
    both["abs_diff"] = both["difference"].abs()
    top = both.sort_values("abs_diff", ascending=False).head(15)
    top = summarise(top, ["geography", "naics_sector_code"], "top_gap_cell", labels)
    top = top.sort_values("difference", key=lambda x: x.abs(), ascending=False)
    parts.append(top)

    r = pd.concat(parts, ignore_index=True)
    total_gap = overall["difference"].iloc[0]
    r["share_of_total_gap"] = (r["difference"] / total_gap).round(3)

    # Standard columns
    r["geography_level"] = r["geography"].map(lambda g: "municipality" if isinstance(g, str) else "niagara_cd")
    r["geography"] = r["geography"].fillna("Niagara")
    r["naics_sector_code"] = r["naics_sector_code"].fillna("ALL")
    r["naics_sector_label"] = r["naics_sector_code"].map(labels).fillna("All sectors")
    if "size_band" not in r.columns:
        r["size_band"] = pd.NA
    r["year"] = NEI_YEAR
    r["ref_period"] = CBC_REF_PERIOD
    r["evidence_type"] = "observed_niagara"
    r["source"] = SOURCE
    cols = ["summary_type", "geography_level", "geography", "year", "ref_period",
            "naics_sector_code", "naics_sector_label", "size_band",
            "nei_count", "cbc_count", "difference", "ratio_nei_to_cbc", "share_of_total_gap",
            "nei_count_no_size_band", "nei_count_in_nei_only_cells", "cbc_count_in_cbc_only_cells",
            "cells_both", "cells_nei_only", "cells_cbc_only", "evidence_type", "source"]
    r = r[cols]
    return to_int_columns(r, ["nei_count", "cbc_count", "difference", "nei_count_no_size_band",
                              "nei_count_in_nei_only_cells", "cbc_count_in_cbc_only_cells"])


# ----------------------------------------------------------------------------
# Niagara rows, composition and concentration
# ----------------------------------------------------------------------------
STANDARD_SECTORS = ["11", "21", "22", "23", "31-33", "41", "44-45", "48-49", "51", "52",
                    "53", "54", "55", "56", "61", "62", "71", "72", "81", "91"]
SUM_COLS = ["reference_count", "cross_check_count", "nei_count_sized", "nei_count_no_size_band",
            "cbc_count", "jobs_low", "jobs_mid", "jobs_high"]
SMALL_SECTOR_LIMIT = 10


def _msum(x):
    return x.sum(min_count=1)      # all-missing stays missing, never 0


def build_niagara_rows(muni: pd.DataFrame) -> pd.DataFrame:
    """One row per sector: the sum of the 12 municipalities."""
    agg = {c: _msum for c in SUM_COLS}
    agg["jobs_high_open"] = lambda x: bool(x.astype("boolean").fillna(False).any())
    g = muni.groupby(["naics_sector_code", "naics_sector_label"], as_index=False).agg(agg)
    g["jobs_high_open"] = g["jobs_high_open"].astype("boolean").where(g["jobs_low"].notna())
    g = to_int_columns(g, ["reference_count", "cross_check_count", "nei_count_sized",
                           "nei_count_no_size_band", "cbc_count", "jobs_low", "jobs_high"])
    g["jobs_mid"] = g["jobs_mid"].round(1)
    g["geography_level"] = "niagara_cd"
    g["geography"] = "Niagara"
    g["year"] = NEI_YEAR
    g["ref_period"] = CBC_REF_PERIOD
    g["in_nei"] = g["reference_count"].notna()
    g["in_cbc"] = g["cross_check_count"].notna()
    g["reference_source"] = g["in_nei"].map({True: "NEI", False: "none (CBC only)"})
    g["cross_check_source"] = g["in_cbc"].map({True: "CBC", False: "none (NEI only)"})
    g["difference"] = g["nei_count_sized"] - g["cbc_count"]
    g["ratio_nei_to_cbc"] = (g["nei_count_sized"] / g["cbc_count"].where(g["cbc_count"] > 0)).round(3)
    g["nei_count"] = g["nei_count_sized"]            # used by gap_flag
    g["gap_flag"] = g.apply(gap_flag, axis=1)
    g = g.drop(columns="nei_count")
    g["evidence_type"] = "observed_niagara"
    g["source"] = SOURCE
    g["jobs_evidence_type"] = pd.Series("proxy", index=g.index).where(g["jobs_low"].notna())
    g["jobs_note"] = pd.Series(JOBS_NOTE, index=g.index).where(g["jobs_low"].notna())
    return g.reindex(columns=muni.columns)


def add_composition(core: pd.DataFrame) -> pd.DataFrame:
    """Append Niagara rows, then add shares and concentration indicators."""
    muni = core[core["geography_level"] == "municipality"]
    allr = pd.concat([muni, build_niagara_rows(muni)], ignore_index=True)

    ref = allr["reference_count"].astype("Float64")
    mid = allr["jobs_mid"].astype("Float64")
    by_geo = allr["geography"]
    allr["geography_total_businesses"] = ref.groupby(by_geo).transform("sum").round().astype("Int64")
    allr["geography_total_jobs_mid"] = mid.groupby(by_geo).transform("sum").round(1)
    allr["share_of_businesses_pct"] = (100 * ref / ref.groupby(by_geo).transform("sum")).round(2)
    allr["share_of_jobs_mid_pct"] = (100 * mid / mid.groupby(by_geo).transform("sum")).round(2)

    rows = []
    for geo, g in allr.groupby("geography"):
        sized = g[g["reference_count"].notna() & (g["naics_sector_code"] != "UNCLASSIFIED")]
        total = float(g["reference_count"].astype("Float64").sum())
        top = sized.sort_values(["reference_count", "naics_sector_code"],
                                ascending=[False, True]).head(3)
        present = set(sized["naics_sector_code"]) & set(STANDARD_SECTORS)
        rows.append({
            "geography": geo,
            "top3_sector_share_pct": round(100 * float(top["reference_count"].sum()) / total, 2),
            "top3_sector_codes": " | ".join(top["naics_sector_code"]),
            "n_sectors_under_10": int((sized["reference_count"] < SMALL_SECTOR_LIMIT).sum()),
            "n_sectors_no_record": len(STANDARD_SECTORS) - len(present),
        })
    allr = allr.merge(pd.DataFrame(rows), on="geography", how="left")

    order = {"municipality": 0, "niagara_cd": 1}
    allr["_o"] = allr["geography_level"].map(order)
    allr = allr.sort_values(["_o", "geography", "naics_sector_code"]).drop(columns="_o")
    return allr.reset_index(drop=True)


# ----------------------------------------------------------------------------
# Main
# ----------------------------------------------------------------------------
def main() -> None:
    nei = load_nei()
    cbc_detail = load_cbc_detail()
    labels = sector_label_map(nei, cbc_detail)

    # Sanity checks on inputs
    assert nei["geography"].nunique() == 12, "expected 12 NEI municipalities"
    assert cbc_detail["geography"].nunique() == 12, "expected 12 CBC municipalities"
    assert not nei.duplicated(KEYS_BAND).any(), "duplicate NEI keys"
    assert not cbc_detail.duplicated(["geography", "naics_sector_code", "size_band_detail"]).any(), "duplicate CBC keys"
    mapped = cbc_detail["size_band_detail"].map(lambda d: CBC_BANDS[d][0])
    assert (mapped == cbc_detail["size_band"]).all(), "CBC band mismatch with crosswalk"

    by_band = join_by_size_band(nei, cbc_detail, labels)
    by_cell = join_by_cell(nei, cbc_detail, labels)

    # Nothing lost in the joins
    assert by_band["nei_count"].sum() == nei["nei_count"].sum()
    assert by_band["cbc_count"].sum() == cbc_detail["cbc_count"].sum()
    assert by_cell["nei_count_all"].sum() == nei["nei_count"].sum()
    assert by_cell["cbc_count"].sum() == cbc_detail["cbc_count"].sum()

    # Build outputs
    core = build_core(by_cell)
    emp = build_employment_range(cbc_detail)
    core = core.merge(emp, on=KEYS_CELL, how="left")
    core["jobs_high_open"] = core["jobs_high_open"].astype("boolean")   # missing where no CBC
    core = to_int_columns(core, ["jobs_low", "jobs_high"])
    band_out = build_band_output(by_band)
    recon = build_reconciliation(by_band, by_cell, labels)

    # Municipality-level checks (before Niagara rows are added)
    assert core["reference_count"].sum() == nei["nei_count"].sum()
    assert core["cross_check_count"].sum() == cbc_detail["cbc_count"].sum()
    assert not core.duplicated(["geography", "naics_sector_code"]).any()
    has_jobs = core["jobs_low"].notna()
    assert (core.loc[has_jobs, "jobs_low"] <= core.loc[has_jobs, "jobs_mid"]).all()
    assert (core.loc[has_jobs, "jobs_mid"] <= core.loc[has_jobs, "jobs_high"]).all()
    assert has_jobs.sum() == core["in_cbc"].sum(), "jobs missing where CBC exists"
    assert core.loc[~core["in_cbc"], "jobs_low"].isna().all(), "jobs filled where CBC absent"

    # Add Niagara rows, shares and concentration indicators
    core = add_composition(core)
    muni = core[core["geography_level"] == "municipality"]
    niag = core[core["geography_level"] == "niagara_cd"]

    # Composition checks
    assert niag["reference_count"].sum() == nei["nei_count"].sum()
    assert niag["cross_check_count"].sum() == cbc_detail["cbc_count"].sum()
    assert not core.duplicated(["geography_level", "geography", "naics_sector_code"]).any()
    for col in ["share_of_businesses_pct", "share_of_jobs_mid_pct"]:
        sums = core.groupby("geography")[col].sum()
        assert ((sums - 100).abs() < 0.2).all(), f"{col} does not sum to 100 for every geography"

    core.to_csv(OUT_CORE, index=False)
    band_out.to_csv(OUT_BAND, index=False)
    recon.to_csv(OUT_RECON, index=False)

    print("Wrote", OUT_CORE.name, core.shape, "| municipality rows:", len(muni), "| Niagara rows:", len(niag))
    print("Wrote", OUT_BAND.name, band_out.shape)
    print("Wrote", OUT_RECON.name, recon.shape)
    print("\ngap_flag counts (municipality rows):\n", muni["gap_flag"].value_counts().to_string())
    print("\nEmployment range, municipalities (employer businesses only):")
    print("jobs_low =", int(muni["jobs_low"].sum()),
          "| jobs_mid =", round(float(muni["jobs_mid"].sum()), 1),
          "| jobs_high =", int(muni["jobs_high"].sum()),
          "| cells with open 500+ band:", int(muni["jobs_high_open"].sum()))
    print("\nConcentration indicators:")
    conc = core.drop_duplicates("geography")[
        ["geography", "geography_total_businesses", "top3_sector_share_pct", "top3_sector_codes",
         "n_sectors_under_10", "n_sectors_no_record"]]
    print(conc.to_string(index=False))
    print("\nNiagara sector composition:")
    print(niag[["naics_sector_code", "reference_count", "cross_check_count", "gap_flag",
                "share_of_businesses_pct", "share_of_jobs_mid_pct"]].to_string(index=False))


if __name__ == "__main__":
    main()