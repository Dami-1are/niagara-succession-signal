"""G09: Niagara Enterprise Information turnover proxy by year pair."""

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
    df = load_layer("nei_turnover_proxy")

    measures = ["newly_listed", "became_closed_or_vacant"]
    year_pairs = ["2022-2023", "2023-2024", "2024-2025"]

    df = df[
        df["measure"].isin(measures)
        & df["year_pair"].isin(year_pairs)
        & (df["value_status"] == "ok")
        & (df["evidence_type"] == "proxy")
    ].copy()

    if df.empty:
        raise ValueError("G09 found no eligible NEI proxy records.")

    df["value"] = pd.to_numeric(df["value"], errors="raise")
    df["small_cell_flag"] = (
        df["small_cell"].astype(str).str.strip().str.lower() == "true"
    )

    summary = (
        df.groupby(["year_pair", "measure"], as_index=False)
        .agg(
            total=("value", "sum"),
            records=("value", "size"),
            small_cell_records=("small_cell_flag", "sum"),
        )
    )

    if len(summary) != 6:
        raise ValueError(f"G09 expected 6 aggregated results; found {len(summary)}.")

    if set(summary["year_pair"]) != set(year_pairs):
        raise ValueError("G09 is missing one or more year pairs.")

    if set(summary["measure"]) != set(measures):
        raise ValueError("G09 is missing one or more measures.")

    expected_totals = {
        ("2022-2023", "newly_listed"): 1214,
        ("2022-2023", "became_closed_or_vacant"): 730,
        ("2023-2024", "newly_listed"): 796,
        ("2023-2024", "became_closed_or_vacant"): 813,
        ("2024-2025", "newly_listed"): 495,
        ("2024-2025", "became_closed_or_vacant"): 915,
    }

    for row in summary.itertuples(index=False):
        key = (row.year_pair, row.measure)
        if row.total != expected_totals[key]:
            raise ValueError(
                f"G09 total mismatch for {key}: expected "
                f"{expected_totals[key]}, found {row.total}."
            )

    summary["evidence_type"] = "proxy"
    summary["measure_label"] = summary["measure"].map(
        {
            "newly_listed": "Newly listed",
            "became_closed_or_vacant": "Became closed or vacant",
        }
    )

    summary["year_pair"] = pd.Categorical(
        summary["year_pair"],
        categories=year_pairs,
        ordered=True,
    )
    summary = summary.sort_values(
        ["year_pair", "measure"]
    ).reset_index(drop=True)

    plotted = summary[
        [
            "year_pair",
            "measure",
            "measure_label",
            "total",
            "records",
            "small_cell_records",
            "evidence_type",
        ]
    ].copy()

    fig = new_figure()
    ax = fig.add_axes([0.12, 0.22, 0.83, 0.61])

    positions = list(range(len(year_pairs)))
    bar_width = 0.34
    proxy_color = PALETTE["proxy"]
    hatch_edge = PALETTE["text"]

    for offset, measure, label, hatch in [
        (-bar_width / 2, "newly_listed", "Newly listed", "///"),
        (
            bar_width / 2,
            "became_closed_or_vacant",
            "Became closed or vacant",
            "xx",
        ),
    ]:
        values = (
            plotted[plotted["measure"] == measure]
            .set_index("year_pair")
            .reindex(year_pairs)["total"]
        )

        bars = ax.bar(
            [position + offset for position in positions],
            values,
            width=bar_width,
            color=proxy_color,
            edgecolor=hatch_edge,
            linewidth=0.7,
            hatch=hatch,
            label=label,
        )

        ax.bar_label(bars, padding=3, fontsize=8)

    ax.set_xticks(positions)
    ax.set_xticklabels(year_pairs)
    ax.set_xlabel("Year pair")
    ax.set_ylabel("Aggregated NEI proxy record count")
    ax.set_ylim(bottom=0)
    ax.grid(axis="y", alpha=0.25)
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, fontsize=8)

    add_header(
        fig,
        "NEI turnover proxy by year pair",
        "Aggregated municipality-sector records | 2022–2025",
    )
    add_footer(
        fig,
        "NEI aggregate layer, municipality-sector records.",
        "Small-cell records are included but not interpreted individually. New listings are not necessarily new businesses; closed/vacant does not confirm closure or succession.",
        evidence_label="proxy",
    )

    return save_figure(
        fig,
        "G09",
        "nei_turnover_proxy_by_year_pair",
        plotted,
    )


if __name__ == "__main__":
    build()
