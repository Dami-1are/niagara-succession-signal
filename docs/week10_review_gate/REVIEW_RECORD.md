# Week 10 Review Gate — Review Record

- **Reviewer:** Joyce Ebruphyo Etata (team lead)
- **Date:** 2026-12-21 09:54
- **Branch:** `week10-review-gate`
- **Commit reviewed:** `0ffc9a355c2d022275d8d7a7a444050818042d3e` (`0ffc9a3 Document model and add G11 diagnostics (#145)`)

## 1. Step 2 — Full Rebuild & Verification

| Check | Result | Evidence |
|---|---|---|
| `pip install -r requirements.txt` | PASS | All pinned packages satisfied (`pandas==3.1.0`, `numpy==2.5.4`, `pytest==9.1.1`, `matplotlib==3.10.8`, `pillow==13.0.0`, `scipy==1.18.1`, `fonttools==4.68.0`, `nbformat==5.11.1`, `nbclient==0.11.0`) |
| `python src/build_data_layer.py` | PASS | `BUILD COMPLETE: 8 steps in 13.3s` |
| `python -m pytest tests -q` | PASS | `195 passed, 5 skipped, 2 warnings in 18.80s` |
| `python src/check_consistency.py` | PASS | `SUMMARY: 78 passed, 0 failed` |
| `python src/check_totals.py` | PASS | `SUMMARY: 8 passed, 0 failed` |
| `python src/check_spot.py` | PASS | `SUMMARY: 5 passed, 0 failed` |
| `python src/build_figures.py` | PASS | `Built 18 of 18 figure scripts.` |
| `git status` | FAIL (non-substantive) | Nothing changed under `data/processed/layer/`. Four local rebuild diffs only: `model_artefact.json` (Python/NumPy/Pandas version strings), `G11_model_diagnostics.csv` (15th-decimal float rounding), `G11_model_diagnostics.png` (local font/render bytes), `model_table.csv` (LF/CRLF warning only). |

## 2. Step 3 — Model Checks (Deliverable 4.5, owner: Adeleye / docs: Pesilade)

- **3.1 Target not described as succession closure:** PASS — output CSV notes state "An exit is not a closure or a succession."
- **3.2 Baselines & candidates on same hold-out:** PASS — `B1_last_value`, `B2_mean_last3`, and `C1_level_smoothing` compared across pooled horizons `n=102, 85, 68`.
- **3.3 No leakage:** PASS (recorded via `MODEL_RESULTS.md` and `test_model.py`; rolling-origin expanding window).
- **3.4 Interval coverage reported with n:** PASS — reported in `MODEL_RESULTS.md`, `MODEL_CARD.md`, and `forecast_ontario_sector.csv`. Adopted `B2_mean_last3` interval under-covers nominal 80% at every horizon.
- **3.5 Seed 42 fixed:** PASS — confirmed in `model_artefact.json`.
- **3.6 Scenario A/B labels, `no_benchmark`, assumption IDs:** FAIL (minor doc gap) — CSVs pass completely (`benchmark-applied scenario`, `what-if, not an estimate of Niagara owner intentions`, `no_benchmark`, assumption IDs `A1..A13`). `MODEL_CARD.md` has 0 hits for `benchmark-applied` and `no benchmark`.
- **3.7 G11 label, source line, period:** PASS — registered in `visuals/FIGURE_REGISTER.md` line 27 as `benchmark_not_niagara`, source CSVs cited, period 2018–2023. Currently `draft`.
- **Adoption-rule result:** Baseline-only (`B2_mean_last3`, mean of last three observations); candidate model did not meet the adoption rule across enough sectors.
- **Open `TO CONFIRM` / `DRAFT` marks (blocker for approval):** `MODEL_SPEC.md` (4 `TO CONFIRM`, 1 `DRAFT`), `MODEL_CARD.md` (2 `DRAFT`), `MODEL_RESULTS.md` (1 `TO CONFIRM`, 1 `DRAFT`).

## 3. Step 4 — Impact Checks (Deliverable 4.7, owner: Ani)

- **Banned words:** PASS — `employs`: 0, `risk ranking`: 0, `high risk`: 0, `jobs at risk`: 0, `DRAFT`: 0.
- **Rounding defect:** FAIL — `212,090.5` appears twice (should be `212,091`) and `17,450.5` appears once (should be `17,451`).
- **Duplicate numbering:** FAIL — two sections numbered `11` (`L298: ## 11. Overall conclusion` and `L308: ## 11. Ten-number verification`).
- **Open `TO CONFIRM` marks (blocker):** 5 `TO CONFIRM` occurrences remain in `IMPACT_ANALYSIS.md`.
- **20-number trace (random seed 42, 73 tokens in `IMPACT_ANALYSIS.md`):** Sampled `36.9`, `9,759`, `47.84`, `54.64`, `17,628.0`, `48.3`, `1,618`, `1,873`, `5.1`, `2,134`, `2.2`, `1,542`, `14,395`, `288,582`, `17,450.5`, `9,440.0`, `47.45`, `135,599`, `1,825`, `45.65`. Key fixed totals verified against `build_data_layer.py` and `check_spot.py`: NEI `9,759`, CBC `14,395`, jobs low `135,599`, mid `212,090.5` (`212,091`), high `288,582`; sector CBC counts `1,873` (44-45), `1,825` (23), `1,618` (62); NEI counts `2,134` (44-45), `1,542` (72); Scenario B central share `47.45`.

## 4. Step 5 — Playbook Checks (Deliverable 4.6, owner: Precious)

- **Banned phrases & advice:** PASS — 0 hits for `succession closure`, `owners are aging`, `Niagara owners plan`, `will close because`, `should buy`, `nei_id`. Single hits for `should sell` and `valuation of` are disclaimers in line 152 ("what this playbook is not").
- **Capital gains verification:** PASS — cites Finance Canada (31 Jan 2025), CRA (31 Jan 2025), and PMO cancellation release (21 Mar 2025). `Budget 2025` is explicitly marked unverified and not relied on.
- **12–18 month lead time:** PASS — tagged as `PROPOSED` brief framing only.
- **Open `DRAFT` / `TO CONFIRM` marks (blocker):** `PLAYBOOK.md` line 3 (`Draft for review`) and branch references (`week10-playbook-draft`).

## 5. Step 6 — Cross-checks (`check_report.py`)

| Deliverable | Result | Notes |
|---|---|---|
| `models/MODEL_CARD.md` | PASS | `0 FLAG, 0 REVIEWED, 2 WARN` (tables L65, L79 missing `Source:` line) |
| `notebooks/07_local_economy_impact/IMPACT_ANALYSIS.md` | PASS | `0 FLAG, 1 REVIEWED, 5 WARN` (tables L25, L34, L58, L78, L281 missing `Source:` line) |
| `reports/succession_playbook/PLAYBOOK.md` | PASS | `0 FLAG, 0 REVIEWED, 1 WARN` (table L189 missing `Source:` line) |
