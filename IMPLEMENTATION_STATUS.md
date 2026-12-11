# Implementation status
Environment: Python 3.11 (Homebrew), macOS; versions pinned in requirements*.txt. Latest pytest: 34 passed in 5.41s

| Area | Status | Evidence |
|---|---|---|
| Generator: 3,000 rows, 10 classes, identical bytes for same seed | PASS | `generate_data` run twice, `cmp` identical; test_generator_deterministic_and_balanced |
| Validation / cleaning errors, duplicates, conflicts | PASS | tests/test_schema_and_data.py |
| Three classifiers + dummy, shared folds/holdout, CV-only selection | PASS | tests/test_training_and_inference.py, reports/metrics.json |
| Scaler fitted on training data only | PASS | test_scaler_fitted_on_training_data_only |
| Confusion sums, top-3 >= top-1, reload equivalence, class alignment | PASS | tests |
| Missing/corrupt artifact handling | PASS | test_missing_and_corrupt_artifacts |
| Streamlit AppTest: load, sample, submit, page switch, reset, placeholder block | PASS | tests/test_app.py |
| Streamlit server launch | PASS | health endpoint "ok", HTTP 200 on localhost |
| Notebooks 01–03 execute in order | PASS | executed with nbclient |
| Visual browser inspection, JSON download in browser, screenshots for report | UNVERIFIED | not performed; do manually |
| Fresh-environment install | PARTIAL | venv created and installed here; not repeated on a second machine |

## Deviations / notes
- Scores are modest (best CV macro-F1 ≈ 0.36) because the specified noise (sigma 0.12) causes heavy class overlap. The generator was not tuned to improve results.
- `models/runs/` (all candidate models) is git-ignored; only `career_model.pkl` is the app artifact.
- Report personal details and screenshots remain placeholders.
