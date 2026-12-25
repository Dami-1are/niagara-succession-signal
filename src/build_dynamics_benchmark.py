#!/usr/bin/env python3
"""Build the Ontario business-dynamics benchmark tables (Week 6 data layer).

Reads the two cleaned Statistics Canada Business Dynamics files, plus the Week 6 crosswalks
(data/processed/layer/crosswalk_naics_sector.csv, crosswalk_size_band.csv, naics_sector_list.csv), and writes
    data/processed/layer/benchmark_ontario_dynamics_sector.csv
    data/processed/layer/benchmark_ontario_dynamics_size.csv
    docs/layer_notes/dynamics_benchmark_notes.md

Everything here is ONTARIO data. It is a benchmark, not a measurement of Niagara.

Run from anywhere (paths are resolved from this file's location):
    python src/build_dynamics_benchmark.py

Only pandas and numpy are needed. Nothing in data/raw/ is read or changed.
Build the crosswalks first (src/build_sector_crosswalk.py, src/build_size_crosswalk.py).
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

# --------------------------------------------------------------------------- paths
REPO_ROOT = Path(__file__).resolve().parents[1]
IN_DIR = REPO_ROOT / "data" / "processed" / "statcan" / "business_dynamics"
IND_FILE = IN_DIR / "business_dynamics_industry_ontario_cleaned.csv"
SIZE_FILE = IN_DIR / "business_dynamics_firm_size_ontario_cleaned.csv"
OUT_DIR = REPO_ROOT / "data" / "processed" / "layer"
SECTOR_LIST = OUT_DIR / "naics_sector_list.csv"
SECTOR_XWALK = OUT_DIR / "crosswalk_naics_sector.csv"
SIZE_XWALK = OUT_DIR / "crosswalk_size_band.csv"
OUT_SECTOR = OUT_DIR / "benchmark_ontario_dynamics_sector.csv"
OUT_SIZE = OUT_DIR / "benchmark_ontario_dynamics_size.csv"
NOTES_FILE = REPO_ROOT / "docs" / "layer_notes" / "dynamics_benchmark_notes.md"

# --------------------------------------------------------------------------- settings
IND_TABLE = "33-10-0087-01"                    # StatCan tables, as named in BUSINESS_DYNAMICS_CLEANING_REPORT.md
SIZE_TABLE = "33-10-0088-01"
# Figures documented in the cleaning report. The script stops if the cleaned files no longer match,
# which would mean the report is out of date.
REPORT_EXPECTED = {"industry_rows": 2484, "size_rows": 828, "industry_missing_dotdot": 36,
                   "size_missing_x": 196, "industry_missing_x": 0}
WINDOW_START, WINDOW_END = 2012, 2023      # one NAICS edition applies to all of these years
NAICS_EDITION = "2012 NAICS"
N_YEARS = WINDOW_END - WINDOW_START + 1

GEOGRAPHY_LEVEL = "ontario"
GEOGRAPHY = "Ontario"
EVIDENCE_TYPE = "benchmark_not_niagara"
DEFINITION_NOTE = ("Exit means an employer business no longer active as an employer. "
                   "It is not necessarily a closure or a succession.")

ALL_LABEL = "All sectors"                    # label for naics_sector_code = ALL (size table covers every sector)
BD_SOURCE = "Business Dynamics"                # value of the `source` column in both crosswalks
TOTAL_LABEL_SECTOR = "Private sector"          # the source's all-industries total (not mapped by the crosswalk)
SECTOR_SIZE_BAND = "no_size_band"              # the sector table has no size split
# The four non-overlapping size groups the task allows. The crosswalk decides which groups are used;
# this list is only a safety check that the crosswalk and the task agree.
EXPECTED_SIZE_GROUPS = {"Less than 5 employees", "5 to less than 20 employees",
                        "20 to less than 50 employees", "50 employees or more"}

# Source measure -> (measure name used here, unit)
IND_MEASURES = {
    "Number of active employer businesses in the private sector": ("active_businesses", "count"),
    "Number of entrants": ("entrants", "count"),
    "Number of exits": ("exits", "count"),
    "Entry rate": ("entry_rate", "rate_percent"),
    "Exit rate": ("exit_rate", "rate_percent"),
}
SIZE_MEASURES = {
    "Number of active employer businesses in the private sector": ("active_businesses", "count"),
    "Number of entrants": ("entrants", "count"),
    "Number of exits": ("exits", "count"),
}

# Validation tolerances.  Every count in the source is a multiple of 10 (reported precision of 10), so a
# count can be about 5 away from the underlying value.
TOL_SUM_COUNTS = 25         # four counts (+/-5 each) vs a total (+/-5)
TOL_ALL_RATE_PP = 0.1       # derived vs published rate for the all-industries total (percentage points)
TOL_SECTOR_RATE_PP = 0.1    # derived vs published rate for every sector and year (percentage points)

OUTPUT_COLUMNS = [
    "geography_level", "geography", "year", "naics_sector_code", "naics_sector_label",
    "size_band", "size_band_detail", "measure", "value", "unit", "value_status", "quality_flag",
    "evidence_type", "source", "row_type", "definition_note",
]
FORBIDDEN_COLUMNS = {"business_name", "name", "address", "postal_code", "website", "nei_id"}


# --------------------------------------------------------------------------- helpers
def fail(msg: str) -> None:
    sys.exit(f"ERROR: {msg}")


def require_columns(df: pd.DataFrame, cols: list[str], label: str) -> None:
    missing = [c for c in cols if c not in df.columns]
    if missing:
        fail(f"{label} is missing expected columns {missing}. Found: {list(df.columns)}")


def to_value_status(interpretation: str) -> str:
    s = str(interpretation).lower()
    if s.startswith("observed"):
        return "ok"
    if s.startswith("suppressed"):
        return "suppressed"
    if s.startswith("unavailable"):
        return "not_available"
    fail(f"Unrecognised status_interpretation: {interpretation!r}")
    return ""


def combine_status(*statuses: pd.Series) -> pd.Series:
    """Status of a value derived from several inputs: ok only if all are ok."""
    stack = pd.concat(statuses, axis=1)
    all_ok = (stack == "ok").all(axis=1)
    any_supp = (stack == "suppressed").any(axis=1)
    return pd.Series(np.select([all_ok, any_supp], ["ok", "suppressed"], "not_available"), index=stack.index)


def fmt(v, decimals: int = 2) -> str:
    if isinstance(v, (float, np.floating)):
        return "" if pd.isna(v) else f"{v:,.{decimals}f}"
    if isinstance(v, (int, np.integer)):
        return f"{v:,}"
    return "" if v is None or (not isinstance(v, str) and pd.isna(v)) else str(v)


def md_table(df: pd.DataFrame, index: bool = True, decimals: int = 2) -> str:
    d = df.reset_index() if index else df
    cols = [str(c) for c in d.columns]
    lines = ["| " + " | ".join(cols) + " |", "|" + "|".join(["---"] * len(cols)) + "|"]
    for row in d.itertuples(index=False):          # itertuples keeps each column's type (ints stay ints)
        lines.append("| " + " | ".join(fmt(v, decimals) for v in row) + " |")
    return "\n".join(lines)


def finish_columns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["geography_level"] = GEOGRAPHY_LEVEL
    df["geography"] = GEOGRAPHY
    df["evidence_type"] = EVIDENCE_TYPE
    df["definition_note"] = DEFINITION_NOTE
    df["year"] = df["year"].astype("Int64")
    return df[OUTPUT_COLUMNS]


# --------------------------------------------------------------------------- read inputs
class Crosswalks:
    """The Week 6 sector list and the Business Dynamics rows of the two crosswalks."""
    def __init__(self) -> None:
        for f in (SECTOR_LIST, SECTOR_XWALK, SIZE_XWALK):
            if not f.exists():
                fail(f"Crosswalk file not found: {f}\n"
                     "Build the crosswalks first (src/build_sector_crosswalk.py, src/build_size_crosswalk.py).")
        sector_list = pd.read_csv(SECTOR_LIST, dtype=str, keep_default_na=False)
        require_columns(sector_list, ["naics_sector_code", "naics_sector_label"], "naics_sector_list.csv")
        self.sector_labels = dict(zip(sector_list["naics_sector_code"], sector_list["naics_sector_label"]))
        self.sector_order = list(self.sector_labels)            # file order: 20 sectors, then UNCLASSIFIED
        if "UNCLASSIFIED" not in self.sector_labels:
            fail("naics_sector_list.csv has no UNCLASSIFIED row")

        xs = pd.read_csv(SECTOR_XWALK, dtype=str, keep_default_na=False)
        require_columns(xs, ["source", "source_code", "source_label", "naics_sector_code",
                             "naics_sector_label", "rule"], "crosswalk_naics_sector.csv")
        self.sector_map = xs[xs["source"] == BD_SOURCE].copy()
        if self.sector_map.empty:
            fail(f"crosswalk_naics_sector.csv has no '{BD_SOURCE}' rows")
        for code, label in zip(self.sector_map["naics_sector_code"], self.sector_map["naics_sector_label"]):
            if self.sector_labels.get(code) != label:
                fail(f"Crosswalk pair ({code}, {label}) is not in naics_sector_list.csv")

        xz = pd.read_csv(SIZE_XWALK, dtype=str, keep_default_na=False)
        require_columns(xz, ["source", "source_label", "size_band", "rule"], "crosswalk_size_band.csv")
        bd = xz[xz["source"] == BD_SOURCE].reset_index(drop=True)
        if bd.empty:
            fail(f"crosswalk_size_band.csv has no '{BD_SOURCE}' rows")
        totals = bd[bd["size_band"] == "control_total"]
        if len(totals) != 1:
            fail("Expected exactly one control_total row for Business Dynamics in the size crosswalk")
        self.size_total_label = totals["source_label"].iloc[0]
        # groups to use: not_comparable and NOT flagged as overlapping
        used = bd[(bd["size_band"] == "not_comparable") & (~bd["rule"].str.contains("OVERLAPS", case=False))]
        if set(used["source_label"]) != EXPECTED_SIZE_GROUPS:
            fail("Crosswalk and task disagree on the four non-overlapping size groups: "
                 f"{sorted(used['source_label'])}")
        self.size_used = used.reset_index(drop=True)                       # crosswalk order: smallest to largest
        self.size_group_order = list(self.size_used["source_label"])
        self.size_band_of = dict(zip(used["source_label"], used["size_band"]))
        self.size_overlap_labels = list(bd[bd["rule"].str.contains("OVERLAPS", case=False)]["source_label"])
        self.size_source_order = list(bd["source_label"])


def read_inputs() -> tuple[pd.DataFrame, pd.DataFrame]:
    for f in (IND_FILE, SIZE_FILE):
        if not f.exists():
            fail(f"Input file not found: {f}")
    ind = pd.read_csv(IND_FILE, dtype={"naics_code": str})
    size = pd.read_csv(SIZE_FILE)
    require_columns(ind, ["ref_date", "geo", "business_dynamics_measure", "uom", "value", "status",
                          "status_interpretation", "industry_label", "naics_code", "naics_version",
                          "vector"], "industry file")
    require_columns(size, ["ref_date", "geo", "business_dynamics_measure", "firm_size", "uom", "value",
                           "status", "status_interpretation", "vector"], "firm-size file")
    for name, df in (("industry", ind), ("firm-size", size)):
        if set(df["geo"].unique()) != {"Ontario"}:
            fail(f"{name} file is not Ontario only: {df['geo'].unique()}")
        bad = df["value"].isna() != (df["status_interpretation"].map(to_value_status) != "ok")
        if bad.any():
            fail(f"{name} file: value is missing/present inconsistently with its status")
    return ind, size


def check_against_cleaning_report(ind: pd.DataFrame, size: pd.DataFrame) -> None:
    """The cleaned files must match the figures in docs/data_audits/BUSINESS_DYNAMICS_CLEANING_REPORT.md."""
    got = {"industry_rows": len(ind), "size_rows": len(size),
           "industry_missing_dotdot": int((ind["status"] == "..").sum()),
           "size_missing_x": int((size["status"] == "x").sum()),
           "industry_missing_x": int((ind["status"] == "x").sum())}
    diff = {k: (got[k], REPORT_EXPECTED[k]) for k in REPORT_EXPECTED if got[k] != REPORT_EXPECTED[k]}
    if diff:
        fail("Cleaned files no longer match the cleaning report (found, documented): " + str(diff))


# --------------------------------------------------------------------------- sector table
def map_sectors(ind: pd.DataFrame, xw: Crosswalks) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Map industries to standard sectors with the crosswalk. The source's all-industries total is
    not mapped by the crosswalk, so it is returned separately (used for validation only)."""
    ind = ind.copy()
    # crosswalk key: the NAICS code, or the industry name for the unclassified group
    ind["source_code"] = ind["naics_code"].fillna(ind["industry_label"])
    m = xw.sector_map[["source_code", "source_label", "naics_sector_code", "naics_sector_label"]]
    ind = ind.merge(m, on="source_code", how="left", validate="many_to_one")
    unmapped = ind[ind["naics_sector_code"].isna()]
    allowed_unmapped = {TOTAL_LABEL_SECTOR}
    extra = set(unmapped["industry_label"]) - allowed_unmapped
    if extra:
        fail(f"Industries not found in the sector crosswalk: {sorted(extra)}")
    total = unmapped.copy()
    mapped = ind[ind["naics_sector_code"].notna()].copy()
    # the file's own labels must agree with the crosswalk's source labels
    coded = mapped[mapped["naics_code"].notna()]
    if (coded["industry_label"] != coded["source_label"]).any():
        fail("Industry labels in the file differ from the crosswalk source labels")
    return mapped, total


def build_sector_yearly(mapped: pd.DataFrame) -> pd.DataFrame:
    w = mapped[mapped["ref_date"].between(WINDOW_START, WINDOW_END)].copy()
    if set(w["naics_version"]) != {NAICS_EDITION}:
        fail(f"Window {WINDOW_START}-{WINDOW_END} mixes NAICS editions: {sorted(w['naics_version'].unique())}")
    if sorted(w["ref_date"].unique()) != list(range(WINDOW_START, WINDOW_END + 1)):
        fail("Industry file has gaps inside the analysis window")
    w = w[w["business_dynamics_measure"].isin(IND_MEASURES)].copy()
    w["measure"] = w["business_dynamics_measure"].map(lambda m: IND_MEASURES[m][0])
    w["unit"] = w["business_dynamics_measure"].map(lambda m: IND_MEASURES[m][1])
    w["year"] = w["ref_date"]
    w["size_band"] = SECTOR_SIZE_BAND           # sector table has no size split
    w["size_band_detail"] = ""
    w["value_status"] = w["status_interpretation"].map(to_value_status)
    w["quality_flag"] = w["status"].fillna("")
    w["source"] = (f"Statistics Canada table {IND_TABLE} (Business Dynamics by industry), Ontario; "
                   + IND_FILE.name + "; vector " + w["vector"].astype(str))
    w["row_type"] = "yearly"
    return w[["year", "naics_sector_code", "naics_sector_label", "size_band", "size_band_detail", "measure",
              "value", "unit", "value_status", "quality_flag", "source", "row_type"]]


def summary_rows(yearly: pd.DataFrame, group_cols: list[str], measures: list[str], source_text: str) -> pd.DataFrame:
    """Average, lowest and highest yearly value over the window. A summary is only
    computed when every year in the window is present; otherwise it stays missing."""
    out = []
    base = yearly[yearly["measure"].isin(measures)]
    for keys, g in base.groupby(group_cols + ["measure"], sort=False):
        keys = keys if isinstance(keys, tuple) else (keys,)
        meta = dict(zip(group_cols + ["measure"], keys))
        ok = g[(g["value_status"] == "ok") & g["value"].notna()]["value"]
        complete = len(ok) == N_YEARS
        for stat, fn in (("avg", np.mean), ("min", np.min), ("max", np.max)):
            out.append({**meta,
                        "measure": f"{meta['measure']}_{stat}_{WINDOW_START}_{WINDOW_END}",
                        "year": pd.NA,
                        "value": round(float(fn(ok)), 3) if complete else np.nan,
                        "unit": "rate_percent",
                        "value_status": "ok" if complete else "not_available",
                        "quality_flag": "",
                        "source": source_text,
                        "row_type": "summary"})
    return pd.DataFrame(out)


def sort_table(table: pd.DataFrame, order_col: str, order: list[str]) -> pd.DataFrame:
    table = table.copy()
    table["_o"] = table[order_col].map({c: i for i, c in enumerate(order)})
    table["_s"] = (table["row_type"] == "summary").astype(int)
    return table.sort_values(["_o", "_s", "measure", "year"], kind="stable").drop(columns=["_o", "_s"])


def build_sector_table(mapped: pd.DataFrame, ind_total: pd.DataFrame, xw: Crosswalks) -> tuple[pd.DataFrame, pd.DataFrame]:
    # The source's all-industries total ("Private sector") is not in the sector crosswalk. It is added here
    # explicitly as naics_sector_code = ALL (ALL is in the standard code list).
    all_rows = ind_total.copy()
    all_rows["naics_sector_code"], all_rows["naics_sector_label"] = "ALL", ALL_LABEL
    yearly = build_sector_yearly(pd.concat([mapped, all_rows], ignore_index=True))
    # Unclassified is kept but never summarised or compared with the real sectors.
    summ_base = yearly[yearly["naics_sector_code"] != "UNCLASSIFIED"]
    summ = summary_rows(
        summ_base, ["naics_sector_code", "naics_sector_label", "size_band", "size_band_detail"],
        ["entry_rate", "exit_rate"],
        f"Computed by src/build_dynamics_benchmark.py from the yearly published rates in this file, "
        f"{WINDOW_START}-{WINDOW_END} (equal weight per year)")
    table = sort_table(pd.concat([yearly, summ], ignore_index=True), "naics_sector_code", ["ALL"] + xw.sector_order)
    return finish_columns(table), yearly


# --------------------------------------------------------------------------- size table
def build_size_table(size: pd.DataFrame, xw: Crosswalks) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    w = size[size["ref_date"].between(WINDOW_START, WINDOW_END)].copy()
    w = w[w["business_dynamics_measure"].isin(SIZE_MEASURES)].copy()
    w["measure"] = w["business_dynamics_measure"].map(lambda m: SIZE_MEASURES[m][0])
    w["unit"] = w["business_dynamics_measure"].map(lambda m: SIZE_MEASURES[m][1])
    w["year"] = w["ref_date"]
    w["value_status"] = w["status_interpretation"].map(to_value_status)
    w["quality_flag"] = w["status"].fillna("")

    # control total: validation only. Starts one year early (2011) because the rate check needs the previous year.
    total = size[size["ref_date"].between(WINDOW_START - 1, WINDOW_END)
                 & size["business_dynamics_measure"].isin(SIZE_MEASURES)
                 & (size["firm_size"] == xw.size_total_label)].copy()
    total["measure"] = total["business_dynamics_measure"].map(lambda m: SIZE_MEASURES[m][0])
    total["year"] = total["ref_date"]

    core = w[w["firm_size"].isin(xw.size_group_order)].copy()        # the four non-overlapping groups
    core["size_band"] = core["firm_size"].map(xw.size_band_of)       # crosswalk value (not_comparable)
    core["size_band_detail"] = core["firm_size"]                     # original group name kept
    core["source"] = (f"Statistics Canada table {SIZE_TABLE} (Business Dynamics by firm size), Ontario; "
                      + SIZE_FILE.name + "; vector " + core["vector"].astype(str))
    core["row_type"] = "yearly"
    core["naics_sector_code"], core["naics_sector_label"] = "ALL", ALL_LABEL

    # derived rates = 100 x count / AVERAGE of active businesses in the previous and the current year.
    # This is the denominator StatCan uses for its published rates (checked: the industry file's published
    # rates are reproduced to within 0.05 pp). The previous year for 2012 is 2011, read only for this denominator.
    grp = ["size_band", "size_band_detail"]
    idx = grp + ["year"]
    ext = size[size["ref_date"].between(WINDOW_START - 1, WINDOW_END)
               & size["business_dynamics_measure"].isin(SIZE_MEASURES)
               & size["firm_size"].isin(xw.size_group_order)].copy()
    ext["measure"] = ext["business_dynamics_measure"].map(lambda m: SIZE_MEASURES[m][0])
    ext["year"] = ext["ref_date"]
    ext["value_status"] = ext["status_interpretation"].map(to_value_status)
    ext["size_band"] = ext["firm_size"].map(xw.size_band_of)
    ext["size_band_detail"] = ext["firm_size"]
    val = ext.pivot(index=idx, columns="measure", values="value")
    sts = ext.pivot(index=idx, columns="measure", values="value_status")
    active, active_status = val["active_businesses"], sts["active_businesses"]
    denominator = (active + active.groupby(level=grp).shift(1)) / 2
    prev_status = active_status.groupby(level=grp).shift(1).fillna("not_available")
    derived = []
    for num, name in (("entrants", "entry_rate_derived"), ("exits", "exit_rate_derived")):
        d = pd.DataFrame({"value": (100 * val[num] / denominator).round(3),
                          "value_status": combine_status(sts[num], active_status, prev_status)}).reset_index()
        d = d[d["year"] >= WINDOW_START].copy()
        d.loc[d["value_status"] != "ok", "value"] = np.nan
        d["measure"], d["unit"], d["quality_flag"], d["row_type"] = name, "rate_percent", "", "yearly"
        d["naics_sector_code"], d["naics_sector_label"] = "ALL", ALL_LABEL
        d["source"] = (f"DERIVED by src/build_dynamics_benchmark.py: 100 x {num} / average of active_businesses "
                       f"in the previous and current year, same size group; counts from {SIZE_FILE.name}")
        derived.append(d)
    keep = ["year", "naics_sector_code", "naics_sector_label", "size_band", "size_band_detail", "measure",
            "value", "unit", "value_status", "quality_flag", "source", "row_type"]
    yearly = pd.concat([core[keep]] + [d[keep] for d in derived], ignore_index=True)

    summ = summary_rows(
        yearly, ["naics_sector_code", "naics_sector_label", "size_band", "size_band_detail"],
        ["entry_rate_derived", "exit_rate_derived"],
        f"DERIVED: computed by src/build_dynamics_benchmark.py from the yearly derived rates in this file, "
        f"{WINDOW_START}-{WINDOW_END} (equal weight per year)")
    table = sort_table(pd.concat([yearly, summ], ignore_index=True), "size_band_detail", xw.size_group_order)
    core_src = size[size["firm_size"].isin(xw.size_group_order)]
    return finish_columns(table), yearly, total, core_src


# --------------------------------------------------------------------------- missing-value report
def missing_report(ind: pd.DataFrame, size: pd.DataFrame, sector_yearly: pd.DataFrame,
                   size_yearly: pd.DataFrame, core_src: pd.DataFrame, xw: Crosswalks) -> dict:
    def line(label, df):
        return {"scope": label, "cells": len(df), "missing": int(df["value"].isna().sum())}

    in_win = lambda d: d[d["ref_date"].between(WINDOW_START, WINDOW_END)]
    ind_rows = pd.DataFrame([
        line("whole file (2001-2023, includes the total row)", ind),
        line(f"analysis window ({WINDOW_START}-{WINDOW_END})", in_win(ind)),
        line("rows kept in the sector table (yearly)", sector_yearly)])
    size_rows = pd.DataFrame([
        line("whole file (2001-2023, all 9 groups)", size),
        line(f"analysis window ({WINDOW_START}-{WINDOW_END}), all 9 groups", in_win(size)),
        line("four groups used, whole period", core_src),
        line("rows kept in the size table (yearly, counts)", size_yearly[size_yearly["unit"] == "count"])])
    for df in (ind_rows, size_rows):
        df["% missing"] = (100 * df["missing"] / df["cells"]).round(1)

    ind_miss = ind[ind["value"].isna()]
    size_miss = size[size["value"].isna()]
    rank = {g: i for i, g in enumerate(xw.size_source_order)}
    by_group = (size.assign(missing=size["value"].isna())
                .groupby("firm_size")["missing"].sum().astype(int).rename("missing cells (whole file)"))
    by_group = by_group.iloc[sorted(range(len(by_group)), key=lambda i: rank.get(by_group.index[i], 99))]
    return {
        "ind_rows": ind_rows, "size_rows": size_rows,
        "ind_status": ind_miss.groupby("status_interpretation").size().rename("cells"),
        "size_status": size_miss.groupby("status_interpretation").size().rename("cells"),
        "ind_years": sorted(ind_miss["ref_date"].unique().tolist()),
        "ind_measures": sorted(ind_miss["business_dynamics_measure"].unique().tolist()),
        "size_by_group": by_group.to_frame(),
    }


# --------------------------------------------------------------------------- validation
def validate(size_yearly: pd.DataFrame, size_total: pd.DataFrame, ind_total: pd.DataFrame,
             mapped: pd.DataFrame, xw: Crosswalks) -> dict:
    res = {}
    # (a) the four size groups must add up to the all-sizes total in the same file
    core = size_yearly[size_yearly["unit"] == "count"]
    sums = core.pivot_table(index="year", columns="measure", values="value", aggfunc="sum", dropna=False)
    cnt = core.pivot_table(index="year", columns="measure", values="value", aggfunc="count")
    sums = sums.where(cnt == 4)                        # only if all four groups have a value
    tot = size_total.pivot(index="year", columns="measure", values="value").loc[WINDOW_START:WINDOW_END]
    diff = sums - tot
    res["size_sum_max"] = diff.abs().max()
    sel = [y for y in (2012, 2016, 2020, 2023) if y in diff.index]
    res["size_sum_table"] = pd.DataFrame({
        "year": [str(y) for y in sel],
        "exits: sum of 4 groups": [sums.loc[y, "exits"] for y in sel],
        "exits: all-sizes total": [tot.loc[y, "exits"] for y in sel],
        "difference": [diff.loc[y, "exits"] for y in sel]}).set_index("year")
    if (res["size_sum_max"] > TOL_SUM_COUNTS).any() or diff.isna().any().any():
        fail("Size groups do not add up to the all-sizes total within rounding:\n" + diff.to_string())

    # (b1) sector level (same file): derived vs published. Derived = 100 x count / average of active businesses
    #      in the previous and current year (StatCan's denominator). 2011 is read only for the 2012 denominator.
    base = pd.concat([mapped, ind_total], ignore_index=True)
    base = base[base["ref_date"].between(WINDOW_START - 1, WINDOW_END)
                & base["business_dynamics_measure"].isin(IND_MEASURES)].copy()
    base["measure"] = base["business_dynamics_measure"].map(lambda m: IND_MEASURES[m][0])
    base["code"] = base["naics_sector_code"].fillna("ALL")
    wide = base.pivot_table(index=["code", "ref_date"], columns="measure", values="value")
    sden = (wide["active_businesses"] + wide["active_businesses"].groupby(level="code").shift(1)) / 2
    gap = pd.DataFrame({
        "entry_gap_pp": (100 * wide["entrants"] / sden - wide["entry_rate"]).abs(),
        "exit_gap_pp": (100 * wide["exits"] / sden - wide["exit_rate"]).abs()}).reset_index()
    gap = gap[gap["ref_date"] >= WINDOW_START].rename(columns={"code": "naics_sector_code"})
    per_sector = gap.groupby("naics_sector_code").agg(entry_max=("entry_gap_pp", "max"), exit_max=("exit_gap_pp", "max"))
    res["sector_gap_max"] = per_sector.max()
    res["sector_gap_groups"] = len(per_sector)
    if (per_sector > TOL_SECTOR_RATE_PP).any().any():
        fail(f"Derived sector rates differ from published rates by more than {TOL_SECTOR_RATE_PP} pp:\n"
             + per_sector.round(3).to_string())

    # (b2) the size file has no published rates: compare its derived total with the published
    #      all-industries rate in the industry file (the source's own total row)
    tw = size_total.pivot(index="year", columns="measure", values="value")
    it = ind_total[ind_total["ref_date"].between(WINDOW_START, WINDOW_END)].copy()
    it["measure"] = it["business_dynamics_measure"].map(lambda m: IND_MEASURES.get(m, ("",))[0])
    pub = it.pivot(index="ref_date", columns="measure", values="value")
    den = (tw["active_businesses"] + tw["active_businesses"].shift(1)) / 2   # average of previous and current year
    cross = pd.DataFrame({
        "entry: derived (size file total)": 100 * tw["entrants"] / den,
        "entry: published (industry file)": pub["entry_rate"],
        "exit: derived (size file total)": 100 * tw["exits"] / den,
        "exit: published (industry file)": pub["exit_rate"]}).loc[WINDOW_START:WINDOW_END]
    cross["entry gap (pp)"] = (cross.iloc[:, 0] - cross.iloc[:, 1]).abs()
    cross["exit gap (pp)"] = (cross.iloc[:, 2] - cross.iloc[:, 3]).abs()
    res["cross"] = cross
    if cross[["entry gap (pp)", "exit gap (pp)"]].max().max() > TOL_ALL_RATE_PP:
        fail("Derived rates for the all-sizes total differ from published rates by more than "
             f"{TOL_ALL_RATE_PP} pp:\n" + cross.round(2).to_string())
    return res


# --------------------------------------------------------------------------- final self-checks
def self_checks(sector: pd.DataFrame, size_t: pd.DataFrame, mapped: pd.DataFrame, core_src: pd.DataFrame,
                xw: Crosswalks) -> None:
    for name, t in (("sector", sector), ("size", size_t)):
        assert list(t.columns) == OUTPUT_COLUMNS, f"{name}: unexpected columns"
        assert not (set(t.columns) & FORBIDDEN_COLUMNS), f"{name}: forbidden column present"
        assert set(t["geography"]) == {"Ontario"} and set(t["geography_level"]) == {"ontario"}
        assert set(t["evidence_type"]) == {EVIDENCE_TYPE}
        assert (t["definition_note"] == DEFINITION_NOTE).all(), f"{name}: definition_note missing on some rows"
        assert t["year"].dropna().between(WINDOW_START, WINDOW_END).all(), f"{name}: year outside window"
        assert set(t["value_status"]) <= {"ok", "suppressed", "not_available"}
        assert (t["value"].isna() == (t["value_status"] != "ok")).all(), f"{name}: value/status mismatch"
        assert set(t["unit"]) <= {"count", "percent", "rate_percent", "years", "persons"}
        assert t["naics_sector_code"].isin(xw.sector_order + ["ALL"]).all(), f"{name}: sector code outside the sector list"
    # sector table: exactly the crosswalk's sectors, no total row, Unclassified never summarised
    assert set(sector["naics_sector_code"]) == set(xw.sector_map["naics_sector_code"]) | {"ALL"}, "sector codes differ from the crosswalk plus ALL"
    assert set(sector.loc[sector["naics_sector_code"] == "ALL", "naics_sector_label"]) == {ALL_LABEL}, "ALL rows need the ALL label"
    assert len(sector[(sector["naics_sector_code"] == "ALL") & (sector["row_type"] == "yearly")]) == 5 * N_YEARS, "ALL rows: expected 5 measures x years"
    assert set(sector["size_band"]) == {SECTOR_SIZE_BAND}
    assert sector[(sector["naics_sector_code"] == "UNCLASSIFIED") & (sector["row_type"] == "summary")].empty
    absent = set(xw.sector_order) - {"UNCLASSIFIED"} - set(xw.sector_map["naics_sector_code"])
    assert not (absent & set(sector["naics_sector_code"])), "sectors absent from the source must not be filled in"
    # size table: only the four non-overlapping groups, with the crosswalk size_band
    assert set(size_t["size_band_detail"]) == set(xw.size_group_order), "size table must hold only the four groups"
    assert set(size_t["size_band"]) == set(xw.size_band_of.values())
    assert not (set(size_t["size_band_detail"]) & set(xw.size_overlap_labels)), "overlapping group present"
    assert set(size_t["naics_sector_code"]) == {"ALL"}
    # missing values must not have become zero
    cnt_measures = [m for m in IND_MEASURES if IND_MEASURES[m][1] == "count"]
    for t, src in ((sector, mapped), (size_t, core_src)):
        out_zero = int(((t["value"] == 0) & (t["unit"] == "count") & (t["row_type"] == "yearly")).sum())
        s = src[src["ref_date"].between(WINDOW_START, WINDOW_END) & src["business_dynamics_measure"].isin(cnt_measures)]
        assert out_zero == int((s["value"] == 0).sum()), "zero count differs from source: a missing value became zero?"


# --------------------------------------------------------------------------- methods note
def write_notes(sector: pd.DataFrame, size_t: pd.DataFrame, miss: dict, val: dict,
                size_raw: pd.DataFrame, ind_raw: pd.DataFrame, xw: Crosswalks) -> None:
    cols = [f"{m}_{s}_{WINDOW_START}_{WINDOW_END}" for m in ("entry_rate", "exit_rate") for s in ("avg", "min", "max")]
    glance = (sector[sector["row_type"] == "summary"]
              .pivot_table(index=["naics_sector_code", "naics_sector_label"], columns="measure", values="value"))[cols]
    glance = glance.reindex([c for c in ["ALL"] + xw.sector_order if c in glance.index.get_level_values(0)], level=0)
    glance.columns = ["entry avg", "entry min", "entry max", "exit avg", "exit min", "exit max"]
    scols = [f"{m}_{s}_{WINDOW_START}_{WINDOW_END}" for m in ("entry_rate_derived", "exit_rate_derived")
             for s in ("avg", "min", "max")]
    size_glance = (size_t[size_t["row_type"] == "summary"]
                   .pivot_table(index="size_band_detail", columns="measure", values="value"))[scols].reindex(xw.size_group_order)
    size_glance.columns = ["entry avg", "entry min", "entry max", "exit avg", "exit min", "exit max"]

    absent = [f"{c} ({xw.sector_labels[c]})" for c in xw.sector_order
              if c != "UNCLASSIFIED" and c not in set(sector["naics_sector_code"])]
    gap_max = val["sector_gap_max"]
    overlap_txt = ", ".join(xw.size_overlap_labels)

    text = f"""# Ontario business dynamics benchmark: methods note

_Generated by `src/build_dynamics_benchmark.py`. Re-run the script to regenerate this note and both tables._

## 1. What this is, and what it is not

Two tables of **Ontario** business entry and exit rates, one by sector and one by business size. They are the
closest open evidence for the forecasting model, but they are **Ontario data, not Niagara data**
(proxy 9 in the Week 6 layer specification).

- Every row is labelled `geography = Ontario`, `evidence_type = benchmark_not_niagara`.
- Percentages here must **not** be presented as measured Niagara rates, as closure rates, or as succession-related
  closure rates. Scenario estimates that apply them to Niagara counts belong in later deliverables (4.5 and 4.7), not in
  this data layer.
- Every row carries this definition note: "{DEFINITION_NOTE}"
- The data cover employer businesses in the private sector only. Four of the 20 standard NAICS sectors are not in the
  source and are **not filled in**: {", ".join(absent)}.

## 2. Inputs and outputs

| | File |
|---|---|
| Input | `data/processed/statcan/business_dynamics/business_dynamics_industry_ontario_cleaned.csv` (StatCan table {IND_TABLE}) |
| Input | `data/processed/statcan/business_dynamics/business_dynamics_firm_size_ontario_cleaned.csv` (StatCan table {SIZE_TABLE}) |
| Input (crosswalk) | `data/processed/layer/crosswalk_naics_sector.csv` (Business Dynamics rows) |
| Input (crosswalk) | `data/processed/layer/crosswalk_size_band.csv` (Business Dynamics rows) |
| Input (list) | `data/processed/layer/naics_sector_list.csv` |
| Output | `data/processed/layer/benchmark_ontario_dynamics_sector.csv` ({len(sector):,} rows) |
| Output | `data/processed/layer/benchmark_ontario_dynamics_size.csv` ({len(size_t):,} rows) |

Nothing in `data/raw/` is read or changed. The script checks the exact column names of every input before it runs, and
stops if the cleaned files no longer match the figures in `docs/data_audits/BUSINESS_DYNAMICS_CLEANING_REPORT.md`
(row counts and the number of `..` and `x` cells). The two source files are only compared with each other for validation;
they are not merged.

## 3. Time window and NAICS edition

Both tables use **{WINDOW_START}-{WINDOW_END}**. The source switches NAICS edition in 2002, 2007 and 2012, so this
is the longest window in which a single edition applies (**{NAICS_EDITION}** for every year used, as the sector
crosswalk also states). The script stops with an error if the window ever mixes editions. The only data outside the window
is the {WINDOW_START - 1} active-business count in the size file, read to form the denominator of the {WINDOW_START}
derived rates (section 5).

## 4. Sector table (`benchmark_ontario_dynamics_sector.csv`)

- Sector codes and labels come from the **sector crosswalk** (Business Dynamics rows) and are checked against
  `naics_sector_list.csv`. The script stops if any industry is missing from the crosswalk or any label differs.
- **`ALL` rows** (all private-sector industries together) come from the source's own total row, "Private sector".
  The sector crosswalk does not map that total, so the script adds it explicitly; `ALL` is in the standard code list.
  Sectors with no Ontario benchmark in this source (see section 1) are not filled in, and the `ALL` rows are not a
  rate for those sectors. Any later use of `ALL` as a fallback belongs in the scenario deliverables (4.5 and 4.7).
  The same total row also validates the size table (section 8).
- **Unclassified businesses** are kept as `UNCLASSIFIED`. They have **no summary rows** and should not be compared
  with the real sectors (their entry rate is above 30%).
- Measures kept: `active_businesses`, `entrants`, `exits` (unit `count`) and the published `entry_rate`,
  `exit_rate` (unit `rate_percent`). Incumbents are not carried.
- `size_band = no_size_band` and `size_band_detail` is empty, because this table has no size split.

## 5. Size table (`benchmark_ontario_dynamics_size.csv`)

- Only the four **non-overlapping** groups the size crosswalk marks for use: {", ".join(xw.size_group_order)}.
- Not used: the all-sizes total (a control total, validation only) and the groups that **overlap** the main four:
  {overlap_txt}.
- The size crosswalk gives these groups `size_band = {", ".join(sorted(set(xw.size_band_of.values())))}`, because they
  cannot be rolled into the standard bands (`1-4`, `5-99`, `100-499`, `500+`). As the crosswalk does for CBC, the original
  group name is kept in `size_band_detail`; this column is what separates the four groups.
- Size is defined in the source by **Average Labour Units (ALUs)**, as the cleaning report notes, and the group names say
  "employees". The source classification is kept as it is and no Micro/Small/Medium/Large recoding is applied.
- The source has counts only. Rates are **derived** as `100 x count / average of active businesses in the previous and
  the current year` for the same group, and are named `entry_rate_derived` and `exit_rate_derived`. This is the
  denominator that reproduces StatCan's own published rates in the industry file (section 8), so derived and published
  rates share one definition. The `source` column of those rows says "DERIVED".
- `naics_sector_code = ALL` ("{ALL_LABEL}") on every row, because this table covers all industries together.

## 6. Summary rows for modelling

For each sector, the `ALL` total and each size group (not Unclassified), the tables hold rows with `row_type = summary`:
the **average, lowest and highest yearly** entry and exit rate over {WINDOW_START}-{WINDOW_END}
(for example `exit_rate_min_{WINDOW_START}_{WINDOW_END}`). `year` is empty on these rows. The average gives each year
equal weight. A summary is only calculated when all {N_YEARS} years are present; otherwise it stays missing with
`value_status = not_available`. The range lets the model use more than a single average.

### Sector benchmark at a glance (percent of active businesses per year, {WINDOW_START}-{WINDOW_END})

{md_table(glance, index=True)}

### Size benchmark at a glance (derived rates)

{md_table(size_glance, index=True)}

## 7. Missing and suppressed values

Missing and suppressed values stay missing (empty `value`). They are never turned into zero.
`value_status` is `ok`, `suppressed` or `not_available`. The files hold no quality letters, only the
StatCan status symbol, which is kept in `quality_flag` (`x` suppressed, `..` not available; empty when none).

**Industry file** (`{ind_raw.shape[0]:,}` rows)

{md_table(miss["ind_rows"], index=False, decimals=1)}

All missing industry cells are `{", ".join(miss["ind_status"].index)}` ({int(miss["ind_status"].sum())} cells), in year(s)
{", ".join(map(str, miss["ind_years"]))}, for measure(s): {", ".join(miss["ind_measures"])}. They are outside the analysis window.

**Firm-size file** (`{size_raw.shape[0]:,}` rows)

{md_table(miss["size_rows"], index=False, decimals=1)}

All missing size cells are `{", ".join(miss["size_status"].index)}` ({int(miss["size_status"].sum())} cells). Missing cells
by size group (whole file):

{md_table(miss["size_by_group"], index=True)}

The suppressed cells all fall in the larger, overlapping size groups that are not used. The four groups kept have
no missing values in this window.

## 8. Validation

**(a) Size groups add up to the all-sizes total.** The four groups' counts were compared with the source's
all-sizes total for **every year {WINDOW_START}-{WINDOW_END}**. Every count in the source is a multiple of 10 (the cleaning report describes counts as reported at the source's stated precision), so
a difference of up to {TOL_SUM_COUNTS} is expected; the script stops if it is exceeded.

{md_table(val["size_sum_table"], index=True, decimals=0)}

Largest absolute difference over all years: active businesses {val["size_sum_max"]["active_businesses"]:,.0f},
entrants {val["size_sum_max"]["entrants"]:,.0f}, exits {val["size_sum_max"]["exits"]:,.0f}.

**(b) Derived rates vs published rates.**

- *Sector level (same file).* The published `entry_rate` and `exit_rate` of every group ({int(val["sector_gap_groups"])} groups: the 16 sectors, `UNCLASSIFIED` and `ALL`) were recomputed as
  `100 x count / average of active businesses in the previous and current year` and compared for every year. Largest gap
  anywhere: entry {gap_max["entry_max"]:.3f} pp, exit {gap_max["exit_max"]:.3f} pp (the script stops above
  {TOL_SECTOR_RATE_PP} pp; published rates are given to one decimal, so up to 0.05 pp is rounding). The same-year
  denominator (`100 x count / active`) does not reproduce the published rates: it differs by more than 1 pp for some
  small groups, so it is not used. The sector table carries the published rates, not these recomputed ones.

- *Total (across files).* The size file has no published rates, so its derived all-sizes total (average-denominator
  definition, as used in the size table) was compared with the published all-industries rate in the industry file.
  Largest gap over all years: entry {val["cross"]["entry gap (pp)"].max():.3f} pp, exit
  {val["cross"]["exit gap (pp)"].max():.3f} pp (the script stops above {TOL_ALL_RATE_PP} pp). Published rates are
  given to one decimal, so a gap of up to 0.05 pp is rounding.

## 9. Limitations

- **Ontario is not Niagara.** Sector mix, size mix and shocks differ. Use these as a benchmark and range only.
- **An exit is not a failure and not a succession.** It includes sales, mergers, reorganisations and businesses
  that stop having employees.
- **Derived size rates are our calculation,** not published StatCan rates. Size groups are based on Average Labour Units,
  not a head count of employees. It is not verified whether the source assigns a business's size class at entry, at exit
  or on average, so size-group exit rates may be affected by firms that shrink before leaving.
- **Precision and suppression.** Counts are reported in units of 10, so small sectors (for example Mining,
  Management of companies) have noisy rates.
- **2020 is inside the window** and lifts the highest yearly exit values; the minimum/maximum rows show this.
- **Scope.** Employer businesses in the private sector only; Utilities, Educational services, Health care and
  Public administration are absent from the source.
- **Not comparable with other size bands.** These size groups cannot be joined to the NEI and CBC bands
  (`1-4`, `5-99`, `100-499`, `500+`).

## 10. Decisions to confirm with the layer-specification author

1. **`size_band = not_comparable`** for the four size groups (taken from the size crosswalk). `not_comparable` is not in the
   allowed `size_band` list in section 2 of the layer specification, which lists only `1-4`, `5-99`, `100-499`, `500+` and
   `no_size_band`. Either add it to that list or confirm another value.
2. **`size_band = no_size_band`** in the sector table, which has no size split. Confirm this is the intended value.
3. **`ALL` rows in the sector table** come from the source's "Private sector" total, which the sector crosswalk deliberately
   does not map. Confirm this is wanted, or add a mapping for it to `crosswalk_naics_sector.csv`.

## 11. Cross-check with the cleaning report

`docs/data_audits/BUSINESS_DYNAMICS_CLEANING_REPORT.md` was read and compared with this build. Consistent points:

- Ontario only (`DGUID = 2016A000235`); 2,484 industry rows and 828 firm-size rows (checked by the script).
- 36 industry cells are `..` (unavailable) and 196 firm-size cells are `x` (suppressed); none became zero (checked by the script).
- NAICS editions: 2012 NAICS covers 2012-2023, which is the window used. Earlier years are not harmonised and are not used.
- Overlapping size groups are not summed or used. Exits are not interpreted as retirement, succession, ownership
  transfer or closure for a known reason; the definition note on every row says so.
- No Niagara values are created, and the two files are not merged.

Added from the report: the StatCan table numbers ({IND_TABLE} and {SIZE_TABLE}) in `source`, and the Average Labour Unit
basis of the size groups (sections 5 and 9).
"""
    NOTES_FILE.parent.mkdir(parents=True, exist_ok=True)
    NOTES_FILE.write_text(text, encoding="utf-8")


# --------------------------------------------------------------------------- main
def main() -> None:
    xw = Crosswalks()
    ind_raw, size_raw = read_inputs()
    check_against_cleaning_report(ind_raw, size_raw)
    mapped, ind_total = map_sectors(ind_raw, xw)

    sector_table, sector_yearly = build_sector_table(mapped, ind_total, xw)
    size_table, size_yearly, size_total, core_src = build_size_table(size_raw, xw)

    miss = missing_report(ind_raw, size_raw, sector_yearly, size_yearly, core_src, xw)
    val = validate(size_yearly, size_total, ind_total, mapped, xw)
    self_checks(sector_table, size_table, mapped, core_src, xw)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    sector_table.to_csv(OUT_SECTOR, index=False)
    size_table.to_csv(OUT_SIZE, index=False)
    write_notes(sector_table, size_table, miss, val, size_raw, ind_raw, xw)

    print(f"Window {WINDOW_START}-{WINDOW_END}, NAICS edition {NAICS_EDITION}")
    print(f"Wrote {OUT_SECTOR.relative_to(REPO_ROOT)}  ({len(sector_table):,} rows)")
    print(f"Wrote {OUT_SIZE.relative_to(REPO_ROOT)}  ({len(size_table):,} rows)")
    print(f"Wrote {NOTES_FILE.relative_to(REPO_ROOT)}")
    print("\nMissing cells")
    print("  industry file:", int(miss["ind_rows"].iloc[0]["missing"]), "of", int(miss["ind_rows"].iloc[0]["cells"]),
          "| in window:", int(miss["ind_rows"].iloc[1]["missing"]))
    print("  size file    :", int(miss["size_rows"].iloc[0]["missing"]), "of", int(miss["size_rows"].iloc[0]["cells"]),
          "| four groups used:", int(miss["size_rows"].iloc[2]["missing"]))
    print("\nValidation passed")
    print("  size groups vs total, max abs difference:", val["size_sum_max"].to_dict())
    print("  sector rates vs published, max gap pp:", val["sector_gap_max"].round(3).to_dict())
    print("  derived vs published rate (all-industries total), max gap pp:",
          val["cross"][["entry gap (pp)", "exit gap (pp)"]].max().round(3).to_dict())


if __name__ == "__main__":
    main()
