"""AppTest checks against the real trained artifacts (models/, reports/)."""
import json

import pytest
from streamlit.testing.v1 import AppTest

from career_advisor import schema as S
from career_advisor.ui import assessment

pytestmark = pytest.mark.skipif(not (S.ROOT / "models" / "career_model.pkl").exists(), reason="train the model first")
APP = str(S.ROOT / "app.py")


def _boot(start="assessment"):
    import streamlit as st
    from career_advisor.ui import shell
    st.set_page_config(layout="wide")
    shell.run(start)


def _app(start="assessment"):
    """Start the app on a given page (the real app defaults to Home)."""
    at = AppTest.from_function(_boot, kwargs={"start": start}, default_timeout=90)
    at.run()
    return at


def _click(at, label):
    [b for b in at.button if b.label == label][0].click().run()


def _form_button(at, label):
    [b for b in at.get("form_submit_button") if b.proto.label.startswith(label)][0].click().run()


def _complete(at):
    _click(at, "Programming-oriented")
    _form_button(at, "Continue")
    _form_button(at, "Continue")
    _form_button(at, "See my suggestions")


def test_loads_with_provenance_and_step1():
    at = _app()
    assert not at.exception
    assert at.session_state["ca_step"] == 1
    assert any("Synthetic demo data" in h.proto.body for h in at.get("html"))
    assert at.session_state["ca_result"] is None  # no prediction before submission


def test_full_flow_matches_baseline_and_preserves_state():
    at = _app()
    _complete(at)
    assert not at.exception
    res = at.session_state["ca_result"]
    assert res is not None and len(res["recommendations"]) == 3
    base = json.loads((S.ROOT / "tests" / "ui_baseline_fixtures.json").read_text())["Programming-oriented"]
    assert res["run_id"] == base["run_id"]
    for career, score in base["all_scores"].items():
        assert abs(res["all_scores"][career] - score) < 1e-9
    assert set(res["input_profile"]) == set(S.feature_columns())
    assert "Synthetic" in res["disclaimer"]


def test_validation_preserves_values_and_blocks_progress():
    at = _app()
    _form_button(at, "Continue")           # default draft: scores 50
    _form_button(at, "Continue")           # default skills 3
    _form_button(at, "See my suggestions")  # nothing selected in step 3
    assert at.session_state["ca_result"] is None
    assert len(at.session_state["ca_errors"]) == 4
    assert any("Choose an option" in e.value for e in at.error)
    assert at.session_state["ca_draft"]["math_score"] == 50 and at.session_state["ca_step"] == 3


def test_back_preserves_and_reset_confirms():
    at = _app()
    _click(at, "Organizer")
    _form_button(at, "Continue")
    _form_button(at, "Back")
    assert at.session_state["ca_step"] == 1 and at.session_state["ca_draft"]["math_score"] == 60
    _click(at, "Reset profile")
    assert at.session_state["ca_confirm_reset"] is True
    _click(at, "Yes, reset")
    assert at.session_state["ca_draft"]["math_score"] == 50 and at.session_state["ca_result"] is None


def test_stale_result_flagged_after_draft_edit():
    def script():
        import streamlit as st
        from career_advisor.ui import nav
        nav.init_state()
        st.session_state["ca_result"] = {"input_profile": dict(st.session_state["ca_draft"], interest_area="Business", preferred_activity="Coding", work_style="Mixed", work_environment="Office")}
        st.session_state["ca_draft"].update(interest_area="Business", preferred_activity="Coding", work_style="Mixed", work_environment="Office")
        st.write("same" if nav.draft_matches_result() else "stale")
        st.session_state["ca_draft"]["math_score"] = 10
        st.write("same" if nav.draft_matches_result() else "stale")
    at = AppTest.from_function(script).run()
    assert [m.value for m in at.markdown] == ["same", "stale"]


def test_messages():
    assert assessment._message("math_score") == "Enter a mathematics score between 0 and 100."


def test_schema_unchanged_fifteen_fields():
    assert len(S.feature_columns()) == 15 and len(S.career_names()) == 10


def test_home_and_navigation_present():
    at = _app("home")
    assert not at.exception
    assert any("Welcome to Career Compass" in (e.value or "") for e in at.get("html"))
    assert [b.label for b in at.button if b.label == "Start assessment"]


def test_all_pages_render():
    for page in ("suggestions", "explore", "performance", "about"):
        at = _app(page)
        assert not at.exception, page

