import json

import joblib
import numpy as np
import pandas as pd
import pytest

from career_advisor import evaluation as E
from career_advisor import pipelines as P
from career_advisor import schema as S
from career_advisor.inference import ArtifactError, load_artifacts, recommend
from career_advisor.catalog import load_catalog


def test_select_winner_uses_cv_only():
    cv = {P.DECISION_TREE: 0.50, P.RANDOM_FOREST: 0.70, P.KNN: 0.60}
    assert P.select_winner(cv)[0] == P.RANDOM_FOREST  # holdout ranking is never an input


def test_select_winner_tie_break():
    assert P.select_winner({P.DECISION_TREE: 0.700, P.RANDOM_FOREST: 0.703, P.KNN: 0.702})[0] == P.DECISION_TREE
    assert P.select_winner({P.DECISION_TREE: 0.60, P.RANDOM_FOREST: 0.703, P.KNN: 0.700})[0] == P.RANDOM_FOREST


def test_rank_scores_ties_by_name():
    classes = ["B", "A", "C"]
    assert list(E.rank_scores(np.array([[0.4, 0.4, 0.2]]), classes)[0]) == [1, 0, 2]


def test_scaler_fitted_on_training_data_only():
    X = pd.DataFrame([{**{c: 50 for c in S.numeric_columns()}, **{c: 3 for c in S.skill_columns()},
                       "interest_area": "Technology", "preferred_activity": "Coding", "work_style": "Mixed", "work_environment": "Office"}] * 20)
    X["math_score"] = np.linspace(40, 60, 20)
    y = ["Software Engineer", "Data Analyst"] * 10
    pipe = P.build_pipeline(P.KNN).fit(X, y)
    scaler = pipe.named_steps["prep"].named_transformers_["scores"].named_steps["scale"]
    assert abs(scaler.mean_[0] - 50) < 1e-9
    extreme = X.copy(); extreme["math_score"] = 10_000
    pipe.predict(extreme)  # transform of extreme holdout values does not refit
    assert abs(scaler.mean_[0] - 50) < 1e-9


def test_end_to_end_artifacts(trained):
    root, summary, bundle = trained
    metrics = json.loads((root / "reports" / "metrics.json").read_text())
    meta = json.loads((root / "models" / "model_metadata.json").read_text())
    assert metrics["run_id"] == meta["run_id"] == bundle.run_id
    for m in P.ALL_MODELS:
        assert m in metrics["cv"] and m in metrics["holdout"]
    cv_only = {m: metrics["cv"][m]["cv_f1_macro_mean"] for m in P.CANDIDATES}
    assert metrics["winner"] == P.select_winner(cv_only)[0]
    assert np.sum(metrics["confusion_matrix"]["raw"]) == metrics["split"]["test_size"]
    for m in P.ALL_MODELS:
        assert metrics["holdout"][m]["top3_accuracy"] >= metrics["holdout"][m]["accuracy"] - 1e-12
    assert metrics["split"]["train_test_profile_hashes_disjoint"]
    comp = pd.read_csv(root / "reports" / "model_comparison.csv")
    assert len(comp) == 5 and {"cv_f1_macro_mean", "test_accuracy"} <= set(comp.columns)
    assert (root / "reports" / "figures" / "confusion_matrix_raw.png").exists()
    preds = pd.read_csv(root / "reports" / "test_predictions.csv")
    assert len(preds) == metrics["split"]["test_size"]


def test_saved_model_reproduces_predictions(trained, good_profile):
    root, _, bundle = trained
    reloaded = joblib.load(root / "models" / "career_model.pkl")
    row = S.validate_profile(good_profile)
    assert np.allclose(reloaded.predict_proba(row), bundle.model.predict_proba(row))


def test_recommend_valid(trained, good_profile):
    _, _, bundle = trained
    res = recommend(good_profile, bundle)
    careers = [r["career"] for r in res["recommendations"]]
    assert len(set(careers)) == 3 and set(careers) <= set(S.career_names())
    scores = np.array(list(res["all_scores"].values()))
    assert len(scores) == 10 and np.isfinite(scores).all() and abs(scores.sum() - 1) < 1e-6
    assert all(0 <= r["model_score"] <= 1 for r in res["recommendations"])
    assert [r["model_score"] for r in res["recommendations"]] == sorted((r["model_score"] for r in res["recommendations"]), reverse=True)
    assert "uncalibrated" in res["disclaimer"] and "Synthetic" in res["disclaimer"]
    json.dumps(res)


@pytest.mark.parametrize("score,skill", [(0, 1), (100, 5)])
def test_extremes(trained, good_profile, score, skill):
    _, _, bundle = trained
    for k in S.numeric_columns():
        good_profile[k] = score
    for k in S.skill_columns():
        good_profile[k] = skill
    assert len(recommend(good_profile, bundle)["recommendations"]) == 3


def test_invalid_profile_rejected(trained, good_profile):
    good_profile["math_score"] = 500
    with pytest.raises(ValueError):
        recommend(good_profile, trained[2])


def test_class_alignment_uses_estimator_order(trained, good_profile):
    _, _, bundle = trained
    assert bundle.classes == list(bundle.model.classes_)
    res = recommend(good_profile, bundle)
    proba = bundle.model.predict_proba(S.validate_profile(good_profile))[0]
    best = bundle.classes[int(np.argmax(proba))]
    assert res["recommendations"][0]["career"] == best


def test_catalog_complete():
    cat = load_catalog()
    assert set(cat) == set(S.career_names()) and all(len(v["learning_actions"]) == 3 for v in cat.values())


def test_missing_and_corrupt_artifacts(trained, tmp_path):
    root, _, _ = trained
    with pytest.raises(ArtifactError, match="Train first"):
        load_artifacts(tmp_path / "nope", tmp_path / "nope")
    import shutil
    shutil.copytree(root / "models", tmp_path / "models"); shutil.copytree(root / "reports", tmp_path / "reports")
    (tmp_path / "models" / "career_model.pkl").write_bytes(b"corrupt")
    with pytest.raises(ArtifactError):
        load_artifacts(tmp_path / "models", tmp_path / "reports")
    shutil.copy(root / "models" / "career_model.pkl", tmp_path / "models" / "career_model.pkl")
    m = json.loads((tmp_path / "reports" / "metrics.json").read_text()); m["run_id"] = "other"
    (tmp_path / "reports" / "metrics.json").write_text(json.dumps(m))
    with pytest.raises(ArtifactError, match="do not match"):
        load_artifacts(tmp_path / "models", tmp_path / "reports")


def test_real_data_requires_provenance(trained, tmp_path):
    from career_advisor.train import train_and_evaluate
    root, _, _ = trained
    with pytest.raises(ValueError, match="provenance"):
        train_and_evaluate(root / "data" / "raw" / "students.csv", "real", 42, root=tmp_path, verbose=False)


def test_multiple_interests_and_activities_average_all_pairings():
    from career_advisor.inference import load_artifacts, recommend
    from career_advisor.ui.assessment import SAMPLES
    bundle = load_artifacts()
    base = dict(SAMPLES["Programming-oriented"])
    single = recommend(base, bundle)
    as_list = recommend({**base, "interest_area": [base["interest_area"]], "preferred_activity": [base["preferred_activity"]]}, bundle)
    assert as_list["all_scores"] == single["all_scores"] and as_list["profile_combinations"] == 1
    multi = recommend({**base, "interest_area": ["Technology", "Business"], "preferred_activity": ["Coding", "Analyzing Data"]}, bundle)
    assert multi["profile_combinations"] == 4
    assert abs(sum(multi["all_scores"].values()) - 1.0) < 1e-6
    assert multi["input_profile"]["interest_area"] == ["Technology", "Business"]
    from career_advisor.inference import _combinations
    combos, w = _combinations({**base, "interest_area": ["Technology", "Business", "Healthcare"], "preferred_activity": ["Coding"]})
    assert len(combos) == 3 and abs(w.sum() - 1) < 1e-9 and w[0] > w[1] == w[2]  # main choice weighs most
    try:
        recommend({**base, "interest_area": []}, bundle)
    except ValueError as exc:
        assert "required" in str(exc).lower()
    else:
        raise AssertionError("an empty selection must be rejected")
