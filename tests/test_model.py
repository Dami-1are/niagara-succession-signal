"""Regression tests for the Deliverable 4.5 model outputs.

Run from the repository root with: python -m pytest tests -q
"""
from pathlib import Path
import hashlib

import nbformat
import pandas as pd
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
MODEL_TABLE_NOTEBOOK = ROOT / "notebooks" / "05_modelling" / "01_model_table.ipynb"
FIT_NOTEBOOK = ROOT / "notebooks" / "05_modelling" / "02_fit.ipynb"
MODEL_TABLE = ROOT / "models" / "inputs" / "model_table.csv"
OUTPUTS = ROOT / "models" / "outputs"


def _sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def test_model_table_rebuilds_identically():
    """Execute the documented table-build notebook twice and compare outputs."""
    notebook = nbformat.read(MODEL_TABLE_NOTEBOOK, as_version=4)
    hashes = []
    for _ in range(2):
        fresh = nbformat.from_dict(notebook)
        client = NotebookClient(
            fresh,
            timeout=300,
            kernel_name="python3",
            resources={"metadata": {"path": str(ROOT)}},
        )
        try:
            client.execute()
        finally:
            if client.km is not None and client.km.is_alive():
                client.km.shutdown_kernel(now=True)
        assert MODEL_TABLE.is_file(), "Model-table notebook did not write its output."
        hashes.append(_sha256(MODEL_TABLE))
    assert hashes[0] == hashes[1], "Repeated model-table builds produced different bytes."


def test_forecast_file_has_required_columns_and_no_missing_values():
    forecast_path = OUTPUTS / "forecast_ontario_sector.csv"
    assert forecast_path.is_file()
    forecast = pd.read_csv(forecast_path)
    required = {
        "naics_sector_code", "naics_sector_label", "forecast_year",
        "horizon_years", "low_pct", "central_pct", "high_pct",
        "method", "evidence_label",
    }
    assert required.issubset(forecast.columns)
    assert not forecast.empty
    assert not forecast.isna().any().any()


def test_forecast_intervals_are_ordered():
    forecast = pd.read_csv(OUTPUTS / "forecast_ontario_sector.csv")
    assert (forecast["low_pct"] <= forecast["central_pct"]).all()
    assert (forecast["central_pct"] <= forecast["high_pct"]).all()


def test_scenario_sector_rows_exclude_niagara_total():
    scenario = pd.read_csv(OUTPUTS / "scenario_niagara_5to10yr_whatif.csv")
    municipality_rows = scenario[scenario["geography"] == "niagara_sector"]
    total_rows = scenario[scenario["geography"] == "niagara_total"]
    assert len(total_rows) == 1
    assert not municipality_rows.empty
    assert "ALL" not in set(municipality_rows["naics_sector_code"].astype(str))
    assert len(municipality_rows) == scenario["geography"].eq("niagara_sector").sum()
    assert not municipality_rows["geography"].eq("niagara_total").any()


def test_fixed_seed_and_model_outputs_are_reproducible():
    """The recorded seed and deterministic forecast output must remain stable."""
    import json

    artefact_path = OUTPUTS / "model_artefact.json"
    artefact = json.loads(artefact_path.read_text(encoding="utf-8"))
    assert artefact["seed"] == 42
    notebook = nbformat.read(FIT_NOTEBOOK, as_version=4)
    output_paths = [OUTPUTS / "forecast_ontario_sector.csv", artefact_path]
    hashes = []
    for _ in range(2):
        fresh = nbformat.from_dict(notebook)
        client = NotebookClient(
            fresh,
            timeout=300,
            kernel_name="python3",
            resources={"metadata": {"path": str(ROOT)}},
        )
        try:
            client.execute()
        finally:
            if client.km is not None and client.km.is_alive():
                client.km.shutdown_kernel(now=True)
        hashes.append(tuple(_sha256(path) for path in output_paths))
    assert hashes[0] == hashes[1], "Repeated fixed-seed model fits produced different outputs."
