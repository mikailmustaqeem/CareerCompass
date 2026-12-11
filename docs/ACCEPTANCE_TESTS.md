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
