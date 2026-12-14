# Model Card

- **Model:** Logistic Regression inside a full preprocessing pipeline (`models/career_model.pkl`), run run-20261212T230955Z.
- **Task:** single-label classification into ten career categories; top-three ranking of class scores.
- **Candidates:** Decision Tree, Random Forest, KNN, Logistic Regression (added because the synthetic labels are an argmax of weighted linear scores, which a linear model fits well) and a dummy baseline.
- **Selection:** Logistic Regression had the highest mean CV macro-F1 (no tie within 0.005). Metric: mean 5-fold CV macro-F1 on the training partition. Selected parameters: `{'C': 3}`.
- **Split:** 80/20 stratified, random_state 42; train 2400, holdout 600; feature-profile hashes disjoint: True.
- **Environment:** Python 3.11.15, scikit-learn 1.9.1, pandas 3.1.2, numpy 2.4.6.

## Results (from `reports/model_comparison.csv`)
| Model | CV macro-F1 mean ± std | Holdout accuracy | Macro precision | Macro recall | Macro-F1 | Top-3 accuracy |
|---|---|---|---|---|---|---|
| Decision Tree | 0.483 ± 0.027 | 0.462 | 0.471 | 0.462 | 0.460 | 0.697 |
| Random Forest | 0.626 ± 0.011 | 0.635 | 0.647 | 0.635 | 0.628 | 0.920 |
| KNN | 0.563 ± 0.014 | 0.550 | 0.552 | 0.550 | 0.545 | 0.882 |
| Logistic Regression | 0.891 ± 0.011 | 0.870 | 0.873 | 0.870 | 0.870 | 0.992 |
| Dummy baseline | 0.018 ± 0.000 | 0.100 | 0.010 | 0.100 | 0.018 | 0.300 |

CV std is fold-to-fold spread, not a confidence interval. Holdout comparison across models is descriptive; the winner was chosen by CV only.

## What these numbers mean
The synthetic labels were generated with very little noise (sigma 0.01), so they are close to a deterministic function of the inputs and a good model can recover them. Applying the generator's own noise-free formula to the complete rows gives 93.0% top-1 accuracy, which is the practical ceiling on this data. These scores show the pipeline works; they are **not** evidence that the model predicts suitable careers for real students. No external validation, user study or fairness study has been done.

## Intended use and limits
Educational demonstration of a supervised ML workflow and exploratory career browsing. Not for admissions, hiring or counseling decisions. Scores are uncalibrated `predict_proba` outputs, not probabilities of success.

## History
Noise sigma was 0.12 in the blueprint (CV macro-F1 about 0.36), 0.05 in the previous build (holdout accuracy 62.2%), and is 0.01 now. A review on the 0.05 build found Logistic Regression better than a neural net, gradient boosting and interaction features, so no further model types were added.
