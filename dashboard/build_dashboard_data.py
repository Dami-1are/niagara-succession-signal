#!/usr/bin/env python3
"""
Build aggregate dashboard dataset and embed it into dashboard/niagara_dashboard.html.
Strictly aggregate level only; keeps NEI and CBC separate; never edits layer files.
"""

from pathlib import Path
import json
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parent.parent
LAYER_DIR = REPO_ROOT / "data" / "processed" / "layer"
DASHBOARD_DIR = REPO_ROOT / "dashboard"
HTML_PATH = DASHBOARD_DIR / "niagara_dashboard.html"
JSON_OUT = DASHBOARD_DIR / "dashboard_data.json"


def main() -> None:
    core_path = LAYER_DIR / "core_municipality_sector.csv"
    df = pd.read_csv(core_path)
    muni_df = df[df["geography_level"] == "municipality"].copy()

    muni_df["nei_count"] = (
        muni_df["nei_count_sized"].fillna(0) + muni_df["nei_count_no_size_band"].fillna(0)
    ).round().astype(int)
    muni_df["cbc_count"] = muni_df["cbc_count"].round().astype("Int64")  # a missing record stays missing, not zero

    records = []
    for _, row in muni_df.iterrows():
        muni = str(row["geography"]).strip()
        sector = str(row["naics_sector_label"]).strip()
        code = str(row["naics_sector_code"]).strip()

        nei_val = int(row["nei_count"])
        records.append({
            "municipality": muni,
            "sector_code": code,
            "sector": sector,
            "source": "NEI",
            "source_full": "Consolidated NEI Opendata (Niagara Region)",
            "period": "2025",
            "count": nei_val,
            "small_cell": bool(nei_val < 10),
            "no_record": False,
            "evidence_label": "observed_niagara",
            "layer_file": "data/processed/layer/core_municipality_sector.csv",
            "columns": "geography_level (municipality), geography, naics_sector_label, nei_count_sized + nei_count_no_size_band",
        })

        cbc_missing = bool(pd.isna(row["cbc_count"]))
        cbc_val = None if cbc_missing else int(row["cbc_count"])
        records.append({
            "municipality": muni,
            "sector_code": code,
            "sector": sector,
            "source": "CBC",
            "source_full": "Canadian Business Counts (Statistics Canada Table 33-10-1176-01)",
            "period": "2026-01",
            "count": cbc_val,
            "small_cell": (not cbc_missing) and bool(cbc_val < 10),
            "no_record": cbc_missing,
            "evidence_label": "observed_niagara",
            "layer_file": "data/processed/layer/core_municipality_sector.csv",
            "columns": "geography_level (municipality), geography, naics_sector_label, cbc_count",
        })

    benchmarks = {
        "NEI": {
            "label": "Ontario benchmark, not a Niagara result",
            "note": "Statistics Canada Table 33-10-1196-01 (Q3 2026): 18.9% of surveyed Ontario businesses intend to sell/transfer ownership within 10 years (quality flag A). Not a Niagara count or succession rate.",
            "source_file": "data/processed/layer/benchmark_ontario_succession.csv",
            "period": "2026 Q3",
            "evidence_label": "benchmark_not_niagara",
        },
        "CBC": {
            "label": "Ontario benchmark, not a Niagara result",
            "note": "Statistics Canada Table 33-10-1196-01 (Q3 2026): 18.9% Ontario 10-year sale/transfer intention benchmark (quality flag A). Not a Niagara count or succession rate.",
            "source_file": "data/processed/layer/benchmark_ontario_succession.csv",
            "period": "2026 Q3",
            "evidence_label": "benchmark_not_niagara",
        },
    }

    municipalities = sorted(muni_df["geography"].dropna().astype(str).str.strip().unique().tolist())
    sectors = sorted(muni_df["naics_sector_label"].dropna().astype(str).str.strip().unique().tolist())

    payload = {
        "metadata": {
            "project": "Niagara Succession Signal - Deliverable 4.9",
            "totals_check": {
                "nei_municipality_total_2025": int(muni_df["nei_count"].sum()),
                "cbc_municipality_total_2026_01": int(muni_df["cbc_count"].sum()),
            },
            "municipalities": municipalities,
            "sectors": sectors,
            "benchmarks": benchmarks,
        },
        "records": records,
    }

    JSON_OUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    html_text = HTML_PATH.read_text(encoding="utf-8")
    start_marker = "const DASHBOARD_DATA = "
    end_marker = ";\n\n    function populateDropdowns()"
    start_idx = html_text.find(start_marker)
    end_idx = html_text.find(end_marker)
    if start_idx == -1 or end_idx == -1:
        raise RuntimeError("Could not locate DASHBOARD_DATA block in niagara_dashboard.html")

    json_str = json.dumps(payload, ensure_ascii=True)
    updated_html = (
        html_text[: start_idx + len(start_marker)]
        + json_str
        + html_text[end_idx:]
    )
    HTML_PATH.write_text(updated_html, encoding="utf-8")
    print(f"Wrote {JSON_OUT} and embedded {len(records)} aggregate records into {HTML_PATH}.")
    print(
        f"Verified totals -> NEI (2025): {payload['metadata']['totals_check']['nei_municipality_total_2025']}, "
        f"CBC (2026-01): {payload['metadata']['totals_check']['cbc_municipality_total_2026_01']}"
    )


if __name__ == "__main__":
    main()
