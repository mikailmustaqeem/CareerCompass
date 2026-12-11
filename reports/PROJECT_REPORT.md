# docs/PROJECT_REPORT_TEMPLATE.md

# AI-Based Student Career Recommendation System

Status: populated from run run-20261211T221403Z. Personal details remain placeholders.

## Title page
Course: Machine Learning (Python). Group members/names/IDs: [enter]. Instructor: [enter]. Submission date: [enter].

## Abstract
This educational application takes fifteen student-profile features and ranks ten career categories. It was trained on 3000 **synthetic** profiles and compares Decision Tree, Random Forest and KNN with a dummy baseline. Random Forest was selected by cross-validated macro-F1 (0.359 ± 0.017); on the 600-row holdout it reached accuracy 0.352, macro-F1 0.338 and top-3 accuracy 0.702. Synthetic data means this does not validate real career suitability.

## 1. Introduction and problem statement
Students may find it difficult to explore careers across interests and skills. This prototype demonstrates how structured profile data can be processed by basic classifiers to provide exploratory suggestions. It supports, rather than replaces, reflection and career counseling.

## 2. Objectives and scope
Build a reproducible Python workflow; compare Decision Tree, Random Forest and KNN; present top-three scores and career information; evaluate on a held-out set; develop a Streamlit interface. Explain the ten-category limitation and excluded product features.

## 3. Dataset and preprocessing
Insert actual raw/clean row counts, class counts, missing values, discarded duplicates/conflicts and source/provenance. Include the schema table, generator assumptions when synthetic, and privacy choices. Explain why cleaning retains raw values and preprocessing is fitted only within training folds.

## 4. Methodology
Explain supervised multiclass learning and the three algorithms at course level. Describe 80/20 stratification, five-fold CV, pipelines, KNN scaling, categorical one-hot encoding, small parameter grids, macro-F1 selection, tie-break and dummy baseline. Distinguish training-fold validation from final holdout evaluation.

## 5. Architecture and interface
Explain modules from ARCHITECTURE.md. Include real app screenshots captured after implementation: form, top-three suggestions, career explorer and evaluation dashboard. Do not represent design mockups as running software.

## 6. Results
Populate this table from reports/model_comparison.csv; do not guess values.

| Model | CV macro-F1 mean ± std | Holdout accuracy | Macro precision | Macro recall | Macro-F1 | Top-3 accuracy |
|---|---|---|---|---|---|---|
| Decision Tree | 0.260 ± 0.019 | 0.258 | 0.211 | 0.258 | 0.211 | 0.528 |
| Random Forest | 0.359 ± 0.017 | 0.352 | 0.354 | 0.352 | 0.338 | 0.702 |
| KNN | 0.309 ± 0.016 | 0.307 | 0.313 | 0.307 | 0.306 | 0.613 |
| Dummy baseline | 0.018 ± 0.000 | 0.100 | 0.010 | 0.100 | 0.018 | 0.300 |


Random Forest was selected by CV: Random Forest had the highest mean CV macro-F1 (no tie within 0.005). Discuss errors in the confusion matrix and per-class support. Include genuine plots. Explain score ties and that high top-three accuracy may partly reflect a small fixed label set and synthetic assumptions.

## 7. Testing
Insert actual pytest output summary, integration test outcome, environment and package versions, UI checks, invalid-input behavior and sample profile outputs. Sample profiles illustrate behavior; they are not validated clinical or career assessments.

## 8. Limitations and ethical considerations
Synthetic labels reproduce manually chosen assumptions; balancing alters class prevalence; self-report can be inconsistent; preferences may change; categories omit many careers; scores are uncalibrated; no longitudinal success labels, user study, external validation or fairness study has been completed. Excluding demographics does not establish fairness. Do not assert causal effects or career success probabilities.

## 9. Future work
Collect consented, representative data with justified labels; evaluate external/generalization performance; involve career counselors; investigate calibration and multi-label relevance; test accessibility and usability; broaden careers only when data supports them. These are future tasks, not delivered features.

## 10. Conclusion
Summarize the implemented educational workflow and measured findings without overstating suitability or real-world effectiveness.

## References and appendices
Use official software documentation in ML_SPEC.md and verified dataset provenance only. Include data dictionary, member contributions, setup commands and run metadata. Claude must replace pending results only after training and retain personal-detail placeholders where needed.
