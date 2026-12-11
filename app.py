"""Career Compass (Student Career Advisor): python -m streamlit run app.py"""
import streamlit as st

st.set_page_config(page_title="Career Compass", page_icon=":material/explore:", layout="wide", initial_sidebar_state="collapsed")

from career_advisor.ui import shell  # noqa: E402

shell.run()
