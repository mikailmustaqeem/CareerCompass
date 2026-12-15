"""Training CLI: cleaning, CV model selection, holdout evaluation and safe publishing.

Usage: python -m career_advisor.train --input data/raw/students.csv --source synthetic --seed 42
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import scipy
import sklearn
from sklearn.model_selection import GridSearchCV, StratifiedKFold, cross_val_score, train_test_split

from . import __version__
from . import evaluation as E
from . import pipelines as P
from . import schema as S
from .data import clean_dataset, profile_hash

PROVENANCE_KEYS = ["source_url_or_collection_method", "license_or_permission", "label_meaning", "collection_date", "population", "limitations"]
DISCLAIMER_SYNTHETIC = ("Synthetic demonstration data: the model learned manually chosen scoring assumptions, "
                        "not validated career suitability.")


# EXPLAIN: Convert numpy values to plain Python so results can be written as JSON.
def _jsonable(obj):
    if isinstance(obj, dict):
        return {str(k): _jsonable(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_jsonable(v) for v in obj]
    if isinstance(obj, (np.integer,)):
        return int(obj)
    if isinstance(obj, (np.floating,)):
        return float(obj)
    return obj


# EXPLAIN: Write a metrics/metadata dictionary to a JSON file.
def _write_json(path: Path, payload: dict) -> None:
    path.write_text(json.dumps(_jsonable(payload), indent=2, ensure_ascii=False), encoding="utf-8")


# EXPLAIN: Copy a finished file into place atomically so the app never sees a half-written model.
def _publish(src: Path, dst: Path) -> None:
    """Copy via a temp file in the destination folder, then atomically replace."""
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp = dst.with_name(dst.name + ".tmp")
    shutil.copyfile(src, tmp)
    os.replace(tmp, dst)


# EXPLAIN: Collect where the data came from (synthetic or real, with required details for real data).
def _load_provenance(source: str, input_path: Path, provenance_path: Path | None) -> dict:
    if source == "synthetic":
        manifest = input_path.with_name("generation_manifest.json")
        info = json.loads(manifest.read_text(encoding="utf-8")) if manifest.exists() else {}
        return {"source": "synthetic", "generation_manifest": info}
    if provenance_path is None or not Path(provenance_path).exists():
        raise ValueError("Real data requires --provenance path/to/provenance.json.")
    prov = json.loads(Path(provenance_path).read_text(encoding="utf-8"))
    missing = [k for k in PROVENANCE_KEYS if not str(prov.get(k, "")).strip()]
    if missing:
        raise ValueError(f"Provenance file is missing required fields: {', '.join(missing)}.")
    return {"source": "real", **prov}


# EXPLAIN: Tune one model with 5-fold cross-validation (macro-F1) and refit it on the full training split.
def run_cv(model_name: str, X, y, cv) -> tuple[object, dict]:
    """Tune (or just cross-validate, for the baseline) and refit on the full training partition."""
    pipe = P.build_pipeline(model_name)
    grid = P.parameter_grid(model_name)
    if not grid:
        scores = cross_val_score(pipe, X, y, cv=cv, scoring="f1_macro")
        pipe.fit(X, y)
        return pipe, {"cv_f1_macro_mean": float(scores.mean()), "cv_f1_macro_std": float(scores.std()), "best_params": {}}
    search = GridSearchCV(pipe, grid, scoring="f1_macro", cv=cv, n_jobs=-1, refit=True)
    search.fit(X, y)
    i = search.best_index_
    return search.best_estimator_, {
        "cv_f1_macro_mean": float(search.cv_results_["mean_test_score"][i]),
        "cv_f1_macro_std": float(search.cv_results_["std_test_score"][i]),
        "best_params": {k.replace("clf__", ""): v for k, v in search.best_params_.items()},
    }


# EXPLAIN: The whole training run: clean data, 80/20 split, compare 4 models plus a dummy baseline, pick the winner by CV, test once on holdout, save model, metrics and charts.
def train_and_evaluate(input_path: Path, source: str = "synthetic", seed: int = 42, provenance_path: Path | None = None,
                       root: Path | None = None, verbose: bool = True) -> dict:
    """Run the whole workflow and publish validated artifacts under `root` (default: repo root)."""
    root = Path(root) if root else S.ROOT
    input_path = Path(input_path)
    if source not in ("synthetic", "real"):
        raise ValueError("--source must be 'synthetic' or 'real'.")
    log = print if verbose else (lambda *a, **k: None)
    provenance = _load_provenance(source, input_path, provenance_path)

    raw = pd.read_csv(input_path, dtype=str, keep_default_na=False, encoding="utf-8")
    if source == "real" and "student_id" in raw.columns and raw["student_id"].duplicated().any():
        raise ValueError("Real data has repeated student_id values; group-safe splitting is not supported, so the import is rejected.")
    clean, audit = clean_dataset(raw)
    log(f"Cleaned {audit['rows_input']} -> {audit['rows_clean']} rows; duplicates removed {audit['exact_duplicates_removed']}, conflicts removed {audit['conflicting_rows_removed']}")

    run_id = datetime.now(timezone.utc).strftime("run-%Y%m%dT%H%M%SZ")
    stage = root / ".staging" / run_id
    if stage.exists():
        shutil.rmtree(stage)
    (stage / "models").mkdir(parents=True)
    (stage / "reports" / "figures").mkdir(parents=True)

    clean.to_csv(stage / "students_clean.csv", index=False, lineterminator="\n")

    feats, target = S.feature_columns(), S.target_column()
    X_all, y_all = clean[feats], clean[target]
    ids = clean["student_id"] if "student_id" in clean.columns else pd.Series([f"ROW{i:05d}" for i in range(len(clean))])
    hashes = profile_hash(clean)
    idx_train, idx_test = train_test_split(np.arange(len(clean)), test_size=0.2, stratify=y_all, random_state=seed)
    X_train, y_train = X_all.iloc[idx_train], y_all.iloc[idx_train]
    X_test, y_test = X_all.iloc[idx_test], y_all.iloc[idx_test]
    disjoint = set(hashes.iloc[idx_train]).isdisjoint(set(hashes.iloc[idx_test]))
    if not disjoint:
        raise RuntimeError("Train and holdout share feature profiles; refusing to continue.")
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=seed)

    fitted, cv_results = {}, {}
    for name in P.ALL_MODELS:
        log(f"Cross-validating {name} ...")
        fitted[name], cv_results[name] = run_cv(name, X_train, y_train, cv)
        log(f"  CV macro-F1 {cv_results[name]['cv_f1_macro_mean']:.4f} ± {cv_results[name]['cv_f1_macro_std']:.4f}  {cv_results[name]['best_params']}")

    # Selection uses CV only
    winner, rule = P.select_winner({m: cv_results[m]["cv_f1_macro_mean"] for m in P.CANDIDATES})
    log(f"Winner (CV-selected): {winner}. {rule}")

    # Holdout evaluation, after selection is final
    classes = list(fitted[winner].classes_)
    holdout = {}
    for name in P.ALL_MODELS:
        est = fitted[name]
        if list(est.classes_) != classes:
            raise RuntimeError("Class order differs between models.")
        proba = est.predict_proba(X_test)
        pred = est.predict(X_test)
        holdout[name] = E.holdout_metrics(y_test, pred, proba, classes)
    win_proba = fitted[winner].predict_proba(X_test)
    win_pred = fitted[winner].predict(X_test)
    raw_cm, norm_cm = E.confusion(y_test, win_pred, classes)
    assert raw_cm.sum() == len(y_test)

    # Reports
    rows = []
    for name in P.ALL_MODELS:
        h = holdout[name]
        rows.append({"model": name, "role": "baseline" if name == P.DUMMY else "candidate", "selected": name == winner,
                     "best_params": json.dumps(_jsonable(cv_results[name]["best_params"])),
                     "cv_f1_macro_mean": cv_results[name]["cv_f1_macro_mean"], "cv_f1_macro_std": cv_results[name]["cv_f1_macro_std"],
                     "test_accuracy": h["accuracy"], "test_precision_macro": h["precision_macro"], "test_recall_macro": h["recall_macro"],
                     "test_f1_macro": h["f1_macro"], "test_precision_weighted": h["precision_weighted"],
                     "test_recall_weighted": h["recall_weighted"], "test_f1_weighted": h["f1_weighted"], "test_top3_accuracy": h["top3_accuracy"]})
    rep = stage / "reports"
    pd.DataFrame(rows).to_csv(rep / "model_comparison.csv", index=False, lineterminator="\n")

    order = E.rank_scores(win_proba, classes)[:, :3]
    pred_rows = pd.DataFrame({"student_id": ids.iloc[idx_test].to_numpy(), "profile_hash": hashes.iloc[idx_test].to_numpy(),
                              "actual": y_test.to_numpy(), "predicted": win_pred})
    for k in range(3):
        pred_rows[f"top{k + 1}_label"] = np.array(classes)[order[:, k]]
        pred_rows[f"top{k + 1}_score"] = win_proba[np.arange(len(order)), order[:, k]]
    pred_rows.to_csv(rep / "test_predictions.csv", index=False, lineterminator="\n")

    fig = rep / "figures"
    E.plot_cv_comparison(cv_results, winner, fig / "cv_comparison.png", run_id)
    E.plot_class_distribution(audit["class_counts"], fig / "class_distribution.png", run_id, f"Class distribution ({source} data, cleaned)")
    E.plot_score_distributions(clean, fig / "score_distributions.png", run_id)
    E.plot_missingness(audit["missing_cells_by_column"], audit["rows_clean"], fig / "missingness.png", run_id)
    E.plot_confusion(raw_cm, classes, fig / "confusion_matrix_raw.png", run_id, False, winner)
    E.plot_confusion(norm_cm, classes, fig / "confusion_matrix_normalized.png", run_id, True, winner)

    data_hash = S.file_sha256(input_path)
    versions = {"python": platform.python_version(), "scikit-learn": sklearn.__version__, "numpy": np.__version__,
                "pandas": pd.__version__, "scipy": scipy.__version__, "joblib": joblib.__version__}
    trained_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
    train_counts = y_train.value_counts()
    test_counts = y_test.value_counts()
    metrics = {
        "run_id": run_id, "trained_at": trained_at, "seed": seed, "dataset_source": source, "provenance": provenance,
        "dataset_sha256": data_hash, "selection_metric": "cv_f1_macro (mean over 5 stratified folds, training partition only)",
        "selection_rule": rule, "winner": winner,
        "split": {"test_fraction": 0.2, "stratified": True, "random_state": seed, "train_size": int(len(idx_train)), "test_size": int(len(idx_test)),
                  "train_class_counts": {c: int(train_counts.get(c, 0)) for c in classes},
                  "test_class_counts": {c: int(test_counts.get(c, 0)) for c in classes},
                  "train_test_profile_hashes_disjoint": disjoint, "cv": "StratifiedKFold(n_splits=5, shuffle=True)"},
        "cleaning_audit": audit,
        "cv": cv_results, "holdout": holdout,
        "holdout_best_model_by_macro_f1": max(P.CANDIDATES, key=lambda m: holdout[m]["f1_macro"]),
        "confusion_matrix": {"labels": classes, "raw": raw_cm.tolist(), "row_normalized": norm_cm.tolist()},
        "notes": ["CV std is the spread of fold scores, not a confidence interval.",
                  "Holdout comparison across models is descriptive; the winner was chosen by CV only.",
                  "Model scores from predict_proba are uncalibrated and are not probabilities of career success."],
        "limitations": [DISCLAIMER_SYNTHETIC if source == "synthetic" else "Real-data labels are only as valid as their provenance states.",
                        "Single-label classification of ten career categories; no external validation, user study or fairness study."],
    }
    _write_json(rep / "metrics.json", metrics)

    joblib.dump(fitted[winner], stage / "models" / "career_model.pkl")
    runs = stage / "models" / "runs" / run_id
    runs.mkdir(parents=True)
    for name in P.ALL_MODELS:
        joblib.dump(fitted[name], runs / f"{name.lower().replace(' ', '_')}.pkl")
    metadata = {"run_id": run_id, "model_name": winner, "seed": seed, "classes": classes, "feature_order": feats,
                "schema_version": S.load_schema()["schema_version"], "schema_sha256": S.schema_fingerprint(),
                "dataset_source": source, "dataset_sha256": data_hash, "trained_at": trained_at,
                "package_versions": versions, "selected_params": cv_results[winner]["best_params"],
                "cv_f1_macro_mean": cv_results[winner]["cv_f1_macro_mean"], "cv_f1_macro_std": cv_results[winner]["cv_f1_macro_std"],
                "model_sha256": S.file_sha256(stage / "models" / "career_model.pkl"), "app_version": __version__}
    _write_json(stage / "models" / "model_metadata.json", metadata)

    # Validate the staged bundle before publishing: reload and compare predictions
    reloaded = joblib.load(stage / "models" / "career_model.pkl")
    if not np.allclose(reloaded.predict_proba(X_test.head(20)), fitted[winner].predict_proba(X_test.head(20))):
        raise RuntimeError("Reloaded model does not reproduce predictions; nothing was published.")
    if metadata["run_id"] != metrics["run_id"] or list(reloaded.classes_) != classes:
        raise RuntimeError("Staged artifacts are inconsistent; nothing was published.")

    # Publish: model + metadata first, reports last
    _publish(stage / "models" / "career_model.pkl", root / "models" / "career_model.pkl")
    shutil.copytree(stage / "models" / "runs" / run_id, root / "models" / "runs" / run_id, dirs_exist_ok=True)
    _publish(stage / "models" / "model_metadata.json", root / "models" / "model_metadata.json")
    _publish(stage / "students_clean.csv", root / "data" / "processed" / "students_clean.csv")
    for f in sorted((stage / "reports").rglob("*")):
        if f.is_file():
            _publish(f, root / "reports" / f.relative_to(stage / "reports"))
    shutil.rmtree(stage)
    shutil.rmtree(root / ".staging", ignore_errors=True) if not any((root / ".staging").iterdir()) else None

    log(f"Published run {run_id}.")
    return {"run_id": run_id, "winner": winner, "selection_rule": rule, "cv": cv_results,
            "holdout": {m: {k: v for k, v in h.items() if k != "per_class"} for m, h in holdout.items()}, "metrics_path": str(root / "reports" / "metrics.json")}


# EXPLAIN: Command-line entry point: python -m career_advisor.train --input ... --source synthetic --seed 42
def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input", type=Path, default=S.ROOT / "data" / "raw" / "students.csv")
    p.add_argument("--source", choices=["synthetic", "real"], default="synthetic")
    p.add_argument("--provenance", type=Path, default=None)
    p.add_argument("--seed", type=int, default=42)
    args = p.parse_args(argv)
    try:
        summary = train_and_evaluate(args.input, args.source, args.seed, args.provenance)
    except (ValueError, FileNotFoundError) as exc:
        print(f"Training failed: {exc}", file=sys.stderr)
        return 1
    print(json.dumps({"run_id": summary["run_id"], "winner": summary["winner"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
