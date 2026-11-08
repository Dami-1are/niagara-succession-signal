"""
IG01: Niagara at a Glance
Builds a one-page infographic and its complete plotted-data CSV.
All displayed figures are read from the processed data layer.
"""

import re
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

from visual_style import (
    PALETTE,
    load_layer,
    save_figure,
    new_figure,
    add_header,
    add_footer,
)


EVIDENCE = "observed_niagara"

CBC_SOURCE = "Statistics Canada 33-10-1176-01"
NEI_SOURCE = "Niagara Employment Inventory"

CBC_PERIOD = "January 2026"
NEI_PERIOD = "2025"


def require_columns(df, columns, filename):
    missing = [column for column in columns if column not in df.columns]
    if missing:
        raise ValueError(
            f"{filename} is missing required columns: {missing}"
        )


def to_number(series):
    return pd.to_numeric(series, errors="coerce").fillna(0)


def size_band_key(value):
    """Normalize size-band labels to their numeric endpoints."""
    numbers = re.findall(r"\d+", str(value))
    return tuple(numbers[:2])


def build():
    # ---------------------------------------------------------
    # 1. Load source data
    # ---------------------------------------------------------
    reconciliation = load_layer("core_reconciliation_summary.csv")
    core = load_layer("core_municipality_sector.csv")
    cbc = load_layer("cbc_municipality_sector.csv")

    require_columns(
        reconciliation,
        [
            "summary_type",
            "geography_level",
            "geography",
            "ref_period",
            "nei_count",
            "nei_count_no_size_band",
            "cbc_count",
        ],
        "core_reconciliation_summary.csv",
    )

    require_columns(
        core,
        [
            "geography_level",
            "geography",
            "naics_sector_label",
            "cbc_count",
        ],
        "core_municipality_sector.csv",
    )

    require_columns(
        cbc,
        [
            "geography_level",
            "geography",
            "size_band",
            "measure",
            "value",
            "value_status",
        ],
        "cbc_municipality_sector.csv",
    )

    # ---------------------------------------------------------
    # 2. Separate CBC and NEI totals
    # ---------------------------------------------------------
    overall = reconciliation[
        (reconciliation["summary_type"] == "overall")
        & (reconciliation["geography_level"] == "niagara_cd")
        & (reconciliation["geography"] == "Niagara")
    ].copy()

    if len(overall) != 1:
        raise ValueError(
            "Expected exactly one overall Niagara reconciliation row; "
            f"found {len(overall)}."
        )

    overall_row = overall.iloc[0]

    cbc_total = int(float(overall_row["cbc_count"]))

    # NEI total includes businesses with and without a size band.
    nei_total = int(
        float(overall_row["nei_count"])
        + float(overall_row["nei_count_no_size_band"])
    )

    # ---------------------------------------------------------
    # 3. Municipality counts and sector counts
    # ---------------------------------------------------------
    municipality_data = core[
        core["geography_level"] == "municipality"
    ].copy()

    municipality_data["cbc_count"] = to_number(
        municipality_data["cbc_count"]
    )

    municipality_counts = (
        municipality_data.groupby("geography")["cbc_count"]
        .sum()
        .sort_values(ascending=True)
    )

    municipality_total = int(municipality_counts.sum())

    if municipality_total != cbc_total:
        raise ValueError(
            "Municipality reconciliation failed: "
            f"municipality sum = {municipality_total:,}, "
            f"CBC total = {cbc_total:,}."
        )

    if len(municipality_counts) != 12:
        raise ValueError(
            "Expected 12 Niagara municipalities; "
            f"found {len(municipality_counts)}."
        )

    sector_counts = (
        municipality_data.groupby("naics_sector_label")["cbc_count"]
        .sum()
        .sort_values(ascending=False)
        .head(4)
        .sort_values(ascending=True)
    )

    # ---------------------------------------------------------
    # 4. CBC employee-size bands
    # ---------------------------------------------------------
    size_data = cbc[
        (cbc["geography_level"] == "municipality")
        & (cbc["measure"] == "business_count")
        & (cbc["value_status"] == "ok")
    ].copy()

    size_data["value"] = to_number(size_data["value"])

    size_summary = (
        size_data.groupby("size_band")["value"]
        .sum()
    )

    size_1_to_4 = 0
    size_5_to_99 = 0

    for band, value in size_summary.items():
        key = size_band_key(band)

        if key == ("1", "4"):
            size_1_to_4 = int(value)
        elif key == ("5", "99"):
            size_5_to_99 = int(value)

    if size_1_to_4 == 0 or size_5_to_99 == 0:
        raise ValueError(
            "Could not identify both CBC size bands (1-4 and 5-99). "
            f"Available bands: {list(size_summary.index)}"
        )

    if size_1_to_4 + size_5_to_99 > cbc_total:
        raise ValueError(
            "The two size-band counts exceed the CBC total."
        )

    # Calculate shares using the CBC employer-business denominator.
    size_1_to_4_pct = size_1_to_4 / cbc_total * 100
    size_5_to_99_pct = size_5_to_99 / cbc_total * 100

    # ---------------------------------------------------------
    # 5. Build complete plotted-data CSV
    # Every number displayed in the infographic is recorded.
    # ---------------------------------------------------------
    records = []

    def add_record(panel, metric, label, count, denominator,
                   period, source):
        share = (
            count / denominator * 100
            if denominator is not None and denominator > 0
            else None
        )

        records.append({
            "panel": panel,
            "metric": metric,
            "label": label,
            "count": int(count),
            "share_pct": round(share, 1) if share is not None else None,
            "denominator": (
                int(denominator) if denominator is not None else None
            ),
            "reference_period": period,
            "source": source,
            "evidence_label": EVIDENCE,
        })

    add_record(
        "Source totals",
        "CBC employer businesses",
        "CBC employer businesses",
        cbc_total,
        None,
        CBC_PERIOD,
        CBC_SOURCE,
    )

    add_record(
        "Source totals",
        "NEI operating businesses",
        "NEI operating businesses",
        nei_total,
        None,
        NEI_PERIOD,
        NEI_SOURCE,
    )

    add_record(
        "Employee size",
        "1-4 employees",
        "1-4 employees",
        size_1_to_4,
        cbc_total,
        CBC_PERIOD,
        CBC_SOURCE,
    )

    add_record(
        "Employee size",
        "5-99 employees",
        "5-99 employees",
        size_5_to_99,
        cbc_total,
        CBC_PERIOD,
        CBC_SOURCE,
    )

    for municipality, count in municipality_counts.items():
        add_record(
            "Municipalities",
            "CBC employer businesses",
            municipality,
            count,
            cbc_total,
            CBC_PERIOD,
            CBC_SOURCE,
        )

    for sector, count in sector_counts.items():
        add_record(
            "Leading sectors",
            "CBC employer businesses",
            sector,
            count,
            cbc_total,
            CBC_PERIOD,
            CBC_SOURCE,
        )

    plotted_data = pd.DataFrame(records)

    # 2 totals + 2 size bands + 12 municipalities + 4 sectors.
    if len(plotted_data) != 20:
        raise ValueError(
            f"Expected 20 plotted-data records; found {len(plotted_data)}."
        )

    # ---------------------------------------------------------
    # 6. Create infographic
    # ---------------------------------------------------------
    fig = new_figure(kind="infographic")

    add_header(
        fig,
        "Niagara at a Glance",
        "Niagara Census Division | CBC: January 2026 | "
        "NEI: 2025 | Counts are from separate sources",
    )

    gs = fig.add_gridspec(
        3,
        2,
        left=0.30,
        right=0.92,
        top=0.82,
        bottom=0.22,
        height_ratios=[1.05, 2.5, 1.35],
        hspace=0.9,
        wspace=0.35,
    )

    ax_totals = fig.add_subplot(gs[0, 0])
    ax_size = fig.add_subplot(gs[0, 1])
    ax_municipalities = fig.add_subplot(gs[1, :])
    ax_sectors = fig.add_subplot(gs[2, :])

    # Panel 1: Separate source totals.
    ax_totals.set_title(
        "1. Two sources, two counts",
        fontsize=10,
        fontweight="bold",
        loc="left",
    )

    total_bars = ax_totals.bar(
        [
            "CBC, Jan 2026\nBusinesses\nwith employees",
            "NEI, 2025\nBusinesses\noperating",
        ],
        [cbc_total, nei_total],
        color=[PALETTE["niagara"], PALETTE["proxy"]],
        width=0.58,
    )

    ax_totals.bar_label(
        total_bars,
        labels=[f"{cbc_total:,}", f"{nei_total:,}"],
        padding=3,
        fontsize=9,
        fontweight="bold",
    )

    ax_totals.set_ylim(0, max(cbc_total, nei_total) * 1.2)
    ax_totals.set_ylabel("Businesses", fontsize=8)
    ax_totals.tick_params(axis="both", labelsize=7)
    ax_totals.spines[["top", "right"]].set_visible(False)

    # Panel 2: Employee-size bands.
    ax_size.set_title(
        "2. CBC employer size",
        fontsize=10,
        fontweight="bold",
        loc="left",
    )

    size_labels = ["5-99 employees", "1-4 employees"]
    size_values = [size_5_to_99_pct, size_1_to_4_pct]
    size_counts = [size_5_to_99, size_1_to_4]

    size_bars = ax_size.barh(
        size_labels,
        size_values,
        color=[PALETTE["niagara_alt"], PALETTE["niagara"]],
        height=0.55,
    )

    for bar, pct, count in zip(
        size_bars, size_values, size_counts
    ):
        ax_size.text(
            pct + 1,
            bar.get_y() + bar.get_height() / 2,
            f"{pct:.1f}% ({count:,})",
            va="center",
            fontsize=8,
            fontweight="bold",
        )

    ax_size.set_xlim(0, max(size_values) * 1.65)
    ax_size.set_xlabel(
        "Share of CBC employer businesses\n"
        "Remainder have 100+ employees",
        fontsize=7,
    )
    ax_size.tick_params(axis="both", labelsize=8)
    ax_size.spines[["top", "right"]].set_visible(False)

    # Panel 3: Municipality distribution.
    ax_municipalities.set_title(
        "3. Where CBC employer businesses are located",
        fontsize=10,
        fontweight="bold",
        loc="left",
    )

    muni_values = municipality_counts.values
    muni_labels = municipality_counts.index
    muni_bars = ax_municipalities.barh(
        muni_labels,
        muni_values,
        color=PALETTE["niagara"],
        height=0.68,
    )

    for bar, count in zip(muni_bars, muni_values):
        pct = count / cbc_total * 100
        ax_municipalities.text(
            count + cbc_total * 0.006,
            bar.get_y() + bar.get_height() / 2,
            f"{count:,.0f} ({pct:.1f}%)",
            va="center",
            fontsize=7,
        )

    ax_municipalities.set_xlim(0, max(muni_values) * 1.35)
    ax_municipalities.set_xlabel(
        f"CBC employer businesses | {CBC_PERIOD}",
        fontsize=8,
    )
    ax_municipalities.tick_params(axis="y", labelsize=7)
    ax_municipalities.tick_params(axis="x", labelsize=7)
    ax_municipalities.spines[["top", "right"]].set_visible(False)

    # Panel 4: Four leading sectors.
    ax_sectors.set_title(
        "4. What businesses do: four largest CBC sectors",
        fontsize=10,
        fontweight="bold",
        loc="left",
    )

    sector_values = sector_counts.values
    sector_labels = sector_counts.index

    sector_bars = ax_sectors.barh(
        sector_labels,
        sector_values,
        color=PALETTE["context"],
        height=0.58,
    )

    for bar, count in zip(sector_bars, sector_values):
        pct = count / cbc_total * 100
        ax_sectors.text(
            count + cbc_total * 0.006,
            bar.get_y() + bar.get_height() / 2,
            f"{count:,.0f} ({pct:.1f}%)",
            va="center",
            fontsize=7,
        )

    ax_sectors.set_xlim(0, max(sector_values) * 1.4)
    ax_sectors.set_xlabel(
        f"CBC employer businesses | {CBC_PERIOD}",
        fontsize=8,
    )
    ax_sectors.tick_params(axis="y", labelsize=7)
    ax_sectors.tick_params(axis="x", labelsize=7)
    ax_sectors.spines[["top", "right"]].set_visible(False)

    # Bottom caveat: wrapped with explicit line breaks so it stays on the page.
    fig.text(
        0.10,
        0.155,
        "WHAT THIS DOES NOT SHOW",
        fontsize=8,
        fontweight="bold",
        color=PALETTE["text"],
    )

    fig.text(
        0.10,
        0.145,
        "No Niagara succession data exists yet. No business-owner age data. "
        "No reasons for business closures.\n"
        "Municipal business entry and exit data are not available here; "
        "NEI turnover is a proxy.",
        fontsize=7.5,
        color=PALETTE["muted"],
        va="top",
        linespacing=1.4,
    )

    add_footer(
        fig,
        f"{CBC_SOURCE}; {NEI_SOURCE}. "
        "Geography: Niagara Census Division and its municipalities.",
        "CBC and NEI counts describe different source populations. "
        "They must not be added, averaged or subtracted.",
        evidence_label=EVIDENCE,
    )

    # ---------------------------------------------------------
    # 7. Save PNG, PDF and plotted-data CSV
    # ---------------------------------------------------------
    save_figure(
        fig,
        "IG01",
        "niagara_at_a_glance",
        plotted_data,
    )

    plt.close(fig)

    print("IG01 built successfully.")
    print(f"CBC total: {cbc_total:,}")
    print(f"NEI total: {nei_total:,}")
    print(f"Municipality total: {municipality_total:,}")
    print(f"Plotted-data records: {len(plotted_data)}")


if __name__ == "__main__":
    build()