# Canadian Business Counts (CBC) Aggregation Methods Note

**Deliverables:** 4.1 & 4.7  
**Reference Period:** 2026-01 (Single Snapshot)  
**Author:** Stephen Olusoji Ayankoso  
**Branch:** week6-cbc-aggregate  

---

## 1. Overview
This methods note documents the data extraction, filtering, size-band mapping, and control-reconciliation procedures applied to the Statistics Canada Canadian Business Counts dataset (Table 33-10-1176-01) for the 12 Niagara Region municipalities.

## 2. Rows Kept and Excluded
* **Kept:** Rows where `naics_level_name == 'sector'`, alongside explicit aggregate codes (`UNCLASSIFIED`, `ALL`). Employment size bands are restricted to the eight standard employee-count categories, with `Total, with employees` retained strictly as a reconciliation control total.
* **Excluded:** Subsectors, industry groups, and aggregate sub-totals to completely eliminate double counting across hierarchical NAICS levels.

## 3. Control-Check Results
Automated reconciliation was executed for each of the 12 Niagara municipalities:
1. Sector rows plus unclassified counts reconcile exactly with total industry aggregates.
2. The summation of individual employment size bands matches `Total, with employees`.
* **Result:** All control checks passed successfully with zero discrepancies. Missing and suppressed values were preserved as missing and were never substituted with zeros.

## 4. Denominators & Shares
* **Niagara Employer Business Denominator:** $14,395$ (established in Week 5 EDA notebook `03_business_counts_eda.ipynb`).
* Micro-business share (1–4 employees) and small-business share (1–99 employees) were calculated against this baseline.

## 5. Risk Disclaimer (R20)
> **Important:** Data represents a single static snapshot (`2026-01`) and **must not** be used for longitudinal trend analysis without appropriate baseline adjustments.