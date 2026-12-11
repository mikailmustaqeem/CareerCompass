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
