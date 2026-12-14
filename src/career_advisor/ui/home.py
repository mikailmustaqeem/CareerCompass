"""Dashboard home: live profile stats, model-score chart, next-step card, recommended careers and skills."""
from __future__ import annotations

import html
from datetime import date

import altair as alt
import pandas as pd
import streamlit as st

from .. import catalog as C
from .. import schema as S
from . import components as UI
from . import nav


def _stats(draft: dict, res: dict | None) -> list[tuple[str, str, str, str, str]]:
    cats = S.categorical_columns()
    chosen = sum(1 for f in cats if draft.get(f))
    if res:
        p = res["input_profile"]
        scores = [float(p[f]) for f in S.numeric_columns()]
        strong = sum(1 for f in S.skill_columns() if p[f] >= 4)
        avg, sk = f"{sum(scores) / len(scores):.0f}%", f"{strong}/{len(S.skill_columns())}"
        top, topn = res["recommendations"][0]["career"], "Highest model score"
    else:
        avg = sk = "-"
        top, topn = "Not yet", "Submit your profile"
    return [("ac", "cc-i1", "Subject average", avg, "From your last submission" if res else "Not submitted yet"),
            ("sk", "cc-i2", "Skills rated 4+", sk, "Out of 8 skills" if res else "Not submitted yet"),
            ("in", "cc-i3", "Interest choices", f"{chosen}/{len(cats)}", "Selected so far"),
            ("nx", "cc-i4", "Top match", top, topn)]


def _stat_row(draft: dict, res: dict | None) -> None:
    cards = "".join(f'<div class="cc-stat"><div class="ico {c}"><span class="ic-{i}"></span></div><div><div class="l">{l}</div>'
                    f'<div class="v" style="{"font-size:19px" if len(v) > 10 else ""}">{html.escape(v)}</div><div class="n m">{html.escape(n)}</div></div></div>'
                    for i, c, l, v, n in _stats(draft, res))
    st.html(f'<div class="cc-stats">{cards}</div>')


def _chart(res: dict | None) -> None:
    with st.container(border=True):
        st.html('<p class="cc-panelhead">Model scores by career</p><p class="cc-panelsub">Uncalibrated scores for all ten fields. They are not probabilities of career success.</p>')
        if not res:
            st.html('<div class="cc-empty">Your chart appears here after you submit the assessment.</div>')
            return
        top = res["recommendations"][0]["career"]
        df = pd.DataFrame({"Career": list(res["all_scores"]), "Score": [v * 100 for v in res["all_scores"].values()]})
        df["Top"] = df["Career"] == top
        chart = alt.Chart(df).mark_bar(cornerRadiusTopRight=6, cornerRadiusBottomRight=6, size=16).encode(
            y=alt.Y("Career:N", sort=None, axis=alt.Axis(labelLimit=200, title=None)), x=alt.X("Score:Q", scale=alt.Scale(domain=[0, 100]), axis=alt.Axis(title="Model score (%)")),
            color=alt.condition("datum.Top", alt.value("#5853F8"), alt.value("#E0DDFC")), tooltip=["Career", alt.Tooltip("Score", format=".1f")]).properties(height=300)
        st.altair_chart(chart, width="stretch")


def _coach(draft: dict, res: dict | None) -> None:
    with st.container(key="coach"):
        st.html('<div class="cc-coach-eyebrow">YOUR NEXT STEP</div>')
        if not res:
            st.subheader("Build your profile")
            st.write("Enter your subject scores, rate your skills and choose your interests to see three suggested career fields.")
            box, label, dest = "Three short steps, about two minutes", "Build my profile", "assessment"
        elif not nav.draft_matches_result():
            st.subheader("Update your suggestions")
            st.write("Your profile has changed since your last submission.")
            box, label, dest = "Re-submit to refresh the ranking", "Edit profile", "assessment"
        else:
            top = res["recommendations"][0]
            st.subheader(f"Explore {top['career']}")
            st.write("This field scored highest for your last submitted profile. Read what it involves and try a first step.")
            box, label, dest = top["learning_actions"][0], "See my suggestions", "suggestions"
        st.html(f'<div class="cc-actionbox"><small>{"SUGGESTED ACTION" if res else "WHAT TO EXPECT"}</small>{html.escape(box)}</div>')
        st.button(label, key="coach_cta", icon=":material/arrow_forward:", on_click=nav.go, args=(dest,))


def _recommended(res: dict | None) -> None:
    with st.container(border=True):
        st.html('<p class="cc-panelhead">Recommended for you</p><p class="cc-panelsub">The three highest model scores from your submitted profile.</p>')
        if not res:
            st.html('<div class="cc-empty">No suggestions yet. Complete the assessment to rank the ten career fields.</div>')
            return
        cat = C.load_catalog()
        for rec in res["recommendations"]:
            name = rec["career"]
            c1, c2, c3, c4 = st.columns([0.7, 4, 1.6, 1.4], vertical_alignment="center")
            c1.html(f'<div class="cc-avatar">#{rec["rank"]}</div>')
            c2.markdown(f"**{name}**")
            c2.caption(cat[name]["description"])
            c3.html(f'<span class="cc-chip2">Model score {rec["model_score"] * 100:.0f}%</span>')
            c4.button("View", key=f"rec_{rec['rank']}", icon=":material/arrow_forward:",
                      on_click=lambda n=name: (st.session_state.__setitem__("ca_selected_career", n), nav.go("explore")))


def _skills(draft: dict, res: dict | None) -> None:
    with st.container(border=True):
        st.html('<p class="cc-panelhead">Your skill ratings</p><p class="cc-panelsub">Self-ratings from 1 to 5, highest first.</p>')
        if not res:
            st.html('<div class="cc-empty">Skill ratings appear after you submit.</div>')
            return
        p = res["input_profile"]
        rows = "".join(f'<div class="cc-skill"><span>{html.escape(UI.display_label(f))}</span><span class="cc-dots">{"●" * int(p[f])}<i>{"●" * (5 - int(p[f]))}</i></span></div>'
                       for f in sorted(S.skill_columns(), key=lambda f: (-p[f], f))[:5])
        st.html(rows + '<p class="cc-panelsub" style="margin-top:8px">These are your own ratings, not measured talents.</p>')


def render() -> None:
    bundle, _ = nav.get_bundle()
    res = st.session_state.get("ca_result")
    draft = st.session_state["ca_draft"]
    st.html(f'<p class="cc-eyebrow2">CAREER DASHBOARD</p><h1 class="cc-greet">{"Welcome back" if res else "Welcome to Career Compass"}</h1>'
            f'<p class="cc-sub">Discover career fields based on your subjects, skills and interests. {date.today().strftime("%A, %B %d, %Y")}</p>')
    _stat_row(draft, res)
    left, right = st.columns([2.2, 1], gap="large")
    with left:
        _chart(res)
        _recommended(res)
    with right:
        _coach(draft, res)
        _skills(draft, res)
