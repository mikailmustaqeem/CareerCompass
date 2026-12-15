"""Your suggestions page."""
from __future__ import annotations

import json

import altair as alt
import pandas as pd
import streamlit as st

from .. import catalog as C
from .. import schema as S
from . import components as UI
from . import nav

SIMILAR_GAP = 0.10
LABELS = ["First suggestion", "Another field to explore", "Another field to explore"]


# EXPLAIN: Format a score as a percentage.
def _pct(v: float) -> str:
    p = v * 100
    return "<1%" if 0 < p < 1 else f"{p:.0f}%"


# EXPLAIN: Open a career in the Explore page.
def _explore(career: str) -> None:
    st.session_state["ca_selected_career"] = career
    nav.go("explore")


# EXPLAIN: Summary of the submitted profile, with main and extra choices.
def _summary(res: dict) -> None:
    p = res["input_profile"]
    skills = sorted(S.skill_columns(), key=lambda f: (-p[f], f))
    top = [f"{UI.display_label(f)} ({p[f]})" for f in skills if p[f] >= 4][:3]
    with st.container(border=True):
        st.subheader("Your submitted profile")
        join = lambda v: (v[0] + (f" (also {', '.join(v[1:])})" if len(v) > 1 else "")) if isinstance(v, (list, tuple)) else str(v)  # noqa: E731
        st.write(f"**Interest area:** {join(p['interest_area'])} · **Preferred activity:** {join(p['preferred_activity'])}")
        if res.get("profile_combinations", 1) > 1:
            st.caption(f"You chose several options, so the model scored {res['profile_combinations']} combinations and combined them, giving your main choices the most weight. It was trained on one choice at a time.")
        st.write("**Highest self-ratings:** " + (", ".join(top) if top else "none rated 4 or above"))
        st.caption("Summaries use what you entered. They are not measured talents.")


# EXPLAIN: One recommendation card: score ring, job requirements and learning ideas.
def _card(rec: dict, label: str, featured: bool, key: str) -> None:
    with st.container(border=True):
        head, ring = st.columns([3, 1.2], vertical_alignment="center")
        with head:
            st.html(f'<span class="cc-rank">#{rec["rank"]} · {label}</span>')
            st.subheader(rec["career"])
        res = st.session_state.get("ca_result") or {}
        with ring:
            UI.score_ring(rec["model_score"])
            if res.get("profile_combinations", 1) > 1:
                st.html(f'<div class="cc-ring-note">Main choices only: {_pct(rec.get("main_choice_score", rec["model_score"]))}</div>')
        st.write(rec["description"])
        profile = res.get("input_profile", {})
        reqs = []
        for f in C.load_catalog()[rec["career"]]["core_skills"]:
            if f in profile:
                reqs.append((UI.ui_text(UI.display_label(f)), max(1, min(5, round(C.skill_level(f, profile[f]))))))
        UI.requirements(reqs)
        if featured:
            for a in rec["learning_actions"][:2]:
                st.write(f"- {a}")
        with st.expander("Profile-based learning ideas"):
            if rec["strengths_matched"]:
                st.write("Core skills you rated 4 or higher: " + ", ".join(UI.ui_text(s) for s in rec["strengths_matched"]) + ".")
            if rec["skills_to_develop"]:
                st.write("Skills you could build further:")
                for g in rec["skills_to_develop"]:
                    st.write(f"- {UI.ui_text(g['label'])} (your value: {g['your_value']:g})")
            else:
                st.write("No core skill below level 4.")
            st.caption("These ideas compare your answers with catalog guidance. They are not an explanation of how the model decided.")
        st.button("Explore this career", key=key, on_click=_explore, args=(rec["career"],), icon=":material/arrow_forward:")


# EXPLAIN: Expander with all ten scores.
def _all_scores(res: dict) -> None:
    df = pd.DataFrame({"Career": list(res["all_scores"]), "Model score (%)": [v * 100 for v in res["all_scores"].values()]})
    chart = alt.Chart(df).mark_bar(color="#5853F8").encode(
        x=alt.X("Model score (%):Q", scale=alt.Scale(domain=[0, 100]), axis=alt.Axis(format="d", title="Model score (%)")),
        y=alt.Y("Career:N", sort=None, axis=alt.Axis(labelLimit=260, title=None)), tooltip=["Career", alt.Tooltip("Model score (%)", format=".1f")])
    st.altair_chart(chart, width="stretch")
    df.insert(0, "Rank", range(1, len(df) + 1))
    st.dataframe(df, hide_index=True, width="stretch")


# EXPLAIN: Draw the Recommendations page.
def render() -> None:
    bundle, error = nav.get_bundle()
    res = st.session_state.get("ca_result")
    if res is None:
        UI.header(None, "Your shortlist starts with your profile")
        st.write("Answer a few questions about your subjects, skills and interests, and we’ll suggest three career fields to explore.")
        st.button("Build my profile", type="primary", on_click=nav.go, args=("assessment",))
        return
    UI.header(None, "Your career exploration shortlist", "Three fields to investigate based on your submitted profile.")
    if not nav.draft_matches_result():
        st.warning("Profile changed — update suggestions. The shortlist below still reflects your last submitted profile.", icon=":material/sync_problem:")
    c1, c2, _ = st.columns([1, 1.2, 3])
    c1.button("Edit profile", on_click=nav.go, args=("assessment",), icon=":material/edit:")
    try:
        payload = json.dumps(res, indent=2, ensure_ascii=False).encode("utf-8")
        c2.download_button("Download results", payload, file_name="career_suggestions.json", mime="application/json", icon=":material/download:")
    except (TypeError, ValueError):
        c2.error("The download could not be prepared. Please try again.")
    _summary(res)
    recs = res["recommendations"]
    if recs[0]["model_score"] - recs[1]["model_score"] < SIMILAR_GAP:
        st.info("Several fields have similar scores. Explore more than one option.")
    st.caption("Model scores rank categories in the training data. They are not probabilities of career success, and they need not add up to 100%. "
               "A high score means the model strongly favours that field for this profile, not that you will succeed in it.")
    UI.scope_notice()
    _card(recs[0], LABELS[0], True, "explore_1")
    cols = st.columns(2)
    for col, rec, lab, k in zip(cols, recs[1:], LABELS[1:], ("explore_2", "explore_3")):
        with col:
            _card(rec, lab, False, k)
    st.header("What you could try next")
    for r in recs:
        st.write(f"- **{r['career']}:** {r['learning_actions'][0]}")
    st.header("How to read these suggestions")
    st.write("The classifier scores all ten catalog fields and we show the three highest. The catalog is limited, so a field you like may be missing. "
             "Use the shortlist as a starting point for exploration, not a decision.")
    with st.expander("View all model scores"):
        _all_scores(res)
    st.caption(res["disclaimer"])
