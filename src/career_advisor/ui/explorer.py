"""Explore careers page."""
from __future__ import annotations

import streamlit as st

from .. import catalog as C
from .. import schema as S
from . import components as UI

ALL = "All interest areas"


def _keep(key: str, default) -> None:
    """Keep widget state alive across page switches."""
    st.session_state[key] = st.session_state.get(key, default)


def _clear() -> None:
    st.session_state["ex_q"] = ""
    st.session_state["ex_interest"] = ALL


def _select(name: str | None) -> None:
    st.session_state["ca_selected_career"] = name


def _icon(entry: dict) -> str:
    return f":material/{entry.get('icon', 'work')}:"


def _details(name: str, entry: dict) -> None:
    st.button("Back to careers", on_click=_select, args=(None,), icon=":material/arrow_back:")
    st.header(f"{name}")
    UI.chips([entry["interest_area"] + " (catalog group)"])
    st.subheader("Overview")
    st.write(entry["description"])
    st.subheader("Foundational skills")
    for f in entry["core_skills"]:
        st.write(f"- {UI.display_label(f)}")
    st.subheader("Practical learning activities")
    for a in entry["learning_actions"]:
        st.write(f"- {a}")
    st.caption(C.catalog_note())


def render() -> None:
    catalog = C.load_catalog()
    sel = st.session_state.get("ca_selected_career")
    if sel in catalog:
        UI.header(None, "Discover the career fields")
        _details(sel, catalog[sel])
        return
    UI.header(None, "Discover the career fields", "Browse the ten fields in this app. Descriptions are general educational guidance.")
    _keep("ex_q", "")
    _keep("ex_interest", ALL)
    interests = sorted({e["interest_area"] for e in catalog.values()})
    c1, c2 = st.columns([2, 1])
    q = c1.text_input("Search by title or skill", key="ex_q", placeholder="e.g. design, analytical")
    area = c2.selectbox("Interest area", [ALL] + interests, key="ex_interest")
    needle = q.strip().lower()
    def matches(n: str, e: dict) -> bool:
        hay = " ".join([n, e["description"]] + [UI.display_label(f) for f in e["core_skills"]]).lower()
        return (not needle or needle in hay) and (area == ALL or e["interest_area"] == area)
    shown = {n: e for n, e in catalog.items() if matches(n, e)}
    active = bool(needle) or area != ALL
    c1, c2 = st.columns([3, 1])
    c1.write(f"Showing {len(shown)} of {len(catalog)} fields.")
    if active:
        c2.button("Clear filters", on_click=_clear, icon=":material/filter_alt_off:")
    if not shown:
        st.info("No careers match these filters. Try a different keyword or clear filters.")
        return
    items = list(shown.items())
    for i in range(0, len(items), 3):
        cols = st.columns(3)
        for col, (name, entry) in zip(cols, items[i:i + 3]):
            with col, st.container(border=True):
                st.markdown(f"### {_icon(entry)} {name}")
                st.write(entry["description"])
                UI.chips([UI.display_label(f) for f in entry["core_skills"]])
                st.button("View details", key=f"view_{name}", on_click=_select, args=(name,), width="stretch")
