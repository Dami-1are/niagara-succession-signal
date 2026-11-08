"""IG03 - Niagara's population age: what it does and does not show.

Context infographic from the Census age table (context_census_age_municipality.csv).
Four elements, all labelled CONTEXT:
  1. Niagara's share of the population aged 65 or over (2021)
  2. Ranked bars of that share for the 12 municipalities (2021)
  3. A 2016 to 2021 arrow chart per municipality (change_share_65_plus_pp)
  4. A bold "What this does not show" box

No business counts appear here (the census file has none). No number is typed into
this script: every value comes from the layer file and is saved in the plotted CSV.

Run with:  python src/build_figures.py --only IG03
"""
import math
from decimal import ROUND_HALF_UP, Decimal

import matplotlib.pyplot as plt
import matplotlib.text
import pandas as pd
from matplotlib.patches import Rectangle

from visual_style import (
    PALETTE,
    add_footer,
    add_header,
    load_layer,
    municipalities_only,
    new_figure,
    niagara_total,
    save_figure,
)

FIG_ID = "IG03"
SLUG = "population_age_context"
EVIDENCE_LABEL = "context"
BANNED = ["risk", "exposed", "owners are aging", "owners are ageing", "owners plan"]


def fmt1(x, sign=False):
    """One decimal place, rounding .x5 up (5.25 -> 5.3), the way a reader expects."""
    d = Decimal(str(round(float(x), 6))).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
    return f"{d:+}" if sign else f"{d}"


# ------------------------------------------------------------------ data step
def read_age_data():
    """Return a table with one row per municipality plus the Niagara values.

    share_65_plus is stored for 2016 and 2021. change_share_65_plus_pp is stored
    on the 2021 rows (change from 2016 to 2021, in percentage points).
    """
    census = load_layer("context_census_age_municipality")
    munis = municipalities_only(census)    # the 12 municipalities
    total = niagara_total(census)          # the Niagara row (never drawn as a 13th bar)

    def pick(df, measure, year=None):
        d = df[df["measure"] == measure]
        if year is not None:
            d = d[d["year"] == year]
        return d.set_index("geography")["value"]

    table = pd.DataFrame({
        "share_65_plus_2016": pick(munis, "share_65_plus", 2016),
        "share_65_plus_2021": pick(munis, "share_65_plus", 2021),
        "change_share_65_plus_pp": pick(munis, "change_share_65_plus_pp"),
    })
    if len(table) != 12 or table.isna().any().any():
        raise ValueError("Expected 12 municipalities with all three values.")

    niagara = {
        "share_65_plus_2016": pick(total, "share_65_plus", 2016)["Niagara"],
        "share_65_plus_2021": pick(total, "share_65_plus", 2021)["Niagara"],
        "change_share_65_plus_pp": pick(total, "change_share_65_plus_pp")["Niagara"],
    }
    table = table.sort_values("share_65_plus_2021", ascending=False)
    table["rank_2021"] = range(1, 13)
    return table, niagara


def check_banned_text(fig):
    texts = [t.get_text() for t in fig.findobj(matplotlib.text.Text) if t.get_text().strip()]
    hits = [(t, word) for t in texts for word in BANNED if word in t.lower()]
    if hits:
        raise ValueError(f"Banned wording found on figure: {hits}")
    print(f"  banned-claims check: {len(texts)} text items, none of {BANNED} found")


# ----------------------------------------------------------------------- build
def build():
    table, niagara = read_age_data()
    colour = PALETTE["context"]
    n21, n16, nchg = (niagara["share_65_plus_2021"], niagara["share_65_plus_2016"],
                      niagara["change_share_65_plus_pp"])

    # Numbers check: the change column should equal 2021 minus 2016 (tolerance for rounding).
    gap = (table["share_65_plus_2021"] - table["share_65_plus_2016"] - table["change_share_65_plus_pp"]).abs()
    print(f"  Niagara 65+ share 2021: {fmt1(n21)}% (2016: {fmt1(n16)}%, change {fmt1(nchg, True)} pp)")
    print(table.round(2).to_string())
    print(f"  change check: largest gap between 'change' column and 2021 minus 2016 = {gap.max():.3f} pp")

    # Shared horizontal scale for both charts, from the data, starting at zero.
    xmax = math.ceil(max(table["share_65_plus_2021"].max(), table["share_65_plus_2016"].max()) / 5) * 5 + 5
    names = list(table.index)
    ypos = list(range(len(names)))

    fig = new_figure("infographic")
    add_header(
        fig,
        "Niagara's population age: what it does and does not show",
        "Census of Population 2016 and 2021, Niagara census division and its 12 municipalities. Context only.",
    )

    # Element 1: Niagara's 65+ share.
    fig.text(0.04, 0.885, f"{fmt1(n21)}%", fontsize=40, fontweight="bold", color=colour,
             ha="left", va="top")
    fig.text(0.30, 0.872,
             f"of Niagara's population was aged 65 or over (Census 2021).\n"
             f"It was {fmt1(n16)}% in 2016, a change of {fmt1(nchg, True)} percentage points.\n"
             f"Population age is not owner age.",
             fontsize=10.5, color=PALETTE["text"], ha="left", va="top", linespacing=1.5)

    # Element 2: ranked bars (bars start at zero).
    fig.text(0.04, 0.776, "Share of residents aged 65 or over, 2021 (percent), by municipality",
             fontsize=10.5, fontweight="bold", color=PALETTE["text"], ha="left", va="bottom")
    ax1 = fig.add_axes([0.24, 0.50, 0.70, 0.265])
    ax1.barh(ypos, table["share_65_plus_2021"], color=colour, height=0.7)
    for y, v in zip(ypos, table["share_65_plus_2021"]):
        ax1.text(v - 0.5, y, f"{fmt1(v)}%", va="center", ha="right", fontsize=9,
                 fontweight="bold", color=PALETTE["text"])
    ax1.axvline(n21, color=PALETTE["muted"], linestyle="--", linewidth=1.2)
    ax1.text(n21 + 0.5, len(names) - 1, f"Niagara overall {fmt1(n21)}%", fontsize=9,
             color=PALETTE["muted"], ha="left", va="center")
    ax1.set_yticks(ypos)
    ax1.set_yticklabels(names)
    ax1.set_ylim(len(names) - 0.4, -0.6)
    ax1.set_xlim(0, xmax)

    # Element 3: 2016 to 2021 arrows (open circle = 2016, arrow head = 2021).
    fig.text(0.04, 0.452, "Share aged 65 or over (percent), 2016 to 2021: open circle = 2016, arrow head = 2021",
             fontsize=10.5, fontweight="bold", color=PALETTE["text"], ha="left", va="bottom")
    ax2 = fig.add_axes([0.24, 0.19, 0.70, 0.25])
    for y, (_, r) in zip(ypos, table.iterrows()):
        ax2.plot(r["share_65_plus_2016"], y, marker="o", markerfacecolor="white",
                 markeredgecolor=colour, markersize=6, linestyle="none", zorder=3)
        ax2.annotate("", xy=(r["share_65_plus_2021"], y), xytext=(r["share_65_plus_2016"], y),
                     arrowprops=dict(arrowstyle="-|>", color=colour, lw=1.6,
                                     shrinkA=3, shrinkB=0), zorder=2)
        ax2.text(xmax - 0.5, y, f"{fmt1(r['change_share_65_plus_pp'], True)} pp", va="center", ha="right",
                 fontsize=9, color=PALETTE["text"])
    ax2.set_yticks(ypos)
    ax2.set_yticklabels(names)
    ax2.set_ylim(len(names) - 0.4, -0.6)
    ax2.set_xlim(0, xmax)

    # Element 4: bold "What this does not show" box.
    box = fig.add_axes([0.04, 0.085, 0.92, 0.075])
    box.axis("off")
    box.add_patch(Rectangle((0, 0), 1, 1, transform=box.transAxes, facecolor="white",
                            edgecolor=PALETTE["text"], linewidth=2))
    box.text(0.02, 0.86, "What this does not show", fontsize=11, fontweight="bold",
             color=PALETTE["text"], ha="left", va="top", transform=box.transAxes)
    box.text(0.02, 0.58,
             "Population age is not owner age. Self-employment is not business ownership.\n"
             "This chart does not say which businesses will be sold or will close.",
             fontsize=9.5, fontweight="bold", color=PALETTE["text"], ha="left", va="top",
             transform=box.transAxes, linespacing=1.4)

    add_footer(
        fig,
        "context_census_age_municipality.csv, columns share_65_plus and change_share_65_plus_pp "
        "(Census 2016, 2021).",
        "Population age is not owner age.",
        EVIDENCE_LABEL,
    )

    check_banned_text(fig)

    # Data behind the figure: every number drawn is in this table.
    plotted = table.reset_index().rename(columns={"geography": "municipality"})
    plotted.insert(0, "element", "municipality")
    niagara_row = pd.DataFrame([{
        "element": "niagara_reference_not_a_bar", "municipality": "Niagara",
        "share_65_plus_2016": n16, "share_65_plus_2021": n21,
        "change_share_65_plus_pp": nchg, "rank_2021": pd.NA}])
    plotted = pd.concat([plotted, niagara_row], ignore_index=True)
    plotted["source_file"] = "context_census_age_municipality.csv"
    plotted["evidence_label"] = EVIDENCE_LABEL
    save_figure(fig, FIG_ID, SLUG, plotted)


if __name__ == "__main__":
    build()
