"""G07: Ontario business exit rates by sector, 2012–2023."""

import matplotlib.pyplot as plt
import pandas as pd

from visual_style import (
    PALETTE,
    add_footer,
    add_header,
    load_layer,
    new_figure,
    save_figure,
)


def build():
    df = load_layer("benchmark_ontario_dynamics_sector")

    measures = {
        "exit_rate_min_2012_2023": "minimum",
        "exit_rate_avg_2012_2023": "average",
        "exit_rate_max_2012_2023": "maximum",
    }

    df = df[
        df["measure"].isin(measures)
        & (df["row_type"] == "summary")
        & (~df["naics_sector_code"].isin(["ALL", "UNCLASSIFIED"]))
        & (df["value_status"] == "ok")
        & (df["evidence_type"] == "benchmark_not_niagara")
    ].copy()

    df["value"] = pd.to_numeric(df["value"], errors="raise")
    df["statistic"] = df["measure"].map(measures)

    wide = df.pivot(
        index=["naics_sector_code", "naics_sector_label"],
        columns="statistic",
        values="value",
    ).reset_index()

    required = {"minimum", "average", "maximum"}
    if not required.issubset(wide.columns):
        raise ValueError("G07 is missing one or more exit-rate summary measures.")

    if len(wide) != 16:
        raise ValueError(f"G07 expected 16 sectors; found {len(wide)}.")

    if wide[list(required)].isna().any().any():
        raise ValueError("G07 contains missing summary values.")

    if not (
        (wide["minimum"] <= wide["average"])
        & (wide["average"] <= wide["maximum"])
    ).all():
        raise ValueError("G07 found a minimum/average/maximum ordering issue.")

    wide = wide.sort_values("average", ascending=True).reset_index(drop=True)
    wide["evidence_type"] = "benchmark_not_niagara"

    plotted = wide[
        [
            "naics_sector_code",
            "naics_sector_label",
            "minimum",
            "average",
            "maximum",
            "evidence_type",
        ]
    ].copy()

    fig = new_figure()
    ax = fig.add_axes([0.35, 0.19, 0.60, 0.64])

    y = range(len(plotted))

    for position, row in enumerate(plotted.itertuples(index=False)):
        ax.hlines(
            position,
            row.minimum,
            row.maximum,
            color=PALETTE["benchmark"],
            linewidth=2.2,
        )
        ax.scatter(
            row.average,
            position,
            color=PALETTE["text"],
            edgecolor="white",
            linewidth=0.6,
            s=42,
            zorder=3,
        )

    ax.set_yticks(list(y))
    ax.set_yticklabels(plotted["naics_sector_label"], fontsize=8)
    ax.set_xlabel("Exit rate (%)")
    ax.grid(axis="x", alpha=0.25)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.set_axisbelow(True)

    fig.text(
        0.67,
        0.855,
        "Range: minimum to maximum  |  Dot: average",
        fontsize=8,
        color=PALETTE["muted"],
        ha="center",
    )

    add_header(
        fig,
        "Ontario business exit rates by sector, 2012 to 2023",
        "Ontario business dynamics benchmark | Sector averages and observed range, 2012–2023",
    )
    add_footer(
        fig,
        "Statistics Canada, Ontario business dynamics sector layer.",
        "Ontario benchmark, not a Niagara result. Exit means no longer active as an employer; it does not establish closure or succession.",
        evidence_label="benchmark_not_niagara",
    )

    return save_figure(
        fig,
        "G07",
        "ontario_exit_rates_by_sector",
        plotted,
    )


if __name__ == "__main__":
    build()
