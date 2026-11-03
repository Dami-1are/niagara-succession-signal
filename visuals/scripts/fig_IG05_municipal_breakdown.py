import sys
import textwrap
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from visual_style import (
    PALETTE,
    load_layer,
    municipalities_only,
    new_figure,
    add_header,
    add_footer,
    save_figure,
)

FIG_ID = "IG05"
SLUG = "municipal_breakdown"


def build():
    core = municipalities_only(
        load_layer("core_municipality_sector")
    ).copy()

    core["nei_count"] = (
        core["nei_count_sized"] + core["nei_count_no_size_band"]
    )

    data = (
        core.groupby("geography", as_index=False)
        .agg(
            nei_count=("nei_count", "sum"),
            cbc_count=("cbc_count", "sum"),
        )
    )

    cbc_total = int(data["cbc_count"].sum())
    nei_total = int(data["nei_count"].sum())

    data["cbc_share_pct"] = data["cbc_count"] / cbc_total * 100
    data["nei_share_pct"] = data["nei_count"] / nei_total * 100

    data = data.sort_values(
        "cbc_count", ascending=False
    ).reset_index(drop=True)

    assert len(data) == 12
    assert cbc_total == 14395
    assert nei_total == 9759
    assert data["geography"].is_unique

    print("\nIG05 municipal data:")
    print(data.round(1).to_string(index=False))
    print(f"\nCBC total: {cbc_total:,}")
    print(f"NEI total: {nei_total:,}")

    fig = new_figure("infographic")

    add_header(
        fig,
        "Where Niagara's businesses are",
        "CBC employer businesses: January 2026 | "
        "NEI operating businesses: 2025 | Niagara Region",
    )

    label_ax = fig.add_axes([0.04, 0.16, 0.29, 0.70])
    cbc_ax = fig.add_axes([0.35, 0.16, 0.29, 0.70])
    nei_ax = fig.add_axes([0.68, 0.16, 0.28, 0.70])

    n = len(data)

    label_ax.set_ylim(-0.5, n - 0.5)
    label_ax.invert_yaxis()
    label_ax.set_xlim(0, 1)
    label_ax.axis("off")

    for i, municipality in enumerate(data["geography"]):
        label_ax.text(
            1, i,
            textwrap.fill(str(municipality), width=24),
            ha="right",
            va="center",
            fontsize=9,
            color=PALETTE["text"],
        )

    def draw_panel(ax, counts, shares, title, total):
        ax.set_ylim(-0.5, n - 0.5)
        ax.invert_yaxis()

        max_count = max(counts.max() * 1.55, 1)
        ax.set_xlim(0, max_count)

        colors = [
            PALETTE["grey_out"] if value < 10
            else PALETTE["niagara"]
            for value in counts
        ]

        for i, (count, share) in enumerate(zip(counts, shares)):
            ax.barh(i, count, color=colors[i], height=0.62)

            ax.text(
                count + max_count * 0.025,
                i,
                f"{int(count):,} | {share:.1f}%",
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
            "core_municipality_sector.csv: geography, cbc_count, "
            "nei_count_sized, nei_count_no_size_band."
        ),
        caveat=(
            "NAICS = North American Industry Classification System. "
            "CBC = Canadian Business Counts; NEI = Niagara "
            "Entrepreneurship Initiative. Different populations; "
            "counts and shares are not directly comparable."
        ),
        evidence_label="observed_niagara",
    )

    save_figure(
        fig,
        FIG_ID,
        SLUG,
        data[
            [
                "geography",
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
