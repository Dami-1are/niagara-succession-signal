"""IG02 - Where Niagara's businesses are (counts, two sources).

Two side-by-side schematic tile maps of the 12 municipalities:
  Panel A: CBC employer businesses, January 2026  (cbc_municipality_sector.csv)
  Panel B: NEI operating businesses, 2025         (nei_municipality_sector.csv)

Colour shows the count only. Each panel has its own colour scale and source line.
No number is typed into this script: every value comes from the layer files or from
visuals/data/IG02_tile_grid_layout.csv, and every value drawn is saved in the
plotted-data CSV by save_figure().

Run with:  python src/build_figures.py --only IG02
"""
import matplotlib.cm as cm
import matplotlib.pyplot as plt
import matplotlib.text
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap, PowerNorm, to_rgb
from matplotlib.patches import Rectangle

from visual_style import (
    PALETTE,
    VISUALS_DIR,
    add_footer,
    add_header,
    evidence_badge,
    load_layer,
    municipalities_only,
    new_figure,
    save_figure,
)

FIG_ID = "IG02"
SLUG = "business_map"
EVIDENCE_LABEL = "observed_niagara"
NEI_YEAR = 2025          # the issue asks for NEI 2025
SMALL_CELL = 10          # cells under 10 businesses are greyed and not interpreted
LAYOUT_FILE = VISUALS_DIR / "data" / "IG02_tile_grid_layout.csv"

# Words that must never appear on the figure (banned-claims check, run in build()).
BANNED = ["risk", "exposed", "owners are aging", "owners are ageing", "owners plan"]


# ------------------------------------------------------------------ data step
def cbc_counts():
    """CBC employer businesses per municipality (January 2026).

    Keep the 12 municipality rows (drops the Niagara total row), keep only the
    business_count measure (the file also holds share measures), then sum the
    value column within each municipality.
    """
    df = municipalities_only(load_layer("cbc_municipality_sector"))
    df = df[df["measure"] == "business_count"]
    if set(df["ref_period"].unique()) != {"2026-01"}:
        raise ValueError(f"Expected CBC ref_period 2026-01, found {df['ref_period'].unique()}")
    return df.groupby("geography")["value"].sum()


def nei_counts():
    """NEI operating businesses per municipality (2025).

    Keep the 12 municipality rows, the year 2025, and only operating_businesses
    (closed_or_vacant_records is a different measure and is not counted).
    """
    df = municipalities_only(load_layer("nei_municipality_sector"))
    df = df[(df["year"] == NEI_YEAR) & (df["measure"] == "operating_businesses")]
    return df.groupby("geography")["value"].sum()


def read_layout(municipalities):
    """Tile positions (row 1 = north / Lake Ontario, row 3 = south / Lake Erie)."""
    layout = pd.read_csv(LAYOUT_FILE)
    if len(layout) != 12 or set(layout["municipality"]) != set(municipalities):
        raise ValueError("Tile layout must list exactly the 12 municipalities in the data.")
    if layout.duplicated(["row", "col"]).any():
        raise ValueError("Two tiles share the same grid position.")
    return layout


# ------------------------------------------------------------------- drawing
def blend_with_white(hex_colour, keep):
    """Lighter tint of a palette colour, so the scale is one hue (no new colours)."""
    r, g, b = to_rgb(hex_colour)
    return (keep * r + (1 - keep), keep * g + (1 - keep), keep * b + (1 - keep))


def draw_panel(fig, box, title, subtitle, counts, layout, source_line, total_label):
    """One tile map with its own colour scale, colour key and source line.

    box = (left, bottom, width, height) of the map in figure coordinates.
    Returns the rows drawn (for the plotted-data CSV).
    """
    left, bottom, width, height = box
    vmax = counts.max()
    # One colour (the project's Niagara blue), pale for small counts, full for the largest.
    cmap = LinearSegmentedColormap.from_list(
        "niagara_seq", [blend_with_white(PALETTE["niagara"], 0.12), PALETTE["niagara"]]
    )
    # Square-root scale: one very large municipality would otherwise make all others look the same.
    norm = PowerNorm(gamma=0.5, vmin=0, vmax=vmax)

    fig.text(left, bottom + height + 0.045, title, fontsize=10.5, fontweight="bold",
             color=PALETTE["text"], ha="left", va="bottom")
    fig.text(left, bottom + height + 0.043, subtitle, fontsize=9, color=PALETTE["muted"],
             ha="left", va="top")

    ax = fig.add_axes([left, bottom, width, height])
    ax.set_xlim(0.5, 4.5)
    ax.set_ylim(3.9, 0.1)  # row 1 (north) at the top
    ax.set_aspect("equal", adjustable="box", anchor="N")
    ax.axis("off")

    rows = []
    for _, tile in layout.iterrows():
        name = tile["municipality"]
        value = counts[name]
        small = value < SMALL_CELL
        face = PALETTE["grey_out"] if small else cmap(norm(value))
        ax.add_patch(Rectangle((tile["col"] - 0.48, tile["row"] - 0.48), 0.96, 0.96,
                               facecolor=face, edgecolor="white", linewidth=1.5))
        # Dark text on pale tiles, white text on dark tiles (readable in greyscale too).
        r, g, b = to_rgb(face)
        ink = "white" if (0.299 * r + 0.587 * g + 0.114 * b) < 0.5 else PALETTE["text"]
        label = name.replace("Niagara-on-the-Lake", "Niagara-on-\nthe-Lake").replace(
            "St. Catharines", "St.\nCatharines").replace("Port Colborne", "Port\nColborne").replace(
            "West Lincoln", "West\nLincoln").replace("Niagara Falls", "Niagara\nFalls").replace(
            "Fort Erie", "Fort\nErie")
        ax.text(tile["col"], tile["row"] - 0.12, label, ha="center", va="center",
                fontsize=9, color=ink, linespacing=1.0)
        ax.text(tile["col"], tile["row"] + 0.30, f"{value:,.0f}", ha="center", va="center",
                fontsize=10, fontweight="bold", color=ink)
        rows.append({"municipality": name, "tile_row": tile["row"], "tile_col": tile["col"],
                     "count": value, "grey_out_under_10": bool(small)})

    ax.text(0.5, 0.28, "Lake Ontario (north)", fontsize=9, fontstyle="italic",
            color=PALETTE["muted"], ha="left", va="center")
    ax.text(0.5, 3.75, "Lake Erie (south)", fontsize=9, fontstyle="italic",
            color=PALETTE["muted"], ha="left", va="center")

    # Colour key for this panel only.
    key = fig.add_axes([left, bottom - 0.045, width * 0.8, 0.012])
    cb = fig.colorbar(cm.ScalarMappable(norm=norm, cmap=cmap), cax=key,
                      orientation="horizontal", ticks=[0, vmax])
    cb.ax.set_xticklabels([f"0", f"{vmax:,.0f}"])
    cb.ax.tick_params(labelsize=9)
    cb.outline.set_visible(False)
    fig.text(left, bottom - 0.083, "Colour key: businesses per municipality (square-root scale)",
             fontsize=9, color=PALETTE["muted"], ha="left", va="top")
    fig.text(left, bottom - 0.105, total_label, fontsize=9, fontweight="bold",
             color=PALETTE["text"], ha="left", va="top")
    fig.text(left, bottom - 0.128, source_line, fontsize=7.5, color=PALETTE["muted"],
             ha="left", va="top", wrap=True)
    return rows


def check_banned_text(fig):
    """Banned-claims check on every piece of text drawn on the figure."""
    texts = [t.get_text() for t in fig.findobj(matplotlib.text.Text) if t.get_text().strip()]
    hits = [(t, word) for t in texts for word in BANNED if word in t.lower()]
    if hits:
        raise ValueError(f"Banned wording found on figure: {hits}")
    print(f"  banned-claims check: {len(texts)} text items, none of {BANNED} found")


# ----------------------------------------------------------------------- build
def build():
    cbc = cbc_counts()
    nei = nei_counts()
    if len(cbc) != 12 or len(nei) != 12:
        raise ValueError("Each panel needs exactly 12 municipalities (no Niagara total tile).")
    layout = read_layout(cbc.index)

    # Print the values behind the map (numbers check) and confirm the small-cell rule.
    print("  Panel A (CBC, Jan 2026) total:", f"{cbc.sum():,.0f}")
    print("  Panel B (NEI, 2025) total:    ", f"{nei.sum():,.0f}")
    print(pd.DataFrame({"CBC_Jan2026": cbc, "NEI_2025": nei}).sort_values("CBC_Jan2026", ascending=False).to_string())
    print(f"  small-cell check: smallest CBC {cbc.min():,.0f}, smallest NEI {nei.min():,.0f} "
          f"({'none under' if min(cbc.min(), nei.min()) >= SMALL_CELL else 'SOME UNDER'} {SMALL_CELL})")

    fig = new_figure("infographic")
    add_header(
        fig,
        "Where Niagara's businesses are (counts, two sources)",
        "Counts for the 12 local-area municipalities, from two sources.\n"
        "Schematic map, not to scale: equal tiles roughly follow geography.",
    )

    cbc_rows = draw_panel(
        fig, (0.04, 0.50, 0.44, 0.30),
        "A. Canadian Business Counts (CBC)", "Employer businesses, January 2026",
        cbc, layout,
        "Source: cbc_municipality_sector.csv, business_count,\nsummed by municipality.",
        f"Total, 12 municipalities: {cbc.sum():,.0f}",
    )
    nei_rows = draw_panel(
        fig, (0.53, 0.50, 0.44, 0.30),
        "B. Niagara Employment Inventory (NEI)", "Operating businesses, 2025",
        nei, layout,
        "Source: nei_municipality_sector.csv, operating_businesses,\n2025, summed by municipality.",
        f"Total, 12 municipalities: {nei.sum():,.0f}",
    )

    # Plain-words key (standards section 1): define CBC and NEI on the figure.
    fig.text(
        0.04, 0.275,
        "How to read this map",
        fontsize=10.5, fontweight="bold", color=PALETTE["text"], ha="left", va="top",
    )
    fig.text(
        0.04, 0.252,
        "CBC (Canadian Business Counts, Statistics Canada): a count of employer businesses.\n"
        "NEI (Niagara Employment Inventory, Niagara Region): a count of public-facing business records.\n"
        "The two sources count different things, so each panel has its own colour scale and total.\n"
        "They are never added, averaged or merged. Darker colour means a larger count, nothing more.",
        fontsize=9, color=PALETTE["text"], ha="left", va="top", linespacing=1.5,
    )

    add_footer(
        fig,
        "cbc_municipality_sector.csv (business_count, 2026-01); "
        "nei_municipality_sector.csv (operating_businesses, 2025).",
        "Counts show where each source's records sit. CBC and NEI are not added together.",
    )
    evidence_badge(fig, EVIDENCE_LABEL, y=0.915)  # below the title so they do not overlap

    check_banned_text(fig)

    # Data behind the figure: every number drawn is in this table.
    cbc_df = pd.DataFrame(cbc_rows).assign(
        panel="A", source_file="cbc_municipality_sector.csv", source_column="value (business_count)",
        period="January 2026", panel_total=cbc.sum(), evidence_label=EVIDENCE_LABEL)
    nei_df = pd.DataFrame(nei_rows).assign(
        panel="B", source_file="nei_municipality_sector.csv", source_column="value (operating_businesses)",
        period="2025", panel_total=nei.sum(), evidence_label=EVIDENCE_LABEL)
    plotted = pd.concat([cbc_df, nei_df], ignore_index=True)[
        ["panel", "source_file", "source_column", "period", "municipality", "tile_row", "tile_col",
         "count", "grey_out_under_10", "panel_total", "evidence_label"]]
    save_figure(fig, FIG_ID, SLUG, plotted)


if __name__ == "__main__":
    build()
