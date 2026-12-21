"""G11: hold-out comparison and prediction-interval diagnostics."""

import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "src"))

import matplotlib.pyplot as plt
import pandas as pd

from visual_style import (
    PALETTE,
    add_footer,
    add_header,
    new_figure,
    save_figure,
)

METHODS = ["B1_last_value", "B2_mean_last3", "C1_level_smoothing"]
METHOD_LABELS = {
    "B1_last_value": "Last value (B1)",
    "B2_mean_last3": "Mean last 3 (B2, adopted)",
    "C1_level_smoothing": "Level smoothing (C1)",
}


def build():
    outputs = REPO_ROOT / "models" / "outputs"
    metrics = pd.read_csv(outputs / "validation_metrics_overall.csv")
    coverage = pd.read_csv(outputs / "validation_interval_coverage.csv")
    cases = pd.read_csv(outputs / "validation_cases.csv")

    metrics = metrics[metrics["scoring"] == "all_years"].copy()
    metrics = metrics[metrics["method"].isin(METHODS)]
    if len(metrics) != 9:
        raise ValueError(f"G11 expected 9 all-years metric rows; found {len(metrics)}.")

    adopted_coverage = coverage[
        (coverage["scoring"] == "all_years")
        & (coverage["method"] == "B2_mean_last3")
    ].copy()
    if len(adopted_coverage) != 3:
        raise ValueError("G11 expected three interval-coverage rows for adopted B2.")

    # Use the all-sector series at the one-year horizon to show the actuals,
    # all three methods, and the adopted method's empirical interval where issued.
    holdout = cases[
        (cases["naics_sector_code"].astype(str) == "ALL")
        & (cases["horizon"] == 1)
        & (cases["method"].isin(METHODS))
    ].copy()
    if holdout.empty:
        raise ValueError("G11 could not find all-sector, one-year hold-out cases.")
    actual = holdout[["target_year", "actual"]].drop_duplicates()
    if actual["target_year"].duplicated().any():
        raise ValueError("G11 found inconsistent actual values for a target year.")
    wide = holdout.pivot(index="target_year", columns="method", values="forecast").reset_index()
    interval = holdout[holdout["method"] == "B2_mean_last3"][["target_year", "pi_low", "pi_high"]]
    plotted_holdout = actual.merge(wide, on="target_year", validate="one_to_one").merge(
        interval, on="target_year", validate="one_to_one"
    ).sort_values("target_year")

    plotted_metrics = metrics[["method", "horizon", "n_cases", "MAE_pp", "min_abs_error", "max_abs_error"]].copy()
    plotted_metrics["method_label"] = plotted_metrics["method"].map(METHOD_LABELS)
    plotted_coverage = adopted_coverage[["method", "horizon", "n_cases", "n_with_interval", "coverage", "nominal", "mean_width_pp"]].copy()
    plotted_coverage["method_label"] = "Mean last 3 (B2, adopted)"

    fig = new_figure()
    ax1 = fig.add_axes([0.10, 0.57, 0.84, 0.24])
    ax2 = fig.add_axes([0.10, 0.22, 0.84, 0.22])

    # Panel A: hold-out forecast comparison with the available B2 interval.
    years = plotted_holdout["target_year"]
    ax1.plot(years, plotted_holdout["actual"], marker="o", color=PALETTE["text"], linewidth=2, label="Actual")
    ax1.plot(years, plotted_holdout["B1_last_value"], marker="s", linestyle="--", color=PALETTE["benchmark"], label="Last value (B1)")
    ax1.plot(years, plotted_holdout["B2_mean_last3"], marker="o", color=PALETTE["niagara"], label="Mean last 3 (B2, adopted)")
    ax1.plot(years, plotted_holdout["C1_level_smoothing"], marker="^", linestyle=":", color=PALETTE["proxy"], label="Level smoothing (C1)")
    ax1.fill_between(
        years.to_numpy(dtype=float),
        plotted_holdout["pi_low"].to_numpy(dtype=float),
        plotted_holdout["pi_high"].to_numpy(dtype=float),
        color=PALETTE["niagara_alt"], alpha=0.22, hatch="//", linewidth=0,
        label="B2 empirical interval (where available)",
    )
    ax1.set_title("All-sector Ontario series: one-year hold-out", loc="left", fontsize=10, fontweight="bold")
    ax1.set_ylabel("Exit rate (%)")
    ax1.grid(axis="y", alpha=0.25)
    ax1.set_axisbelow(True)
    ax1.legend(frameon=False, fontsize=8, ncol=2, loc="best")

    # Panel B: pooled MAE across all 17 series for each forecast horizon.
    width = 0.22
    positions = {method: [] for method in METHODS}
    for offset, method in enumerate(METHODS):
        rows = plotted_metrics[plotted_metrics["method"] == method].sort_values("horizon")
        x = rows["horizon"].to_numpy(dtype=float) + (offset - 1) * width
        color = {
            "B1_last_value": PALETTE["benchmark"],
            "B2_mean_last3": PALETTE["niagara"],
            "C1_level_smoothing": PALETTE["proxy"],
        }[method]
        ax2.bar(x, rows["MAE_pp"], width=width, color=color, edgecolor=PALETTE["text"], linewidth=0.5,
                label=METHOD_LABELS[method])
        positions[method] = x
    ax2.set_title("Mean absolute error on the same rolling hold-out", loc="left", fontsize=10, fontweight="bold")
    ax2.set_xlabel("Forecast horizon (years ahead)")
    ax2.set_ylabel("MAE (percentage points)")
    ax2.set_xticks([1, 2, 3], ["1 year", "2 years", "3 years"])
    ax2.set_ylim(bottom=0)
    ax2.grid(axis="y", alpha=0.25)
    ax2.set_axisbelow(True)
    ax2.legend(frameon=False, fontsize=8, ncol=3, loc="upper left")

    coverage_text = "   ".join(
        f"{int(row.horizon)}y: {row.coverage:.0%} ({int(row.n_with_interval)}/{int(row.n_cases)} intervals)"
        for row in plotted_coverage.itertuples(index=False)
    )
    fig.text(0.10, 0.865, f"B2 interval coverage (nominal 80%): {coverage_text}", fontsize=8, color=PALETTE["text"])

    add_header(
        fig,
        "Ontario model: hold-out diagnostics",
        "Ontario business-exit-rate benchmark | 17 series, 2012–2023 rolling-origin validation; one-year all-sector example",
    )
    add_footer(
        fig,
        "models/outputs/validation_cases.csv; validation_metrics_overall.csv; validation_interval_coverage.csv (validation outputs).",
        "Ontario benchmark, not a Niagara result. B2 is adopted; interval coverage is below nominal at every horizon. Exit is not closure or succession.",
        evidence_label="benchmark_not_niagara",
    )

    # One tidy CSV carries the exact plotted values for each panel without
    # multiplying unrelated hold-out, metric and coverage rows together.
    holdout_export = plotted_holdout.copy()
    holdout_export["record_type"] = "one_year_all_sector_holdout"
    metric_export = plotted_metrics.copy()
    metric_export["record_type"] = "pooled_mae_by_horizon"
    coverage_export = plotted_coverage.copy()
    coverage_export["record_type"] = "adopted_method_interval_coverage"
    plotted = pd.concat([holdout_export, metric_export, coverage_export], ignore_index=True, sort=False)
    return save_figure(fig, "G11", "model_diagnostics", plotted)


if __name__ == "__main__":
    build()
