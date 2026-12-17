# How to replicate the data layer, tests and figures

## What to install

- Python **3.12.10** and git. The release was built and tested on 3.12.10; `requirements.txt` does not pin Python itself.
- The packages pinned in `requirements.txt`: pandas 3.1.0, numpy 2.5.4, pytest 9.1.1, matplotlib 3.10.8 and pillow 13.0.0. The run script installs them into a new `.venv`.
- Not needed to rebuild the layer: the raw Census files and the raw Canadian Business Counts file. The committed `data/interim/` files are enough. Re-running the cleaning notebooks needs Jupyter, which `requirements.txt` does not list.

## What to run

From a clean clone, in the repository root. On Windows:

```
powershell -ExecutionPolicy Bypass -File innovation\replication_package\run_all.ps1 -Record
```

On macOS, Linux or Git Bash:

```
bash innovation/replication_package/run_all.sh --record
```

The script creates `.venv`, installs the packages, then runs these steps in order and stops at the first failure: layer rebuild (8 steps), layer tests, three check scripts, figure build, figure tests (when `tests/test_figures.py` exists), and a final check that the rebuilt layer matches the committed files. Add `-SkipInstall` (PowerShell) or `--skip-install` (shell) to use an environment you have already prepared, and `-PythonExe <path>` to choose the Python that creates `.venv`.

## What you should see

- `BUILD COMPLETE: 8 steps`
- Layer tests: 190 passed, 5 skipped, 0 failed. The 5 skips are by design: the size-band check does not apply to the five tables that have no `size_band` column.
- Checks: `check_consistency.py` 78 passed, `check_totals.py` 8 passed, `check_spot.py` 5 passed.
- Figures: every figure marked `built` in `visuals/FIGURE_REGISTER.md` is rebuilt without error.
- `No changes under data/processed/layer/`, then `ALL STEPS PASSED`.

The counts come from `LAYER_RELEASE_NOTES.md` and `docs/layer_notes/validation_report.md`.

## How long it takes

`-Record` writes the time of every step, and the total, to `CLEAN_RUN_RECORD.md` in this folder. That file is the recorded clean-environment run: date, system, Python version, package versions, result and seconds for each step. For reference, the layer tests alone took 4.54 seconds in the validation run.

## How seeds are fixed

No step uses randomness. The build still fixes seed 42 (`random.seed` and `PYTHONHASHSEED`) and prints the Python and package versions at the start, and `run_all` sets `PYTHONHASHSEED=42` as well. The model-table notebook uses no random step, and the model specification fixes seed 42 for any model step that needs one (`MODEL_SPEC.md`, sections 5 and 11).

## Model steps (4.5)

The model table is built from layer files only by `notebooks/05_modelling/01_model_table.ipynb`, which writes `models/inputs/model_table.csv`. The fit, forecast and scenario steps are added to `run_all.ps1`, `run_all.sh` and this file when 4.5 is released; `run_all` shows them as a marked, skipped step until then.

## What cannot be replicated from this repository

The raw downloads, and any non-public NEI material. See `DATA_REFRESH.md`. The access route and the ethics check are in `ACCESS_AND_ETHICS.md`. Every source and transformation is listed in `SOURCES_AND_TRANSFORMATIONS.md`.
