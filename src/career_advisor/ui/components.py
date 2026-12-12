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


_NAV_JS = """<script>
(function () {
  var w = window.parent, d = w.document;
  if (w.__ccNavInit) return; w.__ccNavInit = true;
  var last = 0;
  function nav() { return d.querySelector('.st-key-topnav'); }
  d.addEventListener('scroll', function (e) {
    var t = e.target, isMain = t && t.getAttribute && t.getAttribute('data-testid') === 'stMain';
    if (!(t === d || isMain)) return;
    var y = isMain ? t.scrollTop : (d.scrollingElement || d.documentElement).scrollTop, n = nav();
    if (!n) return;
    if (y <= 24) n.classList.remove('cc-hide');
    else if (y > last + 6) n.classList.add('cc-hide');
    else if (y < last - 6) n.classList.remove('cc-hide');
    last = y;
  }, true);
  d.addEventListener('focusin', function (e) {
    var n = nav(); if (n && n.contains(e.target)) n.classList.remove('cc-hide');
  });
})();
</script>"""


def topnav(pages: dict, nav: list) -> None:
    """Floating top navigation: hides when scrolling down and returns when scrolling up (see _NAV_JS)."""
    with st.container(key="topnav", horizontal=True, vertical_alignment="center", gap="small"):
        st.html(f'<div class="cc-logo">{LOGO}<span class="cc-logo-name">CAREER COMPASS</span></div>')
        with st.container(key="navlinks", horizontal=True, vertical_alignment="center", gap="small"):
            for key, label, _ in nav:
                st.page_link(pages[key], label=label)
        if st.button("Start assessment", type="primary", key="nav_cta"):
            st.switch_page(pages["assessment"])
    with st.container(key="jshost"):
        st.iframe(_NAV_JS, height=1)


def hero(title: str, subtitle: str, cta: tuple[str, str] | None = None, tall: bool = False) -> None:
    with st.container(key="herotall" if tall else "hero"):
        st.title(title)
        st.write(subtitle)
        if cta:
            from . import nav as _nav
            st.button(cta[0], type="primary", key="hero_cta", on_click=_nav.go, args=(cta[1],))


def score_ring(score: float) -> None:
    """Circular model-score badge (static HTML; the score is a number, not a probability of success)."""
    pct = max(0.0, min(1.0, score)) * 100
    st.html(f'<div class="cc-ring-wrap"><div class="cc-ring" role="img" aria-label="Model score {pct:.1f} percent" '
            f'style="background:conic-gradient(#C2570C {pct * 3.6:.1f}deg,#EFE5D8 0)"><span>{pct:.0f}%</span></div>'
            f'<div class="cc-ring-label">Model score<br>(uncalibrated)</div></div>')
