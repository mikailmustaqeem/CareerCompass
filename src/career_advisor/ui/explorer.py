"""Explore careers page."""
from __future__ import annotations

import streamlit as st

from .. import catalog as C
from .. import schema as S
from . import components as UI

ALL = "All interest areas"


# EXPLAIN: Keep search/filter widget state alive when the user switches pages.
def _keep(key: str, default) -> None:
    """Keep widget state alive across page switches."""
    st.session_state[key] = st.session_state.get(key, default)


# EXPLAIN: Reset the search box and interest filter.
def _clear() -> None:
    st.session_state["ex_q"] = ""
    st.session_state["ex_interest"] = ALL


# EXPLAIN: Remember which career card was opened.
def _select(name: str | None) -> None:
    st.session_state["ca_selected_career"] = name


# EXPLAIN: Pick the icon for a career.
def _icon(entry: dict) -> str:
    return f":material/{entry.get('icon', 'work')}:"


# EXPLAIN: Detail view of one career: description, skills and learning actions.
def _details(name: str, entry: dict) -> None:
    import html as _h
    with st.container(key="crumbs", horizontal=True, vertical_alignment="center", gap="small"):
        st.button("Explore careers", on_click=_select, args=(None,), icon=":material/arrow_back:", type="tertiary", key="back_btn")
        st.html(f'<span class="cc-crumb">/ {_h.escape(name)}</span>')
    with st.container(key="careerhero"):
        st.html(f'<span class="cc-heroeyebrow">{_h.escape(entry["interest_area"].upper())} · CATALOG GROUP</span>')
        st.markdown(f"## {_icon(entry)} {name}")
        st.write(entry["description"])
    c1, c2, c3 = st.columns([1, 1.4, 1], gap="medium")
    with c1, st.container(border=True, key="detail_skills"):
        st.html('<p class="cc-panelhead">Foundational skills</p><p class="cc-panelsub">What this field leans on most</p>')
        st.html("".join(f'<div class="cc-skillrow"><span class="ic-nx"></span>{_h.escape(UI.display_label(f))}</div>' for f in entry["core_skills"]))
    with c2, st.container(border=True, key="detail_steps"):
        st.html('<p class="cc-panelhead">Practical learning activities</p><p class="cc-panelsub">Small first steps you can try</p>')
        st.html("".join(f'<div class="cc-stepitem"><span class="n">{i}</span><span>{_h.escape(a)}</span></div>' for i, a in enumerate(entry["learning_actions"], 1)))
    with c3, st.container(border=True, key="detail_next"):
        st.html('<p class="cc-panelhead">Where to next</p><p class="cc-panelsub">See how this field fits you</p>')
        from . import nav as _nav
        st.button("Build my profile", on_click=_nav.go, args=("assessment",), icon=":material/edit_note:", width="stretch", key="detail_cta1")
        if st.session_state.get("ca_result"):
            st.button("My recommendations", on_click=_nav.go, args=("suggestions",), icon=":material/explore:", width="stretch", key="detail_cta2")
    st.caption(C.catalog_note())


# EXPLAIN: Draw the Explore careers page: filters, equal-height cards and detail view.
def render() -> None:
    catalog = C.load_catalog()
    sel = st.session_state.get("ca_selected_career")
    if sel in catalog:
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
    # EXPLAIN: Does a career match the search and filter text?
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
            with col, st.container(border=True, key=f"career_{name}"):
                st.markdown(f"### {_icon(entry)} {name}")
                st.write(entry["description"])
                UI.chips([UI.display_label(f) for f in entry["core_skills"]])
                st.button("View details", key=f"view_{name}", on_click=_select, args=(name,), width="stretch")
