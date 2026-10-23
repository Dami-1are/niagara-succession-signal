

from pathlib import Path

import pandas as pd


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
