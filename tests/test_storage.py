"""Stored browser data is untrusted: only a fully valid draft may be restored."""
from career_advisor.ui import nav, storage


def _good() -> dict:
    d = nav.default_draft()
    d.update(interest_area=["Technology", "Business"], preferred_activity=["Coding"], work_style="Mixed", work_environment="Office")
    return d


def test_valid_draft_round_trips():
    out = storage._valid_draft(_good())
    assert out is not None and out["interest_area"] == ["Technology", "Business"] and out["work_style"] == "Mixed"


def test_tampered_or_malformed_data_is_rejected():
    for bad in (None, "x", [], {**_good(), "math_score": 500}, {**_good(), "interest_area": ["<script>"]}, {**_good(), "work_style": "Nope"}):
        assert storage._valid_draft(bad) is None
