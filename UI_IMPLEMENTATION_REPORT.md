# UI implementation report

Implements `UI_REDESIGN_SPEC.md` (Career Compass). Prediction code, schema, models and data were not changed (only `config/careers.json` gained `interest_area` and `icon` fields for browsing filters and icons).

## Original UI findings (verified, before screenshot: `reports/ui_screenshots/before/assessment_original.jpg`)
Single long page with a radio sidebar, default-styled form (many full-width sliders), dense debug-style sidebar text, no stepper, results mixed with the form, yellow/blue stock alerts.

## Changed files
New: `ui/theme.py`, `ui/components.py`, `ui/nav.py`, `ui/assessment.py`, `ui/results.py`, `ui/performance.py`; rewritten: `app.py`, `ui/explorer.py`, `ui/about.py`, `.streamlit/config.toml`, `tests/test_app.py`; removed: `ui/form.py`, `ui/evaluation_view.py`. Added `tests/ui_baseline_fixtures.json` (scores captured before the redesign).

## Completed
- Shell: `st.navigation` (hidden) + native `st.page_link` sidebar with five stable pages, identity, provenance badge; tokens in theme config and one scoped CSS block.
- Assessment: three steps, one form per step, Back/Continue callbacks, drafts kept separate from the submitted result, inline and summary errors, spinner on inference, reset with inline confirmation, sample profiles, stale-result warning.
- Suggestions: empty state, featured + two cards, model-score bars, disclaimers, similar-score note, all-scores chart/table, JSON download.
- Explore: search, interest filter (catalog mapping), count, clear filters, 3-column grid, details view with Back, zero-match message.
- Performance: tabs (overview, error analysis, data & run details), values only from saved artifacts, derived largest-mix-up statement.
- About: sections A–H, metadata-driven dataset text, role-only team cards.

## Verified
- `pytest`: 37 passed (includes AppTest flow, validation, back/reset, stale detection, and score parity with the pre-redesign baseline within 1e-9).
- In Chrome at ~1800 px: assessment steps 1–3 (values preserved across steps), submit → suggestions, explore, performance, about rendered; screenshots in `reports/ui_screenshots/after/`.
- Iframe emulation: no page-level horizontal scroll at 390 px (assessment, explore, performance, about) and at 768 px (assessment).

## Not verified / known issues
- 1440, 1024 widths and remaining 768 pages, 200% zoom, keyboard-only walkthrough, contrast measurement: not performed. Window resizing was not possible in this browser, and no real narrow-screen screenshot was captured.
- JSON download not exercised in the browser (button renders; payload built in memory).
- Skill input uses native sliders (segmented control not keyboard-verified). Career grid is 3 columns that stack on narrow screens; no separate 2-column tablet layout. Sidebar width is fixed to 256 px via scoped CSS only when expanded.
- Streamlit shows the page slightly scrolled on some page switches in screenshots (not reproduced as scrollTop > 0).
- The "Business understanding" label is a UI display name; the schema label is unchanged.

## Revision 2: top-navigation redesign (from the supplied mockup)
- Replaced the sidebar with a sticky top navbar (logo, Home / My assessment / My results / Explore careers / Performance / About, "Start assessment" button), orange + cream theme, hero banner, overlapping assessment card with a stepper ("Your subjects / skills / interests") and a "What happens next?" side panel, plus a new Home page.
- New/changed: `ui/shell.py`, `ui/home.py`, `ui/theme.py`, `ui/components.py`, `ui/assessment.py`, `app.py`, `.streamlit/config.toml`. "I have marks, not percentages" is a small marks-to-percentage helper.
- The hero uses a gradient. To use a photo, add `static/hero.jpg` (picked up automatically). The mockup's AI-generated photo was not reused.
- Verified (headless Chrome via Playwright, 1440 px and 390 px): navbar, hero, card, side panel render; no page-level horizontal scroll at 1440 or 390 px on all pages. Screenshots: `reports/ui_screenshots/after/v2_*.png`. pytest: 39 passed.
- Not verified: keyboard walkthrough, contrast measurements (primary orange #C2570C chosen for ~4.5:1 with white text), 768/1024 px, in-browser flow after the redesign. The Chrome extension was disconnected, so interactive clicking was not repeated.
- Other pages still use default Streamlit blue alert boxes in places (e.g. some st.info notices).

## Revision 3: motion, floating navbar, input/dropdown polish
- Floating navbar (`st.container(horizontal=True)` + sticky wrapper): hides on scroll down, returns on scroll up (small script in `ui/components.py`, run through `st.iframe`; it only toggles a CSS class). Links, logo and CTA are laid out with flexbox and wrap to a second row below ~1060 px.
- Motion (ease-in-out, `cubic-bezier(.4,0,.2,1)`, ~0.2-0.4 s): new page content fades and slides in on route changes, buttons/links/inputs/cards/tabs transition, dropdown menus fade in, expanders animate open/close (Chrome-class browsers), nav underline slides. `prefers-reduced-motion` disables all of it.
- Inputs, number fields, selectboxes: white fields, 12 px radius, warm border, hover and focus ring; custom dropdown menu with rounded options, hover and selected states. Buttons restyled (secondary/primary/tertiary).
- Verified with headless Chrome (Playwright): nav hides on scroll down and shows on scroll up; selecting a dropdown option works; route change plays the `cc-in` animation; no horizontal scroll at 390/768/1024/1440 px; screenshots `reports/ui_screenshots/after/v3_*.png`. pytest passes.
- Not verified: Safari/Firefox (closing-expander animation uses `::details-content`, which needs a recent Chromium; others just open/close instantly), keyboard walkthrough, real touch devices.
- "Like provatask": I did not have access to that site's design, so the field/dropdown styling is my own modern take (white fields, soft borders, focus ring, rounded menus), not a copy.

## Revision 4: full-width layout, photo hero, chips, score rings, model change
- Content now spans the full window width (fluid padding, no 1160 px cap). Hero is a full-width banner with a photo (`static/hero.jpg`, cropped from the owner-supplied mockup; AI-generated imagery) fading into a dark-green text panel. Home uses a tall hero; other pages use a shorter one.
- Replaced the step progress bar with a "STEP X OF 3" label plus a checklist in the side panel; interests/work preferences are now selectable chips instead of dropdowns; model-score bars replaced by circular score rings.
- Model: generator noise 0.12 → 0.05, Logistic Regression added. CV macro-F1 0.36 → 0.671; holdout accuracy 0.35 → 0.622; top-3 0.70 → 0.922. Tests: 39 passed.
- Verified with headless Chrome at 1920/1024/390 px (no horizontal scroll) including chip selection and submitting to the results page.
