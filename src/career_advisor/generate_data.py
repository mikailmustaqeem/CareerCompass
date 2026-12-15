"""Seeded synthetic data generator (transparent noisy-scoring assumptions).

Usage: python -m career_advisor.generate_data --rows 3000 --seed 42 --output data/raw/students.csv
"""
from __future__ import annotations

import argparse
import json
import platform
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

from . import schema as S

GENERATOR_VERSION = "1.0"
BATCH = 2000


# EXPLAIN: Read config/generator.json (career weights, bonuses, noise level).
def load_generator_config() -> dict:
    return json.loads((S.CONFIG_DIR / "generator.json").read_text(encoding="utf-8"))


# EXPLAIN: Sample random student profiles, then label each with the career that has the highest noisy score. Inputs never depend on the label.
def _candidates(rng: np.random.Generator, n: int, cfg: dict) -> pd.DataFrame:
    """Sample n candidate profiles and assign the argmax noisy career. Features never depend on the label."""
    schema = S.load_schema()
    data: dict[str, np.ndarray] = {}
    # Preferences: independent, uniform over schema categories (nonzero probability each)
    for name, spec in schema["categorical"].items():
        data[name] = rng.choice(spec["values"], size=n)
    # Academic scores: shared aptitude + independent noise
    aptitude = rng.normal(0, 1, n)
    for name in S.numeric_columns():
        data[name] = np.round(np.clip(60 + 9 * aptitude + rng.normal(0, 14, n), 0, 100), 1)
    # Skills: two weak shared factors (technical, social) + independent noise
    tech, social = rng.normal(0, 1, n), rng.normal(0, 1, n)
    tech_skills = {"programming_skill", "analytical_skill", "attention_to_detail"}
    for name in S.skill_columns():
        shared = 0.35 * (tech if name in tech_skills else social) + 0.2 * aptitude
        data[name] = np.clip(np.rint(3 + shared + rng.normal(0, 1.0, n)), 1, 5).astype(int)
    frame = pd.DataFrame(data)[S.feature_columns()]

    # Normalize to 0-1
    norm = pd.DataFrame(index=frame.index)
    for name in S.numeric_columns():
        norm[name] = frame[name] / 100.0
    for name in S.skill_columns():
        norm[name] = (frame[name] - 1) / 4.0
    careers = S.career_names()
    scores = np.zeros((n, len(careers)))
    for j, career in enumerate(careers):
        spec = cfg["careers"][career]
        s = sum(w * norm[f].to_numpy() for f, w in spec["weights"].items())
        s = s + cfg["interest_bonus"] * (frame["interest_area"].to_numpy() == spec["interest"])
        s = s + cfg["activity_bonus"] * (frame["preferred_activity"].to_numpy() == spec["activity"])
        scores[:, j] = s
    scores += rng.normal(0, cfg["noise_sigma"], scores.shape)
    frame[S.target_column()] = np.array(careers)[scores.argmax(axis=1)]
    return frame


# EXPLAIN: Build the full synthetic dataset (balanced classes, ~1% blanked cells) and return it with its metadata.
def generate(rows: int = 3000, seed: int = 42) -> tuple[pd.DataFrame, dict]:
    cfg = load_generator_config()
    careers = S.career_names()
    if rows % len(careers) or rows // len(careers) < 10:
        raise ValueError("--rows must be a multiple of 10 with at least 10 rows per class.")
    per_class = rows // len(careers)
    rng = np.random.default_rng(seed)
    accepted: dict[str, list[pd.DataFrame]] = {c: [] for c in careers}
    have = {c: 0 for c in careers}
    attempts = 0
    while any(have[c] < per_class for c in careers):
        if attempts >= cfg["max_attempts"]:
            raise RuntimeError(f"Could not reach {per_class} rows per class within {cfg['max_attempts']} candidates: {have}")
        batch = _candidates(rng, BATCH, cfg)
        attempts += BATCH
        for c in careers:
            need = per_class - have[c]
            if need > 0:
                part = batch[batch[S.target_column()] == c].head(need)
                accepted[c].append(part)
                have[c] += len(part)
    frame = pd.concat([p for parts in accepted.values() for p in parts], ignore_index=True)
    frame = frame.iloc[rng.permutation(len(frame))].reset_index(drop=True)
    # Missing values injected only after labels exist; never in the label
    mask = rng.random((len(frame), len(S.feature_columns()))) < cfg["missing_rate"]
    for k, name in enumerate(S.feature_columns()):
        frame[name] = frame[name].astype(object).where(~mask[:, k], np.nan) if name in S.categorical_columns() \
            else frame[name].astype("float64").where(~mask[:, k], np.nan)
    for name in S.skill_columns():
        frame[name] = frame[name].astype("Int64")
    frame.insert(0, "student_id", [f"DEMO{i + 1:05d}" for i in range(len(frame))])
    info = {"candidates_drawn": attempts, "rows_per_class": per_class}
    return frame, info


# EXPLAIN: Command-line entry point: python -m career_advisor.generate_data --rows 3000 --seed 42 --output ...
def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--rows", type=int, default=3000)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--output", type=Path, default=S.ROOT / "data" / "raw" / "students.csv")
    args = p.parse_args(argv)
    frame, info = generate(args.rows, args.seed)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(args.output, index=False, encoding="utf-8", lineterminator="\n")
    feats = S.feature_columns()
    manifest = {
        "data_source": "synthetic",
        "generator_version": GENERATOR_VERSION,
        "seed": args.seed,
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "python": platform.python_version(),
        "numpy": np.__version__,
        "rows": int(len(frame)),
        "candidates_drawn": info["candidates_drawn"],
        "class_counts": {k: int(v) for k, v in frame[S.target_column()].value_counts().sort_index().items()},
        "class_balance_note": "Rows were accepted per class until each class reached the same count, so class prevalence is artificial.",
        "missing_cells": int(frame[feats].isna().sum().sum()),
        "missing_rate": float(frame[feats].isna().sum().sum() / (len(frame) * len(feats))),
        "sha256": {
            "students_csv": S.file_sha256(args.output),
            "schema_json": S.file_sha256(S.CONFIG_DIR / "schema.json"),
            "generator_json": S.file_sha256(S.CONFIG_DIR / "generator.json"),
        },
    }
    manifest_path = args.output.with_name("generation_manifest.json")
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"Wrote {len(frame)} rows to {args.output}")
    print(f"Class counts: {manifest['class_counts']}")
    print(f"Manifest: {manifest_path}")


if __name__ == "__main__":
    main()
