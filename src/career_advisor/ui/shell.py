"""App shell: pages, sidebar, top bar and routing (shared by app.py and the tests)."""
import streamlit as st

from . import about, assessment, explorer, home, nav, performance, results, storage, theme
from .components import sidebar, topbar

PAGE_DEFS = [("home", home.render, "Dashboard"), ("assessment", assessment.render, "Assessment"), ("suggestions", results.render, "Career recommendations"),
             ("explore", explorer.render, "Explore careers"), ("performance", performance.render, "Model performance"), ("about", about.render, "About project")]


# EXPLAIN: App shell: sets up navigation, sidebar, top bar and restores/saves the browser copy of the profile.
def run(start: str = "home") -> None:
    theme.inject_css()
    nav.init_state()
    storage.restore()
    pages = {key: st.Page(fn, title=title, url_path=key, default=(key == start)) for key, fn, title in PAGE_DEFS}
    nav.PAGES.update(pages)
    current = st.navigation(list(pages.values()), position="hidden")
    key = next(k for k, p in pages.items() if p.title == current.title)
    sidebar(pages, key)
    topbar(key, current.title)
    current.run()
    storage.save()
