"""Shared style and helpers for all Week 8 figures (Deliverables 4.3 and 4.4).

Every figure script imports from this file so that all figures look like one set,
carry the same labels, and are saved the same way. Rules are in
visuals/VISUAL_STANDARDS.md.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # no screen needed; same output on every machine
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[1]
LAYER_DIR = REPO_ROOT / "data" / "processed" / "layer"
VISUALS_DIR = REPO_ROOT / "visuals"

TEAM_FOOTER = (
    "Niagara Succession Signal | DataraFlow Founder Challenge 2026 | DF-FC-2026-001"
)

# Colour-blind-safe palette (Okabe-Ito). Defined once; use these names only.
PALETTE = {
    "niagara": "#0072B2",      # blue: Niagara observed data
    "niagara_alt": "#56B4E9",  # light blue: second Niagara source or series
    "proxy": "#E69F00",        # orange: proxy (always hatched)
    "context": "#009E73",      # green-teal: context
    "benchmark": "#8C8C8C",    # grey: Ontario or Canada benchmark
    "grey_out": "#D9D9D9",     # cells under 10 and missing data
    "text": "#1F1F1F",
    "muted": "#595959",
}

# The four evidence labels from REPORT_STANDARDS.md and how each is drawn.
EVIDENCE = {
    "observed_niagara": {
        "tag": "OBSERVED: NIAGARA",
        "color": PALETTE["niagara"],
        "hatch": None,
    },
    "proxy": {
        "tag": "PROXY (ESTIMATE)",
        "color": PALETTE["proxy"],
        "hatch": "///",
    },
    "context": {
        "tag": "CONTEXT",
        "color": PALETTE["context"],
        "hatch": None,
    },
    "benchmark_not_niagara": {
        "tag": "BENCHMARK, NOT A NIAGARA RESULT",
        "color": PALETTE["benchmark"],
        "hatch": None,
    },
}

# Fixed fonts and PDF settings so a rebuild gives identical files.
plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.titlesize": 11,
        "axes.labelsize": 10,
        "xtick.labelsize": 9,
        "ytick.labelsize": 9,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "pdf.fonttype": 42,
        "savefig.facecolor": "white",
    }
)

GRAPH_SIZE_IN = (9.0, 5.5)         # x 200 dpi = 1800 x 1100 px
INFOGRAPHIC_SIZE_IN = (8.27, 11.69)  # A4 portrait; x 300 dpi = 2480 x 3508 px
GRAPH_DPI = 200
INFOGRAPHIC_DPI = 300


def style_for(evidence_label):
    """Return the drawing style (tag, colour, hatch) for an evidence label."""
    if evidence_label not in EVIDENCE:
        raise ValueError(
            f"Unknown evidence label {evidence_label!r}. Use one of {list(EVIDENCE)}"
        )
    return EVIDENCE[evidence_label]


# ---------------------------------------------------------------- layer reading
def load_layer(name):
    """Read data/processed/layer/<name>.csv (name with or without .csv)."""
    name = name[:-4] if name.endswith(".csv") else name
    path = LAYER_DIR / f"{name}.csv"
    if not path.exists():
        raise FileNotFoundError(f"Layer file not found: {path}")
    return pd.read_csv(path)


def municipalities_only(df):
    """Keep the 12 municipality rows. Drops the Niagara total row.

    The core, CBC and census tables hold a total row (geography_level
    'niagara_cd') beside the municipalities. Summing both doubles the total.
    """
    out = df[df["geography_level"] == "municipality"].copy()
    if out.empty:
        raise ValueError("No municipality rows found. Check geography_level.")
    return out


def niagara_total(df):
    """Keep only the Niagara total row(s)."""
    out = df[df["geography_level"] == "niagara_cd"].copy()
    if out.empty:
        raise ValueError("No Niagara total rows found in this table.")
    return out


# --------------------------------------------------------------- figure frames
def new_figure(kind="graph"):
    """Create a blank figure at the standard size. kind: 'graph' or 'infographic'."""
    size = GRAPH_SIZE_IN if kind == "graph" else INFOGRAPHIC_SIZE_IN
    fig = plt.figure(figsize=size)
    fig.kind = kind
    return fig


def add_header(fig, title, subtitle):
    """Plain-words title and a source, geography and period subtitle."""
    fig.text(0.04, 0.965, title, fontsize=15, fontweight="bold",
             color=PALETTE["text"], ha="left", va="top", wrap=True)
    fig.text(0.04, 0.92, subtitle, fontsize=9.5, color=PALETTE["muted"],
             ha="left", va="top", wrap=True)


def evidence_badge(fig, evidence_label, x=0.96, y=0.965):
    """Coloured tag in the top-right corner naming the evidence label."""
    s = style_for(evidence_label)
    fig.text(x, y, s["tag"], fontsize=8, fontweight="bold", color="white",
             ha="right", va="top",
             bbox=dict(boxstyle="round,pad=0.35", fc=s["color"], ec="none"))


def add_footer(fig, source, caveat, evidence_label=None):
    """Source line, one-line caveat, and the project footer."""
    fig.text(0.04, 0.062, f"Source: {source}", fontsize=7.5,
             color=PALETTE["muted"], ha="left", va="bottom", wrap=True)
    fig.text(0.04, 0.038, caveat, fontsize=7.5, fontstyle="italic",
             color=PALETTE["text"], ha="left", va="bottom", wrap=True)
    fig.text(0.04, 0.012, TEAM_FOOTER, fontsize=7, color=PALETTE["muted"],
             ha="left", va="bottom")
    if evidence_label:
        evidence_badge(fig, evidence_label)


def save_figure(fig, fig_id, slug, plotted_df, folder=None):
    """Write PNG, PDF and the plotted-data CSV in one call.

    folder: 'infographics' or 'graphs' (default chosen from the figure kind).
    plotted_df: the exact data drawn, including every number shown on the figure.
    Returns the three paths.
    """
    kind = getattr(fig, "kind", "graph")
    folder = folder or ("infographics" if kind == "infographic" else "graphs")
    dpi = INFOGRAPHIC_DPI if kind == "infographic" else GRAPH_DPI
    out_dir = VISUALS_DIR / folder
    data_dir = VISUALS_DIR / "data"
    out_dir.mkdir(parents=True, exist_ok=True)
    data_dir.mkdir(parents=True, exist_ok=True)

    stem = f"{fig_id}_{slug}"
    png = out_dir / f"{stem}.png"
    pdf = out_dir / f"{stem}.pdf"
    csv = data_dir / f"{stem}.csv"

    # Fixed metadata (no timestamps) so rebuilds are byte-identical.
    fig.savefig(png, dpi=dpi, metadata={"Software": None})
    fig.savefig(pdf, metadata={"CreationDate": None, "Creator": None,
                               "Producer": None})
    plotted_df.to_csv(csv, index=False)
    plt.close(fig)

    for p in (png, pdf, csv):
        print(f"  wrote {p.relative_to(REPO_ROOT)}")
    return png, pdf, csv
