# G11 - Model Diagnostics Plan

**Status:** Built as draft; Joyce release review required
**Deliverable:** 4.4
**Dependency:** Decision 3 / confirmation from Joyce and deliverable 4.5

## 1. Approval and repository inspection

Joyce has confirmed Decision 3 and Adeleye has confirmed that the existing outputs in `models/outputs/` are the approved deliverable 4.5 results. G11 is therefore built from those saved validation outputs. It is registered as `draft`; Joyce must review it and change the register status to `released` when approved.



The following repository locations were inspected:

- `notebooks/05_modelling/`
- `notebooks/06_evaluation/`
- `models/`

At inspection time, these locations contained README files but no validated model artifacts or model evaluation outputs.

This is a repository-scoped observation. It does not establish that no model exists elsewhere.

## 2. Build decision

G11 is built from the confirmed, existing model validation outputs. No synthetic or newly fitted results were substituted.

## 3. Diagnostics required after model confirmation

1. **Target and feature audit**
   - Confirm target definition, feature definitions, data provenance, and prediction unit.
   - Identify missing values, target leakage, and features unavailable at prediction time.

2. **Data split and leakage checks**
   - Confirm train, validation, and test separation.
   - Check for duplicate entities and temporal or spatial leakage.
   - Match validation strategy to the intended deployment setting.

3. **Baseline comparison**
   - Compare against a simple, appropriate baseline.
   - Document whether the model improves on that baseline.

4. **Validation and performance**
   - Select metrics appropriate to the confirmed task.
   - Use cross-validation or another justified validation method where appropriate.
   - Preserve test-set independence.

5. **Error analysis**
   - For regression: inspect residuals, error distribution, and influential observations.
   - For classification: inspect confusion matrix, precision, recall, F1, ROC/PR metrics as appropriate, and threshold sensitivity.

6. **Subgroup and spatial diagnostics**
   - Check performance across relevant groups and geographic units where sample sizes permit.
   - Identify unstable or poorly supported subgroup results.
   - Do not infer causality or make unsupported local risk claims.

7. **Interpretability and robustness**
   - Assess feature importance or SHAP only where appropriate and defensible.
   - Check sensitivity to reasonable modelling choices and data perturbations.

8. **Reproducibility and reporting**
   - Record data version, code, parameters, random seeds, and evaluation procedure.
   - Document limitations, intended use, and model status.

## 4. Figure release conditions

G11 may be built only after:

- Joyce / Decision 3 and deliverable 4.5 confirm the model to be evaluated.
- The model artifact and evaluation data are located and reviewed.
- Diagnostics are computed from validated results.
- Figures and claims are checked against the project visual standards.

G11 remains **draft** until Joyce completes the release review and updates `visuals/FIGURE_REGISTER.md` to `released`.

## 5. Built deliverable

- Script: `visuals/scripts/fig_G11_model_diagnostics.py`
- Outputs: `visuals/graphs/G11_model_diagnostics.png`, `visuals/graphs/G11_model_diagnostics.pdf`, and `visuals/data/G11_model_diagnostics.csv`
- Evidence label: `benchmark_not_niagara`
- Diagnostics: one-year all-sector actual/forecast comparison with the adopted B2 empirical interval where available; pooled MAE comparison for B1, B2 and C1 across horizons; B2 interval coverage against the nominal 80%.
- Interpretation: B2 is the adopted baseline; observed interval coverage is below nominal at every horizon.
