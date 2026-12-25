
"""G10: Census population age context vs CBC micro-business proxy."""

import sys
from pathlib import Path

# Allow this script to import the shared visual style helper from src/.
REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "src"))

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from scipy.stats import spearmanr

from visual_style import (
    PALETTE,
    add_footer,
    add_header,
    load_layer,
    save_figure,
)

RANDOM_SEED = 42
BOOTSTRAP_RESAMPLES = 10_000

MUNICIPALITIES = [
    "Fort Erie",
    "Grimsby",
    "Lincoln",
    "Niagara Falls",
    "Niagara-on-the-Lake",
    "Pelham",
    "Port Colborne",
    "St. Catharines",
    "Thorold",
    "Wainfleet",
    "Welland",
    "West Lincoln",
]


def bootstrap_spearman(x, y):
    """Return deterministic percentile CI and valid bootstrap count."""
    rng = np.random.default_rng(RANDOM_SEED)
    correlations = []

    for _ in range(BOOTSTRAP_RESAMPLES):
        indices = rng.integers(0, len(x), size=len(x))
        sample_x = x[indices]
        sample_y = y[indices]

        # Constant samples do not have a defined Spearman correlation.
        if np.unique(sample_x).size < 2 or np.unique(sample_y).size < 2:
            continue

        rho = spearmanr(sample_x, sample_y).statistic

        if np.isfinite(rho):
            correlations.append(rho)

    if not correlations:
        raise ValueError("G10 produced no valid bootstrap correlations.")

    lower, upper = np.percentile(correlations, [2.5, 97.5])

    return float(lower), float(upper), len(correlations)


def build():
    census = load_layer("context_census_age_municipality")
    cbc = load_layer("cbc_municipality_sector")

    # Filter Census 2021 population aged 65+ context.
    census = census[
        (census["geography_level"] == "municipality")
        & (census["geography"].isin(MUNICIPALITIES))
        & (census["year"].astype(str) == "2021")
        & (census["measure"] == "share_65_plus")
    ].copy()

    # Filter CBC January 2026 micro-business proxy.
    cbc = cbc[
        (cbc["geography_level"] == "municipality")
        & (cbc["geography"].isin(MUNICIPALITIES))
        & (cbc["ref_period"] == "2026-01")
        & (cbc["measure"] == "micro_business_share_1_4")
    ].copy()

    # Validate source evidence labels and statuses.
    if set(census["evidence_type"]) != {"context"}:
        raise ValueError("G10 Census records must all be labelled context.")

    if set(cbc["evidence_type"]) != {"proxy"}:
        raise ValueError("G10 CBC records must all be labelled proxy.")

    if not (census["value_status"] == "ok").all():
        raise ValueError("G10 Census records contain non-ok statuses.")

    if not (cbc["value_status"] == "ok").all():
        raise ValueError("G10 CBC records contain non-ok statuses.")

    # Validate one record per municipality in each source.
    if census["geography"].duplicated().any():
        raise ValueError("G10 Census data contains duplicate municipalities.")

    if cbc["geography"].duplicated().any():
        raise ValueError("G10 CBC data contains duplicate municipalities.")

    if len(census) != 12 or len(cbc) != 12:
        raise ValueError(
            f"G10 expected 12 records per source; "
            f"found Census={len(census)}, CBC={len(cbc)}."
        )

    census["value"] = pd.to_numeric(census["value"], errors="raise")
    cbc["value"] = pd.to_numeric(cbc["value"], errors="raise")

    census_values = census[
        ["geography", "value", "evidence_type"]
    ].rename(
        columns={
            "value": "share_65_plus_2021",
            "evidence_type": "census_evidence_type",
        }
    )

    cbc_values = cbc[
        ["geography", "value", "evidence_type"]
    ].rename(
        columns={
            "value": "micro_business_share_1_4_2026",
            "evidence_type": "cbc_evidence_type",
        }
    )

    # Join the two sources and validate the municipality matches.
    plotted = census_values.merge(
        cbc_values,
        on="geography",
        how="outer",
        validate="one_to_one",
        indicator=True,
    )

    if not (plotted["_merge"] == "both").all() or len(plotted) != 12:
        raise ValueError(
            "G10 municipality join did not produce 12 matched rows."
        )

    plotted = plotted.drop(columns="_merge")
    plotted["municipality"] = plotted["geography"]

    plotted = plotted[
        [
            "municipality",
            "share_65_plus_2021",
            "micro_business_share_1_4_2026",
            "census_evidence_type",
            "cbc_evidence_type",
        ]
    ].sort_values("municipality").reset_index(drop=True)

    x = plotted["share_65_plus_2021"].to_numpy(dtype=float)
    y = plotted["micro_business_share_1_4_2026"].to_numpy(dtype=float)

    # Calculate Spearman correlation and bootstrap confidence interval.
    rho = float(spearmanr(x, y).statistic)
    ci_lower, ci_upper, valid_draws = bootstrap_spearman(x, y)

    plotted["spearman_rho"] = rho
    plotted["bootstrap_ci_95_lower"] = ci_lower
    plotted["bootstrap_ci_95_upper"] = ci_upper
    plotted["bootstrap_valid_draws"] = valid_draws
    plotted["bootstrap_seed"] = RANDOM_SEED

    no_clear_relationship = ci_lower <= 0 <= ci_upper

    if no_clear_relationship:
        interpretation = (
            "No clear relationship across the 12 municipalities."
        )
    else:
        interpretation = (
            "Descriptive association across the 12 municipalities only."
        )

    # Create the scatter plot.
    fig = plt.figure()
    ax = fig.add_axes([0.12, 0.25, 0.80, 0.55])

    context_color = PALETTE["context"]
    proxy_color = PALETTE["proxy"]

    ax.scatter(
        x,
        y,
        s=65,
        color=proxy_color,
        edgecolor=PALETTE["text"],
        linewidth=0.8,
        zorder=3,
        label="CBC micro-business share (proxy)",
    )

    # Label all 12 municipality points.
    for row in plotted.itertuples(index=False):
        ax.annotate(
            row.municipality,
            (
                row.share_65_plus_2021,
                row.micro_business_share_1_4_2026,
            ),
            xytext=(5, 5),
            textcoords="offset points",
            fontsize=7,
        )

    ax.set_xlabel(
        "Population aged 65+ (%) — Census 2021 (context)",
        color=context_color,
    )

    ax.set_ylabel(
        "Businesses with 1–4 employees (%) — Jan 2026 (proxy)",
        color=proxy_color,
    )

    ax.tick_params(axis="x", colors=context_color)
    ax.tick_params(axis="y", colors=proxy_color)

    ax.grid(alpha=0.25)
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)

    # Display correlation and confidence interval.
    ax.text(
        0.02,
        0.97,
        f"Spearman's rho = {rho:.2f}\n"
        f"95% bootstrap CI: [{ci_lower:.2f}, {ci_upper:.2f}]",
        transform=ax.transAxes,
        ha="left",
        va="top",
        fontsize=8,
        bbox={
            "boxstyle": "round,pad=0.4",
            "facecolor": "white",
            "edgecolor": PALETTE["muted"],
            "alpha": 0.9,
        },
    )

    add_header(
        fig,
        "Population age and micro-business share",
        "12 Niagara municipalities | Census 2021 context vs CBC January 2026 proxy",
    )

    add_footer(
        fig,
        "Statistics Canada Census 2021; Canadian Business Counts, January 2026.",
        (
            "12 municipalities only. Correlation is not causation. "
            "Population age is not owner age. "
            "The two measures are from different years (2021 and 2026)."
        ),
    )

    fig.text(
        0.12,
        0.16,
        interpretation,
        fontsize=8.5,
        fontweight="bold",
        color=PALETTE["text"],
    )

    fig.text(
        0.12,
        0.125,
        "Green-teal = Census context | Orange = CBC proxy estimate",
        fontsize=8,
        color=PALETTE["muted"],
    )

    print(f"G10 Spearman rho: {rho:.4f}")
    print(
        f"G10 bootstrap 95% CI: "
        f"[{ci_lower:.4f}, {ci_upper:.4f}]"
    )
    print(
        f"G10 valid bootstrap draws: "
        f"{valid_draws}/{BOOTSTRAP_RESAMPLES}"
    )
    print(f"G10 interpretation: {interpretation}")

    return save_figure(
        fig,
        "G10",
        "age_business_mix_correlation",
        plotted,
    )


if __name__ == "__main__":
    build()
