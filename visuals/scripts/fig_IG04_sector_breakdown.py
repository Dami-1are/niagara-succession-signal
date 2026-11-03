import sys
import textwrap
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from visual_style import (
    PALETTE,
    load_layer,
    niagara_total,
    new_figure,
    add_header,
    add_footer,
    save_figure,
)

FIG_ID = "IG04"
SLUG = "sector_breakdown"


def build():
    core = niagara_total(load_layer("core_municipality_sector"))
    sectors = load_layer("naics_sector_list")

    # Reconcile NEI counts using both components.
    core["nei_count"] = (
        core["nei_count_sized"] + core["nei_count_no_size_band"]
    )

    # Use the official NAICS labels.
    data = core.merge(
        sectors[["naics_sector_code", "naics_sector_label"]],
        on="naics_sector_code",
        how="left",
        suffixes=("_core", ""),
        validate="one_to_one",
    )

    data["cbc_count"] = data["cbc_count"].astype(float)
    data["nei_count"] = data["nei_count"].astype(float)

    # Keep missing NEI values missing.
    cbc_total = int(data["cbc_count"].sum())
    nei_total = int(
        data.loc[
            data["naics_sector_code"] != "UNCLASSIFIED",
            "nei_count",
        ].sum()
    )

    data["cbc_share_pct"] = data["cbc_count"] / cbc_total * 100
    data["nei_share_pct"] = data["nei_count"] / nei_total * 100

    data["display_sector"] = data["naics_sector_label"]

    data["is_unclassified"] = (
        data["naics_sector_code"] == "UNCLASSIFIED"
    )

    data = data.sort_values(
        ["is_unclassified", "cbc_count"],
        ascending=[True, False],
    ).reset_index(drop=True)

    # Validate totals before drawing.
    assert cbc_total == 14395
    assert nei_total == 9759
    assert data.loc[
        data["is_unclassified"], "nei_count"
    ].isna().all()

    print("\nIG04 sector data:")
    print(
        data[
            [
                "naics_sector_code",
                "display_sector",
                "cbc_count",
                "cbc_share_pct",
                "nei_count",
                "nei_share_pct",
            ]
        ].round(1).to_string(index=False)
    )

    # A4 portrait infographic.
    fig = new_figure("infographic")

    add_header(
        fig,
        "What Niagara's businesses do",
        "CBC employer businesses: January 2026 | "
        "NEI operating businesses: 2025 | Niagara Region",
    )

    # Three aligned columns: sector names, CBC, NEI.
    label_ax = fig.add_axes([0.04, 0.16, 0.39, 0.70])
    cbc_ax = fig.add_axes([0.45, 0.16, 0.24, 0.70])
    nei_ax = fig.add_axes([0.73, 0.16, 0.23, 0.70])

    n = len(data)

    # Sector labels.
    label_ax.set_ylim(-0.5, n - 0.5)
    label_ax.invert_yaxis()
    label_ax.set_xlim(0, 1)
    label_ax.axis("off")

    for i, label in enumerate(data["display_sector"]):
        wrapped_label = textwrap.fill(str(label), width=43)

        label_ax.text(
            1,
            i,
            wrapped_label,
            ha="right",
            va="center",
            fontsize=9,
            color=PALETTE["text"],
            linespacing=1.05,
        )

    def draw_panel(ax, counts, shares, title, total):
        ax.set_ylim(-0.5, n - 0.5)
        ax.invert_yaxis()

        max_count = max(counts.dropna().max() * 1.65, 1)
        ax.set_xlim(0, max_count)

        colors = [
            PALETTE["grey_out"]
            if pd.notna(value) and value < 10
            else PALETTE["niagara"]
            for value in counts
        ]

        for i, (count, share) in enumerate(zip(counts, shares)):

            # Explicitly show unavailable values.
            if pd.isna(count):
                ax.text(
                    max_count * 0.025,
                    i,
                    "n/a",
                    va="center",
                    ha="left",
                    fontsize=9,
                    color=PALETTE["text"],
                )
                continue

            ax.barh(
                i,
                count,
                color=colors[i],
                height=0.62,
            )

            if count < 10:
                label = f"{int(count)} | <10"
            else:
                label = f"{int(count):,} | {share:.1f}%"

            ax.text(
                count + max_count * 0.025,
                i,
                label,
                va="center",
                ha="left",
                fontsize=9,
                color=PALETTE["text"],
                clip_on=False,
            )

        ax.set_title(
            f"{title}\nTotal: {total:,}",
            fontsize=10,
            fontweight="bold",
            loc="left",
            pad=12,
        )

        ax.set_yticks([])
        ax.set_xlabel("Business count", fontsize=9)
        ax.tick_params(axis="x", labelsize=9)
        ax.grid(axis="x", alpha=0.2)
        ax.set_axisbelow(True)

    draw_panel(
        cbc_ax,
        data["cbc_count"],
        data["cbc_share_pct"],
        "CBC | Employer businesses",
        cbc_total,
    )

    draw_panel(
        nei_ax,
        data["nei_count"],
        data["nei_share_pct"],
        "NEI | Operating businesses",
        nei_total,
    )

    add_footer(
        fig,
        source=(
            "core_municipality_sector.csv: cbc_count, "
            "nei_count_sized, nei_count_no_size_band; "
            "naics_sector_list.csv: naics_sector_label."
        ),
        caveat=(
            "NAICS = North American Industry Classification System. "
            "CBC = Canadian Business Counts; NEI = Niagara "
            "Entrepreneurship Initiative. Different populations; "
            "shares are not directly comparable. "
            "Counts below 10 are not interpreted."
        ),
        evidence_label="observed_niagara",
    )

    save_figure(
        fig,
        FIG_ID,
        SLUG,
        data[
            [
                "naics_sector_code",
                "display_sector",
                "cbc_count",
                "cbc_share_pct",
                "nei_count",
                "nei_share_pct",
            ]
        ],
        folder="infographics",
    )


if __name__ == "__main__":
    build()