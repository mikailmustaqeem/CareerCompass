# Complete Claude Code Build Blueprint

# README.md

# Student Career Advisor — Claude Code build package

## What this package is
An implementation-ready specification for the four-member Python machine learning project “AI-Based Student Career Recommendation System.” This is a documentation and configuration starter, not a completed or trained application. No model results have been invented. The earlier presentation was unavailable; this specification follows the proposal supplied in chat and makes new implementation decisions explicit.

## Start with Claude Code
1. Extract this folder into your local development directory.
2. Open a terminal in this folder and start Claude Code (`claude`, if already installed).
3. Paste the complete contents of `START_HERE_CLAUDE_PROMPT.md`.
4. Let Claude implement, run, and verify each phase. Review `docs/ACCEPTANCE_TESTS.md` against the actual application.
5. Read the generated setup instructions in the app's README and run the commands locally.

Do not supply cloud credentials: this app needs no paid APIs, Google Cloud, LLM service, database, or external account. It runs locally with Python and Streamlit. Initial package installation needs internet access.

## Reading order
- CLAUDE.md: permanent implementation rules and definition of done.
- docs/PRODUCT_SPEC.md: functionality and interface.
- docs/DATASET_SPEC.md: exact schema, synthetic generator and real-data migration.
- docs/ML_SPEC.md: training, fair comparison and evaluation.
- docs/ARCHITECTURE.md: files, interfaces, artifact contracts and commands.
- docs/ACCEPTANCE_TESTS.md: verifiable completion requirements.
- docs/PROJECT_REPORT_TEMPLATE.md: academic report with evidence placeholders.
- docs/TEAM_AND_PRESENTATION.md: four-member responsibilities, demo and viva.
- config/: machine-readable starting schema and career catalog.

## Final implementation scope
Ten career categories, fifteen model inputs, Decision Tree / Random Forest / KNN comparison, a dummy baseline, a Streamlit recommendation interface, top-three scores, career descriptions, skill-development suggestions, downloadable results, evaluation charts, three notebooks and reproducible training.

Default data is clearly labeled synthetic demonstration data. A trained model learns synthetic labeling assumptions, not validated career suitability. A real-data import path must exist, with explicit provenance and validation.


---

# CLAUDE.md

# Implementation contract

Build the entire runnable Python project described in this folder. Preserve these specifications; add source files, tests and generated artifacts. Do not stop at a plan, mock interface, TODOs or an unexecuted code dump.

## Rules
- Python 3.11 is the reference environment; use pathlib, type hints, small functions and understandable code.
- Use scikit-learn models, Pandas, NumPy, Streamlit, Matplotlib/Seaborn, Joblib and pytest. No LLM calls or paid services.
- Use the fifteen raw features and ten target labels in config. Exclude identifiers, target and generator internals from X.
- Separate structural cleaning from fitted transforms. Fit imputers, encoders and scalers only inside pipelines on training folds.
- Train all three required classifiers. Select the winning pipeline using training cross-validation macro-F1, never test performance.
- Persist the whole preprocessing-plus-classifier pipeline as career_model.pkl with Joblib. Load only trusted local artifacts.
- Do not label predict_proba outputs as probability of career success. Use “Model score” and explain that scores are uncalibrated.
- Do not invent performance, sources, user studies or real-world validation. Synthetic status must be visible in the app, exports, model card and report.
- Do not collect names, email addresses or demographic identifiers. Do not persist student submissions by default.
- Commands must work from repository root. Support paths containing spaces. No absolute developer-specific paths.
- Fail helpfully for absent or incompatible artifacts; never silently regenerate data or retrain during Streamlit reruns.
- No automatic cloud deployment or external publication is required.

## Build sequence
1. Implement configuration, schema validation, career catalog and deterministic synthetic data generation.
2. Implement training pipelines, cross-validation, baseline, artifact generation and genuine evaluation.
3. Implement inference and the complete Streamlit UI.
4. Implement meaningful tests, run the commands, exercise the interface and fix failures.
5. Generate three readable notebooks and final report populated only from actual output.
6. Update README, DATA_CARD.md, MODEL_CARD.md and IMPLEMENTATION_STATUS.md.

## Definition of done
All acceptance requirements pass. A fresh checkout can install dependencies, generate demo data, train, test and launch. The prediction path uses the saved winning pipeline. Reports and UI read the same artifacts. Provide actual executed commands, results and any remaining limitations. If execution is unavailable, explicitly mark those checks unverified and still deliver complete code.


---

# START_HERE_CLAUDE_PROMPT.md

Read CLAUDE.md and every document in docs/, then inspect config/. Implement the complete Student Career Advisor Python project in this folder.

Use the supplied proposal-derived scope and the concrete contracts in these documents. Build a working local application, not only a specification. Start with deterministic synthetic data so it runs without an external dataset; implement validated CSV import for future real data. Include all three classifiers, a fair model comparison, top-three recommendations, career descriptions, charts, notebooks, tests and academic documentation.

Proceed through the phases autonomously. Choose routine implementation details yourself and record any deviations. Do not ask me to select a dataset to get started. Do not require cloud accounts or paid APIs. Never claim synthetic-data accuracy establishes real career guidance validity.

Create an isolated Python virtual environment. Install compatible dependencies, record resolved versions, generate data and train models. Run pytest and meaningful inference and Streamlit smoke checks. Inspect the rendered app if browser access is available. If a dependency or environment restriction blocks execution, describe it accurately and provide exact local verification commands.

At completion, provide: (1) concise implementation summary, (2) exact macOS setup/run commands, (3) actual model comparison and winning CV metric, (4) tests and checks executed, (5) generated deliverables and (6) remaining limitations. Fill the report from generated metrics, leaving only personal/group details for us to enter. Keep this project's educational level beginner–intermediate.


---

# docs/PRODUCT_SPEC.md

# Product requirements and interface

## Goal and audience
Help students explore potential career fields using academic scores, self-reported skills and interests. Demonstrate supervised multiclass classification for a four-person machine learning course project. Recommendations are exploratory guidance, not admissions, hiring or psychometric decisions.

## User journey
Open app → understand demonstration status → complete fifteen-field profile → submit once → receive three ranked suggestions → inspect skills and optional learning actions → optionally download results. Users can also explore career information and model evaluation.

## Required screens
### 1. Career Advisor
- Title, short purpose and always-visible synthetic/real-data provenance badge.
- Notice: “Educational prototype. Suggestions reflect patterns in the training data and are not definitive career decisions.”
- A Streamlit form grouped into Academic performance, Skills, and Preferences.
- Academic inputs: mathematics, science and English scores, each 0–100.
- Eight skills: programming, analytical thinking, communication, creativity, leadership, teamwork, attention to detail, business aptitude. Integer 1–5 with scale legend: 1 beginner/low self-rating; 3 developing; 5 strong self-rating. These are not validated psychological measurements.
- Four select boxes: interest area, preferred activity, work style and work environment. Initially show a “Select…” placeholder; require explicit choices. Exclude placeholder from schema categories.
- Numeric defaults may be 50 for scores and 3 for skills; explain they are editable examples.
- Submit button: Get career suggestions. Validate on submit. Invalid input yields a precise field error without a traceback.
- Three result cards with rank, career, model score %, description, core skills and exploratory learning actions.
- A top-three bar chart and optional expandable full ten-class score table.
- Explain that the three scores need not sum to 100%, because they are drawn from all ten classes. Never renormalize only the top three.
- “Why explore this?” uses catalog requirements and the user's self-reported strengths, clearly labeled heuristic context, not a model explanation or causal reasoning.
- “Skills to develop” compares skill ratings against catalog guidance. Do not infer ability from protected traits or assert a student is unsuitable.
- Download a UTF-8 JSON result including profile, suggestions, raw model scores, model/run ID, provenance and disclaimer. Generate in memory; do not save submissions on the server.
- Clear/reset button removes prior profile/result from session state.
- Optional three sample profile buttons populate fields without immediately submitting. They are illustrations, not guaranteed career outcomes.

### 2. Career Explorer
Search/select among ten careers. Show descriptions, foundational skills and three practical learning activities per career. No invented salary, demand statistics, placement rates or external certifications.

### 3. Model Evaluation
Load generated metrics, never hardcode results. Show dataset source, row/class counts, split, seed, selection metric, winning model, CV macro-F1 mean/std for all models and dummy baseline. Show holdout accuracy and macro/weighted precision, recall and F1. Include per-class support, raw and row-normalized confusion matrices, model-comparison chart and top-three accuracy. Separate CV selection results from holdout descriptive comparison.

### 4. About & Methodology
Show workflow, synthetic labeling assumptions, data limitations, uncalibrated-score explanation, no server-side profile storage, member responsibilities and data/model cards. Do not call the model an LLM or suggest online learning.

## Visual design
Clean academic dashboard; light neutral background, dark readable text, one blue/teal accent, spacious form groups and three consistent recommendation cards. Prefer native Streamlit components. Add a responsive sidebar; cards stack on narrow layouts. Never rely solely on color to identify rank/model. Use labeled plots, readable ticks and accessible contrast. Handle missing artifacts with exact training command and disable prediction.

## Non-goals
Accounts, payment, Google Cloud deployment, chatbot, live job scraping, CV uploads, personality diagnosis, recommendation guarantees and automatic model training in UI are excluded.


---

# docs/DATASET_SPEC.md

# Dataset and data generation specification

## Contract
CSV `data/raw/students.csv`; UTF-8; one row per profile. Target `career` is one of the exact ten catalog names. Optional `student_id` is metadata only. Fifteen features: three numeric scores, eight ordinal skills and four categorical preferences. The machine-readable field definitions are in config/schema.json.

| Field | Allowed values |
|---|---|
| math_score, science_score, english_score | Numeric 0–100 inclusive |
| programming_skill, analytical_skill, communication_skill, creativity_skill | Integer 1–5 |
| leadership_skill, teamwork_skill, attention_to_detail, business_skill | Integer 1–5 |
| interest_area | Technology; Business; Creative Arts; Healthcare; Engineering |
| preferred_activity | Coding; Analyzing Data; Designing; Helping People; Organizing; Building Systems |
| work_style | Independent; Team-based; Mixed |
| work_environment | Office; Remote; Laboratory; Field; Flexible |
| career | Software Engineer; Data Analyst; Data Scientist; Cybersecurity Analyst; UI/UX Designer; Business Analyst; Digital Marketing Specialist; Project Coordinator; Healthcare Administrator; Mechanical Engineer |

Labels represent fields to explore rather than verified future outcomes. This is a single-label classification prototype; top-three scores rank its classes, not three independently validated suitability labels.

## Default synthetic generator
Use NumPy default_rng with seed 42. Generate 3,000 profiles initially. Commit the generator and its configuration. Avoid templates with a fixed target-defining field or explicitly encoding the target in a feature.

Implement a documented, transparent scoring generator:
1. Sample preferences independently from the schema categories with nonzero probability for every category.
2. Generate mildly correlated academic scores from a shared aptitude component plus independent noise; clip 0–100. Generate skills with shared weak factors and independent noise, round and clip 1–5. Avoid drawing features directly from the eventual class label.
3. Normalize scores to 0–1; map skills with (value−1)/4.
4. Compute ten noisy career scores using the fixed weighted profiles below. Unlisted numeric feature weights are zero. Add preference bonuses: +0.15 for the listed interest match; +0.10 for listed activity match. No work-style/environment bonus by default: they serve as exploratory inputs and may have weak/no learned predictive value. State this in the data card.
5. Add independent normal noise with sigma 0.12 to every career score and assign the argmax career. Do not save score vectors, logits or target-related internals in training features.
6. Audit class counts. Require >=100 rows per class in the final demo dataset. If needed, generate additional candidates deterministically until each class has 300 accepted rows; cap attempts at 200,000 and fail clearly if unmet. This label-stratified acceptance produces an artificial balanced class distribution; disclose it. Shuffle accepted rows using the seeded RNG.
7. Inject approximately 1% missing feature cells only after assigning targets to exercise imputation. Never blank labels. Do not intentionally insert invalid values into the final training file; use separate fixtures for validation tests.
8. Record seed, algorithm/config version, date, row counts, missingness and SHA-256 hashes in a generation manifest.

### Generator score weights (sum numeric weights to 1 per career)
| Career | Numeric weights | Interest | Activity |
|---|---|---|---|
| Software Engineer | programming .45, analytical .25, math .20, detail .10 | Technology | Coding |
| Data Analyst | analytical .35, math .30, detail .20, business .15 | Business | Analyzing Data |
| Data Scientist | math .30, analytical .30, programming .25, science .15 | Technology | Analyzing Data |
| Cybersecurity Analyst | analytical .30, programming .30, detail .30, math .10 | Technology | Building Systems |
| UI/UX Designer | creativity .45, communication .25, detail .15, teamwork .15 | Creative Arts | Designing |
| Business Analyst | business .35, analytical .25, communication .25, english .15 | Business | Analyzing Data |
| Digital Marketing Specialist | creativity .30, communication .30, business .25, english .15 | Business | Designing |
| Project Coordinator | leadership .35, teamwork .30, communication .25, detail .10 | Business | Organizing |
| Healthcare Administrator | communication .25, detail .25, business .25, teamwork .15, science .10 | Healthcare | Helping People |
| Mechanical Engineer | science .35, math .30, analytical .20, detail .15 | Engineering | Building Systems |

Aliases in this table map to full schema names (programming→programming_skill, analytical→analytical_skill, math→math_score, detail→attention_to_detail, etc.). Implement an explicit mapping, not string guessing. This heuristic is a demonstration data assumption, not sourced occupational science.

## Cleaning and validation
- Required columns: fifteen features plus career. Optional student_id is ignored in X. Reject unknown extra columns unless explicitly declared metadata in configuration.
- Strip whitespace around string values, canonicalize only documented case/whitespace variants, and convert blank features to missing values.
- Parse numeric values; reject nonnumeric tokens, infinities, out-of-range scores and nonintegral skills. Allow missing features for pipeline imputation; reject columns that are entirely missing.
- Reject missing/unknown target labels and unknown nonblank categories. Pipeline handle_unknown='ignore' is a robustness fallback, not permission for invalid UI values.
- Drop exact duplicate training rows excluding ID. Detect identical feature profiles with conflicting labels; exclude those profiles from all splits and report counts, rather than leaking them across splits.
- Fail if fewer than ten classes remain or any class has fewer than ten records. Report class counts and cleaning actions.
- Save structurally cleaned raw-valued `data/processed/students_clean.csv`, not globally fitted encoded/scaled features.

## Real data migration
Use `--input path/to/real.csv --source real --provenance path/to/provenance.json`. Require provenance with source URL or collection method, license/permission, label meaning, collection date, population and limitations. Never mark data as real merely because a file was uploaded. Labels must be justified; “current occupation” is not automatically “suitable career.” Confirm schema mapping and class compatibility. Do not merge synthetic and real rows silently. Repeated students require group-level splitting; if identifiers reveal repeated observations, implement group-safe splits or reject the import until supported. Keep the default demo operational if no suitable real data exists.


---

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


---

# docs/ARCHITECTURE.md

# Architecture, source layout and interfaces

## Required layout
| Path | Responsibility |
|---|---|
| app.py | Streamlit entry point and navigation |
| src/career_advisor/schema.py | Config loading, shared profile/CSV validation |
| src/career_advisor/data.py | Structural cleaning and dataset audits |
| src/career_advisor/generate_data.py | Seeded synthetic generator CLI |
| src/career_advisor/train.py | Training CLI, CV selection, evaluation and publishing |
| src/career_advisor/pipelines.py | Preprocessing and model/search factories |
| src/career_advisor/evaluation.py | Metrics, plots and export utilities |
| src/career_advisor/inference.py | Trusted artifact loader and top-three scoring |
| src/career_advisor/catalog.py | Career descriptions and heuristic learning actions |
| src/career_advisor/ui/ | Form, results and evaluation views |
| config/schema.json | Single input schema contract |
| config/careers.json | Career catalog and relevant skill mappings |
| config/generator.json | Fixed generator weights, bonuses and noise |
| data/raw/, data/processed/ | Reproducible demo and cleaned dataset |
| models/ | Pipeline and metadata |
| reports/ | Metrics, figures, predictions and final academic report |
| notebooks/01_data_exploration.ipynb | Data source, cleaning audit and EDA |
| notebooks/02_model_training.ipynb | Pipeline design and CV comparison |
| notebooks/03_evaluation.ipynb | Held-out results and interpretation |
| tests/ | Schema, generator, training and inference tests |
| requirements.txt | Fully resolved compatible runtime dependencies |
| requirements-dev.txt | Test/notebook dependencies |
| pyproject.toml | Editable package discovery and Python requirement |
| .gitignore | Virtualenv/cache/private CSV and transient files |

Use a src layout with `pip install -e .`. Notebooks import shared modules rather than duplicate the training code. Execute notebooks in order against the same generated run artifacts; do not silently retrain a different model for a chart.

## Public interfaces
- `validate_profile(profile: dict) -> pandas.DataFrame`: exactly one validated raw-feature row in schema order; raise ValueError with field-specific messages.
- `clean_dataset(frame: DataFrame) -> tuple[DataFrame, dict]`: structurally cleaned raw values and audit.
- `build_pipeline(model_name: str) -> Pipeline` and `parameter_grid(model_name: str) -> dict`.
- `train_and_evaluate(input_path: Path, source: str, seed: int, ...) -> dict`: writes artifacts and returns actual run summary.
- `load_artifacts(model_dir: Path, reports_dir: Path) -> model bundle`: validates schema, run_id, class ordering and compatible package metadata.
- `recommend(profile: dict, bundle) -> dict`: validated profile, top three, all scores, contextual learning actions and run metadata.
- `load_catalog() -> dict`: exact ten labels and complete descriptions.

## Recommendation response
JSON object: schema_version, run_id, model_name, dataset_source, generated_at, input_profile, recommendations (rank, career, model_score, description, skills_to_develop, learning_actions), all_scores, disclaimer. Keep raw numeric score precision in JSON and format percentages only in UI. No names or email.

## macOS setup and intended commands
```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt -r requirements-dev.txt
python -m pip install -e .
python -m career_advisor.generate_data --rows 3000 --seed 42 --output data/raw/students.csv
python -m career_advisor.train --input data/raw/students.csv --source synthetic --seed 42
python -m pytest -q
python -m streamlit run app.py
```
These are contracts for the completed implementation, not commands that work in this documentation-only starter. If Python 3.11 is unavailable, document installation or verify another supported version without silently changing requirements.

## Runtime behavior
Use st.form to avoid predicting on every edit. Store submitted results in session_state. Cache only the trusted model bundle with st.cache_resource, keyed by artifact fingerprint/run ID so a new training run invalidates it. Read-only inference must be safe across users; do not mutate cached estimators. Use st.cache_data for nonprivate static reports if useful. Start locally on localhost. Serve no arbitrary pickle upload, shell commands, training controls or CSV upload endpoint.

## Dependencies and reproducibility
Resolve compatible stable package versions in the actual build environment, verify installation, and pin those exact versions in delivered requirements files. Do not invent a tested lockfile in advance. Record package versions in artifacts and compare on load. Use seed 42 for splits, folds and stochastic estimators; timestamps/run IDs may differ. Include checksums for data, schema and generator config. Document whether generated artifacts are committed or regenerated; include a usable demo run in the final delivery when size permits.


---

# docs/ACCEPTANCE_TESTS.md

# Acceptance checklist

Mark each item PASS / FAIL / UNVERIFIED with evidence in IMPLEMENTATION_STATUS.md. Documentation alone does not count as execution.

## Dataset and schema
- Generated demo has 3,000 rows and ten classes; all expected categories and columns validate.
- Two runs with identical seed/config produce identical CSV bytes; manifest timestamps may differ.
- Cleaning reports missingness, exact duplicates, conflicting profiles and row counts.
- Invalid ranges, unknown labels, malformed numeric tokens, all-missing columns and fractional skill values produce clear errors.
- IDs, career labels and latent generator scores never reach the predictor matrix.
- Train/holdout feature-profile hashes are disjoint. If repeated real students exist, splitting is grouped or import is rejected.

## ML integrity
- Decision Tree, Random Forest and KNN genuinely train; DummyClassifier baseline is reported.
- Fitted preprocessing lives inside each CV pipeline. Scaler statistics come from training data only; inspect with a fixture containing an extreme holdout value.
- Same folds and same holdout across models. Winner selection function depends on CV values only; test this with fabricated metric fixtures where holdout ranking differs.
- Actual metrics, plots, per-class support and best parameters exist and agree with reports.
- Confusion matrix counts sum to test set size. Top-three accuracy is >= top-one accuracy for the consistent tie rule.
- Saved-and-reloaded pipeline produces equivalent predictions and scores on sample inputs.
- Probability-column/class alignment holds even when catalog order differs from estimator order.

## Prediction and UI
- A valid profile returns three unique catalog careers and ten finite scores that sum to one within tolerance.
- Known input extremes (all scores 0 or 100, all skills 1 or 5) work without crashes.
- Missing model gives setup guidance; mismatched schema/run artifacts disable inference clearly.
- Career descriptions and learning activities cover every class.
- AppTest or equivalent checks app load, form submission and visible results using real trained artifacts; a browser/manual check covers layout and downloadable JSON.
- Switching pages preserves results; reset clears session values; editing fields does not trigger an unsolicited prediction.
- Synthetic badge, uncalibrated-score explanation and guidance disclaimer are visible in results and exports.
- Evaluation page shows the same run/model as recommendation page.
- User submissions create no server-side profile files or identifying logs.

## Delivery
- Fresh-environment install, generate, train, pytest and Streamlit launch commands were attempted and documented.
- Three notebooks open, execute in order and agree with CLI artifacts.
- Final report has actual results, no placeholder performance figures, and a limitations section.
- All four member responsibilities and demonstration script are present.

## Suggested meaningful pytest cases
Use unit tests for field validation, deterministic generation, duplicate conflict handling, CV selection and score sorting. Add one end-to-end integration test on a small valid generated dataset (>=10 rows/class, sufficient for folds and KNN neighbor grid). Reuse its artifacts for inference tests instead of retraining for every test. Validate missing/corrupt artifact handling. Keep training tests practical for a student laptop; no need to test every Streamlit widget or third-party implementation.


---

# docs/PROJECT_REPORT_TEMPLATE.md

# AI-Based Student Career Recommendation System

Status: report template; results must be populated after implementation and actual execution.

## Title page
Course: Machine Learning (Python). Group members/names/IDs: [enter]. Instructor: [enter]. Submission date: [enter].

## Abstract
Describe an educational supervised classification application that takes fifteen student-profile features and ranks ten career categories. State dataset source and size from the actual run, the three compared algorithms and CV-based selection. Insert the selected model's actual held-out metrics. Explicitly state whether the dataset is synthetic and that this does not validate real career suitability.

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

| Model | CV macro-F1 mean ± std | Holdout accuracy | Holdout macro precision | Holdout macro recall | Holdout macro-F1 | Holdout top-3 accuracy |
|---|---|---|---|---|---|---|
| Dummy baseline | pending | pending | pending | pending | pending | pending |
| Decision Tree | pending | pending | pending | pending | pending | pending |
| Random Forest | pending | pending | pending | pending | pending | pending |
| KNN | pending | pending | pending | pending | pending | pending |

State which model was selected by CV and why. Discuss errors in the confusion matrix and per-class support. Include genuine plots. Explain score ties and that high top-three accuracy may partly reflect a small fixed label set and synthetic assumptions.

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


---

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
