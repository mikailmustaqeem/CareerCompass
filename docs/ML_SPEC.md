# docs/ML_SPEC.md

# Machine learning and evaluation contract

## Problem and leakage controls
Multiclass supervised classification with ten classes. Split the structurally cleaned raw data into 80% training and 20% holdout with stratification and random_state=42. Freeze held-out row IDs/hashes. Use five-fold StratifiedKFold(shuffle=True, random_state=42) inside the training partition only. No holdout-dependent feature engineering, tuning, label changes or winner selection.

## Preprocessing pipelines
Use ColumnTransformer. Numeric scores: median imputation; skills: most-frequent imputation. KNN: apply StandardScaler to both numeric groups after imputation. Tree/RF pipelines do not need scaling. Categorical fields: most-frequent imputation and OneHotEncoder(handle_unknown='ignore'). All transformations belong inside the estimator Pipeline passed to GridSearchCV. Keep feature order in the saved metadata. Use dense transformed arrays for this small dataset, documenting the chosen supported encoder parameter.

## Models and small parameter search
- DecisionTreeClassifier(random_state=42): max_depth [5,10,None], min_samples_leaf [2,5].
- RandomForestClassifier(random_state=42,n_estimators=150): max_depth [10,None], min_samples_leaf [1,3]. Use one controlled parallelism level to avoid oversubscribing CPUs.
- KNeighborsClassifier: n_neighbors [5,11,21], weights ['uniform','distance']; Euclidean distance by default.
- DummyClassifier(strategy='most_frequent'): same folds and appropriate preprocessing.

Use scoring='f1_macro'. For each model retain mean/std CV macro-F1 and best parameters. Select the highest CV mean; if means differ by <=0.005 prefer Decision Tree, then Random Forest, then KNN for a deterministic pedagogical simplicity tie-break. Record the applied rule. Refit each best estimator on the full training partition. Save only the selected pipeline as the application artifact; other fitted models may be saved under run-specific names for reproducibility.

## Holdout reporting
Evaluate all tuned candidates on the same untouched holdout only after selection is finalized. Label comparison as descriptive; the winner remains CV-selected even if another model scores higher on holdout.

Compute accuracy; macro and weighted precision/recall/F1 (zero_division=0); per-class metrics and support; top-three accuracy from predict_proba; raw and row-normalized confusion matrices using fixed label ordering. Include train size/test size and class distributions. Clearly distinguish CV standard deviation from a confidence interval. No minimum accuracy claim or fabricated goal such as “must achieve 95%.” Investigate implausibly perfect scores rather than tuning to a presentation target.

For top-three accuracy explicitly align probability columns with estimator.classes_. Sort scores descending; deterministic ties use career name ascending. Standard top_k_accuracy_score may use a different tie convention: use one documented convention consistently or explain any difference. Each prediction must return three unique known labels and finite scores in [0,1]; all ten class scores sum approximately to one.

## Model scores and learning suggestions
All three proposed classifiers implement predict_proba. Display uncalibrated model scores, not likelihood of career success. High scores on synthetic inputs do not establish real-world confidence. Optional message when top two differ by <0.10: “Several fields have similar model scores; explore more than one option.” This threshold is a UI heuristic, not validated uncertainty quantification.

Learning suggestions use the catalog only: rank relevant skill gaps below level 4, take up to three, and present supportive learning actions. Never claim feature matching is a faithful explanation of the classifier.

## Required output artifacts
- `models/career_model.pkl`: entire fitted winning pipeline, saved with joblib.dump.
- `models/model_metadata.json`: run_id, chosen model, seed, classes in model order, schema version, source status, dataset hash, training timestamp, Python/package versions, selected parameters and CV score.
- `reports/metrics.json`: common run_id, split details, per-model CV and holdout results, baseline, winner, cleaning audit, provenance and limitations.
- `reports/model_comparison.csv`: one row per classifier and baseline, separate cv_* and test_* columns.
- `reports/figures/`: CV comparison, class distribution, academic-score distributions, missingness, raw and normalized winning-model confusion matrices. Label every axis and source.
- `reports/test_predictions.csv`: holdout metadata ID/hash, actual label, predicted label and top-three labels/scores; only nonpersonal demo IDs by default.
- `DATA_CARD.md`, `MODEL_CARD.md`: derive from actual training outputs and specify synthetic limitations.

Write artifacts to a staging run folder; publish model, metadata and reports only after all validate. Inference checks matching run_id/schema/class labels before serving. A partial failed training run must not overwrite a valid prior model.

## Authoritative implementation references
Consult current official docs when choosing supported parameters:
- https://scikit-learn.org/stable/common_pitfalls.html
- https://scikit-learn.org/stable/modules/compose.html
- https://scikit-learn.org/stable/modules/grid_search.html
- https://scikit-learn.org/stable/model_persistence.html
- https://docs.streamlit.io/develop/api-reference/caching-and-state/st.cache_resource
- https://docs.streamlit.io/deploy/concepts/dependencies
The concrete schema, generator weights, UI thresholds and class choices are project design decisions rather than claims from these sources.
