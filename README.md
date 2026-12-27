# CBC Reporting Oversight and Abnormal Result Pattern Analysis at Al Sultan Labs

**Abdallah Najeeb · University of Petra · Graduation Project 307498 · First Semester 2026/2027**

This project reconstructs visits from parameter-level CBC exports. It identifies high and low flags that recur together, evaluates whether other measurements reproduce an existing low-hemoglobin flag and separates reporting exceptions for authorized review. The model is a retrospective classification experiment. It has no diagnostic or automatic correction role.

## Results at a glance

The sample contains **1,736 visits**, 38,211 rows and 1,691 recorded patient IDs. The analysis used all rows belonging to each chosen visit. A total of 38,039 results were usable after exclusions at the parameter level.

- **Patterns.** Seventeen directional rules across 14 pairs met support ≥5%, confidence ≥60% and lift ≥1.5. Low Hb and low PCV appeared together in 240 visits. The low Hb → low PCV rule has 13.82% support, 93.75% confidence and 6.21× lift.
- **Classification.** Of 1,710 eligible visits, 250 were low. Across five patient-grouped folds the tree reached 90.70% balanced accuracy and logistic regression reached 90.54%. Both produced 165 disagreements. A paired PID bootstrap did not establish a clear advantage for either model.
- **Review.** The local queue contains 9 visits with repeated MCV entries, 27 other visits with unavailable results and 2 with missing common parameters. A review case does not prove an erroneous laboratory result.

| Classifier | Balanced accuracy | Precision | Recall | TN | FP | FN | TP |
|---|---:|---:|---:|---:|---:|---:|---:|
| Majority | 50.00% | Undefined | 0.00% | 1,460 | 0 | 250 | 0 |
| Logistic regression | 90.54% | 61.52% | 90.80% | 1,318 | 142 | 23 | 227 |
| Decision tree | 90.70% | 61.46% | 91.20% | 1,317 | 143 | 22 | 228 |

The baseline makes no positive calls. Its precision is recorded as zero in the numeric export. The estimates apply only to the selected cohort. The records do not establish trends, cross-site differences, future outcomes or independent clinical validity.

## Local project map

The repository boundary is the **Submission** directory. Keep the restricted **References** directory outside the repository, as its sibling. The local package has more files than a public checkout.

| File or directory | Use |
|---|---|
| [Al_Sultan_Labs_Graduation_Project.ipynb](Al_Sultan_Labs_Graduation_Project.ipynb) | Single executed notebook for the entire analysis |
| CBC_Report.docx and CBC_Report.pdf | Official-template report and 52-page PDF with 46 pages of main text (pp. 5–50) |
| CBC_Defense.pptx | Twelve-slide defense with presenter notes |
| CBC.pbix | Refreshed three-page Power BI Desktop report |
| PowerBI/CBC.pbip | Editable project with relative report and model folders |
| PowerBI_Preview.pdf | Three-page static summary derived from the same aggregates |
| Evidence/ | Aggregate cohort, rule, EDA, validation and sensitivity tables |
| Private/ReviewQueue.csv | Restricted visit-code list for authorized staff only |
| [build_powerbi.py](build_powerbi.py) | Rebuilds the aggregate PBIP definitions |
| [verify_submission.py](verify_submission.py) | Independently checks source selections, results and local file contents |
| [Rubric_Checklist.md](Rubric_Checklist.md) | Evidence for the five official criteria and outstanding publication approval |

## Reproduce the analysis in VS Code

1. Use an authorized copy of the two unchanged files. Keep the names `../References/cbc -- 2025.csv` and `../References/cbc -- 2026.csv` relative to Submission. The notebook checks SHA-256 before it selects any visit. A changed export requires a fresh audit.
2. Open **Submission** in VS Code with the Python and Jupyter extensions. The verified environment used Windows and Python 3.14.5. In a PowerShell terminal in this directory, run the following commands with Python 3.14 on PATH.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

3. Select the .venv kernel in the notebook, restart the kernel, and choose **Run All**. The notebook writes only local tables to Evidence and Private. Preserve the executed copy when saving.
4. Close the PBIP before rebuilding. The builder replaces the generated report definitions. Preserve any manual edits separately first. Run the following from Submission.

```powershell
.\.venv\Scripts\python.exe build_powerbi.py
.\.venv\Scripts\python.exe verify_submission.py
```

The verifier requires the complete local submission and authorized extracts, including the Word template as `../References/Documentation Template.docx`. The analysis itself requires only the two CBC files. A restricted review copy without source files is for inspection, not re-execution.

## Analytical decisions

- Read the first export as UTF-8 with BOM and the second as Windows-1252. Retain literal N/A and text identifiers. Sort distinct 2025 visit codes as strings and sample 887 without replacement using pandas random_state=42. Append all 849 visits from the second file. This removes 4,040 visits and 88,991 rows from the first export before analysis.
- Exclude all rows for ambiguous repeated visit–parameter keys from analytical pivots. No numeric extraction from comments or imputation. Absent keys are screened only among parameters present in at least 99% of visits.
- Count usable H/L flags once per visit. Retain all baskets including empty ones. Compare with complete common panels. The thresholds select patterns for review and do not test significance.
- Classify L versus N/H for Hb. Use RBC, MCV, RDW, WBC and platelets only. Exclude direct Hb proxies MCH and MCHC, PCV, flags, reference fields, identifiers and demographics. The reduced experiment removes RBC and MCV on the same folds.
- Fit scaling only on each logistic training fold. Use balanced class weights for both fitted models. Hold out whole PID groups across both exports. Exact PID matching cannot detect changed identifiers. Resample PID groups 2,000 times to estimate the interval for the paired score difference.

## Use the report

Open **CBC.pbix** for the saved results. For the editable project, open **PowerBI/CBC.pbip** and choose **Home → Refresh**. The four Power Query tables contain only aggregate values. A Desktop refresh reloads that snapshot. A change to the inputs requires the notebook and builder to run again, then a new Desktop refresh and Save As. Neither the script nor the PBIX automatically updates the written report, slides or static preview.

1. **Patterns** ranks the rules by lift. Select a bar to inspect its counts. Base A and Base B are the visit counts for the first and second flags.
2. **Classification** shows low flags recovered and missed. The table provides pooled out-of-fold metrics and error counts.
3. **Review** separates mutually exclusive exception groups from the full distribution of abnormal flags. Only authorized staff should open the separate review CSV. Import VisitCode as text to avoid spreadsheet rounding.

## Confidentiality and publication

Never commit References, Private, raw or visit-level extracts, patient identifiers, cached models, credentials, or source documents with embedded records. Use the Submission folder as the repository root. The allowlist in .gitignore excludes all files except the reviewed notebook, scripts and project documentation needed for reproduction. Recheck outputs before staging a rerun. Keep the presentation, report, PBIX, aggregate evidence and review archive local until sharing scope is approved. No data redistribution license is granted. Publication and reviewer invitations require the project owner's explicit approval.

## Sources

- Al Sultan Labs, restricted 2025 and 2026 CBC exports. The notebook documents source digests and counts.
- [CRAN arules interest measures](https://cran.r-project.org/web/packages/arules/vignettes/interest-measures.html)
- [Sarma, Red Cell Indices, Clinical Methods, chapter 152](https://www.ncbi.nlm.nih.gov/books/NBK260/)
- [Scikit-learn grouped validation](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.StratifiedGroupKFold.html), [model evaluation](https://scikit-learn.org/stable/modules/model_evaluation.html) and [data leakage guidance](https://scikit-learn.org/stable/common_pitfalls.html)
- [Microsoft Learn, Power BI Desktop projects](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview)

