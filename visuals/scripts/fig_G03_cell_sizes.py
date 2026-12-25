


"""G03: Distribution of CBC municipality-sector cell counts."""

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
    # Load municipality-level data only
    df = load_layer("core_municipality_sector")
    df = df[df["geography_level"] == "municipality"].copy()

    # Keep missing CBC values as missing; do not convert them to zero
    values = df["cbc_count"].dropna()

    total_cells = len(df)
    available_cells = len(values)
    missing_cells = int(df["cbc_count"].isna().sum())

    # Calculate the number and share of cells below 10
    below_10 = values[values < 10]
    ten_or_more = values[values >= 10]

    below_count = len(below_10)
    ten_or_more_count = len(ten_or_more)

    below_share = (
        below_count / available_cells * 100
        if available_cells > 0 else 0
    )

    # Save the calculated values for the plotted-data CSV
    plotted_df = pd.DataFrame({
        "metric": [
            "Total municipality-sector cells",
            "Available CBC cells",
            "CBC cells below 10",
            "CBC cells 10 or more",
            "Missing CBC cells",
            "Share of available CBC cells below 10 (%)",
        ],
        "value": [
            total_cells,
            available_cells,
            below_count,
            ten_or_more_count,
            missing_cells,
            round(below_share, 2),
        ],
    })

    # Create figure
    fig = new_figure("graph")

    add_header(
        fig,
        "How thin are the municipality-sector counts?",
        "CBC employer-business counts across Niagara municipalities",
    )

    # Leave sufficient space below the chart for labels and notes
    ax = fig.add_axes([0.14, 0.37, 0.80, 0.45])

    # Create histogram
    bin_edges = range(
        0,
        int(values.max()) + 11,
        10,
    )

    ax.hist(
        values,
        bins=bin_edges,
        color=PALETTE["niagara_alt"],
        edgecolor="white",
    )

    # Shade cells containing fewer than 10 businesses
    ax.axvspan(
        0,
        10,
        color=PALETTE["proxy"],
        alpha=0.25,
        label="Below 10 businesses",
    )

    ax.set_xlabel(
        "CBC businesses per municipality-sector cell",
        labelpad=8,
    )
    ax.set_ylabel("Number of cells")

    ax.set_xlim(left=0)
    ax.legend(frameon=False)
    ax.grid(axis="y", alpha=0.2)
    ax.set_axisbelow(True)

    # Percentage callout below the x-axis label
    fig.text(
        0.14,
        0.255,
        f"{below_count} of {available_cells} available cells "
        f"({below_share:.1f}%) contain fewer than 10 businesses.",
        fontsize=9,
        weight="bold",
    )

    # Missing-cell note
    fig.text(
        0.14,
        0.205,
        f"{missing_cells} cells have missing CBC counts; "
        "they are excluded, not treated as zero.",
        fontsize=9,
    )

    # Source and evidence footer
    add_footer(
        fig,
        "core_municipality_sector.csv: geography_level, cbc_count",
        "Small cell counts limit interpretation of local patterns. "
        "Missing counts are not zero.",
        evidence_label="observed_niagara",
    )

    # Save PNG, PDF and plotted-data CSV
    save_figure(
        fig,
        "G03",
        "cell_sizes",
        plotted_df,
    )


if __name__ == "__main__":
    build()
