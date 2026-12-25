


"""IG07: What the data can and cannot show."""

import sys
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from visual_style import (
    PALETTE,
    new_figure,
    add_header,
    add_footer,
    save_figure,
)


def build():
    panels = [
        {
            "heading": "1. Direct succession plans",
            "missing": (
                "What is missing: No direct Niagara measure of owners' retirement "
                "intentions, succession plans and successor availability."
            ),
            "instead": (
                "What we have instead: Niagara business counts, and Ontario "
                "benchmarks that are not Niagara results."
            ),
            "conclude": (
                "Do not conclude: That Ontario benchmarks describe Niagara, "
                "or how many Niagara businesses face succession challenges."
            ),
            "evidence": "EVIDENCE: OBSERVED NIAGARA + BENCHMARK NOT NIAGARA",
        },
        {
            "heading": "2. Business entry and exit",
            "missing": (
                "What is missing: Municipal entry and exit data. " 
                "Entry and exit rates exist only for Ontario."
            ),
            "instead": (
                "What we have instead: NEI (Niagara Employment Inventory) "
                "records as a proxy, plus Ontario benchmarks, which are "
                "not Niagara results."
            ),
            "conclude": (
                "Do not conclude: That a closed or vacant record is a closure."
            ),
            "evidence": "EVIDENCE: PROXY + BENCHMARK NOT NIAGARA",
        },
        {
            "heading": "3. Exact employment",
            "missing": (
                "What is missing: Exact employment for Niagara businesses."
            ),
            "instead": (
                "What we have instead: Jobs estimated from size bands. CBC counts employer businesses only."
            ),
            "conclude": (
                "Do not conclude: That these estimates are exact counts. "
                "The 500+ band is open-ended."
            ),
            "evidence": "EVIDENCE: PROXY",
        },
        {
            "heading": "4. Business owner age",
            "missing": (
                "What is missing: The ages of Niagara business owners."
            ),
            "instead": (
                "What we have instead: Census age is population age; NEI business age is the age of the business."
            ),
            "conclude": (
                "Do not conclude: That either measure shows an owner's age "
                "or retirement intentions."
            ),
            "evidence": "EVIDENCE: CONTEXT + PROXY",
        },
    ]

    fig = new_figure("infographic")

    add_header(
        fig,
        "What the data can and cannot show",
        "Four important limits when interpreting Niagara business and succession evidence",
    )

    panel_positions = [0.735, 0.565, 0.395, 0.225]
    panel_height = 0.15

    for panel, y in zip(panels, panel_positions):

        card = FancyBboxPatch(
            (0.07, y),
            0.86,
            panel_height,
            boxstyle="round,pad=0.008,rounding_size=0.012",
            transform=fig.transFigure,
            facecolor="white",
            edgecolor=PALETTE["niagara"],
            linewidth=1.2,
        )

        fig.add_artist(card)

        fig.text(
            0.09,
            y + 0.125,
            panel["heading"],
            transform=fig.transFigure,
            fontsize=10,
            fontweight="bold",
            color=PALETTE["niagara"],
            va="center",
        )

        fig.text(
            0.09,
            y + 0.095,
            panel["missing"],
            transform=fig.transFigure,
            fontsize=7.4,
            color=PALETTE["text"],
            va="center",
        )

        fig.text(
            0.09,
            y + 0.065,
            panel["instead"],
            transform=fig.transFigure,
            fontsize=7.0,
            color=PALETTE["text"],
            va="center",
        )

        fig.text(
            0.09,
            y + 0.035,
            panel["conclude"],
            transform=fig.transFigure,
            fontsize=7.4,
            color=PALETTE["text"],
            va="center",
        )

        fig.text(
            0.09,
            y + 0.012,
            panel["evidence"],
            transform=fig.transFigure,
            fontsize=6.5,
            fontweight="bold",
            color=PALETTE["muted"],
            va="center",
        )

    fig.text(
        0.5,
        0.145,
        "These figures describe where businesses are and how they are structured.",
        transform=fig.transFigure,
        fontsize=8.5,
        fontweight="bold",
        color=PALETTE["niagara"],
        ha="center",
    )

    fig.text(
        0.5,
        0.12,
        "They do not show which businesses will close or be sold.",
        transform=fig.transFigure,
        fontsize=8.5,
        fontweight="bold",
        color=PALETTE["niagara"],
        ha="center",
    )

    source = (
        "Niagara Succession Signal research report, "
        "Section 06, and relevant processed evidence layers."
    )

    caveat = (
        "The available evidence cannot calculate direct Niagara succession risk. "
        "NEI and CBC cover different populations and periods."
    )

    add_footer(fig, source, caveat)

    plotted_df = pd.DataFrame(panels)

    save_figure(
        fig,
        "IG07",
        "limits_card",
        plotted_df,
        folder="infographics",
    )


if __name__ == "__main__":
    build()
