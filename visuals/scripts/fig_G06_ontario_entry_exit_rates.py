"""G06: Ontario business entry and exit rates, 2012–2023."""

import matplotlib.pyplot as plt
import pandas as pd

from visual_style import (
    PALETTE,
    add_footer,
    add_header,
    load_layer,
    new_figure,
    save_figure,
)


def build():
    df = load_layer("benchmark_ontario_dynamics_sector")

    df = df[
        (df["naics_sector_code"] == "ALL")
        & (df["measure"].isin(["entry_rate", "exit_rate"]))
        & (df["row_type"] == "yearly")
        & (df["value_status"] == "ok")
        & (df["evidence_type"] == "benchmark_not_niagara")
    ].copy()

    df["year"] = pd.to_numeric(df["year"], errors="raise")
    df["value"] = pd.to_numeric(df["value"], errors="raise")
    df = df.sort_values(["year", "measure"])

    expected = 24
    if len(df) != expected:
        raise ValueError(f"G06 expected {expected} observations; found {len(df)}.")

    if df.groupby("measure")["year"].nunique().to_dict() != {
        "entry_rate": 12,
        "exit_rate": 12,
    }:
        raise ValueError("G06 must contain 12 years for each rate.")

    if set(df["evidence_type"]) != {"benchmark_not_niagara"}:
        raise ValueError("G06 contains an unexpected evidence type.")

    plotted = df[["year", "measure", "value", "evidence_type"]].copy()
    plotted = plotted.rename(columns={"value": "rate_percent"})

    fig = new_figure()
    ax = fig.add_axes([0.10, 0.19, 0.85, 0.64])

    entry = plotted[plotted["measure"] == "entry_rate"]
    exit_rate = plotted[plotted["measure"] == "exit_rate"]

    ax.plot(
        entry["year"],
        entry["rate_percent"],
        marker="o",
        linewidth=2.2,
        markersize=5,
        color=PALETTE["benchmark"],
        label="Entry rate",
    )
    ax.plot(
        exit_rate["year"],
        exit_rate["rate_percent"],
        marker="s",
        linewidth=2.2,
        markersize=5,
        color=PALETTE["text"],
        linestyle="--",
        label="Exit rate",
    )

    ax.set_xlim(2012, 2023)
    ax.set_xticks(range(2012, 2024))
    ax.set_ylabel("Rate (%)")
    ax.set_xlabel("Year")
    ax.grid(axis="y", alpha=0.25)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, loc="upper left")

    add_header(
        fig,
        "Ontario entry and exit rates over time",
        "Ontario business dynamics benchmark | 2012–2023",
    )
    add_footer(
        fig,
        "Statistics Canada, Ontario business dynamics sector layer.",
        "Ontario benchmark, not a Niagara result. Exit means no longer active as an employer; it does not establish why a business exited or whether succession occurred.",
        evidence_label="benchmark_not_niagara",
    )

    return save_figure(
        fig,
        "G06",
        "ontario_entry_exit_rates",
        plotted,
    )


if __name__ == "__main__":
    build()
