# docs/TEAM_AND_PRESENTATION.md

# Team ownership, milestones, demonstration and viva

| Member | Main ownership | Deliverables | Integration responsibility |
|---|---|---|---|
| 1 | Dataset and preprocessing | Generator, schema, students.csv, data card, EDA notebook | Agree raw-column contract with members 2 and 3 |
| 2 | Models and training | Three pipelines, CV search, winning career_model.pkl, metadata, training notebook | Publish model/report bundle matching inference contract |
| 3 | Streamlit and recommendations | app.py, profile form, results, career explorer, JSON download | Consume raw profiles and saved model without duplicated encoding |
| 4 | Evaluation and documentation | Evaluation notebook, plots, tests, report, presentation | Verify metrics, provenance and acceptance evidence across modules |

## Milestones
1. Contract freeze: ten career labels, fifteen features and synthetic source disclosure approved as project defaults.
2. Data gate: generator and schema tests pass; class/missingness audit is recorded.
3. ML gate: CV comparison and frozen-holdout evaluation complete; usable artifacts published.
4. App gate: form-to-prediction flow, career explorer, evaluation dashboard and export work.
5. Submission gate: tests, notebooks, report and presentation agree with one run ID.

## Suggested 12-slide presentation
1. Title and members.
2. Problem statement and motivation.
3. Objectives and project scope.
4. Student inputs and ten career fields.
5. Dataset source, synthetic assumptions and cleaning.
6. End-to-end ML workflow and leakage prevention.
7. Decision Tree, Random Forest and KNN at a conceptual level.
8. CV selection and held-out evaluation design.
9. Actual results and confusion matrix after training.
10. Streamlit screenshots and live demonstration.
11. Member contributions, limitations and ethics.
12. Conclusion and future work.

## Five-minute demo
- 30 sec: Explain educational prototype and synthetic badge.
- 60 sec: Enter a programming-oriented illustrative profile and submit.
- 60 sec: Explain three ranked suggestions, model scores and skills-to-develop; do not promise a fixed result.
- 30 sec: Open Career Explorer and download a JSON result.
- 90 sec: Explain CV model comparison, holdout matrix and baseline.
- 30 sec: State limits and future real-data validation.

## Viva preparation
**Is it a recommender or classifier?** The core is a supervised multiclass classifier; a recommendation layer ranks class scores and adds career information.

**Why three algorithms?** They illustrate interpretable tree rules, tree ensembles and distance-based classification; comparison is empirical on this dataset.

**Why scale KNN?** Distance is affected by feature scales. Scaling is fitted within each training fold.

**Why macro-F1?** It gives every career class equal weight, complementing accuracy and weighted metrics.

**Why a holdout?** It estimates performance on unseen data from the same source; CV tunes/selects without using that holdout.

**What does a 70% model score mean?** It is the classifier's uncalibrated score for a class, not a 70% chance of career success.

**Where did labels come from?** In default mode, explicit noisy heuristic scoring assumptions. The evaluation measures agreement with that generator on new synthetic profiles.

**Is it ready for real career counseling?** No validation for that use has been established. It demonstrates a complete ML pipeline and supports career exploration.

**What if every model performs poorly?** Report the result honestly, inspect data quality and class overlap, and do not tune on the held-out test set.

**Why save the pipeline?** It keeps preprocessing identical between training and app inference.
