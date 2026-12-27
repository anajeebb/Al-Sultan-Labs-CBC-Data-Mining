# CBC Reporting Oversight and Abnormal Result Pattern Analysis at Al Sultan Labs

**Abdallah Najeeb · University of Petra · Graduation Project 307498 · First Semester 2026/2027**

This project reconstructs visits from parameter-level CBC exports. It identifies high and low flags that recur together, evaluates whether other measurements reproduce an existing low-hemoglobin flag and separates reporting exceptions for authorized review. The model is a retrospective classification experiment. It has no diagnostic or automatic correction role.

## Guide for academic review

[Final report](CBC_Report.pdf) · [Executed notebook](Al_Sultan_Labs_Graduation_Project.ipynb) · [Defense slides](CBC_Defense.pptx) · [Dashboard preview](PowerBI_Preview.pdf) · [Rubric evidence](Rubric_Checklist.md)

The main findings and recommendations are on page 50 of the report. The following checks use the published aggregate tables and require no access to patient records.

| Review question | Report pages | Evidence |
|---|---|---|
| How were whole visits selected? | 8–10 | [Cohort by export](Evidence/Cohort.csv) |
| Which flags recur together? | 24–31 | [All 17 rules](Evidence/Rules.csv) and [complete panels](Evidence/CompletePanels.csv) |
| How did the classifiers perform on held-out patients? | 32–44 | [Fold results](Evidence/Folds.csv), [confusion matrices](Evidence/Models.csv) and [reduced inputs](Evidence/Reduced.csv) |
| Which records warrant manual review? | 15 and 47–50 | [Exception counts](Evidence/Review.csv) and [Power BI preview](PowerBI_Preview.pdf) |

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

## Project files

The [Word report](CBC_Report.docx) contains the same analysis as the 52-page [PDF report](CBC_Report.pdf). The PDF fixes the page numbering used in this guide. The [defense deck](CBC_Defense.pptx) includes explanatory notes and sources.

The [saved Power BI report](CBC.pbix) supports interactive review in Power BI Desktop. The [editable project](PowerBI/CBC.pbip) requires the full PowerBI directory. The [preview](PowerBI_Preview.pdf) summarizes the same aggregate tables for readers without Power BI Desktop.

## Reproduction with authorized access

The public [notebook](Al_Sultan_Labs_Graduation_Project.ipynb) includes the executed results. Reproduction from source requires the two restricted exports. The original environment used Windows, Python 3.14.5, VS Code and the Python and Jupyter extensions.

1. In a separate working copy, use the folder name `Submission` and place the authorized files at `../References/cbc -- 2025.csv` and `../References/cbc -- 2026.csv` relative to it. The notebook verifies both SHA-256 digests before sampling.
2. From that checkout, create the environment using [requirements.txt](requirements.txt).

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

3. Select the virtual environment as the notebook kernel and choose **Restart Kernel and Run All Cells**. The notebook generates aggregate tables in Evidence and a restricted visit-level queue in Private. The queue stays in the authorized local environment.
4. The [Power BI builder](build_powerbi.py) regenerates the report definitions from the aggregate tables. Run it with the editable project closed, in the working copy only. The [verification script](verify_submission.py) also requires the supplied report files, the local queue and the university template at `../References/Documentation Template.docx`.

```powershell
.\.venv\Scripts\python.exe build_powerbi.py
.\.venv\Scripts\python.exe verify_submission.py
```

The [verification log](Evidence/Verification.txt) records the checks performed in the authorized environment.

## Analytical decisions

- **Selection.** The notebook reads the 2025 export as UTF-8 with BOM and the 2026 export as Windows-1252. It retains identifiers as text and preserves literal N/A values. Sorting distinct 2025 visit codes before sampling 887 visits without replacement with seed 42 makes the selection reproducible. All 849 visits from the second export enter the cohort. The sampling step excludes 4,040 visits and 88,991 rows from 2025.
- **Quality.** Both rows of an ambiguous repeated key are excluded from calculations. The analysis neither extracts numbers from comments nor imputes missing measurements. The missing-field check covers parameters present in at least 99% of visits.
- **Association rules.** Each high or low flag counts once per visit. The primary analysis includes empty baskets. A sensitivity check uses complete panels. The thresholds are exploratory.
- **Classification.** The target distinguishes recorded low Hb from normal or high Hb. The five inputs are RBC, MCV, RDW, WBC and platelets. The reduced model omits RBC and MCV while preserving the folds.
- **Validation.** Each exact patient identifier belongs to a single test fold across both exports. The logistic pipeline estimates scaling parameters on the training fold. Both fitted models use balanced class weights. The paired interval uses 2,000 resamples of patient groups. Changed identifiers could limit the effectiveness of grouping.

## Reading the dashboard

1. **Patterns** ranks the rules by lift. Selecting a rule reveals its joint count and the two individual flag counts. Base A is the denominator for confidence in the displayed direction.
2. **Classification** compares recovered and missed low flags. The table pools predictions from all five held-out folds.
3. **Review** separates mutually exclusive exception groups from the overall distribution of abnormal flags. It contains no visit identifiers.

Refreshing the editable Power BI project reloads four embedded aggregate tables. It does not retrieve new laboratory records. The written report, slides and preview describe the original analysis.

## Data access

The repository includes aggregate evidence and the executed analysis. The raw exports, visit-level review queue, internal course materials and local template are excluded. Local source links in the report resolve only in the authorized project environment. Publication of the analysis grants no right to redistribute the underlying records.

## Sources

- Al Sultan Labs, restricted 2025 and 2026 CBC exports. The notebook documents source digests and counts.
- [CRAN arules interest measures](https://cran.r-project.org/web/packages/arules/vignettes/interest-measures.html)
- [Sarma, Red Cell Indices, Clinical Methods, chapter 152](https://www.ncbi.nlm.nih.gov/books/NBK260/)
- [Scikit-learn grouped validation](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.StratifiedGroupKFold.html), [model evaluation](https://scikit-learn.org/stable/modules/model_evaluation.html) and [data leakage guidance](https://scikit-learn.org/stable/common_pitfalls.html)
- [Microsoft Learn, Power BI Desktop projects](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview)
