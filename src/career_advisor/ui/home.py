"""Home page: hero plus a short overview."""
import streamlit as st

from . import components as UI
from . import nav

CARDS = [("1. Tell us about you", "Enter subject scores, rate your skills and pick the work you enjoy."),
         ("2. We score ten fields", "A trained classifier gives model scores for the ten career fields in the catalog."),
         ("3. Explore three suggestions", "Read descriptions and practical learning ideas, then keep exploring.")]


def render() -> None:
    bundle, _ = nav.get_bundle()
    UI.hero("Find a direction that feels right.", "Start with your subjects, skills and interests.", ("Build my profile", "assessment"), tall=True)
    with st.container(key="card"):
        st.header("How Career Compass works")
        cols = st.columns(3)
        for col, (t, d) in zip(cols, CARDS):
            with col, st.container(border=True):
                st.subheader(t)
                st.write(d)
        UI.status_notice(bundle)
        st.caption("Suggestions are starting points for exploration. They are not probabilities of career success.")
