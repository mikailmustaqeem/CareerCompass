"""Metrics, top-k scoring and plots."""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.metrics import accuracy_score, confusion_matrix, precision_recall_fscore_support

from . import schema as S


# EXPLAIN: Sort classes by score for each row (highest first, ties broken by name) so rankings are repeatable.
def rank_scores(scores: np.ndarray, classes: list[str]) -> np.ndarray:
    """Per-row class indices sorted by score descending, ties by class name ascending.

    `scores` columns must already be aligned with `classes` (estimator.classes_ order).
    """
    scores = np.atleast_2d(scores)
    name_rank = np.argsort(np.argsort(np.array(classes)))  # alphabetical rank of each column
    return np.array([np.lexsort((name_rank, -row)) for row in scores])


# EXPLAIN: Share of students whose true career appears in the model's top k suggestions (k=3 gives the top-three accuracy).
def top_k_accuracy(y_true, scores: np.ndarray, classes: list[str], k: int = 3) -> float:
    order = rank_scores(scores, classes)[:, :k]
    top = np.array(classes)[order]
    return float(np.mean([t in row for t, row in zip(y_true, top)]))


# EXPLAIN: Compute accuracy, macro-F1, per-class recall and top-3 on the held-out 20% test set.
def holdout_metrics(y_true, y_pred, scores: np.ndarray, classes: list[str]) -> dict:
    out = {"accuracy": float(accuracy_score(y_true, y_pred))}
    for avg in ("macro", "weighted"):
        p, r, f, _ = precision_recall_fscore_support(y_true, y_pred, average=avg, zero_division=0)
        out.update({f"precision_{avg}": float(p), f"recall_{avg}": float(r), f"f1_{avg}": float(f)})
    out["top3_accuracy"] = top_k_accuracy(y_true, scores, classes, 3)
    p, r, f, s = precision_recall_fscore_support(y_true, y_pred, labels=classes, zero_division=0)
    out["per_class"] = {c: {"precision": float(p[i]), "recall": float(r[i]), "f1": float(f[i]), "support": int(s[i])} for i, c in enumerate(classes)}
    return out


# EXPLAIN: Build the confusion matrix (raw and row-normalised) to show which careers get mixed up.
def confusion(y_true, y_pred, classes: list[str]) -> tuple[np.ndarray, np.ndarray]:
    raw = confusion_matrix(y_true, y_pred, labels=classes)
    norm = raw / np.maximum(raw.sum(axis=1, keepdims=True), 1)
    return raw, norm


# ---------- plots ----------
# EXPLAIN: Stamp each chart with the run id, save it to disk and close the figure.
def _finish(fig, path: Path, run_id: str) -> None:
    fig.text(0.99, 0.005, f"Source: run {run_id}", ha="right", va="bottom", fontsize=7, color="#555")
    fig.tight_layout(rect=(0, 0.02, 1, 1))
    fig.savefig(path, dpi=130)
    plt.close(fig)


ACCENT = "#0f766e"


# EXPLAIN: Chart: cross-validation macro-F1 of all models, with the winner highlighted.
def plot_cv_comparison(cv: dict[str, dict], winner: str, path: Path, run_id: str) -> None:
    names = list(cv)
    means = [cv[n]["cv_f1_macro_mean"] for n in names]
    stds = [cv[n]["cv_f1_macro_std"] for n in names]
    fig, ax = plt.subplots(figsize=(7, 4))
    colors = [ACCENT if n == winner else "#94a3b8" for n in names]
    bars = ax.bar(names, means, yerr=stds, capsize=4, color=colors, edgecolor="#1f2937", hatch=None)
    for b, n in zip(bars, names):
        if n == winner:
            b.set_hatch("//")
    ax.set_ylabel("CV macro-F1 (mean ± std across 5 folds)")
    ax.set_xlabel("Model (hatched = selected winner)")
    ax.set_title("Cross-validation comparison (training partition only)")
    ax.set_ylim(0, 1)
    _finish(fig, path, run_id)


# EXPLAIN: Chart: how many examples each career has (shows the data is balanced).
def plot_class_distribution(counts: dict[str, int], path: Path, run_id: str, title: str) -> None:
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.barh(list(counts), list(counts.values()), color=ACCENT)
    ax.set_xlabel("Number of profiles")
    ax.set_ylabel("Career")
    ax.set_title(title)
    _finish(fig, path, run_id)


# EXPLAIN: Chart: spread of the three subject scores in the data.
def plot_score_distributions(frame: pd.DataFrame, path: Path, run_id: str) -> None:
    fig, axes = plt.subplots(1, 3, figsize=(11, 3.6), sharey=True)
    for ax, col in zip(axes, S.numeric_columns()):
        ax.hist(frame[col].dropna(), bins=20, range=(0, 100), color=ACCENT, edgecolor="white")
        ax.set_xlabel(f"{S.field_label(col)} (0-100)")
    axes[0].set_ylabel("Number of profiles")
    fig.suptitle("Academic score distributions (cleaned data)")
    _finish(fig, path, run_id)


# EXPLAIN: Chart: how many blank cells each input had before imputation.
def plot_missingness(missing: dict[str, int], n_rows: int, path: Path, run_id: str) -> None:
    fig, ax = plt.subplots(figsize=(8, 5))
    names = list(missing)
    ax.barh(names, [100 * missing[n] / max(n_rows, 1) for n in names], color="#64748b")
    ax.set_xlabel("Missing values (% of rows)")
    ax.set_ylabel("Feature")
    ax.set_title("Missingness by feature (before imputation)")
    ax.invert_yaxis()
    _finish(fig, path, run_id)


# EXPLAIN: Chart: confusion matrix heatmap for the winning model on the test set.
def plot_confusion(matrix: np.ndarray, classes: list[str], path: Path, run_id: str, normalized: bool, model_name: str) -> None:
    fig, ax = plt.subplots(figsize=(8.5, 7))
    im = ax.imshow(matrix, cmap="Blues", vmin=0, vmax=1 if normalized else None)
    ax.set_xticks(range(len(classes)), classes, rotation=45, ha="right", fontsize=8)
    ax.set_yticks(range(len(classes)), classes, fontsize=8)
    ax.set_xlabel("Predicted career")
    ax.set_ylabel("Actual career")
    ax.set_title(f"{model_name}: holdout confusion matrix ({'row-normalized' if normalized else 'counts'})")
    thresh = (matrix.max() or 1) / 2
    for i in range(len(classes)):
        for j in range(len(classes)):
            txt = f"{matrix[i, j]:.2f}" if normalized else f"{int(matrix[i, j])}"
            ax.text(j, i, txt, ha="center", va="center", fontsize=7, color="white" if matrix[i, j] > thresh else "black")
    fig.colorbar(im, ax=ax, fraction=0.046)
    _finish(fig, path, run_id)
