# Model Card

- **Model:** Logistic Regression inside a full preprocessing pipeline (`models/career_model.pkl`), run run-20261212T115329Z.
- **Task:** single-label classification into ten career categories; top-three ranking of class scores.
- **Candidates:** Decision Tree, Random Forest, KNN, Logistic Regression (added because the synthetic labels are an argmax of weighted linear scores, which a linear model fits well) and a dummy baseline.
- **Selection:** Logistic Regression had the highest mean CV macro-F1 (no tie within 0.005). Metric: mean 5-fold CV macro-F1 on the training partition. Selected parameters: `{'C': 0.3}`.
- **Split:** 80/20 stratified, random_state 42; train 2400, holdout 600; feature-profile hashes disjoint: True.
- **Environment:** Python 3.11.15, scikit-learn 1.9.1, pandas 3.1.2, numpy 2.4.6.

## Results (from `reports/model_comparison.csv`)
| Model | CV macro-F1 mean ± std | Holdout accuracy | Macro precision | Macro recall | Macro-F1 | Top-3 accuracy |
|---|---|---|---|---|---|---|
| Decision Tree | 0.399 ± 0.010 | 0.357 | 0.361 | 0.357 | 0.354 | 0.638 |
| Random Forest | 0.533 ± 0.021 | 0.497 | 0.510 | 0.497 | 0.488 | 0.820 |
| KNN | 0.476 ± 0.017 | 0.430 | 0.439 | 0.430 | 0.427 | 0.795 |
| Logistic Regression | 0.671 ± 0.018 | 0.622 | 0.624 | 0.622 | 0.619 | 0.922 |
| Dummy baseline | 0.018 ± 0.000 | 0.100 | 0.010 | 0.100 | 0.018 | 0.300 |

CV std is fold-to-fold spread, not a confidence interval. Holdout comparison across models is descriptive; the winner was chosen by CV only.

## Intended use and limits
Educational demonstration of a supervised ML workflow and exploratory career browsing. Not for admissions, hiring or counseling decisions. Scores are uncalibrated `predict_proba` outputs, not probabilities of success. Metrics reflect agreement with noisy synthetic labels (noise sigma 0.05); remaining errors come from careers whose scoring formulas overlap. Improving this score by changing the synthetic generator does not show real-world accuracy. No external validation, user study or fairness study has been done.
