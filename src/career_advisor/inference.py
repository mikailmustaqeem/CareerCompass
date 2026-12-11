"""Trusted local artifact loader and top-three scoring. Load only artifacts you trained yourself."""
from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

import joblib
import numpy as np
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


class ArtifactError(RuntimeError):
    """Missing, corrupt or incompatible model artifacts (message is user-facing)."""


@dataclass(frozen=True)
class ModelBundle:
    model: object
    metadata: dict
    metrics: dict
    classes: list[str]

    @property
    def run_id(self) -> str:
        return self.metadata["run_id"]

    @property
    def source(self) -> str:
        return self.metadata["dataset_source"]


def artifact_fingerprint(model_dir: Path) -> str:
    """Cheap cache key: changes whenever a new training run is published."""
    meta = Path(model_dir) / "model_metadata.json"
    return f"{meta.stat().st_mtime_ns}-{meta.stat().st_size}" if meta.exists() else "missing"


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


def recommend(profile: dict, bundle: ModelBundle) -> dict:
    """Validate a raw profile, score all ten classes with the saved pipeline, return top three."""
    row = S.validate_profile(profile)
    scores = np.asarray(bundle.model.predict_proba(row))[0]
    if not np.all(np.isfinite(scores)):
        raise ArtifactError("Model returned non-finite scores.")
    # Align by estimator order (bundle.classes), then rank: score desc, name asc
    order = E.rank_scores(scores, bundle.classes)[0]
    clean_profile = {k: (v.item() if hasattr(v, "item") else v) for k, v in row.iloc[0].to_dict().items()}
    catalog = C.load_catalog()
    recs = []
    for rank, j in enumerate(order[:3], start=1):
        career = bundle.classes[j]
        recs.append({"rank": rank, "career": career, "model_score": float(scores[j]),
                     "description": catalog[career]["description"], "core_skills": [S.field_label(f) for f in catalog[career]["core_skills"]],
                     "strengths_matched": C.strengths_for(career, clean_profile),
                     "skills_to_develop": C.skills_to_develop(career, clean_profile),
                     "learning_actions": catalog[career]["learning_actions"]})
    return {"schema_version": RESPONSE_SCHEMA_VERSION, "run_id": bundle.run_id, "model_name": bundle.metadata["model_name"],
            "dataset_source": bundle.source, "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "input_profile": clean_profile, "recommendations": recs,
            "all_scores": {bundle.classes[j]: float(scores[j]) for j in order},
            "disclaimer": DISCLAIMER + (" " + SYNTHETIC_NOTE if bundle.source == "synthetic" else "")}
