"""Build the Week 6 succession benchmark tables and the proxy register.

Run from anywhere:  python src/build_succession_benchmarks.py

Reads (nothing in data/raw/ is touched):
  data/interim/statcan_33101196..33101199_ontario_cleaned.csv
  data/processed/cfib/cfib_succession_evidence_structured.csv
  data/processed/layer/crosswalk_naics_sector.csv, crosswalk_size_band.csv

Writes:
  data/processed/layer/benchmark_ontario_succession.csv
  data/processed/layer/benchmark_canada_cfib.csv
  data/processed/layer/proxy_register.csv
  docs/layer_notes/succession_benchmark_notes.md

Everything here is Ontario or Canada evidence. It is a benchmark, not a measured Niagara rate.
"""
from pathlib import Path
import re
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

STATCAN_FILES = {
    "1196": ROOT / "data/interim/statcan_33101196_ontario_cleaned.csv",
    "1197": ROOT / "data/interim/statcan_33101197_ontario_cleaned.csv",
    "1198": ROOT / "data/interim/statcan_33101198_ontario_cleaned.csv",
    "1199": ROOT / "data/interim/statcan_33101199_ontario_cleaned.csv",
}
CFIB_FILE = ROOT / "data/processed/cfib/cfib_succession_evidence_structured.csv"
SECTOR_CROSSWALK = ROOT / "data/processed/layer/crosswalk_naics_sector.csv"
SIZE_CROSSWALK = ROOT / "data/processed/layer/crosswalk_size_band.csv"
OUTPUT_DIR = ROOT / "data/processed/layer"
NOTES_DIR = ROOT / "docs/layer_notes"
CROSSWALK_SOURCE = "StatCan succession"      # value of the `source` column in both crosswalks

ALL_LABEL = "All sectors"
NO_SIZE_BAND = "no_size_band"

EXPECTED_ROWS = {"1196": 476, "1197": 476, "1198": 1360, "1199": 1020}
EXPECTED_TOTAL = 3332
EXPECTED_CFIB_ROWS = 13
N_CHARACTERISTICS = 68          # business characteristics in every table
N_SECTORS = 16                  # sectors covered by the StatCan succession tables

# first dimension of each table (the response, consideration or scenario)
RESPONSE_COLUMN = {
    "1196": "Intentions for businesses to sell or transfer ownership within the next 10 years",
    "1197": "Expectations related to selling or transferring of the business",
    "1198": "Considerations related to the sale or transfer of the business",
    "1199": "Various scenarios if business is unable to find a suitable buyer or successor",
}
# second dimension, only in tables 1198 and 1199
LEVEL_COLUMN = {"1198": "Level of importance", "1199": "Likelihood"}

STANDARD_COLUMNS = [
    "geography_level", "geography", "year",
    "table_id", "business_characteristic", "characteristic_group",
    "naics_sector_code", "naics_sector_label", "size_band", "size_band_detail",
    "measure", "category", "value", "unit", "value_status",
    "quality_flag", "caution", "evidence_type", "source",
]

CFIB_COLUMNS = [
    "geography_level", "geography", "year",
    "naics_sector_code", "naics_sector_label", "size_band",
    "measure", "value", "unit", "value_status",
    "quality_flag", "evidence_type", "source",
    "population", "source_page", "notes",
]

PROXY_COLUMNS = [
    "proxy_name", "table", "what_it_measures",
    "why_relevant_to_succession", "what_it_is_not",
    "evidence_type", "source", "limitations",
]


def fail(message):
    sys.exit(f"ERROR: {message}")


def read_csv(path):
    if not path.exists():
        raise FileNotFoundError(f"Required input is missing: {path}")
    return pd.read_csv(path, dtype=str, keep_default_na=False)


# --------------------------------------------------------------------------- crosswalks
def build_sector_map():
    """Sector code -> standard label, for the StatCan succession rows of the sector crosswalk."""
    df = read_csv(SECTOR_CROSSWALK)
    required = {"source", "naics_sector_code", "naics_sector_label"}
    if not required.issubset(df.columns):
        raise ValueError(f"Sector crosswalk needs columns: {required}")
    df = df[df["source"] == CROSSWALK_SOURCE]
    mapping = {str(r["naics_sector_code"]).strip(): str(r["naics_sector_label"]).strip()
               for _, r in df.iterrows() if str(r["naics_sector_code"]).strip()}
    if len(mapping) != N_SECTORS:
        fail(f"Expected {N_SECTORS} StatCan succession sectors in the crosswalk, found {len(mapping)}")
    return mapping


def build_size_map():
    """Source size-group label -> (size_band, label), from the size crosswalk."""
    df = read_csv(SIZE_CROSSWALK)
    required = {"source", "source_label", "size_band"}
    if not required.issubset(df.columns):
        raise ValueError(f"Size crosswalk needs columns: {required}")
    df = df[df["source"] == CROSSWALK_SOURCE]
    mapping = {str(r["source_label"]).strip(): str(r["size_band"]).strip() for _, r in df.iterrows()}
    if len(mapping) != 4:
        fail(f"Expected 4 StatCan succession size groups in the size crosswalk, found {len(mapping)}")
    return mapping


def find_sector(text, sector_map):
    """Return (code, label) for a sector row, ('ALL', 'All sectors') for the all-industries
    total, and ('', '') for every other row (size, ownership, age and so on)."""
    text = str(text)
    match = re.search(r"\[(\d{2}(?:-\d{2})?)\]", text)
    if match:
        code = match.group(1)
        if code not in sector_map:
            fail(f"Sector code [{code}] in '{text}' is not in the sector crosswalk")
        return code, sector_map[code]
    if "all industries" in text.lower():
        return "ALL", ALL_LABEL
    return "", ""


def classify_characteristic(label, size_map):
    """Group a business characteristic by what it describes. Uses the start of the label,
    never a word fragment (a match on 'age' would catch 'Engaged', 'agencies' and 'aged')."""
    lower = label.lower()
    if re.search(r"\[\d{2}(?:-\d{2})?\]", label) or "all industries" in lower:
        return "sector"
    if label in size_map or lower.startswith("business or organization size"):
        return "size"
    if lower.startswith("age of business or organization"):
        return "business age"
    if lower.startswith("majority ownership") or lower.startswith("ownership by"):
        return "ownership"
    return "other"


# --------------------------------------------------------------------------- Ontario table
def build_ontario_benchmark(sector_map, size_map):
    frames = []
    for table_id, path in STATCAN_FILES.items():
        df = read_csv(path)
        if len(df) != EXPECTED_ROWS[table_id]:
            raise ValueError(f"{path.name}: expected {EXPECTED_ROWS[table_id]} rows, found {len(df)}")

        response_col = RESPONSE_COLUMN[table_id]
        level_col = LEVEL_COLUMN.get(table_id)
        required = {"REF_DATE", "GEO", "Business characteristics", "VALUE", "STATUS", "UOM", response_col}
        if level_col:
            required.add(level_col)
        missing = required - set(df.columns)
        if missing:
            raise ValueError(f"{path.name} is missing columns: {missing}")

        for _, row in df.iterrows():
            characteristic = str(row["Business characteristics"]).strip()
            sector_code, sector_label = find_sector(characteristic, sector_map)
            characteristic_group = classify_characteristic(characteristic, size_map)

            if characteristic in size_map:
                size_band, size_detail = size_map[characteristic], characteristic
            else:
                size_band, size_detail = NO_SIZE_BAND, ""

            # measure = the question (and the consideration or scenario in tables 1198 and 1199);
            # category = the response and timeline (1196, 1197), the importance level (1198)
            # or the likelihood (1199)
            response = str(row[response_col]).strip()
            if level_col:
                measure = f"{response_col} | {response}"
                category = str(row[level_col]).strip()
            else:
                measure = response_col
                category = response

            raw_value = str(row["VALUE"]).strip()
            quality = str(row["STATUS"]).strip()
            if raw_value in {"", "..", "F"} or quality in {"F", ".."}:
                value = pd.NA
            else:
                try:
                    value = float(raw_value.replace(",", ""))
                except ValueError:
                    value = pd.NA

            if quality == "F":
                value_status = "suppressed"
            elif quality == ".." or pd.isna(value):
                value_status = "not_available"
            else:
                value_status = "ok"

            # StatCan quality letter E = use with caution. D (acceptable) is kept in
            # quality_flag but is not flagged; this is the rule to confirm with the layer-spec author.
            caution = quality == "E"

            frames.append({
                "geography_level": "ontario",
                "geography": "Ontario",
                "year": int(float(row["REF_DATE"])),
                "table_id": f"33-10-{table_id}-01",
                "business_characteristic": characteristic,
                "characteristic_group": characteristic_group,
                "naics_sector_code": sector_code,
                "naics_sector_label": sector_label,
                "size_band": size_band,
                "size_band_detail": size_detail,
                "measure": measure,
                "category": category,
                "value": value,
                "unit": "percent",
                "value_status": value_status,
                "quality_flag": quality,
                "caution": caution,
                "evidence_type": "benchmark_not_niagara",
                "source": f"Statistics Canada table 33-10-{table_id}-01",
            })

    result = pd.DataFrame(frames, columns=STANDARD_COLUMNS)

    if len(result) != EXPECTED_TOTAL:
        raise AssertionError(f"Expected {EXPECTED_TOTAL:,} rows, found {len(result)}")
    # F and .. must stay missing, and nothing else may be missing
    flagged = result["quality_flag"].isin(["F", ".."])
    if result.loc[flagged, "value"].notna().any():
        raise AssertionError("F/.. values must remain missing")
    if result.loc[~flagged, "value"].isna().any():
        raise AssertionError("A value is missing without an F or .. flag")
    # every row must be identifiable: no two rows may share the same labels
    keys = ["table_id", "business_characteristic", "measure", "category"]
    if result.duplicated(keys).any():
        raise AssertionError("Rows cannot be told apart by table, characteristic, measure and category")
    # every characteristic appears the same number of times in each table
    counts = result.groupby("business_characteristic").size()
    if result["business_characteristic"].nunique() != N_CHARACTERISTICS or counts.nunique() != 1:
        raise AssertionError("Business characteristics are not complete in every table")
    # sector coverage: 16 sectors plus the all-industries total
    sector_codes = set(result["naics_sector_code"]) - {"", "ALL"}
    if sector_codes != set(sector_map):
        raise AssertionError(f"Sector codes in the output differ from the crosswalk: {sorted(sector_codes ^ set(sector_map))}")
    sector_rows = result[result["characteristic_group"] == "sector"]
    if set(sector_rows["naics_sector_code"]) - {"ALL"} != set(sector_map) or (sector_rows["naics_sector_code"] == "").any():
        raise AssertionError("Every sector row needs a sector code")
    non_sector = result[result["characteristic_group"] != "sector"]
    if (non_sector["naics_sector_code"] != "").any():
        raise AssertionError("Only sector rows may carry a sector code")
    # owner-age evidence must not be filed under business age
    owner_65 = result["business_characteristic"].str.contains("person aged 65", case=False)
    if owner_65.any() and (result.loc[owner_65, "characteristic_group"] != "ownership").any():
        raise AssertionError("'person aged 65 or older' is ownership, not business age")
    if set(result.loc[result["characteristic_group"] == "business age", "business_characteristic"]) != {
            c for c in result["business_characteristic"].unique() if c.lower().startswith("age of business")}:
        raise AssertionError("business age group holds rows that are not about business age")
    # size groups get the crosswalk band; everything else has no size band
    sized = result["size_band_detail"] != ""
    if set(result.loc[sized, "business_characteristic"]) != set(size_map):
        raise AssertionError("size_band_detail must hold exactly the four source size groups")
    if set(result.loc[~sized, "size_band"]) != {NO_SIZE_BAND}:
        raise AssertionError("Only the four size groups may have a size band")
    return result


# --------------------------------------------------------------------------- CFIB table
def build_cfib_benchmark():
    df = read_csv(CFIB_FILE)
    required = {
        "source", "source_year", "topic", "measure", "category",
        "value", "unit", "population", "geography", "source_page", "notes",
    }
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"CFIB input is missing columns: {missing}")
    if len(df) != EXPECTED_CFIB_ROWS:
        raise ValueError(f"Expected {EXPECTED_CFIB_ROWS} CFIB rows, found {len(df)}")

    records = []
    for _, row in df.iterrows():
        raw_value = str(row["value"]).strip()
        try:
            value = float(raw_value.replace(",", "")) if raw_value else pd.NA
        except ValueError:
            value = pd.NA

        measure_parts = [str(row["topic"]).strip(), str(row["measure"]).strip(), str(row["category"]).strip()]

        records.append({
            "geography_level": "canada",
            "geography": "Canada",
            "year": int(float(row["source_year"])),
            "naics_sector_code": "ALL",
            "naics_sector_label": ALL_LABEL,
            "size_band": NO_SIZE_BAND,
            "measure": " | ".join(x for x in measure_parts if x),
            "value": value,
            "unit": str(row["unit"]).strip().lower() or "percent",
            "value_status": "ok" if not pd.isna(value) else "not_available",
            "quality_flag": "",
            "evidence_type": "benchmark_not_niagara",
            "source": f'{row["source"]} ({row["source_year"]})',
            "population": row["population"],
            "source_page": row["source_page"],
            "notes": row["notes"],
        })
    result = pd.DataFrame(records, columns=CFIB_COLUMNS)
    if result["measure"].duplicated().any():
        raise AssertionError("CFIB measures must be unique")
    if (result[["population", "source_page", "notes"]] == "").any().any():
        raise AssertionError("population, source_page and notes are required on every CFIB row")
    return result


# --------------------------------------------------------------------------- proxy register
def build_proxy_register():
    rows = [
        {
            "proxy_name": "Business age (NEI opening_year)",
            "table": "nei_business_age_proxy",
            "what_it_measures": "Years since a business opened, grouped into age bands.",
            "why_relevant_to_succession": "Business maturity may help identify businesses for further succession research.",
            "what_it_is_not": "The owner's age or proof that succession is planned.",
            "evidence_type": "proxy",
            "source": "NEI; opening_year",
            "limitations": "Opening year may be missing or inaccurate; age alone does not establish succession risk (risk register R17).",
        },
        {
            "proxy_name": "Micro-business share (CBC, 1-4 employees)",
            "table": "cbc_municipality_sector",
            "what_it_measures": "Share of employer businesses with 1-4 employees.",
            "why_relevant_to_succession": "Small employer businesses may have different continuity and transfer constraints.",
            "what_it_is_not": "A measure of owner-operators or succession plans.",
            "evidence_type": "proxy",
            "source": "Canadian Business Counts; size-band crosswalk",
            "limitations": "Excludes non-employer businesses and does not identify owner age or transfer intentions (R17).",
        },
        {
            "proxy_name": "Sector exposure",
            "table": "nei_municipality_sector; cbc_municipality_sector",
            "what_it_measures": "Business distribution by industry sector.",
            "why_relevant_to_succession": "Provides industry context for comparing business composition and possible succession pressures.",
            "what_it_is_not": "A direct measure of succession risk.",
            "evidence_type": "proxy",
            "source": "NAICS sector crosswalk and source datasets",
            "limitations": "Sector differences do not prove a business will close or transfer (R17).",
        },
        {
            "proxy_name": "Population aged 65+ share",
            "table": "context_census_age_municipality",
            "what_it_measures": "Share of municipal residents aged 65 or older.",
            "why_relevant_to_succession": "Provides demographic context for communities where succession support may be relevant.",
            "what_it_is_not": "The share of business owners aged 65+.",
            "evidence_type": "context",
            "source": "Statistics Canada Census age data",
            "limitations": "Resident age is not business-owner age or a measure of retirement intentions (R19, R17).",
        },
        {
            "proxy_name": "Population aged 55-64 share",
            "table": "context_census_age_municipality",
            "what_it_measures": "Share of municipal residents aged 55-64.",
            "why_relevant_to_succession": "Provides context on the population approaching typical retirement ages.",
            "what_it_is_not": "Owners' retirement plans or business succession risk.",
            "evidence_type": "context",
            "source": "Statistics Canada Census age data",
            "limitations": "Population-level age structure cannot be assigned to business owners (R19, R17).",
        },
        {
            "proxy_name": "Self-employed by age and sector",
            "table": "context_selfemployment_niagara",
            "what_it_measures": "Counts of self-employed people by age group and sector at Niagara-wide level.",
            "why_relevant_to_succession": "Shows age patterns among self-employed people that may inform further research.",
            "what_it_is_not": "A direct count of business owners or a municipal-level measure.",
            "evidence_type": "context",
            "source": "Statistics Canada Census self-employment data",
            "limitations": "Self-employment does not equal business ownership; Niagara-wide only; 25% sample with random rounding (R07, R17).",
        },
        {
            "proxy_name": "NEI inventory turnover",
            "table": "nei_turnover_proxy",
            "what_it_measures": "Businesses newly listed or marked closed/vacant between inventory snapshots.",
            "why_relevant_to_succession": "Provides an indirect local signal of changes in the business inventory.",
            "what_it_is_not": "A closure rate or proof that a succession occurred.",
            "evidence_type": "proxy",
            "source": "NEI inventory snapshots",
            "limitations": "Inventory changes can reflect data coverage, listing updates, relocation, or status changes; the reason for a closure is unknown (R03, R17).",
        },
        {
            "proxy_name": "Ontario sale/transfer intention by sector",
            "table": "benchmark_ontario_succession",
            "what_it_measures": "Ontario survey shares reporting an intention to sell or transfer a business within 10 years.",
            "why_relevant_to_succession": "Offers provincial context for succession intentions by business characteristics.",
            "what_it_is_not": "A Niagara rate or evidence that a sale/transfer occurred.",
            "evidence_type": "benchmark_not_niagara",
            "source": "Statistics Canada tables 33-10-1196 to 33-10-1199",
            "limitations": "Survey estimates are provincial, aggregated and subject to source quality flags; not Niagara rates (R17).",
        },
        {
            "proxy_name": "Ontario exit rate by sector and size",
            "table": "benchmark_ontario_dynamics_sector; benchmark_ontario_dynamics_size",
            "what_it_measures": "Ontario employer businesses that stopped being active, by sector and size group.",
            "why_relevant_to_succession": "Adds broader business-dynamics context for interpreting continuity challenges.",
            "what_it_is_not": "A succession-related closure rate.",
            "evidence_type": "benchmark_not_niagara",
            "source": "Statistics Canada Business Dynamics",
            "limitations": "Ontario-wide benchmark; exit does not establish the reason a business stopped operating (R03, R17).",
        },
        {
            "proxy_name": "CFIB succession planning gaps",
            "table": "benchmark_canada_cfib",
            "what_it_measures": "Canadian survey evidence on succession plans, exit methods and reported obstacles.",
            "why_relevant_to_succession": "Provides national context on planning gaps and transfer challenges.",
            "what_it_is_not": "A Niagara or Ontario estimate.",
            "evidence_type": "benchmark_not_niagara",
            "source": "CFIB, Succession Tsunami (2022)",
            "limitations": "National survey from 2022; response categories may allow multiple answers and must retain source notes (R04, R17).",
        },
    ]
    register = pd.DataFrame(rows, columns=PROXY_COLUMNS)
    if len(register) != 10:
        raise AssertionError("The Week 6 specification lists ten proxies")
    if (register[PROXY_COLUMNS] == "").any().any():
        raise AssertionError("Every proxy register field must be filled in")
    expected_types = {"proxy": 4, "context": 3, "benchmark_not_niagara": 3}
    if register["evidence_type"].value_counts().to_dict() != expected_types:
        raise AssertionError(f"Proxy evidence types differ from the specification: expected {expected_types}")
    # Risk register R17: no proxy may be described as direct evidence of succession risk
    for _, r in register.iterrows():
        if re.search(r"\bdirect (measure|evidence)\b", r["what_it_measures"] + " " + r["why_relevant_to_succession"], re.I):
            raise AssertionError(f"{r['proxy_name']} is described as direct evidence")
        if "R17" not in r["limitations"]:
            raise AssertionError(f"{r['proxy_name']} does not reference risk R17")
    return register


# --------------------------------------------------------------------------- methods note
def write_notes(ontario, cfib):
    counts = ontario["value_status"].value_counts()
    group_rows = ontario["characteristic_group"].value_counts()
    group_labels = ontario.groupby("characteristic_group")["business_characteristic"].nunique()
    n_caution = int(ontario["caution"].sum())
    n_d = int((ontario["quality_flag"] == "D").sum())
    n_zero = int((ontario["value"] == 0).sum())

    def group_line(name):
        return f"- `{name}`: {int(group_labels[name])} characteristics, {int(group_rows[name]):,} rows"

    notes = f"""# Week 6 - Succession Benchmark Table and Proxy Register

## Purpose and scope

This layer keeps Ontario Statistics Canada succession survey estimates and Canadian Federation of Independent Business (CFIB) national survey evidence separate from Niagara-specific observations. Ontario and Canada values are benchmarks, not measured Niagara rates. The two benchmark tables are never merged.

## Reproducibility

Run `python src/build_succession_benchmarks.py`. The script reads the four cleaned Ontario StatCan tables, the structured 13-row CFIB table and the sector and size crosswalks. It does not edit `data/raw/`. It stops with an error if a check fails.

## Ontario StatCan benchmark (`benchmark_ontario_succession.csv`)

All {len(ontario):,} source rows are retained (476 + 476 + 1,360 + 1,020), for tables 33-10-1196 to 33-10-1199, Ontario, reference year 2026. Values are percentages of surveyed businesses.

**How a row is identified.** `business_characteristic` says which businesses; `measure` is the question (in tables 1198 and 1199 it also names the consideration or scenario); `category` is the response and timeline (1196, 1197), the level of importance (1198) or the likelihood (1199). The script checks that no two rows share all four labels.

**Groups of business characteristics** (`characteristic_group`):

{group_line("sector")}
{group_line("size")}
{group_line("business age")}
{group_line("ownership")}
{group_line("other")}

The group comes from the start of the characteristic label, never from a word fragment. `sector` includes the all-industries total, which is coded `ALL`.

**Overlapping categories must not be added together.** Ownership categories are not mutually exclusive (a business can be woman-owned and immigrant-owned), the visible-minority groups sit inside "all visible minorities", the non-profit sub-types sit inside "Non-profit organizations", and the timeline answers in table 1196 sit inside the "Yes" answer. Each total or parent row is kept next to its parts; none of them is a sum of the others.

**Sector codes.** `naics_sector_code` is filled only for sector rows: the 16 sectors in the StatCan tables (not 22, 55, 61, 91) through the sector crosswalk, and `ALL` for the all-industries total. It is empty for size, ownership, business age and other rows.

**Size groups.** The four source groups (1 to 4, 5 to 19, 20 to 99, 100 or more employees) cannot be rolled into the standard size bands. They carry `size_band = not_comparable` from the size crosswalk, with the original name in `size_band_detail`. All other rows have `size_band = no_size_band`.

**Missing values.** Every row is kept. Missing values stay empty; they are never imputed or turned into zero.

| value_status | rows | meaning |
|---|---|---|
| `ok` | {int(counts.get("ok", 0)):,} | published value |
| `suppressed` | {int(counts.get("suppressed", 0)):,} | StatCan quality letter `F`: too unreliable to be published |
| `not_available` | {int(counts.get("not_available", 0)):,} | symbol `..`: not available for the reference period |

The original letter or symbol is kept in `quality_flag`. {n_zero:,} values are published zeros (quality letter `A`), not missing values.

**Caution flag.** `caution = True` where `quality_flag` is `E` (StatCan: use with caution). This is {n_caution:,} rows. `D` (acceptable, {n_d:,} rows) is kept visible in `quality_flag` but is not flagged. This rule is to be confirmed with the layer-specification author. An `E` value is published and not suppressed, but it should not be quoted as a precise estimate.

**Owner-age evidence.** The row "Majority ownership, person aged 65 or older" is a characteristic of Ontario businesses in a survey. It sits in the `ownership` group, is a benchmark only, and is not evidence about Niagara business owners.

## CFIB benchmark (`benchmark_canada_cfib.csv`)

All {len(cfib)} CFIB rows are retained, with `population`, `source_page` and `notes` on every row. The evidence is from Canada in 2022, not Niagara or Ontario. Exit-method answers are not mutually exclusive and must not be summed to 100 percent. An intention to exit does not indicate a confirmed transfer or succession outcome.

## Proxy register (`proxy_register.csv`)

The register documents the ten proxies in the Week 6 specification (section 6), with the same evidence types: `proxy` (business age, micro-business share, sector, NEI turnover), `context` (population 65+, population 55-64, self-employment) and `benchmark_not_niagara` (Ontario intention, Ontario exit rate, CFIB gaps). The `table` column names the table in the data layer that holds each proxy.

## Check against the risk register

The register text was checked against R03, R04, R07, R17 and R19 in `RISK_REGISTER.md`. No proxy is described as direct evidence of succession risk, and the script stops if a proxy lacks a reference to R17.

- R03: business exits and inventory changes do not say why a business closed; the exit-rate and NEI turnover proxies say so.
- R04: CFIB is national, not Niagara; the CFIB rows are labelled `benchmark_not_niagara`.
- R07: self-employment is not business ownership.
- R17: every proxy states what it is not.
- R19: population age is not business-owner age.

## Limitations and decisions to confirm

1. There is no direct Niagara succession variable or Niagara business-owner age in this layer.
2. NEI inventory turnover is an indirect inventory-change signal, not a closure rate or succession measure.
3. Ontario survey results and national CFIB evidence must not be presented as Niagara rates. Scenario estimates that apply them to Niagara counts belong in later deliverables (4.5 and 4.7).
4. The `E` caution rule is described above; whether `D` is also flagged is to be confirmed.
5. NEI licensing and redistribution permission remain unresolved; do not redistribute NEI source records until licensing is confirmed.
6. Small-cell modelling rules remain open in the draft specification.

## Validation

The builder checks the row count of each StatCan input and the 3,332-row total, the 13-row CFIB total, that `F` and `..` stay missing and that nothing else is missing, that no two rows share the same labels, that every sector row has its code and no other row has one, that the four size groups carry the crosswalk band, that the owner-age row is not filed under business age, and that the proxy register has the ten proxies with the specified evidence types.
"""
    (NOTES_DIR / "succession_benchmark_notes.md").write_text(notes, encoding="utf-8")


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    NOTES_DIR.mkdir(parents=True, exist_ok=True)

    sector_map = build_sector_map()
    size_map = build_size_map()
    ontario = build_ontario_benchmark(sector_map, size_map)
    cfib = build_cfib_benchmark()
    proxies = build_proxy_register()

    ontario.to_csv(OUTPUT_DIR / "benchmark_ontario_succession.csv", index=False)
    cfib.to_csv(OUTPUT_DIR / "benchmark_canada_cfib.csv", index=False)
    proxies.to_csv(OUTPUT_DIR / "proxy_register.csv", index=False)
    write_notes(ontario, cfib)

    print("Succession benchmark build complete.")
    print(f"Ontario StatCan rows: {len(ontario):,}")
    print(f"Canada CFIB rows: {len(cfib):,}")
    print(f"Proxy register rows: {len(proxies):,}")
    print(f"Methods note: {NOTES_DIR / 'succession_benchmark_notes.md'}")
    print("\nOntario value-status counts:")
    print(ontario["value_status"].value_counts(dropna=False).to_string())
    print("\nOntario quality-flag counts:")
    print(ontario["quality_flag"].replace("", "(blank)").value_counts(dropna=False).to_string())
    print(f"\nCaution rows (quality flag E): {int(ontario['caution'].sum()):,}")
    print("\nRows and characteristics by group:")
    print(ontario.groupby("characteristic_group").agg(
        rows=("value", "size"), characteristics=("business_characteristic", "nunique")).to_string())
    print(f"\nSector codes filled: {ontario['naics_sector_code'].replace('', pd.NA).notna().sum():,} rows; "
          f"blank: {(ontario['naics_sector_code'] == '').sum():,} rows")
    print(f"Size groups with size_band_detail: {(ontario['size_band_detail'] != '').sum():,} rows")


if __name__ == "__main__":
    main()