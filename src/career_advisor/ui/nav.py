"""Navigation registry, shared session state and the cached model bundle."""
from __future__ import annotations

import streamlit as st

from .. import inference
from .. import schema as S

PAGES: dict = {}  # filled by app.py on every run with st.Page objects
NAV = [("home", "Home", ":material/home:"), ("assessment", "My assessment", ":material/edit_note:"),
       ("suggestions", "My results", ":material/explore:"), ("explore", "Explore careers", ":material/travel_explore:"),
       ("performance", "Performance", ":material/monitoring:"), ("about", "About", ":material/info:")]
PLACEHOLDER_OPTIONS = None


# EXPLAIN: Empty starting profile for the assessment.
def default_draft() -> dict:
    schema = S.load_schema()
    d: dict = {k: 50 for k in schema["numeric_scores"]}
    d.update({k: 3 for k in schema["ordinal_skills"]})
    d.update({k: None for k in schema["categorical"]})
    return d


# EXPLAIN: Create session state the first time the app runs.
def init_state() -> None:
    st.session_state.setdefault("ca_draft", default_draft())
    st.session_state.setdefault("ca_step", 1)
    st.session_state.setdefault("ca_errors", {})
    st.session_state.setdefault("ca_result", None)
    st.session_state.setdefault("ca_confirm_reset", False)
    st.session_state.setdefault("ca_selected_career", None)
    st.session_state.setdefault("ca_submit_pending", False)


# EXPLAIN: Switch to another page.
def go(key: str) -> None:
    st.switch_page(PAGES[key])


# EXPLAIN: Load the saved model once and keep it cached (shared, not per user).
@st.cache_resource(show_spinner=False)
def _load(fingerprint: str):
    """Trusted model bundle only (never private student data), keyed by artifact fingerprint."""
    return inference.load_artifacts()


# EXPLAIN: Return the model bundle or the friendly error if it can't be loaded.
def get_bundle():
    try:
        return _load(inference.artifact_fingerprint(S.ROOT / "models")), None
    except inference.ArtifactError as exc:
        return None, str(exc)


# EXPLAIN: True if the current answers are the ones the shown results were computed from.
def draft_matches_result() -> bool:
    res = st.session_state.get("ca_result")
    if not res:
        return True
    draft = st.session_state["ca_draft"]
    for f in S.feature_columns():
        a, b = draft.get(f), res["input_profile"].get(f)
        if a is None or b is None:
            return False
        if f in S.categorical_columns():
            norm = lambda x: (x[0], frozenset(x[1:])) if isinstance(x, (list, tuple)) else (x, frozenset())  # noqa: E731
            if norm(a) != norm(b):
                return False
        elif float(a) != float(b):
            return False
    return True
