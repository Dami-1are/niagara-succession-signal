

"""G05: Availability and quality of Ontario succession benchmark records."""

import pandas as pd

from visual_style import (
    PALETTE,
    load_layer,
    new_figure,
    add_header,
    add_footer,
    save_figure,
)


def build():
    df = load_layer("benchmark_ontario_succession")

    # Confirm the four Statistics Canada tables.
    expected_tables = [
        "33-10-1196-01",
        "33-10-1197-01",
        "33-10-1198-01",
        "33-10-1199-01",
    ]

    table_ids = sorted(df["table_id"].dropna().unique())

    if table_ids != expected_tables:
        raise ValueError(
            f"Unexpected benchmark tables: {table_ids}"
        )

    total_records = len(df)

    # --------------------------------------------------
    # 1. Value availability
    # --------------------------------------------------

    status_order = [
        "ok",
        "suppressed",
        "not_available",
    ]

    status_labels = {
        "ok": "Available",
        "suppressed": "Suppressed",
        "not_available": "Not available",
    }

    availability = (
        df["value_status"]
        .value_counts()
        .reindex(status_order, fill_value=0)
        .rename_axis("status")
        .reset_index(name="record_count")
    )

    availability["display_label"] = (
        availability["status"].map(status_labels)
    )

    availability["measure_type"] = "Value availability"

    availability["share_percent"] = (
        availability["record_count"] / total_records * 100
    )

    non_ok_count = int(
        availability.loc[
            availability["status"] != "ok",
            "record_count",
        ].sum()
    )

    non_ok_share = (
        non_ok_count / total_records * 100
    )

    # --------------------------------------------------
    # 2. Quality flags
    # --------------------------------------------------

    quality_order = [
        "A",
        "B",
        "C",
        "D",
        "E",
        "F",
        "..",
    ]

    quality = (
        df["quality_flag"]
        .fillna("Missing")
        .astype(str)
        .value_counts()
        .reindex(quality_order, fill_value=0)
        .rename_axis("quality_flag")
        .reset_index(name="record_count")
    )

    quality["display_label"] = quality["quality_flag"]
    quality["measure_type"] = "Quality flag"

    quality["share_percent"] = (
        quality["record_count"] / total_records * 100
    )

    # --------------------------------------------------
    # 3. Prepare plotted-data export
    # --------------------------------------------------

    plotted_df = pd.concat(
        [
            availability[
                [
                    "measure_type",
                    "display_label",
                    "record_count",
                    "share_percent",
                ]
            ],
            quality[
                [
                    "measure_type",
                    "display_label",
                    "record_count",
                    "share_percent",
                ]
            ],
        ],
        ignore_index=True,
    )

    # --------------------------------------------------
    # 4. Create figure
    # --------------------------------------------------

    fig = new_figure("graph")

    add_header(
        fig,
        "How reliable are the Ontario benchmark records?",
        (
            "Statistics Canada tables 33-10-1196-01 to 33-10-1199-01"
            f" | Ontario benchmark | {total_records:,} records"
        ),
    )

    # --------------------------------------------------
    # Panel A: Value availability
    # --------------------------------------------------

    ax1 = fig.add_axes([0.18, 0.62, 0.72, 0.19])

    availability_plot = plotted_df[
        plotted_df["measure_type"] == "Value availability"
    ]

    availability_colors = [
        PALETTE["benchmark"],
        PALETTE["grey_out"],
        PALETTE["grey_out"],
    ]

    bars1 = ax1.barh(
        availability_plot["display_label"],
        availability_plot["record_count"],
        color=availability_colors,
    )

    for bar, value in zip(
        bars1,
        availability_plot["record_count"],
    ):
        ax1.text(
            value + 15,
            bar.get_y() + bar.get_height() / 2,
            f"{value:,}",
            va="center",
            fontsize=9,
        )

    ax1.set_title(
        f"Value availability | {non_ok_share:.1f}% suppressed or unavailable",
        loc="left",
        fontsize=11,
    )

    ax1.set_xlabel("Number of records")
    ax1.set_xlim(left=0, right=2600)

    ax1.grid(
        axis="x",
        alpha=0.2,
    )

    ax1.set_axisbelow(True)

    # --------------------------------------------------
    # Panel B: Quality flags
    # --------------------------------------------------

    ax2 = fig.add_axes([0.18, 0.25, 0.72, 0.23])

    quality_plot = plotted_df[
        plotted_df["measure_type"] == "Quality flag"
    ].copy()

    quality_colors = [
        (
            PALETTE["benchmark"]
            if flag in ["A", "B", "C", "D", "E"]
            else PALETTE["grey_out"]
        )
        for flag in quality_plot["display_label"]
    ]

    bars2 = ax2.bar(
        quality_plot["display_label"],
        quality_plot["record_count"],
        color=quality_colors,
    )

    for bar, value in zip(
        bars2,
        quality_plot["record_count"],
    ):
                ax2.text(
            bar.get_x() + bar.get_width() / 2,
            value + 12,
            f"{value:,}",
            ha="center",
            fontsize=8,
        )

    ax2.set_title(
        "Quality flags recorded in the source (F and .. shown separately)",
        loc="left",
        fontsize=11,
    )

    ax2.set_xlabel("Quality flag")
    ax2.set_ylabel("Number of records")

    ax2.set_ylim(
        bottom=0,
        top=1050,
    )

    ax2.grid(
        axis="y",
        alpha=0.2,
    )

    ax2.set_axisbelow(True)

    ax2.text(
        0.0, -0.42,
        "A Excellent | B Very good | C Good | D Acceptable | E Use with caution\n"
        "F Too unreliable to be published | .. Not available",
        transform=ax2.transAxes,
        fontsize=8,
        va="top",
    )

    # --------------------------------------------------
    # 5. Source and limitations
    # --------------------------------------------------

    add_footer(
        fig,
        (
            "benchmark_ontario_succession.csv: "
            "table_id, value_status, quality_flag. "
            "Flag meanings: SUCCESSION_DATA_AUDIT.md."
        ),
        (
            "Ontario benchmark only; not a Niagara estimate. "
            "Suppressed and unavailable values are not zero."
        ),
        evidence_label="benchmark_not_niagara",
    )
    
    # --------------------------------------------------
    # 6. Save PNG, PDF and plotted-data CSV
    # --------------------------------------------------

    save_figure(
        fig,
        "G05",
        "benchmark_reliability",
        plotted_df,
    )


if __name__ == "__main__":
    build()
