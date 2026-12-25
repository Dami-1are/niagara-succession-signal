
"""G02: Size-band distribution of Niagara businesses."""

import pandas as pd
import matplotlib.pyplot as plt

from visual_style import (
    PALETTE,
    load_layer,
    new_figure,
    add_header,
    add_footer,
    save_figure,
)


def build():
    # Load the released layer
    df = load_layer("core_municipality_sector_size_band")

    # Use municipality records to calculate Niagara-wide totals
    df = df[df["geography_level"] == "municipality"].copy()

    # Aggregate NEI and CBC separately; missing values remain missing
    summary = (
        df.groupby("size_band", as_index=False)
        .agg(
            nei_count=("nei_count", lambda x: x.sum(min_count=1)),
            nei_available_cells=("nei_count", "count"),
            cbc_count=("cbc_count", lambda x: x.sum(min_count=1)),
            cbc_available_cells=("cbc_count", "count"),
        )
    )

    # Set the size-band order for the chart
    band_order = ["1-4", "5-99", "100-499", "500+", "no_size_band"]
    summary["size_band"] = pd.Categorical(
        summary["size_band"], categories=band_order, ordered=True
    )
    summary = summary.sort_values("size_band").reset_index(drop=True)

    # Prepare the plotted data CSV
    plotted_df = summary.copy()
    plotted_df["size_band"] = plotted_df["size_band"].astype(str)

    # Create the chart
    fig = new_figure("graph")
    add_header(
        fig,
        "Niagara business counts by employee-size band",
        "Sources: NEI (2025) and Statistics Canada CBC (January 2026) | "
        "12 Niagara municipalities | Counts shown separately by source",
    )

    ax = fig.add_axes([0.10, 0.20, 0.84, 0.62])

    x = range(len(summary))
    width = 0.36

    nei_values = summary["nei_count"]
    cbc_values = summary["cbc_count"]

    ax.bar(
        [i - width / 2 for i in x],
        nei_values,
        width,
        label="NEI",
        color=PALETTE["niagara"],
    )

    # CBC missing values are not converted to zero
    valid_cbc = cbc_values.notna()
    ax.bar(
        [i + width / 2 for i in x if valid_cbc.iloc[i]],
        [cbc_values.iloc[i] for i in x if valid_cbc.iloc[i]],
        width,
        label="CBC",
        color=PALETTE["niagara_alt"],
    )

    ax.set_xticks(list(x))
    ax.set_xticklabels(
        ["1–4", "5–99", "100–499", "500+", "No size band"]
    )
    ax.set_ylabel("Number of businesses")
    ax.set_xlabel("Employee-size band")
    ax.set_ylim(bottom=0)
    ax.legend(frameon=False)
    ax.grid(axis="y", alpha=0.2)
    ax.set_axisbelow(True)

    add_footer(
        fig,
        "core_municipality_sector_size_band.csv: size_band, nei_count, "
        "cbc_count, geography_level",
        "NEI and CBC cover different business populations. "
        "No size band is unavailable for CBC; it is not zero. "
        "Counts are not combined.",
        evidence_label="observed_niagara",
    )

    fig.text(
        0.10,
        0.105,
        "NEI: Niagara Employment Inventory | CBC: Canadian Business Counts",
        fontsize=8,
        color=PALETTE["muted"],
    )

    save_figure(
        fig,
        "G02",
        "size_band_distribution",
        plotted_df,
    )


if __name__ == "__main__":
    build()
