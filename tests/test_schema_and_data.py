import pandas as pd
import pytest

from career_advisor import generate_data
from career_advisor import schema as S
from career_advisor.data import clean_dataset, profile_hash


def test_validate_profile_ok(good_profile):
    row = S.validate_profile(good_profile)
    assert list(row.columns) == S.feature_columns() and len(row) == 1


@pytest.mark.parametrize("field,value,msg", [
    ("math_score", 101, "Mathematics score must be between"),
    ("math_score", -1, "between 0 and 100"),
    ("math_score", "abc", "not a number"),
    ("math_score", float("inf"), "finite"),
    ("programming_skill", 3.5, "whole number"),
    ("programming_skill", 6, "between 1 and 5"),
    ("interest_area", "Astrology", "unknown value"),
    ("work_style", "", "required"),
])
def test_validate_profile_errors(good_profile, field, value, msg):
    good_profile[field] = value
    with pytest.raises(ValueError, match=msg):
        S.validate_profile(good_profile)


def test_category_case_and_whitespace_canonicalized(good_profile):
    good_profile["interest_area"] = "  technology "
    assert S.validate_profile(good_profile).loc[0, "interest_area"] == "Technology"


def test_generator_deterministic_and_balanced():
    a, _ = generate_data.generate(200, seed=3)
    b, _ = generate_data.generate(200, seed=3)
    pd.testing.assert_frame_equal(a, b)
    assert (a["career"].value_counts() == 20).all() and a["career"].nunique() == 10
    assert a["career"].isna().sum() == 0
    clean, audit = clean_dataset(a.astype(str).replace({"<NA>": "", "nan": ""}))
    assert audit["rows_clean"] == 200


def test_generator_rejects_bad_rows():
    with pytest.raises(ValueError):
        generate_data.generate(55)


@pytest.fixture
def small():
    frame, _ = generate_data.generate(200, seed=1)
    return frame.astype(str).replace({"<NA>": "", "nan": ""})


def test_cleaning_errors(small):
    bad = small.copy(); bad.loc[0, "math_score"] = "150"
    with pytest.raises(ValueError, match="between 0 and 100"):
        clean_dataset(bad)
    bad = small.copy(); bad.loc[0, "math_score"] = "ten"
    with pytest.raises(ValueError, match="not a number"):
        clean_dataset(bad)
    bad = small.copy(); bad.loc[0, "career"] = "Astronaut"
    with pytest.raises(ValueError, match="Unknown career"):
        clean_dataset(bad)
    bad = small.copy(); bad.loc[0, "programming_skill"] = "2.5"
    with pytest.raises(ValueError, match="whole number"):
        clean_dataset(bad)
    bad = small.copy(); bad["math_score"] = ""
    with pytest.raises(ValueError, match="entirely missing"):
        clean_dataset(bad)
    bad = small.copy(); bad["extra"] = "x"
    with pytest.raises(ValueError, match="Unknown extra columns"):
        clean_dataset(bad)


def test_duplicates_and_conflicts(small):
    dup = pd.concat([small, small.iloc[[0]].assign(student_id="OTHER")], ignore_index=True)
    _, audit = clean_dataset(dup)
    assert audit["exact_duplicates_removed"] == 1
    other = [c for c in S.career_names() if c != small.loc[1, "career"]][0]
    conflict = pd.concat([small, small.iloc[[1]].assign(student_id="C", career=other)], ignore_index=True)
    clean, audit = clean_dataset(conflict)
    assert audit["conflicting_rows_removed"] == 2 and len(clean) == len(small) - 1


def test_features_exclude_identifiers_and_target():
    feats = S.feature_columns()
    assert len(feats) == 15 and "career" not in feats and "student_id" not in feats


def test_profile_hash_stable(small):
    clean, _ = clean_dataset(small)
    assert profile_hash(clean).is_unique
