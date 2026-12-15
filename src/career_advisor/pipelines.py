"""Preprocessing + model pipelines and small parameter grids."""
from __future__ import annotations

from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier

from . import schema as S

SEED = 42
DECISION_TREE, RANDOM_FOREST, KNN, DUMMY = "Decision Tree", "Random Forest", "KNN", "Dummy baseline"
LOGREG = "Logistic Regression"
CANDIDATES = [DECISION_TREE, RANDOM_FOREST, KNN, LOGREG]  # order = tie-break preference (simplest first)
ALL_MODELS = CANDIDATES + [DUMMY]


# EXPLAIN: Build preprocessing (imputers, one-hot encoder, optional scaler). Fitted only on training folds so nothing leaks from test data.
def build_preprocessor(scale: bool) -> ColumnTransformer:
    """All fitted transforms live here, so they are fitted only on training folds."""
    # EXPLAIN: Numeric branch: fill missing values, then optionally scale.
    def numeric_steps(strategy: str) -> Pipeline:
        steps = [("impute", SimpleImputer(strategy=strategy))]
        if scale:
            steps.append(("scale", StandardScaler()))
        return Pipeline(steps)

    categorical = Pipeline([
        ("impute", SimpleImputer(strategy="most_frequent")),
        # sparse_output=False gives dense arrays (supported since scikit-learn 1.2)
        ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
    ])
    return ColumnTransformer([
        ("scores", numeric_steps("median"), S.numeric_columns()),
        ("skills", numeric_steps("most_frequent"), S.skill_columns()),
        ("prefs", categorical, S.categorical_columns()),
    ])


# EXPLAIN: Combine the preprocessor with one classifier into a single pipeline (this whole object is what gets saved).
def build_pipeline(model_name: str) -> Pipeline:
    if model_name == DECISION_TREE:
        clf, scale = DecisionTreeClassifier(random_state=SEED), False
    elif model_name == RANDOM_FOREST:
        clf, scale = RandomForestClassifier(n_estimators=150, random_state=SEED, n_jobs=1), False
    elif model_name == KNN:
        clf, scale = KNeighborsClassifier(metric="minkowski", p=2), True  # Euclidean
    elif model_name == LOGREG:
        clf, scale = LogisticRegression(max_iter=3000, random_state=SEED), True
    elif model_name == DUMMY:
        clf, scale = DummyClassifier(strategy="most_frequent"), False
    else:
        raise ValueError(f"Unknown model '{model_name}'.")
    return Pipeline([("prep", build_preprocessor(scale)), ("clf", clf)])


# EXPLAIN: Hyper-parameter options GridSearchCV tries for each model.
def parameter_grid(model_name: str) -> dict:
    grids = {
        DECISION_TREE: {"clf__max_depth": [5, 10, None], "clf__min_samples_leaf": [2, 5]},
        RANDOM_FOREST: {"clf__max_depth": [10, None], "clf__min_samples_leaf": [1, 3]},
        KNN: {"clf__n_neighbors": [5, 11, 21], "clf__weights": ["uniform", "distance"]},
        LOGREG: {"clf__C": [0.3, 1, 3, 10]},
        DUMMY: {},
    }
    if model_name not in grids:
        raise ValueError(f"Unknown model '{model_name}'.")
    return grids[model_name]


# EXPLAIN: Choose the best model from cross-validation macro-F1 only, never from test results.
def select_winner(cv_means: dict[str, float], tolerance: float = 0.005) -> tuple[str, str]:
    """Pick the winner from CV macro-F1 means only (never holdout values).

    Models within `tolerance` of the best mean are treated as tied; the tie is broken in
    CANDIDATES order (Decision Tree, then Random Forest, then KNN).
    """
    contenders = {m: v for m, v in cv_means.items() if m in CANDIDATES}
    if not contenders:
        raise ValueError("No candidate models to select from.")
    best = max(contenders.values())
    tied = [m for m in CANDIDATES if m in contenders and best - contenders[m] <= tolerance]
    winner = tied[0]
    if len(tied) > 1:
        rule = f"Tie-break applied: {', '.join(tied)} were within {tolerance} of the best CV macro-F1; chose {winner} by simplicity order (Decision Tree > Random Forest > KNN > Logistic Regression)."
    else:
        rule = f"{winner} had the highest mean CV macro-F1 (no tie within {tolerance})."
    return winner, rule
