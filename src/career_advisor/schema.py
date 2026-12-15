"""Config loading and shared validation for single profiles and CSV data."""
from __future__ import annotations

import hashlib
import json
import math
from functools import lru_cache
from pathlib import Path
from typing import Any

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
CONFIG_DIR = ROOT / "config"


# EXPLAIN: Read config/schema.json, the single source of truth for inputs, ranges and careers.
@lru_cache(maxsize=1)
def load_schema() -> dict:
    return json.loads((CONFIG_DIR / "schema.json").read_text(encoding="utf-8"))


# EXPLAIN: Names of the 0-100 subject score inputs.
def numeric_columns() -> list[str]:
    return list(load_schema()["numeric_scores"])


# EXPLAIN: Names of the 1-5 self-rated skill inputs.
def skill_columns() -> list[str]:
    return list(load_schema()["ordinal_skills"])


# EXPLAIN: Names of the choice inputs (interest, activity, work style, environment).
def categorical_columns() -> list[str]:
    return list(load_schema()["categorical"])


# EXPLAIN: The 15 raw model inputs in fixed order.
def feature_columns() -> list[str]:
    """The fifteen raw model inputs, in schema order."""
    return numeric_columns() + skill_columns() + categorical_columns()


# EXPLAIN: Name of the label column (the career).
def target_column() -> str:
    return load_schema()["target"]


# EXPLAIN: Columns kept for bookkeeping that are never used as model inputs.
def metadata_columns() -> list[str]:
    return list(load_schema()["metadata_columns"])


# EXPLAIN: The 10 career labels the model can predict.
def career_names() -> list[str]:
    return list(load_schema()["careers"])


# EXPLAIN: Friendly display name for an input field.
def field_label(name: str) -> str:
    schema = load_schema()
    for group in ("numeric_scores", "ordinal_skills", "categorical"):
        if name in schema[group]:
            return schema[group][name]["label"]
    return name


# EXPLAIN: Hash a file's bytes to detect changes.
def file_sha256(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


# EXPLAIN: Hash of the schema, stored with the model so a mismatch is caught at load time.
def schema_fingerprint() -> str:
    return file_sha256(CONFIG_DIR / "schema.json")


# EXPLAIN: Match 'technology ' / 'TECHNOLOGY' to the official spelling, else None.
def _canonical_category(value: Any, allowed: list[str]) -> str | None:
    """Match case/whitespace variants to a canonical category, else None."""
    text = " ".join(str(value).split()).casefold()
    for option in allowed:
        if option.casefold() == text:
            return option
    return None


# EXPLAIN: True for empty or missing cell values.
def _is_blank(value: Any) -> bool:
    if value is None:
        return True
    if isinstance(value, float) and math.isnan(value):
        return True
    return isinstance(value, str) and value.strip() == ""


# EXPLAIN: Convert to a finite number or raise ValueError.
def _parse_number(value: Any) -> float:
    """Parse a finite number; raise ValueError on anything else."""
    if isinstance(value, bool):
        raise ValueError("must be a number")
    try:
        number = float(str(value).strip()) if isinstance(value, str) else float(value)
    except (TypeError, ValueError):
        raise ValueError(f"'{value}' is not a number") from None
    if not math.isfinite(number):
        raise ValueError("must be a finite number")
    return number


# EXPLAIN: Check one value against the schema (range or allowed list) and return its clean form.
def validate_value(name: str, value: Any) -> Any:
    """Validate one non-blank feature value; return its canonical form."""
    schema = load_schema()
    label = field_label(name)
    if name in schema["numeric_scores"]:
        spec = schema["numeric_scores"][name]
        number = _parse_number(value)
        if not spec["min"] <= number <= spec["max"]:
            raise ValueError(f"{label} must be between {spec['min']} and {spec['max']} (got {number:g}).")
        return number
    if name in schema["ordinal_skills"]:
        spec = schema["ordinal_skills"][name]
        number = _parse_number(value)
        if number != int(number):
            raise ValueError(f"{label} must be a whole number (got {number:g}).")
        if not spec["min"] <= number <= spec["max"]:
            raise ValueError(f"{label} must be between {spec['min']} and {spec['max']} (got {int(number)}).")
        return int(number)
    allowed = schema["categorical"][name]["values"]
    canonical = _canonical_category(value, allowed)
    if canonical is None:
        raise ValueError(f"{label} has an unknown value '{value}'. Allowed: {', '.join(allowed)}.")
    return canonical


# EXPLAIN: Validate a whole student profile and return a one-row table in schema order, ready for the model.
def validate_profile(profile: dict) -> pd.DataFrame:
    """Validate one UI/API profile and return a single raw-feature row in schema order.

    All fields are required (no missing values for live inputs). Raises ValueError
    listing every problem with field-specific messages.
    """
    errors: list[str] = []
    row: dict[str, Any] = {}
    for name in feature_columns():
        value = profile.get(name)
        if _is_blank(value):
            errors.append(f"{field_label(name)} is required.")
            continue
        try:
            row[name] = validate_value(name, value)
        except ValueError as exc:
            msg = str(exc)
            errors.append(msg if msg.startswith(field_label(name)) else f"{field_label(name)}: {msg}")
    if errors:
        raise ValueError(" ".join(errors))
    return pd.DataFrame([row], columns=feature_columns())
