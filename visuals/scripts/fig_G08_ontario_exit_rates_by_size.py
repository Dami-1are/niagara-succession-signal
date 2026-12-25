"""G08: Ontario business exit rates by firm size, 2012–2023."""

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
    df = load_layer("benchmark_ontario_dynamics_size")

    df = df[
        (df["measure"] == "exit_rate_derived")
        & (df["row_type"] == "yearly")
        & (df["value_status"] == "ok")
        & (df["evidence_type"] == "benchmark_not_niagara")
    ].copy()

    df["year"] = pd.to_numeric(df["year"], errors="raise")
    df["value"] = pd.to_numeric(df["value"], errors="raise")

    expected_bands = [
        "Less than 5 employees",
        "5 to less than 20 employees",
        "20 to less than 50 employees",
        "50 employees or more",
    ]

    if len(df) != 48:
        raise ValueError(f"G08 expected 48 observations; found {len(df)}.")

    if set(df["size_band_detail"]) != set(expected_bands):
        raise ValueError("G08 contains unexpected or missing size bands.")

    for band in expected_bands:
        band_df = df[df["size_band_detail"] == band]
        if len(band_df) != 12 or set(band_df["year"]) != set(range(2012, 2024)):
            raise ValueError(f"G08 expected 12 annual observations for {band}.")

    if set(df["evidence_type"]) != {"benchmark_not_niagara"}:
        raise ValueError("G08 contains an unexpected evidence type.")

    plotted = df[
        ["year", "size_band_detail", "value", "evidence_type"]
    ].copy()
    plotted = plotted.rename(columns={"value": "exit_rate_percent"})
    plotted["size_band_detail"] = pd.Categorical(
        plotted["size_band_detail"],
        categories=expected_bands,
        ordered=True,
    )
    plotted = plotted.sort_values(["size_band_detail", "year"]).reset_index(drop=True)

    fig = new_figure()
    ax = fig.add_axes([0.12, 0.19, 0.83, 0.64])

    line_styles = ["-", "--", "-.", ":"]
    markers = ["o", "s", "^", "D"]

    for index, band in enumerate(expected_bands):
        band_df = plotted[plotted["size_band_detail"] == band]
        ax.plot(
            band_df["year"],
            band_df["exit_rate_percent"],
            color=PALETTE["benchmark"],
            linestyle=line_styles[index],
            marker=markers[index],
            linewidth=2,
            markersize=4,
            label=band,
        )

    ax.set_xlim(2012, 2023)
    ax.set_xticks(range(2012, 2024))
    ax.set_xlabel("Year")
    ax.set_ylabel("Derived exit rate (%)")
    ax.grid(axis="y", alpha=0.25)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, fontsize=8, loc="upper right")

    add_header(
        fig,
        "Ontario exit rates by firm size, 2012 to 2023",
        "Ontario business dynamics benchmark | Size bands based on Average Labour Units",
    )
    add_footer(
        fig,
        "Statistics Canada, Ontario business dynamics size layer.",
        "Ontario benchmark, not a Niagara result. Size bands use Average Labour Units (ALUs), not verified headcounts; they are not directly comparable with Niagara CBC/NEI size bands.",
        evidence_label="benchmark_not_niagara",
    )

    return save_figure(
        fig,
        "G08",
        "ontario_exit_rates_by_firm_size",
        plotted,
    )


if __name__ == "__main__":
    build()
