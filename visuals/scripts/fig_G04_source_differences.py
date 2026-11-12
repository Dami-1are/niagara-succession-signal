
"""G04: Differences between NEI and CBC municipality-sector counts."""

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
    # Load municipality-level data
    df = load_layer("core_municipality_sector")
    df = df[df["geography_level"] == "municipality"].copy()

    # --------------------------------------------------
    # PANEL A: Gap category counts
    # --------------------------------------------------

    order = [
        "similar",
        "cbc_much_higher",
        "small_count",
        "one_source_only",
        "nei_much_higher",
    ]

    labels = {
        "similar": "Similar",
        "cbc_much_higher": "CBC much higher",
        "small_count": "Small count",
        "one_source_only": "One source only",
        "nei_much_higher": "NEI much higher",
    }

    gap_counts = (
        df["gap_flag"]
        .value_counts()
        .reindex(order, fill_value=0)
        .rename_axis("gap_category")
        .reset_index(name="cell_count")
    )

    gap_counts["display_label"] = gap_counts["gap_category"].map(labels)

    gap_colours = [
        PALETTE["niagara"],
        PALETTE["niagara_alt"],
        PALETTE["grey_out"],
        PALETTE["benchmark"],
        PALETTE["niagara"],
    ]

    # --------------------------------------------------
    # PANEL B: NEI-to-CBC ratios by municipality
    # --------------------------------------------------

    ratio_df = df[
        ["geography", "ratio_nei_to_cbc"]
    ].copy()

    ratio_df["ratio_nei_to_cbc"] = pd.to_numeric(
        ratio_df["ratio_nei_to_cbc"],
        errors="coerce",
    )

    # Exclude missing and non-positive ratios
    ratio_df = ratio_df[
        ratio_df["ratio_nei_to_cbc"].notna()
        & (ratio_df["ratio_nei_to_cbc"] > 0)
    ].copy()

    # Calculate median and interquartile range
    ratio_summary = (
        ratio_df.groupby("geography")["ratio_nei_to_cbc"]
        .agg(
            median="median",
            q1=lambda x: x.quantile(0.25),
            q3=lambda x: x.quantile(0.75),
            available_cells="count",
        )
        .reset_index()
        .sort_values("geography")
        .reset_index(drop=True)
    )

    # --------------------------------------------------
    # Prepare plotted-data CSV
    # --------------------------------------------------

    gap_output = gap_counts.copy()
    gap_output["record_type"] = "gap_category"
    gap_output["municipality"] = pd.NA
    gap_output["median"] = pd.NA
    gap_output["q1"] = pd.NA
    gap_output["q3"] = pd.NA
    gap_output["available_cells"] = pd.NA

    ratio_output = ratio_summary.copy()
    ratio_output["record_type"] = "municipality_ratio_summary"

    ratio_output["gap_category"] = pd.NA
    ratio_output["cell_count"] = pd.NA
    ratio_output["display_label"] = pd.NA

    ratio_output = ratio_output.rename(
        columns={"geography": "municipality"}
    )

    plotted_df = pd.concat(
        [gap_output, ratio_output],
        ignore_index=True,
        sort=False,
    )

    # --------------------------------------------------
    # CREATE FIGURE
    # --------------------------------------------------

    fig = new_figure("graph")

    add_header(
        fig,
        "Where do NEI and CBC counts differ?",
        "Niagara municipalities | 245 municipality-sector cells | "
        "NEI 2025 and CBC January 2026",
    )

    # --------------------------------------------------
    # PANEL A: Horizontal bar chart
    # --------------------------------------------------

    ax1 = fig.add_axes([0.27, 0.65, 0.65, 0.18])

    bars = ax1.barh(
        gap_counts["display_label"],
        gap_counts["cell_count"],
        color=gap_colours,
        edgecolor="white",
    )

    for bar, value in zip(bars, gap_counts["cell_count"]):
        ax1.text(
            value + 1,
            bar.get_y() + bar.get_height() / 2,
            str(value),
            va="center",
            fontsize=8,
        )

    ax1.set_title(
        "A. Municipality-sector cells by gap category",
        loc="left",
        fontsize=9,
        weight="bold",
        pad=7,
    )

    ax1.set_xlabel(
        "Number of cells",
        fontsize=8,
        labelpad=5,
    )

    ax1.set_xlim(left=0)
    ax1.grid(axis="x", alpha=0.2)
    ax1.set_axisbelow(True)
    ax1.invert_yaxis()

    # --------------------------------------------------
    # PANEL B: Ratio distribution by municipality
    # --------------------------------------------------

    ax2 = fig.add_axes([0.27, 0.22, 0.65, 0.25])

    positions = list(range(len(ratio_summary)))

    medians = ratio_summary["median"].to_numpy()

    lower_errors = (
        medians - ratio_summary["q1"].to_numpy()
    )

    upper_errors = (
        ratio_summary["q3"].to_numpy() - medians
    )

    ax2.errorbar(
        medians,
        positions,
        xerr=[lower_errors, upper_errors],
        fmt="o",
        color=PALETTE["niagara"],
        ecolor=PALETTE["niagara_alt"],
        capsize=3,
        markersize=5,
    )

    # Reference line at equal NEI and CBC counts
    ax2.axvline(
        1.0,
        color=PALETTE["benchmark"],
        linestyle="--",
        linewidth=1.2,
    )

    ax2.set_title(
        "B. Median NEI-to-CBC ratio by municipality (cells with both sources)",
        loc="left",
        fontsize=9,
        weight="bold",
        pad=7,
    )

    ax2.set_yticks(positions)
    ax2.set_yticklabels(
        ratio_summary["geography"],
        fontsize=7,
    )

    ax2.set_xscale("log")
    ax2.set_xlim(0.04, 1.5)

    ax2.set_xlabel(
        "NEI-to-CBC ratio (log scale; 1.0 = equal)",
        fontsize=8,
        labelpad=5,
    )

    ax2.grid(axis="x", alpha=0.2)
    ax2.set_axisbelow(True)
    ax2.invert_yaxis()

    # Reference-line explanation outside the plotting area
    fig.text(
        0.92,
        0.485,
        "Dashed line = equal counts (1.0)",
        ha="right",
        fontsize=7,
        color=PALETTE["benchmark"],
    )

    # --------------------------------------------------
    # FOOTER
    # --------------------------------------------------

    add_footer(
        fig,
        "Source: core_municipality_sector.csv | gap_flag and ratio_nei_to_cbc",
        "NEI and CBC cover different populations and periods. "
        "Differences do not establish source accuracy or succession risk.",
        evidence_label="observed_niagara",
    )

    # Save PNG, PDF and plotted-data CSV
    save_figure(
        fig,
        "G04",
        "source_differences",
        plotted_df,
    )


if __name__ == "__main__":
    build()
