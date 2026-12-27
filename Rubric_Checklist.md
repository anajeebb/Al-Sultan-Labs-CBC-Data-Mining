# Rubric evidence and verification

**CBC Reporting Oversight and Abnormal Result Pattern Analysis at Al Sultan Labs**
Abdallah Najeeb • University of Petra • 27 December 2026

The University of Petra rubric assigns up to 10 points to each of five criteria. Page references below follow the [52-page report](CBC_Report.pdf). The [executed notebook](Al_Sultan_Labs_Graduation_Project.ipynb) contains the calculations and outputs.

| Criterion | Rubric pages | Evidence in the submission | Check performed |
|---|---:|---|---|
| Data acquiring and preprocessing | 1–2 | Report pp. 5–17, notebook §§1–3, Evidence/Cohort.csv, slides 2 and 10 | Source hashes, real local provenance, encodings, 15-field dictionary, repeat keys, sampling order and visit exclusions documented. Independent draw reproduces 38,211 rows and 1,736 visits. |
| EDA insights | 2 | Report pp. 18–23 and 50, notebook §§3–5, Evidence/Burden.csv, Frequency.csv and Correlations.csv, slides 3–5 and 10, Power BI Patterns and Review | Distinguishes empty panels from zero flags and percentages from counts. Connects 954 visits with three or more flags to the case for grouped display. |
| ML models, building and testing results | 3 | Report pp. 24–44, notebook §§5–8, slides 4–9, Power BI Classification, Evidence/Rules.csv, CompletePanels.csv, Models.csv, Folds.csv, Coefficients.csv and Reduced.csv | Recomputed 17 rules by independent set intersections. All 15 fold records report zero shared PIDs. Pooled matrices reconcile to 1,710 visits. Includes the baseline, precision, recall, balanced accuracy, sensitivity tests and an uncertainty interval. |
| Documentation | 3–4 | Official-template DOCX, PDF, single executed notebook, README, requirements, verification script, PBIP builder and .gitignore | The report follows the 13 official headings. The [README](README.md) documents reproduction, access restrictions and links to evidence. |
| Presentation | 4–5 | CBC_Defense.pptx, CBC.pbix and PowerBI_Preview.pdf | 12 slides with notes and two editable charts. Three report pages connect rule strength, model disagreements and review workloads to supervisor decisions. The preview is an independent summary from the same aggregate tables. |

## Evidence by project objective

| Objective | Acceptance evidence |
|---|---|
| Whole-visit cohort | 887 visits and 19,527 rows from 2025 plus 849 visits and 18,684 rows from 2026. Excluded 4,040 visits from 2025 only. |
| Association mining | Minimum support 5%, confidence 60% and lift 1.5. Complete-panel and support sensitivity checks reported. Highest lift 7.69× across 100 visits. Largest qualifying joint count 450. |
| Low-Hb experiment | The tree recovered 228 of 250 low flags. Logistic regression recovered 227. Both made 165 classification errors. Paired resampling interval includes zero. |
| Operational findings | 9 repeated MCV cases, 27 other visits with unavailable results and 2 visits missing common parameters. The restricted queue matches the 38 unique source visit codes. |

## Report length and navigation

The report contains 46 pages of main text (pp. 5–50), exceeding the 40-page minimum even when the preliminary pages and references are excluded. Pages 24–44 cover association mining, classification and sensitivity analyses.

## Independent checks for the examiner

| Question | How to verify the result |
|---|---|
| Why does reversing a rule change its confidence? | Pages 24 and 28 and [Rules.csv](Evidence/Rules.csv) show 240 joint visits. Dividing by 256 gives 93.75% for low Hb → low PCV. Dividing by 262 gives 91.60% in reverse. |
| Were patients held out consistently? | The Overlap column in [Folds.csv](Evidence/Folds.csv) is zero for every model and fold. This check depends on the consistency of recorded identifiers. |
| Why does ordinary accuracy favor the baseline more than recall does? | Page 36 and [Models.csv](Evidence/Models.csv) show that the baseline correctly classifies 1,460 of 1,710 visits while missing all 250 low flags. |
| What would a supervisor investigate first? | [Review.csv](Evidence/Review.csv) and page 50 distinguish nine repeated MCV cases, 27 other visits with unavailable results and two missing common measurements. These are candidates for verification. |

## Verification scope

- The [verification log](Evidence/Verification.txt) records checks against the restricted local exports. The public aggregate tables support the calculations above without access to patient records.
- The notebook contains nine executed code cells with sequential execution numbers. The published outputs summarize groups and exclude individual observations.
- The [Power BI report](CBC.pbix) contains three pages and 18 visual containers. Its four embedded queries match the [semantic model](PowerBI/CBC.SemanticModel/model.bim). Structural checks do not establish the behavior of every interactive filter.
- The [defense slides](CBC_Defense.pptx) include explanatory notes. The [dashboard preview](PowerBI_Preview.pdf) presents the same aggregate findings in a static format.
- The [repository](https://github.com/anajeebb/Al-Sultan-Labs-CBC-Data-Mining) contains the original analysis and reporting files. The supplied materials included a Word report template. A separate GitHub template was unavailable for comparison.
