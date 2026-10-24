"""Build Week 6 census context tables. Run from anywhere: python src/build_census_context.py"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
AGE_IN = ROOT / "data/interim/census_age_niagara_cleaned.csv"
AGE_OUT = ROOT / "data/processed/layer/context_census_age_municipality.csv"

AGE = "Age (in single years), average age and median age (128)"
TOT = "Gender (3a):Total - Gender[1]"
CY = "Census year (2)"
NOTE = "Population age is not business-owner age. Self-employment is not business ownership."
SRC = "Statistics Canada Census; data/interim/census_age_niagara_cleaned.csv"


def single_year(label):
    if label.isdigit():
        return int(label)
    return {"Under 1 year": 0, "100 years and over": 100}.get(label)


def make_row(geo, year, measure, value, unit):
    return {
        "geography_level": "niagara_cd" if geo == "Niagara" else "municipality",
        "geography": geo, "year": int(year),
        "naics_sector_code": "ALL", "naics_sector_label": "All sectors",   # age table has no sector split
        "measure": measure,
        "value": value, "unit": unit,
        "value_status": "ok" if pd.notna(value) else "not_available",
        "quality_flag": "",   # the Niagara census subset has no status symbols (cleaning report, section 6)
        "evidence_type": "context", "source": SRC, "not_owner_age_note": NOTE,
    }


def build_age_table():
    df = pd.read_csv(AGE_IN)
    df[AGE] = df[AGE].str.strip()
    rows, wide = [], {}
    for (geo, year), g in df.groupby(["GEO", CY]):
        g = g.set_index(AGE)
        ages = pd.Series({l: single_year(l) for l in g.index if single_year(l) is not None})
        assert len(ages) == 101, (geo, year, len(ages))
        single = g.loc[ages.index, TOT]
        total = g.loc["Total - Age", TOT]
        p65 = g.loc["65 years and over", TOT]
        p5564 = single[ages[(ages >= 55) & (ages <= 64)].index].sum(min_count=1)
        median = g.loc["Median age", TOT]
        if geo == "Niagara":
            assert round(single.sum() - total) == {2016: -25, 2021: 30}[int(year)]
        vals = {
            "total_population": (total, "persons"),
            "population_65_plus": (p65, "persons"),
            "share_65_plus": (100 * p65 / total, "percent"),
            "population_55_64": (p5564, "persons"),
            "share_55_64": (100 * p5564 / total, "percent"),
            "median_age": (median, "years"),
        }
        for m, (v, u) in vals.items():
            rows.append(make_row(geo, year, m, round(v, 2) if pd.notna(v) else v, u))
            wide[(geo, int(year), m)] = v
    # change 2016 -> 2021 (stored on year 2021)
    for geo in sorted({k[0] for k in wide}):
        for m, name, unit in [("share_65_plus", "change_share_65_plus_pp", "percent"),
                              ("share_55_64", "change_share_55_64_pp", "percent"),
                              ("median_age", "change_median_age_years", "years")]:
            v = wide[(geo, 2021, m)] - wide[(geo, 2016, m)]
            rows.append(make_row(geo, 2021, name, round(v, 2), unit))
    out = pd.DataFrame(rows)
    assert out["geography"].nunique() == 13 and set(out["year"]) == {2016, 2021}
    n = out[(out.geography == "Niagara") & (out.year == 2021) & (out.measure == "share_65_plus")]
    assert round(n["value"].iloc[0], 1) == 23.3
    return out

SE_IN = ROOT / "data/interim/census_self_employment_niagara_cleaned.csv"
SE_OUT = ROOT / "data/processed/layer/context_selfemployment_niagara.csv"
CROSSWALK = ROOT / "data/processed/layer/crosswalk_naics_sector.csv"
IND = "Industry - Groups - North American Industry Classification System (NAICS) 2017 (428A)"
SE_AGE = "Age (15A)"
AGE_GROUPS = ["15 to 19 years", "20 to 24 years", "25 to 29 years", "30 to 34 years",
              "35 to 44 years", "45 to 54 years", "55 to 64 years", "65 to 74 years",
              "75 years and over"]
SECTORS = ["11", "21", "22", "23", "31-33", "41", "44-45", "48-49", "51", "52", "53",
           "54", "55", "56", "61", "62", "71", "72", "81", "91"]
SE_SRC = ("Statistics Canada Census 2021 (25% sample); labour force status: Employed; "
          "data/interim/census_self_employment_niagara_cleaned.csv")
SE_MEASURE = "self_employed_excl_unpaid_family_workers"

def se_row(code, label, age, value, rollup):
    gap = rollup - value if pd.notna(rollup) and pd.notna(value) else float("nan")
    return {
        "geography_level": "niagara_cd", "geography": "Niagara", "year": 2021,
        "naics_sector_code": code, "naics_sector_label": label, "age_group": age,
        "measure": SE_MEASURE, "value": value, "unit": "persons",
        "value_status": "ok" if pd.notna(value) else "not_available",
        "quality_flag": "", "rollup_check_value": rollup,
        "rollup_minus_published": gap, "evidence_type": "context",
        "source": SE_SRC, "not_owner_age_note": NOTE,
    }


def build_selfemployment_table():
    cw = pd.read_csv(CROSSWALK, dtype=str)
    cw = cw[cw["source"] == "Census self-employment"].copy()
    cw["source_label"] = cw["source_label"].str.strip()
    label_to_code = dict(zip(cw["source_label"], cw["naics_sector_code"]))
    code_to_label = dict(zip(cw["naics_sector_code"], cw["naics_sector_label"].str.strip()))

    df = pd.read_csv(SE_IN)
    df[IND] = df[IND].str.strip()
    unmapped = sorted(set(df[IND]) - set(label_to_code))   # whole file, so every unmappable label is reported
    df[SE_AGE] = df[SE_AGE].str.strip()
    # class_worker_id 6 = self-employed EXCLUDING unpaid family workers (id 5 includes them)
    s = df[(df["class_worker_id"] == 6) & (df["Gender (3)"] == "Total - Gender")
           & (df["Labour force status (3)"] == "Employed")
           & (df["REF_DATE"] == 2021) & (df["GEO"] == "Niagara")].copy()

    s["code"] = s[IND].str.extract(r"^(\d+(?:-\d+)?)")[0]
    s = s[s[SE_AGE].isin(AGE_GROUPS)]
    assert s[SE_AGE].nunique() == 9, "an age group is missing"

    # value = published sector x age cell (one level, so nothing is double counted)
    pub = s[s["code"].isin(SECTORS)].set_index(["code", SE_AGE])["VALUE"]
    assert not pub.index.duplicated().any()

    # check column = roll-up of the 4-digit industry groups through the crosswalk
    detail = s[s["code"].str.len() == 4].copy()
    detail["sector"] = detail[IND].map(label_to_code)
    assert detail["sector"].notna().all(), "4-digit industry without a sector"
    assert not detail.duplicated([IND, SE_AGE]).any()
    rolled = detail.groupby(["sector", SE_AGE])["VALUE"].sum()

    nan = float("nan")
    rows = [se_row(sec, code_to_label.get(sec), age,
                   pub.get((sec, age), nan), rolled.get((sec, age), nan))
            for sec in SECTORS for age in AGE_GROUPS]
    all_pub = s[s[IND] == "All industries"].set_index(SE_AGE)["VALUE"]
    all_roll = detail.groupby(SE_AGE)["VALUE"].sum()
    rows += [se_row("ALL", "All industries", age, all_pub.get(age, nan), all_roll.get(age, nan))
             for age in AGE_GROUPS]
    out = pd.DataFrame(rows)

    sec_rows = out[out.naics_sector_code != "ALL"]
    print("published sector x age cells:", int(sec_rows.value.notna().sum()), "of", len(sec_rows))
    print("not_available cells:", int((sec_rows.value_status == "not_available").sum()))
    print("sum of published sector cells:", sec_rows.value.sum(),
          "| published All industries:", out[out.naics_sector_code == "ALL"].value.sum())
    print("sectors with every age group missing:",
          sorted(sec_rows.groupby("naics_sector_code").value.apply(lambda x: x.isna().all()).loc[lambda x: x].index))
    print("unmapped industry labels:", unmapped)
    return out


if __name__ == "__main__":
    age = build_age_table()
    AGE_OUT.parent.mkdir(parents=True, exist_ok=True)
    age.to_csv(AGE_OUT, index=False)
    print("wrote", AGE_OUT.relative_to(ROOT), age.shape)
    se = build_selfemployment_table()
    se.to_csv(SE_OUT, index=False)
    print("wrote", SE_OUT.relative_to(ROOT), se.shape)
