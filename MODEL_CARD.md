# Model Card

- **Model:** Random Forest inside a full preprocessing pipeline (`models/career_model.pkl`), run run-20261211T221403Z.
- **Task:** single-label classification into ten career categories; top-three ranking of class scores.
- **Selection:** Random Forest had the highest mean CV macro-F1 (no tie within 0.005). Metric: mean 5-fold CV macro-F1 on the training partition. Selected parameters: `{'max_depth': None, 'min_samples_leaf': 3}`.
- **Split:** 80/20 stratified, random_state 42; train 2400, holdout 600; feature-profile hashes disjoint: True.
- **Environment:** Python 3.11.15, scikit-learn 1.9.1, pandas 3.1.2, numpy 2.4.6.

## Results (from `reports/model_comparison.csv`)
| Model | CV macro-F1 mean ± std | Holdout accuracy | Macro precision | Macro recall | Macro-F1 | Top-3 accuracy |
|---|---|---|---|---|---|---|
| Decision Tree | 0.260 ± 0.019 | 0.258 | 0.211 | 0.258 | 0.211 | 0.528 |
| Random Forest | 0.359 ± 0.017 | 0.352 | 0.354 | 0.352 | 0.338 | 0.702 |
| KNN | 0.309 ± 0.016 | 0.307 | 0.313 | 0.307 | 0.306 | 0.613 |
| Dummy baseline | 0.018 ± 0.000 | 0.100 | 0.010 | 0.100 | 0.018 | 0.300 |

CV std is fold-to-fold spread, not a confidence interval. Holdout comparison across models is descriptive; the winner was chosen by CV only.

## Intended use and limits
Educational demonstration of a supervised ML workflow and exploratory career browsing. Not for admissions, hiring or counseling decisions. Scores are uncalibrated `predict_proba` outputs, not probabilities of success. Metrics reflect agreement with noisy synthetic labels (noise sigma 0.12 leaves substantial class overlap, hence modest scores). No external validation, user study or fairness study has been done.
