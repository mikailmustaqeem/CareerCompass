"""Structural cleaning and audits. No fitted (data-dependent) transforms live here."""
from __future__ import annotations

import hashlib

import numpy as np
import pandas as pd

from . import schema as S

MIN_CLASS_RECORDS = 10


# EXPLAIN: Create a stable fingerprint of each row's 15 inputs, used to spot duplicate profiles and leakage.
def profile_hash(frame: pd.DataFrame) -> pd.Series:
    """Stable hash of each row's fifteen raw feature values."""
    cols = S.feature_columns()
    keys = frame[cols].astype(object).where(frame[cols].notna(), "").astype(str).agg("|".join, axis=1)
    return keys.map(lambda k: hashlib.sha256(k.encode()).hexdigest()[:16])


# EXPLAIN: Validate one column cell by cell; blanks become missing values; errors name the row.
def _clean_column(series: pd.Series, name: str) -> pd.Series:
    """Validate one feature column; blanks become missing. Raises ValueError with row numbers."""
    out: list = []
    for idx, raw in series.items():
        if S._is_blank(raw):
            out.append(np.nan)
            continue
        try:
            out.append(S.validate_value(name, raw))
        except ValueError as exc:
            raise ValueError(f"Column '{name}', data row {int(idx) + 2}: {exc}") from None
    return pd.Series(out, index=series.index, name=name, dtype=object if name in S.categorical_columns() else float)


# EXPLAIN: Structural cleaning only (no fitted transforms): validate all columns, drop bad rows, and return an audit of what was changed.
def clean_dataset(frame: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Structurally clean a raw-valued frame and return (clean_frame, audit)."""
    frame = frame.copy()
    frame.columns = [str(c).strip() for c in frame.columns]
    required = S.feature_columns() + [S.target_column()]
    missing_cols = [c for c in required if c not in frame.columns]
    if missing_cols:
        raise ValueError(f"Missing required columns: {', '.join(missing_cols)}.")
    allowed_extra = set(S.metadata_columns())
    unknown = [c for c in frame.columns if c not in required and c not in allowed_extra]
    if unknown:
        raise ValueError(f"Unknown extra columns: {', '.join(unknown)}. Declare metadata columns in config/schema.json.")
    frame = frame.reset_index(drop=True)
    audit: dict = {"rows_input": int(len(frame))}

    clean = pd.DataFrame(index=frame.index)
    for meta in S.metadata_columns():
        if meta in frame.columns:
            clean[meta] = frame[meta]
    for name in S.feature_columns():
        clean[name] = _clean_column(frame[name], name)
        if clean[name].isna().all():
            raise ValueError(f"Column '{name}' is entirely missing.")
    # Target
    careers = S.career_names()
    targets = []
    for idx, raw in frame[S.target_column()].items():
        if S._is_blank(raw):
            raise ValueError(f"Missing career label at data row {int(idx) + 2}.")
        canon = S._canonical_category(raw, careers)
        if canon is None:
            raise ValueError(f"Unknown career label '{raw}' at data row {int(idx) + 2}.")
        targets.append(canon)
    clean[S.target_column()] = targets

    feats = S.feature_columns()
    audit["missing_cells_by_column"] = {c: int(clean[c].isna().sum()) for c in feats}
    audit["missing_cells_total"] = int(sum(audit["missing_cells_by_column"].values()))
    audit["missing_cell_rate"] = audit["missing_cells_total"] / max(1, len(clean) * len(feats))

    # Exact duplicates (excluding ID)
    dup_mask = clean.duplicated(subset=feats + [S.target_column()], keep="first")
    audit["exact_duplicates_removed"] = int(dup_mask.sum())
    clean = clean[~dup_mask]

    # Conflicting profiles: identical features, different labels -> dropped everywhere
    clean = clean.assign(_ph=profile_hash(clean))
    n_labels = clean.groupby("_ph")[S.target_column()].transform("nunique")
    conflict = n_labels > 1
    audit["conflicting_profiles"] = int(clean.loc[conflict, "_ph"].nunique())
    audit["conflicting_rows_removed"] = int(conflict.sum())
    clean = clean[~conflict].drop(columns="_ph").reset_index(drop=True)

    counts = clean[S.target_column()].value_counts()
    audit["rows_clean"] = int(len(clean))
    audit["class_counts"] = {c: int(counts.get(c, 0)) for c in careers}
    short = {c: n for c, n in audit["class_counts"].items() if n < MIN_CLASS_RECORDS}
    if short:
        raise ValueError(f"Classes with fewer than {MIN_CLASS_RECORDS} records after cleaning: {short}.")
    return clean, audit
