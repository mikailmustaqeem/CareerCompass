"""Trusted local artifact loader and top-three scoring. Load only artifacts you trained yourself."""
from __future__ import annotations

import itertools
import json
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import sklearn

from . import catalog as C
from . import evaluation as E
from . import schema as S

TRAIN_COMMAND = ("python -m career_advisor.generate_data --rows 3000 --seed 42 --output data/raw/students.csv && "
                 "python -m career_advisor.train --input data/raw/students.csv --source synthetic --seed 42")
DISCLAIMER = ("Educational prototype. Suggestions reflect patterns in the training data and are not definitive career decisions. "
              "Model scores are uncalibrated and are not probabilities of career success.")
SYNTHETIC_NOTE = "Synthetic demonstration data: the model learned manually chosen scoring assumptions, not validated career suitability."
RESPONSE_SCHEMA_VERSION = "1.0"


# EXPLAIN: Raised when model files are missing or incompatible; its message is shown to the user.
class ArtifactError(RuntimeError):
    """Missing, corrupt or incompatible model artifacts (message is user-facing)."""


# EXPLAIN: Everything the app needs from a training run: the saved pipeline, metadata, metrics and report paths.
@dataclass(frozen=True)
class ModelBundle:
    model: object
    metadata: dict
    metrics: dict
    classes: list[str]

    # EXPLAIN: Id of the training run that produced this model.
    @property
    def run_id(self) -> str:
        return self.metadata["run_id"]

    # EXPLAIN: Whether the training data was synthetic or real.
    @property
    def source(self) -> str:
        return self.metadata["dataset_source"]


# EXPLAIN: Cheap cache key that changes whenever a new model is published, so Streamlit reloads it.
def artifact_fingerprint(model_dir: Path) -> str:
    """Cheap cache key: changes whenever a new training run is published."""
    meta = Path(model_dir) / "model_metadata.json"
    return f"{meta.stat().st_mtime_ns}-{meta.stat().st_size}" if meta.exists() else "missing"


# EXPLAIN: Load and verify the saved pipeline and metrics (schema fingerprint, versions). Never retrains.
def load_artifacts(model_dir: Path | None = None, reports_dir: Path | None = None) -> ModelBundle:
    model_dir = Path(model_dir) if model_dir else S.ROOT / "models"
    reports_dir = Path(reports_dir) if reports_dir else S.ROOT / "reports"
    hint = f" Train first with: {TRAIN_COMMAND}"
    pkl, meta_path, metrics_path = model_dir / "career_model.pkl", model_dir / "model_metadata.json", reports_dir / "metrics.json"
    for f in (pkl, meta_path, metrics_path):
        if not f.exists():
            raise ArtifactError(f"Missing artifact: {f.name}.{hint}")
    try:
        metadata = json.loads(meta_path.read_text(encoding="utf-8"))
        metrics = json.loads(metrics_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ArtifactError(f"Corrupt JSON artifact ({exc}).{hint}") from exc
    if metadata.get("run_id") != metrics.get("run_id"):
        raise ArtifactError(f"Model run ({metadata.get('run_id')}) and report run ({metrics.get('run_id')}) do not match.{hint}")
    if metadata.get("schema_sha256") != S.schema_fingerprint():
        raise ArtifactError(f"The model was trained with a different config/schema.json.{hint}")
    if metadata.get("package_versions", {}).get("scikit-learn") != sklearn.__version__:
        raise ArtifactError(f"Model was trained with scikit-learn {metadata.get('package_versions', {}).get('scikit-learn')}, "
                            f"but {sklearn.__version__} is installed.{hint}")
    if metadata.get("model_sha256") != S.file_sha256(pkl):
        raise ArtifactError(f"career_model.pkl does not match its metadata checksum.{hint}")
    try:
        model = joblib.load(pkl)  # trusted local artifact only
    except Exception as exc:  # noqa: BLE001 - surface any unpickling failure helpfully
        raise ArtifactError(f"Could not load career_model.pkl ({type(exc).__name__}).{hint}") from exc
    classes = [str(c) for c in model.classes_]
    if classes != metadata["classes"] or sorted(classes) != sorted(S.career_names()):
        raise ArtifactError(f"Model classes do not match the career catalog.{hint}")
    C.load_catalog()
    return ModelBundle(model, metadata, metrics, classes)


MULTI_FIELDS = ("interest_area", "preferred_activity")  # may hold several values; the first one is the main choice
MAIN_WEIGHT = 0.7  # share of a multi-choice field given to the main choice; extras split the remaining 0.3


# EXPLAIN: Weights for multi-select choices: main choice 0.7, extras share the remaining 0.3.
def _weights(n: int) -> list[float]:
    return [1.0] if n == 1 else [MAIN_WEIGHT] + [(1 - MAIN_WEIGHT) / (n - 1)] * (n - 1)


# EXPLAIN: Expand multiple interests/activities into every pairing, each with its weight (single choices give one pairing).
def _combinations(profile: dict) -> tuple[list[dict], np.ndarray]:
    """Expand list-valued categorical fields into every pairing with a weight (single-valued profiles give one pairing, weight 1)."""
    options, weights = {}, {}
    for f in S.categorical_columns():
        v = profile.get(f)
        vals = list(dict.fromkeys(v)) if isinstance(v, (list, tuple)) else [v]
        options[f] = vals or [None]  # empty selection -> "required" error from validation
        weights[f] = _weights(len(options[f]))
    names = list(options)
    combos = [dict(profile, **dict(zip(names, c))) for c in itertools.product(*options.values())]
    w = np.array([np.prod(ws) for ws in itertools.product(*(weights[n] for n in names))])
    return combos, w / w.sum()


# EXPLAIN: Core prediction: validate the profile, score all 10 careers with the saved pipeline, combine pairings by weight, return the top 3 with context.
def recommend(profile: dict, bundle: ModelBundle) -> dict:
    """Validate a raw profile, score all ten classes with the saved pipeline, return top three.

    interest_area and preferred_activity may hold several values (first = main choice). The model was trained on one value of each,
    so every pairing is scored with the same saved pipeline and the scores are combined with a weighted average
    (main choice 70%, extras share 30%).
    """
    combos, weights = _combinations(profile)
    rows = pd.concat([S.validate_profile(c) for c in combos], ignore_index=True)
    proba = np.asarray(bundle.model.predict_proba(rows))
    scores = weights @ proba
    row = rows.iloc[[0]]
    # Align by estimator order (bundle.classes), then rank: score desc, name asc
    order = E.rank_scores(scores, bundle.classes)[0]
    first = {k: (v.item() if hasattr(v, "item") else v) for k, v in row.iloc[0].to_dict().items()}
    clean_profile = dict(first)
    for f in S.categorical_columns():
        if isinstance(profile.get(f), (list, tuple)):
            clean_profile[f] = list(dict.fromkeys(r[f] for r in rows.to_dict("records")))
    catalog = C.load_catalog()
    recs = []
    for rank, j in enumerate(order[:3], start=1):
        career = bundle.classes[j]
        recs.append({"rank": rank, "career": career, "model_score": float(scores[j]), "main_choice_score": float(proba[0][j]),
                     "description": catalog[career]["description"], "core_skills": [S.field_label(f) for f in catalog[career]["core_skills"]],
                     "strengths_matched": C.strengths_for(career, first),
                     "skills_to_develop": C.skills_to_develop(career, first),
                     "learning_actions": catalog[career]["learning_actions"]})
    return {"schema_version": RESPONSE_SCHEMA_VERSION, "run_id": bundle.run_id, "model_name": bundle.metadata["model_name"],
            "dataset_source": bundle.source, "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "input_profile": clean_profile, "profile_combinations": len(rows), "recommendations": recs,
            "all_scores": {bundle.classes[j]: float(scores[j]) for j in order},
            "disclaimer": DISCLAIMER + (" " + SYNTHETIC_NOTE if bundle.source == "synthetic" else "")}
