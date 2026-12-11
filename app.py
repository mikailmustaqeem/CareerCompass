"""Career Compass (Student Career Advisor): python -m streamlit run app.py"""
import sys
from pathlib import Path

import streamlit as st

# Makes `career_advisor` importable on hosts that do not run `pip install -e .` (e.g. Streamlit Community Cloud).
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

st.set_page_config(page_title="Career Compass", page_icon=":material/explore:", layout="wide", initial_sidebar_state="collapsed")

from career_advisor.ui import shell  # noqa: E402

shell.run()
