"""Reusable presentation helpers."""
from __future__ import annotations

import html

import streamlit as st

from .. import schema as S
from ..inference import TRAIN_COMMAND, ModelBundle

# Display names for the UI only; schema keys, labels and stored values are unchanged.
DISPLAY = {"business_skill": "Business understanding"}


def display_label(feature: str) -> str:
    return DISPLAY.get(feature, S.field_label(feature))


def ui_text(text: str) -> str:
    return text.replace("Business aptitude", "Business understanding")


def header(eyebrow: str | None, title: str, subtitle: str | None = None) -> None:
    if eyebrow:
        st.html(f'<p class="cc-eyebrow">{html.escape(eyebrow)}</p>')
    st.title(title)
    if subtitle:
        st.write(subtitle)


def chips(items: list[str]) -> None:
    if items:
        st.html('<div class="cc-chips">' + "".join(f'<span class="cc-chip">{html.escape(i)}</span>' for i in items) + "</div>")


def provenance_label(bundle: ModelBundle | None) -> str:
    if bundle is None:
        return "Data source unavailable"
    return "Synthetic demo data" if bundle.source == "synthetic" else "Real dataset · see source"


def status_notice(bundle: ModelBundle | None) -> None:
    if bundle is None:
        return
    st.html(f'<div class="cc-notice">Educational demo · {html.escape(provenance_label(bundle))} · Suggestions reflect the training data, not a definitive career decision.</div>')


def unavailable(error: str | None) -> None:
    """Calm panel for missing or incompatible artifacts; setup steps are tucked into a disclosure."""
    with st.container(border=True):
        st.subheader("This part of the app is not available yet")
        st.write("The trained model files could not be loaded, so suggestions and evaluation results are turned off. "
                 "Nothing is retrained automatically.")
        with st.expander("Developer setup steps"):
            st.code(TRAIN_COMMAND, language="bash")
            if error:
                st.caption(error)


LOGO = '<span class="cc-logo-ico" aria-hidden="true"></span>'


def topnav(pages: dict, nav: list) -> None:
    """Sticky top navigation built from native page links."""
    with st.container(key="topnav"):
        cols = st.columns([2.2] + [len(label) * 0.11 + 0.6 for _, label, _ in nav] + [1.6])
        cols[0].html(f'<div class="cc-logo">{LOGO}<span class="cc-logo-name">CAREER COMPASS</span></div>')
        for col, (key, label, _) in zip(cols[1:-1], nav):
            col.page_link(pages[key], label=label)
        if cols[-1].button("Start assessment", type="primary", key="nav_cta"):
            st.switch_page(pages["assessment"])


def hero(title: str, subtitle: str, cta: tuple[str, str] | None = None) -> None:
    with st.container(key="hero"):
        st.title(title)
        st.write(subtitle)
        if cta:
            from . import nav as _nav
            st.button(cta[0], type="primary", key="hero_cta", on_click=_nav.go, args=(cta[1],))
