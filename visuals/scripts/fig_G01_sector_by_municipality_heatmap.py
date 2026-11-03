import sys
import textwrap
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from visual_style import (
    evidence_badge,
    TEAM_FOOTER,
    PALETTE,
    load_layer,
    municipalities_only,
    new_figure,
    add_header,
    add_footer,
    save_figure,
)

FIG_ID = "G01"
SLUG = "sector_by_municipality_heatmap"


def build():
    # Load municipality-level CBC sector data.
    core = municipalities_only(
        load_layer("core_municipality_sector")
    ).copy()

    # Confirm required data fields.
    required = {
        "geography",
        "naics_sector_code",
        "naics_sector_label",
        "cbc_count",
    }
    assert required.issubset(core.columns)

    # Identify the six largest CBC sectors across Niagara.
    sector_totals = (
        core.groupby(
            ["naics_sector_code", "naics_sector_label"],
            as_index=False,
        )
        .agg(niagara_cbc_count=("cbc_count", "sum"))
        .sort_values(
            ["niagara_cbc_count", "naics_sector_code"],
            ascending=[False, True],
        )
    )

    top_six = sector_totals.head(6).copy()

    print("\nSelected six largest CBC sectors:")
    print(top_six.to_string(index=False))

    # Select the six sectors for all municipalities.
    data = core[
        core["naics_sector_code"].isin(
            top_six["naics_sector_code"]
        )
    ].copy()

    # Calculate within-municipality sector shares.
    cbc_municipality_totals = (
        core.groupby("geography")["cbc_count"]
        .sum()
        .rename("cbc_municipality_total")
    )

    data = data.merge(
        cbc_municipality_totals,
        on="geography",
        how="left"
    )

    data["sector_share_pct"] = (
        data["cbc_count"] / data["cbc_municipality_total"] * 100
    )

    # Preserve a consistent municipality order.
    municipality_order = (
        core.groupby("geography")["cbc_count"]
        .sum()
        .sort_values(ascending=False)
        .index.tolist()
    )

    sector_order = top_six["naics_sector_code"].tolist()

    # Build the plotted count and percentage matrices.
    counts = data.pivot(
        index="naics_sector_code",
        columns="geography",
        values="cbc_count",
    ).reindex(
        index=sector_order,
        columns=municipality_order,
    )

    shares = data.pivot(
        index="naics_sector_code",
        columns="geography",
        values="sector_share_pct",
    ).reindex(
        index=sector_order,
        columns=municipality_order,
    )

    # Check expected dimensions and completeness.
    assert counts.shape == (6, 12)
    assert counts.notna().all().all()
    assert shares.notna().all().all()

    # Prepare long-form plotted data for CSV output.
    plotted = data[
        [
            "geography",
            "naics_sector_code",
            "naics_sector_label",
            "cbc_count",
            "sector_share_pct",
        ]
    ].copy()

    plotted["small_cell"] = plotted["cbc_count"] < 10

    # Display the underlying data for verification.
    print("\nG01 plotted data:")
    print(
        plotted.sort_values(
            ["naics_sector_code", "geography"]
        ).round(2).to_string(index=False)
    )

    print("\nCBC total across municipalities:",
          int(core.groupby("geography")["cbc_count"].sum().sum()))

    # Build graph using project figure dimensions.
    fig = new_figure("graph")

    add_header(
        fig,
        "Sector mix across Niagara municipalities",
        "Six largest CBC sectors | Share of each municipality's "
        "employer businesses | January 2026",
    )

    # Increase left and bottom margins for readable labels and footer.
    ax = fig.add_axes([0.36, 0.45, 0.53, 0.40])

    # Use the project's Niagara blue and light blue palette.
    cmap = LinearSegmentedColormap.from_list(
        "niagara_project",
        [PALETTE["niagara_alt"], PALETTE["niagara"]],
    )

    values = shares.to_numpy(dtype=float)

    image = ax.imshow(
        values,
        aspect="auto",
        cmap=cmap,
        interpolation="nearest",
    )

    # Grey out cells with counts below 10.
    for row in range(counts.shape[0]):
        for col in range(counts.shape[1]):
            count = counts.iloc[row, col]
            share = shares.iloc[row, col]

            if count < 10:
                ax.add_patch(
                    plt.Rectangle(
                        (col - 0.5, row - 0.5),
                        1,
                        1,
                        facecolor=PALETTE["grey_out"],
                        edgecolor="white",
                        linewidth=1,
                    )
                )
                label = f"{int(count)}"
                label_color = PALETTE["text"]
            else:
                label = f"{int(count):,}"
                label_color = (
                    "white" if share >= values.max() * 0.55
                    else PALETTE["text"]
                )

            ax.text(
                col,
                row,
                label,
                ha="center",
                va="center",
                fontsize=9,
                color=label_color,
            )

    # Wrap long sector labels so their prefixes remain visible.
    sector_labels = [
        f"{code} | {textwrap.fill(label, width=29)}"
        for code, label in zip(
            top_six["naics_sector_code"],
            top_six["naics_sector_label"],
        )
    ]

    ax.set_yticks(range(len(sector_labels)))
    ax.set_yticklabels(sector_labels, fontsize=9)

    ax.set_xticks(range(len(municipality_order)))
    ax.set_xticklabels(
        municipality_order,
        rotation=35,
        ha="right",
        fontsize=9,
    )

    ax.set_xlabel("Municipality", fontsize=9)
    ax.set_ylabel("CBC sector", fontsize=9)

    # Percentage colour scale.
    colorbar = fig.colorbar(
        image,
        ax=ax,
        fraction=0.035,
        pad=0.025,
    )
    colorbar.set_label(
        "Share of municipality's CBC businesses (%)",
        fontsize=9,
    )
    colorbar.ax.tick_params(labelsize=9)

    # G01-specific footer layout.
    fig.text(
        0.04, 0.105,
        "Source: core_municipality_sector.csv - CBC employer-business "
        "counts by municipality and NAICS sector, January 2026.",
        fontsize=7, color=PALETTE["muted"], ha="left", va="bottom",
    )

    fig.text(
        0.04, 0.080,
        "CBC = Canadian Business Counts; NAICS = North American "
        "Industry Classification System.",
        fontsize=7, color=PALETTE["muted"], ha="left", va="bottom",
    )

    fig.text(
        0.04, 0.055,
        "Cell labels show counts; shading shows each sector's share "
        "of its municipality's CBC businesses. Counts below 10 are greyed out.",
        fontsize=7, color=PALETTE["text"], ha="left", va="bottom",
    )

    fig.text(
        0.04, 0.032,
        "Differences in sector mix are not differences in risk.",
        fontsize=7, fontstyle="italic",
        color=PALETTE["text"], ha="left", va="bottom",
    )

    fig.text(
        0.04, 0.012,
        TEAM_FOOTER, fontsize=7,
        color=PALETTE["muted"], ha="left", va="bottom",
    )

    evidence_badge(fig, "observed_niagara")

    save_figure(
        fig,
        FIG_ID,
        SLUG,
        plotted,
        folder="graphs",
    )


if __name__ == "__main__":
    build()






