#!/usr/bin/env python3
"""IG06: Estimated jobs in Niagara's small-business base (Deliverable 4.3).

Reads   data/processed/layer/core_municipality_sector.csv  (through load_layer)
Writes  visuals/infographics/IG06_estimated_jobs.png and .pdf
        visuals/data/IG06_estimated_jobs.csv  (low, mid and high for every bar)

These are ESTIMATES of jobs, built from Canadian Business Counts size bands. They are a
proxy, not observed employment, cover employer businesses only, and are NOT an exposure
or risk figure.

Run from anywhere:  python visuals/scripts/fig_IG06_estimated_jobs.py
"""
import math
import re
import sys
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Patch, Rectangle  # noqa: E402
from matplotlib.ticker import FuncFormatter  # noqa: E402

from visual_style import (PALETTE, add_footer, add_header, load_layer,  # noqa: E402
                          municipalities_only, new_figure, niagara_total, save_figure,
                          style_for)

FIG_ID, SLUG = "IG06", "estimated_jobs"
SECTION_04 = ROOT / "reports/research_report/04_findings_niagara.md"
TOL = 0.5                          # jobs; the layer stores midpoints to one decimal
TOP_SECTORS = 10
BANNED = ["employs", "exposed", "exposure", "at risk", "risk", "will close", "owners are aging"]

STYLE = style_for("proxy")         # orange, hatched
FIG_H = 11.69                      # A4 portrait height in inches (layout below is in inches)
FIG_W = 8.27
AX_LEFT, AX_WIDTH = 3.50, 3.85     # shared plot area so the three panels line up (inches)


def half_up(x):
    """Round half up: 212,090.5 shows as 212,091 (Python's round() would give 212,090)."""
    return int(math.floor(float(x) + 0.5))


def fmt(x):
    return f"{half_up(x):,}"


def ax_in(fig, left, top, width, height):
    """Axes placed in inches from the top-left corner of the page."""
    return fig.add_axes([left / FIG_W, 1 - (top + height) / FIG_H, width / FIG_W, height / FIG_H])


# ------------------------------------------------------------------ data
def collect(core):
    muni = municipalities_only(core)
    niag = niagara_total(core)       # one Niagara row per sector; never added to the municipality rows
    for df in (muni, niag):
        df["jobs_high_open"] = df["jobs_high_open"].map({True: True, False: False}).fillna(False).astype(bool)

    def agg(g):
        return pd.Series({
            "jobs_low": g["jobs_low"].sum(min_count=1), "jobs_mid": g["jobs_mid"].sum(min_count=1),
            "jobs_high": g["jobs_high"].sum(min_count=1), "jobs_high_open": bool(g["jobs_high_open"].any()),
            "n_cells_without_cbc_record": int(g["jobs_low"].isna().sum())})

    by_muni = muni.groupby("geography").apply(agg, include_groups=False).reset_index()
    by_muni = by_muni.sort_values("jobs_mid", ascending=False).reset_index(drop=True)
    by_sector = (niag.groupby(["naics_sector_code", "naics_sector_label"]).apply(agg, include_groups=False)
                 .reset_index().sort_values("jobs_mid", ascending=False).reset_index(drop=True))
    total = agg(niag)
    return {"muni": muni, "niag": niag, "by_muni": by_muni, "by_sector": by_sector, "total": total,
            "all_rows_mid": float(core["jobs_mid"].sum())}


def parse_section_04():
    """Read Table 1 (municipality midpoints) and Table 5 (low, midpoint, high) from Section 04."""
    if not SECTION_04.exists():
        return None
    text = SECTION_04.read_text(encoding="utf-8")
    num = lambda s: float(s.replace(",", "").replace("\u2212", "-"))
    t1 = {}
    block = text.split("**Table 1.", 1)[1].split("Source:", 1)[0] if "**Table 1." in text else ""
    for line in block.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 4 and re.fullmatch(r"[\d,]+", cells[3] or ""):
            t1[cells[0]] = num(cells[3])
    t5 = {}
    block = text.split("**Table 5.", 1)[1].split("Source:", 1)[0] if "**Table 5." in text else ""
    for line in block.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 2 and re.fullmatch(r"[\d,]+", cells[1] or ""):
            t5[cells[0]] = num(cells[1])
    return {"table1": t1, "table5": t5}


def run_checks(core, d):
    """Number checks. Differences are reported, never adjusted."""
    problems, log = [], []
    tot = d["total"]
    muni_mid = float(d["by_muni"]["jobs_mid"].sum())
    log.append(f"Niagara estimated jobs, from the Niagara rows: low {tot['jobs_low']:,.0f}, "
               f"midpoint {tot['jobs_mid']:,.1f}, high {tot['jobs_high']:,.0f}")
    log.append(f"Sum of the {len(d['by_muni'])} municipal midpoints: {muni_mid:,.1f}")
    log.append(f"Sum of ALL core rows (municipality + Niagara): {d['all_rows_mid']:,.1f} "
               "(double counts, never used)")
    if abs(muni_mid - float(tot["jobs_mid"])) > TOL:
        problems.append("municipal midpoints do not sum to the Niagara total")
    if abs(d["all_rows_mid"] - 2 * float(tot["jobs_mid"])) > 2 * TOL:
        problems.append("all rows do not sum to twice the Niagara total")
    if "geography_total_jobs_mid" in core.columns:
        for geo, val in core.groupby("geography")["geography_total_jobs_mid"].first().items():
            mine = (float(tot["jobs_mid"]) if geo == "Niagara"
                    else float(d["by_muni"].set_index("geography").loc[geo, "jobs_mid"]))
            if abs(float(val) - mine) > TOL:
                problems.append(f"geography_total_jobs_mid differs for {geo}")
    for label, frame in (("municipality", d["by_muni"]), ("sector", d["by_sector"])):
        if not ((frame["jobs_low"] <= frame["jobs_mid"]) & (frame["jobs_mid"] <= frame["jobs_high"])).all():
            problems.append(f"low <= midpoint <= high fails for a {label} bar")
    n_empty = int(d["muni"]["jobs_low"].isna().sum())
    n_open = int(core["jobs_high_open"].map({True: True, False: False}).fillna(False).astype(bool).sum())
    log.append(f"Municipality rows with empty job values (kept missing, never zero): {n_empty}")
    log.append(f"Core rows with jobs_high_open = True: {n_open} of {len(core)}")

    s04 = parse_section_04()
    if s04 is None:
        log.append("Section 04 not found: Table 1 and Table 5 not compared")
    else:
        t1 = s04["table1"]
        mism = []
        for _, r in d["by_muni"].iterrows():
            shown = half_up(r["jobs_mid"])
            if r["geography"] not in t1:
                mism.append(f"{r['geography']} missing from Table 1")
            elif int(t1[r["geography"]]) != shown:
                mism.append(f"{r['geography']}: figure {shown:,} vs Table 1 {int(t1[r['geography']]):,}")
        log.append(f"Municipal midpoints vs Table 1 of 04_findings_niagara.md ({len(t1)} rows read): "
                   + ("all match" if not mism and len(t1) == len(d['by_muni']) else "DIFFERENCES"))
        log.append(f"  Table 1 values add to {sum(t1.values()):,.0f}; unrounded municipal sum is "
                   f"{muni_mid:,.1f} (each Table 1 value is rounded half up)")
        problems += mism
        t5 = s04["table5"]
        for key, col in (("Low estimate", "jobs_low"), ("Midpoint estimate", "jobs_mid"), ("High estimate", "jobs_high")):
            if key in t5 and abs(t5[key] - half_up(tot[col])) > 0:
                problems.append(f"Table 5 {key} {t5[key]:,.0f} vs layer {half_up(tot[col]):,}")
    print("IG06 checks:\n  " + "\n  ".join(log))
    return problems


# ------------------------------------------------------------------ drawing
def range_bars(ax, frame, labels, xmax, bar_h=0.58):
    """Hatched bar = midpoint; line = low to high; open triangle = high estimate is a floor."""
    y = np.arange(len(frame))[::-1]
    ax.set_xlim(0, xmax)
    ax.set_ylim(-0.6, len(frame) - 0.4)
    ax.barh(y, frame["jobs_mid"], height=bar_h, facecolor=STYLE["color"], edgecolor=PALETTE["text"],
            hatch=STYLE["hatch"], linewidth=0.5, zorder=2)
    pad = xmax * 0.02
    for yi, (_, r) in zip(y, frame.iterrows()):
        ax.plot([r["jobs_low"], r["jobs_high"]], [yi, yi], color=PALETTE["text"], lw=1.6, zorder=4)
        ax.plot([r["jobs_low"]] * 2, [yi - 0.2, yi + 0.2], color=PALETTE["text"], lw=1.6, zorder=4)
        if bool(r["jobs_high_open"]):
            ax.plot(r["jobs_high"], yi, marker=">", ms=7.5, mfc="white", mec=PALETTE["text"], mew=1.3, zorder=5)
            lab_x = r["jobs_high"] + pad * 2.2
        else:
            ax.plot([r["jobs_high"]] * 2, [yi - 0.2, yi + 0.2], color=PALETTE["text"], lw=1.6, zorder=4)
            lab_x = r["jobs_high"] + pad
        ax.text(lab_x, yi, fmt(r["jobs_mid"]), va="center", ha="left", fontsize=9, color=PALETTE["text"])
    ax.set_yticks(y)
    ax.set_yticklabels(labels, linespacing=0.95)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{int(v):,}"))
    ax.grid(axis="x", color=PALETTE["grey_out"], lw=0.7, zorder=0)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0)


def draw(core, d, texts):
    tot = d["total"]
    n_muni = len(d["by_muni"])
    fig = new_figure("infographic")
    say = lambda s: texts.append(s) or s

    title = say("Estimated jobs in Niagara's small-business base")
    subtitle = say(f"Estimated from Canadian Business Counts size bands, Niagara Region ({n_muni} municipalities), "
                   "January 2026. An estimate, not observed employment; employer businesses only.")
    add_header(fig, title, subtitle)

    # ---- panel 1: Niagara total
    ax1 = ax_in(fig, AX_LEFT, 1.72, AX_WIDTH, 0.62)
    one = pd.DataFrame([{"jobs_low": tot["jobs_low"], "jobs_mid": tot["jobs_mid"], "jobs_high": tot["jobs_high"],
                         "jobs_high_open": tot["jobs_high_open"]}])
    xmax1 = float(tot["jobs_high"]) * 1.30
    range_bars(ax1, one, ["Niagara"], xmax1)
    ax1.set_ylim(-0.55, 1.75)
    ax1.set_xticks(np.arange(0, xmax1, 100000))
    ax1.set_xlabel(say("Estimated jobs (midpoint, with low-to-high range)"), labelpad=2)
    ax1.set_title(say("1. Niagara total, estimated jobs"), loc="left", fontweight="bold", pad=22)
    call = say(f"about {fmt(tot['jobs_mid'])} estimated jobs (midpoint)")
    ax1.text(float(tot["jobs_mid"]), 1.22, call, ha="center", va="center", fontsize=10.5, fontweight="bold",
             color=PALETTE["text"], clip_on=False)
    lo_txt, hi_txt = f"low {fmt(tot['jobs_low'])}", f"high {fmt(tot['jobs_high'])} (a floor)"
    ax1.text(float(tot["jobs_low"]), 0.52, lo_txt, ha="center", va="bottom", fontsize=9, color=PALETTE["text"])
    ax1.text(float(tot["jobs_high"]), 0.52, hi_txt, ha="center", va="bottom", fontsize=9, color=PALETTE["text"])
    texts += [lo_txt, hi_txt]

    # ---- box: how these are estimated, with the key to the symbols
    note = str(core["jobs_note"].dropna().iloc[0])
    box_title = say("How these are estimated")
    body = say("Each Canadian Business Counts size band gets a low, midpoint and high number of employees per business "
               "(its minimum, midpoint and maximum); estimated jobs = businesses in the band x that number, added up. "
               "The 500+ band has no maximum, so it uses 500 for all three; where it applies, the high estimate is a "
               "floor, not a true maximum. " + note + " Cells with no Canadian Business Counts record are left out, "
               "not counted as zero. Municipality values are rounded, so they may not add exactly to the Niagara total.")
    bx_l, bx_t, bx_w, bx_h = 0.45, 2.85, 7.37, 1.62
    axb = ax_in(fig, bx_l, bx_t, bx_w, bx_h)
    axb.axis("off")
    axb.add_patch(Rectangle((0, 0), 1, 1, transform=axb.transAxes, facecolor="#F4F6F8", edgecolor=PALETTE["muted"],
                            lw=0.9, clip_on=False))
    axb.text(0.02, 0.94, box_title, transform=axb.transAxes, va="top", fontsize=10.5, fontweight="bold",
             color=PALETTE["text"])
    axb.text(0.02, 0.78, "\n".join(textwrap.wrap(body, 104)), transform=axb.transAxes, va="top", fontsize=9,
             color=PALETTE["text"], linespacing=1.3)
    handles = [Patch(facecolor=STYLE["color"], edgecolor=PALETTE["text"], hatch=STYLE["hatch"],
                     label="Midpoint (bar, number)"),
               Line2D([0], [0], color=PALETTE["text"], lw=1.6, marker="|", ms=9, label="Low to high (line)"),
               Line2D([0], [0], color=PALETTE["text"], lw=1.6, marker=">", ms=7.5, mfc="white", mec=PALETTE["text"],
                      label="High is a floor (open 500+ band)")]
    texts += [h.get_label() for h in handles]
    axb.legend(handles=handles, loc="lower left", bbox_to_anchor=(0.01, 0.01), ncol=3, frameon=False, fontsize=9,
               handlelength=1.6, columnspacing=1.6, handletextpad=0.5)

    # ---- panel 2: municipalities
    bm = d["by_muni"]
    ax2 = ax_in(fig, AX_LEFT, 4.92, AX_WIDTH, 1.85)
    range_bars(ax2, bm, list(bm["geography"]), float(bm["jobs_high"].max()) * 1.2)
    ax2.set_xlabel(say("Estimated jobs (midpoint, with low-to-high range)"), labelpad=2)
    ax2.set_title(say(f"2. Estimated jobs by municipality ({n_muni} municipalities)"), loc="left", fontweight="bold", pad=5)

    # ---- panel 3: sectors
    bs = d["by_sector"].head(TOP_SECTORS)
    ax3 = ax_in(fig, AX_LEFT, 7.72, AX_WIDTH, 1.85)
    wrapped = ["\n".join(textwrap.wrap(s, 47)) for s in bs["naics_sector_label"]]
    range_bars(ax3, bs, wrapped, float(bs["jobs_high"].max()) * 1.2)
    ax3.set_xlabel(say("Estimated jobs (midpoint, with low-to-high range)"), labelpad=2)
    ax3.set_title(say(f"3. Estimated jobs by sector ({TOP_SECTORS} largest by midpoint)"), loc="left", fontweight="bold", pad=5)

    key = say("Key. CBC: Canadian Business Counts, a Statistics Canada count of employer businesses. NAICS: North American "
              "Industry Classification System, which groups businesses into sectors. Proxy: an indirect measure of "
              "something the data do not measure directly.")
    fig.text(0.04, 0.098, "\n".join(textwrap.wrap(key, 116)), fontsize=9, color=PALETTE["muted"], ha="left",
             va="bottom", linespacing=1.25)

    source = say("core_municipality_sector.csv, columns jobs_low, jobs_mid, jobs_high (Niagara rows for panels 1 and 3; "
                 "municipality rows summed over sectors for panel 2). Canadian Business Counts, January 2026.")
    caveat = say("Estimated from size bands, not observed employment, employer businesses only.")
    add_footer(fig, source, caveat, evidence_label="proxy")
    return fig


def plotted_data(d):
    parts = []
    t = d["total"]
    parts.append(pd.DataFrame([{"panel": "1_total", "geography": "Niagara", "naics_sector_code": "ALL",
                                "naics_sector_label": "All sectors",
                                "jobs_low": t["jobs_low"], "jobs_mid": t["jobs_mid"], "jobs_high": t["jobs_high"],
                                "jobs_high_open": t["jobs_high_open"],
                                "n_cells_without_cbc_record": t["n_cells_without_cbc_record"]}]))
    m = d["by_muni"].copy()
    m.insert(0, "panel", "2_municipality")
    m["naics_sector_code"], m["naics_sector_label"] = "ALL", "All sectors"
    parts.append(m)
    s = d["by_sector"].head(TOP_SECTORS).copy()
    s.insert(0, "panel", "3_sector")
    s["geography"] = "Niagara"
    parts.append(s)
    out = pd.concat(parts, ignore_index=True)
    for c in ("jobs_low", "jobs_mid", "jobs_high"):
        out[c] = out[c].astype(float).round(1)
        out[f"{c}_shown"] = out[c].map(half_up)          # the whole-number value printed on the figure
    out["unit"] = "estimated_jobs"
    out["evidence_type"] = "proxy"
    out["note"] = "Estimated from size bands. Not observed employment. Employer businesses only."
    return out[["panel", "geography", "naics_sector_code", "naics_sector_label", "jobs_low", "jobs_mid", "jobs_high",
                "jobs_low_shown", "jobs_mid_shown", "jobs_high_shown", "jobs_high_open",
                "n_cells_without_cbc_record", "unit", "evidence_type", "note"]]


def alt_text(d):
    t = d["total"]
    bm = d["by_muni"]
    return (f"Horizontal bar charts of estimated jobs in Niagara's small-business base, estimated from Canadian Business "
            f"Counts size bands for January 2026: about {fmt(t['jobs_mid'])} jobs in total at the midpoint, within a range of "
            f"{fmt(t['jobs_low'])} to {fmt(t['jobs_high'])}. Bars show the midpoint estimate for each of {len(bm)} municipalities "
            f"and the {TOP_SECTORS} largest sectors with a line for the low-to-high range; {bm.loc[0, 'geography']} "
            f"({fmt(bm.loc[0, 'jobs_mid'])}) and {bm.loc[1, 'geography']} ({fmt(bm.loc[1, 'jobs_mid'])}) are largest, and "
            "the high estimate is a floor where the open-ended 500+ band applies.")


def build():
    core = load_layer("core_municipality_sector")
    d = collect(core)
    problems = run_checks(core, d)
    if problems:
        sys.exit("IG06 NOT BUILT. Report these to the layer or section owner; do not adjust numbers:\n  - "
                 + "\n  - ".join(problems))
    texts = []
    fig = draw(core, d, texts)
    low = " ".join(texts).lower()
    hits = [w for w in BANNED if re.search(r"\b" + re.escape(w) + r"\b", low)]
    if hits:
        sys.exit(f"Banned wording on the figure: {hits}")
    print("Banned-claims check on every word on the figure: none found")
    paths = save_figure(fig, FIG_ID, SLUG, plotted_data(d))
    print("Alt text:", alt_text(d))
    return paths


if __name__ == "__main__":
    build()
