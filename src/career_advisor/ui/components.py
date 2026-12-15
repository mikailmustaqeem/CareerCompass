"""Reusable presentation helpers."""
from __future__ import annotations

import html

import streamlit as st

from .. import schema as S
from ..inference import TRAIN_COMMAND, ModelBundle

# Display names for the UI only; schema keys, labels and stored values are unchanged.
DISPLAY = {"business_skill": "Business understanding"}


# EXPLAIN: Friendly name for a feature.
def display_label(feature: str) -> str:
    return DISPLAY.get(feature, S.field_label(feature))


# EXPLAIN: Tidy catalog text for display.
def ui_text(text: str) -> str:
    return text.replace("Business aptitude", "Business understanding")


# EXPLAIN: Page title block.
def header(eyebrow: str | None, title: str, subtitle: str | None = None) -> None:
    if eyebrow:
        st.html(f'<p class="cc-eyebrow">{html.escape(eyebrow)}</p>')
    st.title(title)
    if subtitle:
        st.write(subtitle)


# EXPLAIN: Row of small tags.
def chips(items: list[str]) -> None:
    if items:
        st.html('<div class="cc-chips">' + "".join(f'<span class="cc-chip">{html.escape(i)}</span>' for i in items) + "</div>")


# EXPLAIN: Job requirement chips with the student's own 1-5 level, coloured by how well it is met.
def requirements(items: list[tuple[str, int]]) -> None:
    """Job requirement chips: each shows the student's own level (1-5) for that skill; colour = how well it is met."""
    if not items:
        return
    kind = lambda lv: "ok" if lv >= 4 else ("mid" if lv >= 3 else "low")  # noqa: E731
    st.html('<div class="cc-reqhead">Job requirements <span>· your level for each skill</span></div><div class="cc-chips">'
            + "".join(f'<span class="cc-chip {kind(lv)}">{html.escape(name)} · {lv}/5</span>' for name, lv in items) + "</div>")


# EXPLAIN: Short text naming data source and model run.
def provenance_label(bundle: ModelBundle | None) -> str:
    if bundle is None:
        return "Data source unavailable"
    return "Synthetic demo data" if bundle.source == "synthetic" else "Real dataset · see source"


# EXPLAIN: Banner line 'Educational demo . data source . model run' (no longer shown on the Recommendations page).
def status_notice(bundle: ModelBundle | None) -> None:
    if bundle is None:
        return
    st.html(f'<div class="cc-notice">Educational demo · {html.escape(provenance_label(bundle))} · Suggestions reflect the training data, not a definitive career decision.</div>')


# EXPLAIN: Calm panel shown when model files are missing; setup command hidden in an expander. Nothing retrains automatically.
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


LOGO = '<span class="ic-logo" aria-hidden="true"></span>'


SIDEBAR = [("WORKSPACE", [("home", "Dashboard", ":material/dashboard:"), ("assessment", "Assessment", ":material/edit_note:"),
                          ("suggestions", "Recommendations", ":material/explore:"), ("explore", "Explore careers", ":material/travel_explore:")]),
           ("INFO", [("about", "About project", ":material/info:")])]  # "performance" page still exists but is hidden from the menu for now
SUBTITLES = {"home": "Your career command center", "assessment": "Tell us about your subjects, skills and interests", "suggestions": "Your ranked career suggestions",
             "explore": "Browse the ten career fields", "performance": "How the models were evaluated", "about": "Data, model and limits"}


# EXPLAIN: Fixed left navigation with the active page highlighted.
def sidebar(pages: dict, current: str = "home") -> None:
    with st.sidebar:
        st.html('<div class="cc-brand"><span class="cc-brand-tile"><span class="ic-logo"></span></span><span class="cc-brand-name">Career Compass</span></div>')
        for cat, items in SIDEBAR:
            st.html(f'<div class="cc-side-cat">{cat}</div>')
            for key, label, icon in items:
                with st.container(key=f"navactive_{key}" if key == current else f"nav_{key}"):
                    st.page_link(pages[key], label=label, icon=icon)


# EXPLAIN: Sticky top bar with page title and Start assessment button.
def topbar(key: str, title: str) -> None:
    from . import nav as _nav
    with st.container(key="topbar", horizontal=True, vertical_alignment="center"):
        st.html(f'<div><div class="cc-tb-title">{html.escape(title)}</div><div class="cc-tb-sub">{html.escape(SUBTITLES.get(key, ""))}</div></div>')
        st.button("Start assessment", key="nav_cta", icon=":material/add:", on_click=_nav.go, args=("assessment",))


# EXPLAIN: Large purple banner at the top of a page.
def hero(title: str, subtitle: str, cta: tuple[str, str] | None = None) -> None:
    with st.container(key="hero"):
        st.title(title)
        st.write(subtitle)
        if cta:
            from . import nav as _nav
            st.button(cta[0], type="primary", key="hero_cta", on_click=_nav.go, args=(cta[1],))


# EXPLAIN: Words for a score band: Strong (60%+), Moderate (25%+), Weak.
def match_strength(score: float) -> str:
    """Plain-language band for a model score; a relative ranking aid, not a chance of success."""
    return "Strong match" if score >= 0.6 else ("Moderate match" if score >= 0.25 else "Weak match")


SCOPE_POINTS = [
    "Only 10 career fields are covered. Medicine, law, architecture, psychology, teaching and many others are not included, so a profile is always matched to one of these ten.",
    "Work style and work environment are collected for your reference but do not influence the model's labels (the synthetic generator does not use them). The other 13 inputs do.",
    "Scores are uncalibrated model scores learned from synthetic data. They rank the ten fields against each other; they are not a chance of success.",
]


# EXPLAIN: Expander explaining the tool's limits (10 careers, unused inputs, uncalibrated scores).
def scope_notice(expanded: bool = False) -> None:
    with st.expander("What this tool covers and what it does not", expanded=expanded):
        for t in SCOPE_POINTS:
            st.write(f"- {t}")


# EXPLAIN: Circular model-score badge; the score is a ranking aid, not a probability of success.
def score_ring(score: float) -> None:
    """Circular model-score badge (static HTML; the score is a number, not a probability of success)."""
    pct = max(0.0, min(1.0, score)) * 100
    label = "&lt;1%" if 0 < pct < 1 else f"{pct:.0f}%"
    st.html(f'<div class="cc-ring-wrap"><div class="cc-ring" role="img" aria-label="Model score {pct:.1f} percent" '
            f'style="background:conic-gradient(#5853F8 {pct * 3.6:.1f}deg,#E5E7EB 0)"><span>{label}</span></div>'
            f'<div class="cc-ring-label">Model score<br>(uncalibrated)<br><b>{match_strength(score)}</b></div></div>')
