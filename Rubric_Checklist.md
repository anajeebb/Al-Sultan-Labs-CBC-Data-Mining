# Rubric evidence and verification

**CBC Reporting Oversight and Abnormal Result Pattern Analysis at Al Sultan Labs**  
Abdallah Najeeb • University of Petra • 27 December 2026

The supplied University of Petra evaluation rubric has five criteria worth up to 10 points each. The mapping below identifies evidence for review. It does not predict a grade. Page references use the fixed PDF edition.

| Criterion | Rubric pages | Evidence in the submission | Check performed |
|---|---:|---|---|
| Data acquiring and preprocessing | 1–2 | Report pp. 5–17, notebook §§1–3, Evidence/Cohort.csv, slides 2 and 10 | Source hashes, real local provenance, encodings, 15-field dictionary, repeat keys, sampling order and visit exclusions documented. Independent draw reproduces 38,211 rows and 1,736 visits. |
| EDA insights | 2 | Report pp. 18–23 and 50, notebook §§3–5, Evidence/Burden.csv, Frequency.csv and Correlations.csv, slides 3–5 and 10, Power BI Patterns and Review | Distinguishes empty panels from zero flags and percentages from counts. Connects 954 visits with three or more flags to the case for grouped display. |
| ML models, building and testing results | 3 | Report pp. 24–44, notebook §§5–8, slides 4–9, Power BI Classification, Evidence/Rules.csv, CompletePanels.csv, Models.csv, Folds.csv, Coefficients.csv and Reduced.csv | Recomputed 17 rules by independent set intersections. All 15 fold records report zero shared PIDs. Pooled matrices reconcile to 1,710 visits. Includes the baseline, precision, recall, balanced accuracy, sensitivity tests and an uncertainty interval. |
| Documentation | 3–4 | Official-template DOCX, PDF, single executed notebook, README, requirements, verification script, PBIP builder and .gitignore | All 13 official section headings and the corrected sole author are present. Reproduction steps and restricted-source links supplied. GitHub publication is pending owner approval. |
| Presentation | 4–5 | CBC_Defense.pptx, CBC.pbix and PowerBI_Preview.pdf | 12 slides with notes and two editable charts. Three report pages connect rule strength, model disagreements and review workloads to supervisor decisions. The preview is an independent summary from the same aggregate tables. |

## Evidence by project objective

| Objective | Acceptance evidence |
|---|---|
| Whole-visit cohort | 887 visits and 19,527 rows from 2025 plus 849 visits and 18,684 rows from 2026. Excluded 4,040 visits from 2025 only. |
| Association mining | Minimum support 5%, confidence 60% and lift 1.5. Complete-panel and support sensitivity checks reported. Highest lift 7.69× across 100 visits. Largest qualifying joint count 450. |
| Low-Hb experiment | The tree recovered 228 of 250 low flags. Logistic regression recovered 227. Both made 165 classification errors. Paired resampling interval includes zero. |
| Operational findings | 9 repeated MCV cases, 27 other visits with unavailable results and 2 visits missing common parameters. The restricted queue matches the 38 unique source visit codes. |

## Report length and navigation

The professor requested a minimum of 40 pages. The PDF contains 52 pages, including 46 pages of main text (pp. 5–50). The count of 46 excludes the cover, contents, abstract, acknowledgment and references. Pages 24–44 cover association mining, classification and sensitivity analyses. The contents pages link to all 49 sections that follow.

## Verification scope

- Source checks used the supplied local CSV files. The original rubric and template are available locally as `../References/grades rubric.pdf` and `../References/Documentation Template.docx`.
- The cumulative notebook was executed in a local Python Jupyter kernel. The nine code cells have sequential execution numbers, actual outputs and no error outputs. No row-level observations are printed.
- The project owner confirmed the corrected Power BI refresh and saved the PBIX. Archive checks verify its embedded DataModel, the three named pages, updated field references and 18 visual containers. This verifies the package structure. It does not test every possible interaction.
- The PDF and slides were checked visually. Word pagination can depend on local fonts and printer settings. Use the PDF for fixed page references.
- The five official assessment areas have local evidence. The rubric's repository requirement is only partly complete until authorized publication. No repository template was included in the supplied folder. No public data links, GitHub push or reviewer invitations were created. Restricted source records remain separate.

## Suggested professor walkthrough

1. Open page 50 for the 38 visits and the recommended first action.
2. Go to pages 24 and 28 and explain why 240 joint visits yield 93.75% confidence in one direction and 91.60% in the other.
3. On page 36, show why the majority baseline's 85.38% accuracy conceals zero recall. Use pages 40–44 to explain the tradeoff between the two fitted models.
4. Demonstrate the three Power BI tabs. Keep the private queue closed unless the lab has authorized the audience to see visit codes.

