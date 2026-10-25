"""Validation tests for the Week 6 data layer (Deliverables 4.1 and 4.2).

Run from the repo root:  python -m pytest tests/test_data_layer.py -v -rs

Part 1 (original tests): crosswalks and the cleaned interim files.
Part 2: every table in data/processed/layer/.
"""
import re
from pathlib import Path
from functools import lru_cache

import pandas as pd
import pytest


ROOT = Path(__file__).resolve().parents[1]
LAYER_DIR = ROOT / "data" / "processed" / "layer"
INTERIM_DIR = ROOT / "data" / "interim"

EXPECTED_COLUMNS = {
    "crosswalk_naics_sector.csv": {
        "source", "source_code", "source_label",
        "naics_sector_code", "naics_sector_label",
        "n_records_in_source", "rule",
    },
    "crosswalk_size_band.csv": {
        "source", "source_label", "size_band",
        "n_records_in_source", "min_employees",
        "max_employees", "rule",
    },
    "naics_sector_list.csv": {
        "naics_sector_code", "naics_sector_label",
    },
}

CBC_FILE = INTERIM_DIR / "canadian_business_counts_niagara_cleaned.csv"
NEI_FILE = INTERIM_DIR / "nei_cleaned_deidentified.csv"

MUNICIPALITIES = {
    "Fort Erie",
    "Grimsby",
    "Lincoln",
    "Niagara Falls",
    "Niagara-on-the-Lake",
    "Pelham",
    "Port Colborne",
    "St. Catharines",
    "Thorold",
    "Wainfleet",
    "Welland",
    "West Lincoln",
}

ALLOWED_EVIDENCE_TYPES = {
    "observed_niagara",
    "proxy",
    "context",
    "benchmark_not_niagara",
}

ALLOWED_SIZE_BANDS = {
    "1-4", "5-99", "100-499", "500+",
    "no_size_band", "control_total", "not_comparable",
}

FORBIDDEN_COLUMNS = {
    "business_name", "business name", "name",
    "address", "street", "postal_code", "postal code",
    "website", "email", "phone", "nei_id",
    "latitude", "longitude", "lat", "lon", "lng",
    "geometry", "coordinates", "objectid", "business_id",
}


def load_layer(filename):
    path = LAYER_DIR / filename
    assert path.is_file(), f"Missing expected layer file: {path}"
    return pd.read_csv(path, dtype={"naics_sector_code": str})


def load_cbc():
    assert CBC_FILE.is_file(), f"Missing CBC data: {CBC_FILE}"
    return pd.read_csv(CBC_FILE, low_memory=False)


def load_nei():
    assert NEI_FILE.is_file(), f"Missing de-identified NEI data: {NEI_FILE}"
    return pd.read_csv(NEI_FILE, low_memory=False)


# ============================================================================
# PART 1: original tests (crosswalks and interim files)
# ============================================================================
def test_expected_layer_reference_files_exist_and_have_standard_columns():
    for filename, expected_columns in EXPECTED_COLUMNS.items():
        df = load_layer(filename)
        assert not df.empty, f"{filename} is empty"
        assert set(df.columns) == expected_columns, (
            f"{filename}: expected {expected_columns}, "
            f"found {set(df.columns)}"
        )


def test_layer_files_have_no_identifying_columns():
    for path in LAYER_DIR.glob("*.csv"):
        df = pd.read_csv(path, nrows=0)
        columns = {c.strip().lower() for c in df.columns}
        found = columns & FORBIDDEN_COLUMNS
        assert not found, f"{path.name} contains identifying columns: {found}"


def test_evidence_type_values_are_allowed_where_column_exists():
    for path in LAYER_DIR.glob("*.csv"):
        df = pd.read_csv(path)
        if "evidence_type" not in df.columns:
            continue

        values = set(df["evidence_type"].dropna().unique())
        assert values <= ALLOWED_EVIDENCE_TYPES, (
            f"{path.name} has invalid evidence_type values: "
            f"{values - ALLOWED_EVIDENCE_TYPES}"
        )


def test_naics_sector_list_has_unique_codes():
    df = load_layer("naics_sector_list.csv")
    assert df["naics_sector_code"].notna().all()
    assert df["naics_sector_code"].is_unique
    assert df["naics_sector_label"].notna().all()


def test_naics_crosswalk_has_valid_codes_and_unique_keys():
    crosswalk = load_layer("crosswalk_naics_sector.csv")
    sectors = load_layer("naics_sector_list.csv")

    assert not crosswalk.duplicated(["source", "source_code"]).any()
    assert crosswalk["naics_sector_code"].notna().all()

    valid_codes = set(sectors["naics_sector_code"])
    mapped_codes = set(crosswalk["naics_sector_code"])
    assert mapped_codes <= valid_codes


def test_size_crosswalk_has_allowed_bands_and_unique_keys():
    df = load_layer("crosswalk_size_band.csv")

    assert df["size_band"].notna().all()
    assert set(df["size_band"]) <= ALLOWED_SIZE_BANDS
    assert not df.duplicated(["source", "source_label"]).any()


def test_crosswalk_record_counts_are_nonnegative_whole_numbers():
    for filename in (
        "crosswalk_naics_sector.csv",
        "crosswalk_size_band.csv",
    ):
        df = load_layer(filename)
        counts = pd.to_numeric(df["n_records_in_source"], errors="coerce")

        assert counts.notna().all(), f"{filename} has invalid counts"
        assert (counts >= 0).all(), f"{filename} has negative counts"
        assert (counts % 1 == 0).all(), f"{filename} has fractional counts"


def test_cbc_has_exactly_the_12_municipalities():
    df = load_cbc()
    assert set(df["geo"].unique()) == MUNICIPALITIES
    assert df["geo_level"].eq("municipality").all()


def test_nei_has_exactly_the_12_municipalities():
    df = load_nei()
    assert set(df["municipality"].dropna().unique()) == MUNICIPALITIES


def test_cbc_has_no_duplicate_keys():
    df = load_cbc()
    keys = ["ref_date", "geo", "employment_size", "naics_code"]
    assert not df.duplicated(keys).any(), "Duplicate CBC keys found"


def test_nei_has_no_duplicate_row_keys():
    df = load_nei()
    assert "objectid" in df.columns
    assert df["objectid"].notna().all()
    assert df["objectid"].is_unique


def test_cbc_counts_are_nonnegative_whole_numbers():
    counts = pd.to_numeric(load_cbc()["business_count"], errors="coerce")
    assert counts.notna().all()
    assert (counts >= 0).all()
    assert (counts % 1 == 0).all()


def test_cbc_control_totals_hold():
    df = load_cbc()
    categories = set(df["naics_category_type"].dropna())

    required = {
        "aggregate_total",
        "aggregate_subtotal_classified",
        "unclassified",
    }
    assert required <= categories, (
        f"CBC is missing control categories: {required - categories}"
    )

    keys = ["ref_date", "geo", "employment_size"]
    controls = df.pivot_table(
        index=keys,
        columns="naics_category_type",
        values="business_count",
        aggfunc="first",
    )

    controls = controls.dropna(subset=list(required))
    assert not controls.empty, "No complete CBC control groups found"

    calculated = (
        controls["aggregate_subtotal_classified"]
        + controls["unclassified"]
    )
    mismatches = controls["aggregate_total"] != calculated

    assert not mismatches.any(), (
        f"{int(mismatches.sum())} CBC control groups do not match"
    )


def test_nei_crosswalk_aggregates_do_not_exceed_filtered_rows():
    nei = load_nei()
    filtered_row_total = len(nei)

    for filename in (
        "crosswalk_naics_sector.csv",
        "crosswalk_size_band.csv",
    ):
        df = load_layer(filename)
        nei_rows = df.loc[df["source"].eq("NEI"), "n_records_in_source"]
        counts = pd.to_numeric(nei_rows, errors="coerce")

        assert counts.notna().all(), f"{filename} has invalid NEI counts"
        assert (counts >= 0).all(), f"{filename} has negative NEI counts"
        assert counts.sum() <= filtered_row_total, (
            f"{filename}: NEI aggregate {counts.sum()} exceeds "
            f"filtered NEI row total {filtered_row_total}"
        )


def test_suppressed_or_unavailable_values_remain_missing():
    files = INTERIM_DIR.glob("statcan_*_ontario_cleaned.csv")
    checked = 0

    for path in files:
        df = pd.read_csv(path, low_memory=False)
        status_col = next(
            (c for c in ("status", "STATUS") if c in df.columns), None
        )
        value_col = next(
            (c for c in ("value", "VALUE") if c in df.columns), None
        )

        if status_col is None or value_col is None:
            continue

        status = df[status_col].astype("string").str.strip().str.lower()
        affected = status.isin({"x", "..", "...", "suppressed"})

        if affected.any():
            checked += int(affected.sum())
            assert df.loc[affected, value_col].isna().all(), (
                f"{path.name}: suppressed/unavailable values are not missing"
            )

    assert checked > 0, (
        "No suppressed/unavailable observations were found to validate; "
        "this check needs review against the source files."
    )


# ============================================================================
# PART 2: every table in data/processed/layer/
# ============================================================================
LONG_TABLES = [
    "nei_municipality_sector",
    "cbc_municipality_sector",
    "nei_business_age_proxy",
    "nei_turnover_proxy",
    "context_census_age_municipality",
    "context_selfemployment_niagara",
    "benchmark_ontario_dynamics_sector",
    "benchmark_ontario_dynamics_size",
    "benchmark_ontario_succession",
    "benchmark_canada_cfib",
]
WIDE_TABLES = [
    "core_municipality_sector",
    "core_municipality_sector_size_band",
    "core_reconciliation_summary",
]
REGISTER_TABLES = ["proxy_register"]
SUPPORT_TABLES = ["crosswalk_naics_sector", "crosswalk_size_band", "naics_sector_list"]

DATA_TABLES = LONG_TABLES + WIDE_TABLES
ALL_TABLES = DATA_TABLES + REGISTER_TABLES + SUPPORT_TABLES

LONG_REQUIRED = [
    "geography_level", "geography", "year", "naics_sector_code", "naics_sector_label",
    "measure", "value", "unit", "value_status", "evidence_type", "source",
]
WIDE_REQUIRED = [
    "geography_level", "geography", "year", "naics_sector_code", "naics_sector_label",
    "evidence_type", "source",
]
REGISTER_REQUIRED = ["proxy_name", "table", "evidence_type", "source"]

GEOGRAPHY_RULES = {
    "municipality": MUNICIPALITIES,
    "niagara_cd": {"Niagara"},
    "ontario": {"Ontario"},
    "canada": {"Canada"},
}

MUNICIPAL_TABLES = [
    "nei_municipality_sector",
    "cbc_municipality_sector",
    "nei_business_age_proxy",
    "nei_turnover_proxy",
    "context_census_age_municipality",
    "core_municipality_sector",
    "core_municipality_sector_size_band",
    "core_reconciliation_summary",
]

EXPECTED_LEVELS = {
    "context_selfemployment_niagara": {"niagara_cd"},
    "benchmark_ontario_dynamics_sector": {"ontario"},
    "benchmark_ontario_dynamics_size": {"ontario"},
    "benchmark_ontario_succession": {"ontario"},
    "benchmark_canada_cfib": {"canada"},
}

# Best reading of the natural key of each table (see docs/LAYER_DATA_DICTIONARY.md).
KEYS = {
    "nei_municipality_sector": ["geography_level", "geography", "year", "naics_sector_code",
                                "size_band", "measure", "size_reported_as_aggregate"],
    "cbc_municipality_sector": ["geography_level", "geography", "ref_period", "naics_sector_code",
                                "size_band_detail", "measure"],
    "nei_business_age_proxy": ["geography_level", "geography", "year", "naics_sector_code", "measure"],
    "nei_turnover_proxy": ["geography_level", "geography", "year", "year_pair",
                           "naics_sector_code", "measure"],
    "context_census_age_municipality": ["geography_level", "geography", "year",
                                        "naics_sector_code", "measure"],
    "context_selfemployment_niagara": ["geography_level", "geography", "year", "naics_sector_code",
                                       "age_group", "measure"],
    "benchmark_ontario_dynamics_sector": ["geography", "year", "naics_sector_code",
                                          "size_band_detail", "measure", "row_type"],
    "benchmark_ontario_dynamics_size": ["geography", "year", "naics_sector_code",
                                        "size_band_detail", "measure", "row_type"],
    "benchmark_ontario_succession": ["geography", "year", "table_id", "business_characteristic",
                                     "characteristic_group", "naics_sector_code",
                                     "size_band_detail", "measure", "category"],
    "benchmark_canada_cfib": ["geography", "year", "measure"],
    "core_municipality_sector": ["geography_level", "geography", "naics_sector_code"],
    "core_municipality_sector_size_band": ["geography_level", "geography",
                                           "naics_sector_code", "size_band"],
    "core_reconciliation_summary": ["summary_type", "geography_level", "geography",
                                    "naics_sector_code", "size_band"],
    "proxy_register": ["proxy_name"],
    "crosswalk_naics_sector": ["source", "source_code"],
    "crosswalk_size_band": ["source", "source_label"],
    "naics_sector_list": ["naics_sector_code"],
}

COUNT_COLUMNS = {
    "core_municipality_sector": [
        "reference_count", "cross_check_count", "nei_count_sized", "nei_count_no_size_band",
        "cbc_count", "jobs_low", "jobs_high", "geography_total_businesses",
        "n_sectors_under_10", "n_sectors_no_record",
    ],
    "core_municipality_sector_size_band": ["nei_count", "cbc_count"],
    "core_reconciliation_summary": [
        "nei_count", "cbc_count", "nei_count_no_size_band", "nei_count_in_nei_only_cells",
        "cbc_count_in_cbc_only_cells", "cells_both", "cells_nei_only", "cells_cbc_only",
    ],
}

EVIDENCE_BY_TABLE = {
    "nei_municipality_sector": {"observed_niagara"},
    "cbc_municipality_sector": {"observed_niagara", "proxy"},
    "nei_business_age_proxy": {"proxy"},
    "nei_turnover_proxy": {"proxy"},
    "context_census_age_municipality": {"context"},
    "context_selfemployment_niagara": {"context"},
    "benchmark_ontario_dynamics_sector": {"benchmark_not_niagara"},
    "benchmark_ontario_dynamics_size": {"benchmark_not_niagara"},
    "benchmark_ontario_succession": {"benchmark_not_niagara"},
    "benchmark_canada_cfib": {"benchmark_not_niagara"},
    "core_municipality_sector": {"observed_niagara"},
    "core_municipality_sector_size_band": {"observed_niagara"},
    "core_reconciliation_summary": {"observed_niagara"},
    "proxy_register": ALLOWED_EVIDENCE_TYPES,
}

LAYER_SIZE_BANDS = ALLOWED_SIZE_BANDS - {"control_total"}
ALLOWED_VALUE_STATUS = {"ok", "suppressed", "not_available"}

# Free-text columns skipped when scanning cell values for web addresses.
TEXT_COLUMNS = {
    "source", "source_page", "note", "notes", "caution", "definition_note",
    "not_owner_age_note", "rule", "jobs_note", "what_it_measures",
    "why_relevant_to_succession", "what_it_is_not", "limitations",
}
POSTAL_CODE = re.compile(r"\b[ABCEGHJ-NPRSTVXY]\d[ABCEGHJ-NPRSTV-Z][ -]?\d[ABCEGHJ-NPRSTV-Z]\d\b")
WEB_ADDRESS = re.compile(r"https?://|www\.", re.IGNORECASE)
NEI_YEAR_COLUMNS = ("year", "survey_year", "data_year", "nei_year", "source_year")


@lru_cache(maxsize=None)
def table(name):
    path = LAYER_DIR / f"{name}.csv"
    assert path.is_file(), f"Missing expected layer file: {path}"
    return pd.read_csv(path, dtype={"naics_sector_code": str}, low_memory=False)


def assert_whole_nonnegative(series, label):
    numeric = pd.to_numeric(series, errors="coerce")
    assert numeric.notna().sum() == series.notna().sum(), f"{label}: non-numeric values"
    numeric = numeric.dropna()
    assert (numeric >= 0).all(), f"{label}: negative values"
    assert (numeric % 1 == 0).all(), f"{label}: fractional values"


# ---- files and standard columns -------------------------------------------
@pytest.mark.parametrize("name", ALL_TABLES)
def test_layer_file_exists_and_is_not_empty(name):
    assert (LAYER_DIR / f"{name}.csv").is_file(), f"Missing {name}.csv"
    assert len(table(name)) > 0, f"{name}.csv is empty"


@pytest.mark.parametrize("name", DATA_TABLES)
def test_standard_columns_are_present(name):
    required = LONG_REQUIRED if name in LONG_TABLES else WIDE_REQUIRED
    missing = [c for c in required if c not in table(name).columns]
    assert not missing, f"{name}: missing standard columns {missing}"


def test_proxy_register_has_required_columns():
    missing = [c for c in REGISTER_REQUIRED if c not in table("proxy_register").columns]
    assert not missing, f"proxy_register: missing columns {missing}"


# ---- geography ------------------------------------------------------------
@pytest.mark.parametrize("name", DATA_TABLES)
def test_geography_level_and_name_agree(name):
    df = table(name)
    assert df["geography_level"].notna().all(), f"{name}: empty geography_level"
    assert df["geography"].notna().all(), f"{name}: empty geography"
    unknown = set(df["geography_level"]) - set(GEOGRAPHY_RULES)
    assert not unknown, f"{name}: unknown geography_level {unknown}"
    for level, allowed in GEOGRAPHY_RULES.items():
        names = set(df.loc[df["geography_level"] == level, "geography"])
        assert names <= allowed, f"{name}: {level} rows have unexpected names {names - allowed}"


@pytest.mark.parametrize("name", MUNICIPAL_TABLES)
def test_municipal_tables_have_exactly_the_12_municipalities(name):
    df = table(name)
    found = set(df.loc[df["geography_level"] == "municipality", "geography"])
    assert found == MUNICIPALITIES, (
        f"{name}: missing {MUNICIPALITIES - found}, unexpected {found - MUNICIPALITIES}"
    )


@pytest.mark.parametrize("name", list(EXPECTED_LEVELS))
def test_benchmark_and_niagara_wide_tables_use_the_right_geography_level(name):
    levels = set(table(name)["geography_level"])
    assert levels == EXPECTED_LEVELS[name], f"{name}: levels {levels}, expected {EXPECTED_LEVELS[name]}"


# ---- duplicates -----------------------------------------------------------
@pytest.mark.parametrize("name", ALL_TABLES)
def test_no_fully_duplicated_rows(name):
    assert not table(name).duplicated().any(), f"{name}: duplicated rows"


@pytest.mark.parametrize("name", list(KEYS))
def test_no_duplicate_keys(name):
    df = table(name)
    keys = KEYS[name]
    missing = [k for k in keys if k not in df.columns]
    assert not missing, f"{name}: key columns not found {missing}"
    dup = df.duplicated(keys, keep=False)
    assert not dup.any(), f"{name}: {int(dup.sum())} rows share a key {keys}"


# ---- counts, years, size bands -------------------------------------------
@pytest.mark.parametrize("name", LONG_TABLES)
def test_long_table_counts_are_nonnegative_whole_numbers(name):
    df = table(name)
    counts = df.loc[df["unit"] == "count", "value"]
    assert_whole_nonnegative(counts, f"{name} (unit=count)")


@pytest.mark.parametrize("name", list(COUNT_COLUMNS))
def test_wide_table_count_columns_are_nonnegative_whole_numbers(name):
    df = table(name)
    for col in COUNT_COLUMNS[name]:
        assert col in df.columns, f"{name}: missing column {col}"
        assert_whole_nonnegative(df[col], f"{name}.{col}")


@pytest.mark.parametrize("name", DATA_TABLES)
def test_year_is_a_whole_number_where_present(name):
    year = pd.to_numeric(table(name)["year"], errors="coerce").dropna()
    assert len(year) > 0, f"{name}: no year values"
    assert (year % 1 == 0).all(), f"{name}: fractional year"


@pytest.mark.parametrize("name", DATA_TABLES)
def test_size_band_values_are_standard_where_column_exists(name):
    df = table(name)
    if "size_band" not in df.columns:
        pytest.skip(f"{name} has no size_band column")
    found = set(df["size_band"].dropna())
    assert found <= LAYER_SIZE_BANDS, f"{name}: unexpected size_band {found - LAYER_SIZE_BANDS}"


# ---- evidence types -------------------------------------------------------
@pytest.mark.parametrize("name", list(EVIDENCE_BY_TABLE))
def test_evidence_type_is_present_and_allowed_for_each_table(name):
    df = table(name)
    assert "evidence_type" in df.columns, f"{name}: no evidence_type column"
    assert df["evidence_type"].notna().all(), f"{name}: empty evidence_type"
    found = set(df["evidence_type"])
    assert found <= ALLOWED_EVIDENCE_TYPES, f"{name}: invalid values {found - ALLOWED_EVIDENCE_TYPES}"
    assert found <= EVIDENCE_BY_TABLE[name], (
        f"{name}: evidence_type {found} not expected for this table (expected {EVIDENCE_BY_TABLE[name]})"
    )


# ---- missing and suppressed values ---------------------------------------
@pytest.mark.parametrize("name", LONG_TABLES)
def test_value_status_matches_missing_values(name):
    df = table(name)
    assert df["value_status"].notna().all(), f"{name}: empty value_status"
    assert set(df["value_status"]) <= ALLOWED_VALUE_STATUS, (
        f"{name}: invalid value_status {set(df['value_status']) - ALLOWED_VALUE_STATUS}"
    )
    value = pd.to_numeric(df["value"], errors="coerce")
    assert value.notna().sum() == df["value"].notna().sum(), f"{name}: non-numeric value"
    missing = value.isna()
    ok = df["value_status"] == "ok"
    assert not (missing & ok).any(), f"{name}: status ok but value is empty"
    assert not ((~missing) & (~ok)).any(), (
        f"{name}: suppressed/not_available rows hold a number (possibly turned into 0)"
    )


def test_core_missing_sources_stay_missing_not_zero():
    core = table("core_municipality_sector")
    in_nei = core["in_nei"].astype(bool)
    in_cbc = core["in_cbc"].astype(bool)
    assert core.loc[~in_nei, ["reference_count", "nei_count_sized", "nei_count_no_size_band"]].isna().all().all()
    assert core.loc[~in_cbc, ["cross_check_count", "cbc_count", "jobs_low", "jobs_mid", "jobs_high"]].isna().all().all()
    assert core.loc[in_nei, "reference_count"].notna().all()
    assert core.loc[in_cbc, ["cross_check_count", "jobs_low", "jobs_mid", "jobs_high"]].notna().all().all()
    assert core.loc[core["jobs_low"].isna(), ["jobs_evidence_type", "jobs_note"]].isna().all().all()


# ---- identifying fields ---------------------------------------------------
@pytest.mark.parametrize("name", ALL_TABLES)
def test_no_identifying_columns_or_values(name):
    df = table(name)
    columns = {c.strip().lower() for c in df.columns}
    assert not (columns & FORBIDDEN_COLUMNS), f"{name}: identifying columns {columns & FORBIDDEN_COLUMNS}"
    for col in df.select_dtypes(include=["object", "string"]).columns:
        values = df[col].dropna().astype(str)
        assert not values.str.contains(POSTAL_CODE).any(), f"{name}.{col}: postal-code-like value"
        if col not in TEXT_COLUMNS:
            assert not values.str.contains(WEB_ADDRESS).any(), f"{name}.{col}: web address"


# ---- Canadian Business Counts in the layer -------------------------------
def test_cbc_layer_has_no_control_totals_in_business_counts():
    cbc = table("cbc_municipality_sector")
    counts = cbc[cbc["measure"] == "business_count"]
    assert len(counts) > 0
    assert not counts["size_band"].eq("control_total").any()
    assert not counts["naics_sector_code"].eq("ALL").any(), "ALL-sector totals would double count"
    assert counts["size_band_detail"].notna().all()


def test_cbc_layer_size_bands_agree_with_size_crosswalk():
    cw = table("crosswalk_size_band")
    cw = cw[(cw["source"] == "CBC") & (cw["size_band"] != "control_total")]
    expected = dict(zip(cw["source_label"], cw["size_band"]))
    cbc = table("cbc_municipality_sector")
    counts = cbc[cbc["measure"] == "business_count"]
    wrong = counts[counts["size_band_detail"].map(expected) != counts["size_band"]]
    assert wrong.empty, f"{len(wrong)} CBC rows disagree with the size crosswalk"


# ---- NEI aggregate counts versus NEI rows ---------------------------------
def test_nei_layer_counts_do_not_exceed_nei_rows_in_total():
    nei = load_nei()
    layer = table("nei_municipality_sector")
    total = layer["value"].sum()
    assert total <= len(nei), f"NEI layer total {total} exceeds NEI rows {len(nei)}"


def test_nei_layer_counts_do_not_exceed_nei_rows_per_year():
    nei = load_nei()
    ycol = next((c for c in NEI_YEAR_COLUMNS if c in nei.columns), None)
    if ycol is None:
        pytest.skip("NEI interim file has no recognised year column; per-year check not run")
    rows_per_year = pd.to_numeric(nei[ycol], errors="coerce").value_counts()
    totals = table("nei_municipality_sector").groupby("year")["value"].sum()
    for year, total in totals.items():
        available = int(rows_per_year.get(int(year), 0))
        assert total <= available, f"NEI {year}: layer total {total} exceeds {available} rows"


# ---- core table reconciles to its source tables ---------------------------
def _core_parts():
    core = table("core_municipality_sector")
    return core[core["geography_level"] == "municipality"], core[core["geography_level"] == "niagara_cd"]


def test_core_totals_match_nei_and_cbc_layer_tables():
    muni, niagara = _core_parts()
    assert muni["year"].nunique() == 1
    year = int(muni["year"].iloc[0])
    nei = table("nei_municipality_sector")
    nei_total = nei[(nei["year"] == year) & (nei["measure"] == "operating_businesses")]["value"].sum()
    cbc = table("cbc_municipality_sector")
    cbc_total = cbc[(cbc["measure"] == "business_count")
                    & (cbc["geography_level"] == "municipality")]["value"].sum()
    assert round(muni["reference_count"].sum()) == round(nei_total)
    assert round(muni["cross_check_count"].sum()) == round(cbc_total)
    assert round(niagara["reference_count"].sum()) == round(nei_total)
    assert round(niagara["cross_check_count"].sum()) == round(cbc_total)


def test_core_nei_parts_add_up_and_differences_are_consistent():
    muni, _ = _core_parts()
    has_nei = muni[muni["in_nei"].astype(bool)]
    assert (has_nei["nei_count_sized"] + has_nei["nei_count_no_size_band"]
            == has_nei["reference_count"]).all()
    both = muni[muni["in_nei"].astype(bool) & muni["in_cbc"].astype(bool)]
    assert (both["nei_count_sized"] - both["cbc_count"] == both["difference"]).all()


def test_core_employment_range_is_ordered_and_labelled_as_proxy():
    core = table("core_municipality_sector")
    has = core[core["jobs_low"].notna()]
    assert len(has) > 0
    assert (has["jobs_low"] >= 0).all()
    assert (has["jobs_low"] <= has["jobs_mid"]).all()
    assert (has["jobs_mid"] <= has["jobs_high"]).all()
    assert set(has["jobs_evidence_type"]) == {"proxy"}
    assert has["jobs_note"].str.contains("Not observed employment").all()


def test_core_shares_sum_to_100_per_geography():
    core = table("core_municipality_sector")
    for col in ("share_of_businesses_pct", "share_of_jobs_mid_pct"):
        sums = core.groupby(["geography_level", "geography"])[col].sum()
        assert ((sums - 100).abs() < 0.25).all(), f"{col} does not sum to 100:\n{sums}"