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
