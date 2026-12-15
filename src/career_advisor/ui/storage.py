"""Browser-only persistence of the student's draft profile (localStorage).

Nothing is sent to or stored on the server. The browser keeps the answers so a page refresh or a return visit restores them.
Stored data is treated as untrusted: every value is re-validated, and suggestions are recomputed with the current saved model
instead of being read back from storage. "Reset profile" removes the stored copy.
"""
from __future__ import annotations

import json

import streamlit as st

from .. import schema as S
from ..inference import recommend
from . import nav

KEY = "cc_profile_v1"
_JS = """
export default function (component) {
  const { data, setTriggerValue } = component;
  const KEY = "%s";
  try {
    const store = window.localStorage;
    if (data && data.save !== undefined && data.save !== null) store.setItem(KEY, data.save);
    if (data && data.clear) store.removeItem(KEY);
    if (data && data.load) setTriggerValue("loaded", store.getItem(KEY) || "none");
  } catch (e) {
    if (data && data.load) setTriggerValue("loaded", "none");
  }
}
""" % KEY
_component = None


# EXPLAIN: Run the small browser script that reads/writes localStorage.
def _mount(**data):
    global _component
    if _component is None:
        _component = st.components.v2.component("cc_profile_storage", js=_JS)
    return _component(data=data, key=f"cc_store_{'_'.join(sorted(data))}", on_loaded_change=lambda: None)


# EXPLAIN: Re-validate saved data from the browser (untrusted) and reject anything odd.
def _valid_draft(raw: object) -> dict | None:
    """Return a clean draft from stored JSON, or None if anything looks wrong."""
    if not isinstance(raw, dict):
        return None
    draft: dict = {}
    try:
        for f in S.feature_columns():
            v = raw.get(f)
            if f in S.categorical_columns():
                if v is None:
                    draft[f] = None
                elif f in ("interest_area", "preferred_activity"):
                    vals = v if isinstance(v, list) else [v]
                    draft[f] = list(dict.fromkeys(S.validate_value(f, x) for x in vals)) or None
                else:
                    draft[f] = S.validate_value(f, v)
            else:
                draft[f] = S.validate_value(f, v)
    except (ValueError, TypeError):
        return None
    return draft


# EXPLAIN: Load the saved profile from the browser once per session.
def restore() -> None:
    """Once per browser session: ask the browser for a saved profile and load it."""
    if st.session_state.get("ca_restored"):
        return
    res = _mount(load=True)
    loaded = getattr(res, "loaded", None)
    if loaded is None:
        return  # the browser has not answered yet
    st.session_state["ca_restored"] = True
    if loaded == "none":
        return
    try:
        payload = json.loads(loaded)
    except ValueError:
        return
    draft = _valid_draft(payload.get("draft")) if isinstance(payload, dict) else None
    if draft is None:
        return
    st.session_state["ca_draft"] = draft
    for k in [k for k in st.session_state if str(k).startswith("w_")]:
        st.session_state.pop(k, None)
    if payload.get("submitted") and all(v not in (None, []) for v in draft.values()):
        bundle, _ = nav.get_bundle()
        if bundle is not None:
            try:
                st.session_state["ca_result"] = recommend(dict(draft), bundle)
            except Exception:  # noqa: BLE001 - a stale or odd saved profile must never break the app
                st.session_state["ca_result"] = None
    st.rerun()


# EXPLAIN: Write the current profile to the browser when it changes.
def save() -> None:
    """Write the current draft to the browser when it changed (or remove it when the profile is back to the default)."""
    if not st.session_state.get("ca_restored"):
        return  # never overwrite a saved profile before it has been read
    draft = st.session_state["ca_draft"]
    if draft == nav.default_draft() and st.session_state.get("ca_result") is None:
        payload = None
    else:
        payload = json.dumps({"v": 1, "draft": draft, "submitted": st.session_state.get("ca_result") is not None})
    if st.session_state.get("ca_saved_payload", "unset") == payload:
        return
    st.session_state["ca_saved_payload"] = payload
    if payload is None:
        _mount(clear=True)
    else:
        _mount(save=payload)
