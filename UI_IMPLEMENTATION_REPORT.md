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

## Revision 5: dashboard layout (purple, left sidebar)
- Reference: a dashboard with a left sidebar, top bar, stat cards, chart, highlighted side card and ranked list. Rebuilt with purple tokens (#5853F8), Inter + Outfit fonts (from Google Fonts, sans-serif fallback offline) and the existing motion system.
- Sidebar replaces the floating navbar; a top bar shows the page title and a "Start assessment" button. The photo hero was removed (`static/hero.jpg` deleted); other pages use a compact purple banner.
- Dashboard home uses real data only: subject average, skills rated 4+, interest choices, top match; a model-score chart for the ten careers; a "next step" card driven by profile state; ranked recommendations with "Model score" chips (uncalibrated, not "match"); skill ratings.
- Deliberately omitted because nothing real backs them: names/greetings, search, notifications, Ask AI, saved items, interviews, application counters.
- The performance page is recoloured only; its layout is unchanged.
- Tests: 39 passed; checked in headless Chrome at 1440 px.

## Revision 6: sidebar/top-bar polish and motion
- Sidebar is fixed (collapse/expand controls hidden), logo pinned at the top above the navigation, "Educational prototype" footer removed (synthetic-data notice remains on every page). "Career recommendations" shortened to "Recommendations" so labels never truncate.
- Top bar is a sticky padded card; "Start assessment" appears only there (other prompts read "Build my profile").
- Explore cards are equal height (measured 295 px for all ten) with the button pinned to the bottom.
- Motion: sidebar slide-in with stagger, top-bar drop-in, stat-card stagger, hover lift on cards/coach panel/sidebar links, press feedback on buttons, chart fade-in; disabled under prefers-reduced-motion. Tests: 39 passed.

## Revision 7
- Career detail page rebuilt: breadcrumb back link at top-left, purple banner, three cards (skills, learning steps, next actions).
- Dropdown options now use a single highlight layer (selected vs hover/focus no longer stack).
- Outfit is the only font (icons and code excepted). Active sidebar item is solid brand purple (active state set by key, since Streamlit exposes no stable active class). Sidebar padding tightened; new logo tile + one-line title.
- Model performance is hidden from the menu (the page still exists at /performance and is covered by tests).

## Revision 8: multiple interests and activities
- Interest area and preferred activity accept several selections (work style and work environment stay single-choice because they do not influence the demo labels).
- The model was trained on one value of each, so the app scores every interest x activity pairing with the same saved pipeline and averages the scores. The result records `profile_combinations` and the Recommendations page states when averaging was used. Model, schema and training are unchanged. A selection of one behaves exactly as before (tested).

## Revision 9: browser-only saved profile
- The draft profile is stored in the student's own browser (localStorage, via an `st.components.v2` component) so a refresh or return visit restores it. Nothing is written on the server; each browser only sees its own data.
- Stored data is untrusted: it is re-validated field by field and suggestions are recomputed with the current saved model rather than read back. Tampered data is ignored. "Reset profile" removes the stored copy.
- This is automatic (no opt-in), as requested; the assessment side panel states where answers are kept. Verified in headless Chrome: save, reload restore, reset clears. Tests: `tests/test_storage.py`.

## Revision 10: requirement chips and score context
- Recommendation cards show a "Job requirements" row: each core skill carries the student's own level (n/5), coloured green (4+), amber (3) or grey (below 3), so the chips differ per student instead of repeating catalog text.
- When several interests/activities were chosen, each card also shows "Main choices only: x%" (`main_choice_score` in the result), explaining why the blended score is lower.
- The top "Educational demo ... run id" banner on the Recommendations page was removed; the synthetic-data disclaimer remains at the bottom of the page and in downloads.

## Revision 11: scope and score honesty (no model change)
- New expander "What this tool covers and what it does not" (assessment side panel, Recommendations, About): only 10 careers are covered; work style and environment do not influence labels; scores are uncalibrated.
- Score ring shows a plain-language band (Strong >= 60%, Moderate >= 25%, Weak) and the Recommendations caption says a high score is not a chance of success.
- About page explains the 87% figure: easier synthetic task, earlier 62% result, and noise-stress results (about 65% and 42%; shuffled labels at chance).
- The model, data and generator are unchanged; calibration and a generator role for work style/environment remain open.

## Revision 12: unlinked Model performance page
- The Model performance page is not in the sidebar and has no button; it opens directly at `/performance` (no password). Anyone who knows the address can open it. It shows only synthetic-run metrics.
