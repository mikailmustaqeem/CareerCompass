# Student Career Advisor — Complete UI Redesign Specification

Version 1.0 • Implementation handoff for Claude Code • Streamlit application

## 1. Scope and Evidences

The requested outcome is a polished, coherent student career exploration application with a complete redesign of navigation, assessment, results, career exploration, evaluation and About & Methodology. Preserve the existing Python prediction pipeline and its data contracts.

**Inspection status:** opening http://localhost:8501 from the available remote browser returned ERR_CONNECTION_REFUSED. No current page screenshots, application source, interaction behavior or visual defects were verified. The user reports that the interface looks basic and raw. Everything below is a proposed design specification, not a claim about observed screens. Claude Code must inspect the actual local application before editing and record its findings separately.

This document supersedes the earlier blueprint's visual and presentation guidance where specified. It does not change the fifteen inputs, ten career labels, model comparison, inference contract or synthetic-data disclosures. Do not retrain a model solely to restyle the interface.

## 2. Design direction

Create an approachable university career workspace: calm, editorial, structured and confident. Prioritize clear decisions and useful information over decorative dashboards. The desired impression is a finished educational product, with strong typography, deliberate spacing, purposeful cards and readable charts.

Use the product name **Career Compass**, with “Student Career Advisor” as a subtitle. This is a display name only; preserve existing repository/package names. Do not invent a university affiliation, accreditation, testimonial or placement outcome. Use a small compass-style line icon or a simple existing icon; avoid emoji as the visual identity.

### Experience principles

1. One primary action per view or step.
2. Explain what students should do before showing technical information.
3. Keep methodology available without letting it dominate the assessment.
4. Use progressive disclosure for details, not for essential limitations.
5. Present suggestions as fields to explore; avoid definitive personality or aptitude judgments.
6. Make every metric traceable to a real saved run.
7. Keep student text concise and friendly; reserve implementation details for technical disclosures.

## 3. Information architecture

| Navigation label | Purpose | Primary action |
|---|---|---|
| Your assessment | Complete or edit a student profile | Continue / See my suggestions |
| Your suggestions | Review the most recent submitted result | Explore this career / Edit profile |
| Explore careers | Browse all ten career fields | View career details |
| Model performance | Understand actual evaluation results | Inspect results and methodology |
| About the project | Understand purpose, process and limitations | Start assessment |

Keep these destinations stable across reruns. “Your suggestions” can open an empty state before submission rather than disappear. Use the same navigation order on all screen sizes. Avoid adding a separate home page that forces an extra click before starting.

## 4. App shell and visual system

### Desktop shell

Use a restrained sidebar, approximately 240–260 px wide, containing identity, navigation and a compact source-status panel. Main content has a maximum width of 1160 px and horizontal padding of 32 px, centered in the available space. At 1440 px viewport width the page should feel spacious without spreading form controls across the entire screen. Top page spacing is 32 px, not a large empty hero region.

Sidebar identity: icon, Career Compass, Student Career Advisor. Navigation uses short labels, consistent line icons and a clear active row. Footer panel: “Educational prototype” and a badge derived from actual provenance: “Synthetic demo data” or “Real dataset · see source.” The latter does not imply validation. Model errors belong to runtime states, not permanently alarming sidebar text.

### Tokens

| Token | Value | Use |
|---|---|---|
| canvas | #F6F8FC | App background |
| surface | #FFFFFF | Main cards and forms |
| surface-muted | #EEF2F7 | Secondary panels |
| text-primary | #17243B | Headings and main copy |
| text-secondary | #475569 | Supporting copy |
| text-muted | #64748B | Metadata, with contrast verification |
| border | #DCE3ED | Card and input borders |
| brand | #1D4ED8 | Main buttons, selected navigation |
| brand-hover | #1E40AF | Primary hover |
| brand-soft | #EFF6FF | Selected section backgrounds |
| success | #166534 | Positive system status |
| warning | #92400E | Caution text |
| error | #B91C1C | Validation and failures |
| radius-input | 8 px | Inputs/buttons |
| radius-card | 16 px | Content cards |
| spacing | 4, 8, 12, 16, 24, 32, 48 px | Shared spacing scale |

Use a system sans-serif stack to avoid network font dependencies. Typography: page title 32/40 px at weight 700; section 22/30 px at 600; card heading 18/26 px at 600; body 16/24 px; helper text 14/20 px. Mobile page titles 26/34 px. Use tabular numerals for model metrics. Shadows are optional and subtle; borders should establish most grouping. Do not use glass effects, heavy gradients, giant illustrations, confetti or looping animations.

Choose one light theme for this implementation. Do not advertise a dark-mode toggle without designing and verifying every view for it. Maintain visible focus outlines; never remove input borders or labels purely for aesthetics.

## 5. Assessment experience

### Page introduction

Eyebrow: “YOUR NEXT CHAPTER”. Heading: “Explore careers that connect with your strengths.” Supporting text: “Tell us about your subjects, skills and interests. We’ll suggest three fields to explore.” A compact notice directly below: “Educational demo · Suggestions reflect the training data, not a definitive career decision.” The provenance phrase must reflect actual metadata.

### Three-step form

Replace a long undifferentiated questionnaire with three numbered steps: 1 Academic profile, 2 Skills, 3 Interests & preferences. Show the current step and a text label, not color alone. Do not imply a validated questionnaire or promise an exact completion time.

Use one visible step at a time. Back/Continue preserve state and validate only fields needed for progression. No inference occurs until final submission. Do not put a multi-step navigation mechanism inside an unsubmitted form in a way that loses values on rerun: use one form per step with explicit submit handlers, or an equivalent verified approach. Keep step data and final submitted profile separate.

### Step 1: Academic profile

White surface with heading “Start with your subjects” and helper “Use your most recent scores, from 0 to 100.” Three labeled numeric inputs: Mathematics, Science and English. Each shows a clear % suffix if supported accessibly; otherwise put “(%)” in label. On desktop arrange three columns; on mobile stack vertically. Numeric inputs retain keyboard support and increment controls. Default 50 is allowed, but mark defaults as examples requiring review. No invented GPA conversion.

### Step 2: Skills

Heading “How would you rate your current skills?” Helper: “These are self-ratings, not a test. Choose a level from 1 to 5.” Legend: 1 Starting out, 2 Basic, 3 Developing, 4 Confident, 5 Strong.

Display the eight required skills as compact two-column rows or cards. Each has a readable name, a short explanation, the current numeric level and an accessible native selection control. Prefer five-choice segmented selection only if supported in the installed version and keyboard verified; otherwise use labeled integer sliders. Avoid eight oversized full-width sliders with excessive vertical gaps.

| Field label | Helper text |
|---|---|
| Programming | Writing and understanding code |
| Analytical thinking | Breaking a problem into smaller parts |
| Communication | Expressing ideas clearly |
| Creativity | Developing ideas and alternatives |
| Leadership | Helping organize and guide a group |
| Teamwork | Working constructively with others |
| Attention to detail | Checking accuracy and noticing small differences |
| Business understanding | Understanding customers and organizational needs |

Do not reinterpret these helpers as validated measurement definitions. Map display labels to existing schema keys without changing stored values.

### Step 3: Interests & preferences

Heading “What kind of work interests you?” Four select controls in two columns, each requiring explicit selection: Interest area, Preferred activity, Work style, Work environment. Display the exact schema choices. Helper: “Choose what feels closest today; interests can change.” For work style/environment disclose in a concise tooltip or note: “These preferences are collected for exploration and may have little influence in the demo model.”

Show a collapsed “Review my profile” panel with all fifteen input values. Final action: **See my career suggestions**. Secondary action: Back. A tertiary Reset action requires a small inline confirmation only if it will discard entered data; no modal interruption for ordinary navigation.

### Validation and progress

Inline field messages identify the issue and correction: “Enter a mathematics score between 0 and 100.” Show a short summary at top if multiple fields fail. Preserve valid values after an error. During inference show “Finding fields to explore…” and disable duplicate submission. On error preserve the profile and offer retry; do not show tracebacks to students.

After a successful submission navigate to Your suggestions. If a student later edits draft values, the existing result remains explicitly tied to the last submitted profile until resubmission. Use “Profile changed — update suggestions” to prevent stale results appearing current.

## 6. Suggestions page

### Header and summary

Title: “Your career exploration shortlist”. Supporting text: “Three fields to investigate based on your submitted profile.” Show a compact summary of submitted interests and strengths; avoid calling them measured talents. Actions: Edit profile (secondary), Download results (tertiary). Show the same source-status notice used elsewhere.

### Recommendation layout

Use one featured first suggestion above two balanced alternative cards on medium/large screens. On narrow screens stack all three in rank order. Do not make the first card imply a definitive best career. Suggested labels: “First suggestion”, “Another field to explore”, “Another field to explore”.

Each card contains rank, career name, one-sentence description, model score, two or three catalog skills and an Explore this career control. The main card may include two short learning actions. Put detailed skills-to-develop in a disclosure or detail panel to prevent three walls of text. All ten possible career names must fit without clipping, including Digital Marketing Specialist and Healthcare Administrator.

Model score display: a compact labeled number and horizontal bar using a shared scale of 0–100%. Supporting sentence directly near the scores: “Model scores rank categories in the training data. They are not probabilities of career success.” Never use “You are 92% suited” or “Perfect match.” Do not rename scores “fit” or “compatibility.” Never renormalize the top three to sum to 100%.

### Supporting sections

- “What you could try next”: up to three concrete catalog learning activities, with no invented completion tracking.
- “How to read these suggestions”: short explanation of the score, the limited career catalog and the role of exploration.
- “View all model scores”: optional full ten-class horizontal chart and text table. Order descending, full career labels and explicit percentage ticks.
- Similar scores message, when existing threshold applies: “Several fields have similar scores. Explore more than one option.”

Heuristic strengths/skill gaps must be labeled “Profile-based learning ideas,” not “Why the AI decided.” Do not imply feature attribution, causal reasoning or SHAP explanations unless actually implemented and independently scoped.

### No-result state

Heading “Your shortlist starts with your profile”. One sentence explaining the assessment and one Start assessment button. Do not use fake recommendation cards or placeholder scores as if they were results.

## 7. Explore careers page

Header “Discover the career fields”. A search input filters by title and catalog skills. Optional interest filter uses an explicit catalog mapping; do not infer it from model predictions. Show count, e.g. “Showing 4 of 10 fields.” Clear filters is visible when active.

Desktop grid: three cards per row; medium: two; mobile: one. Cards contain title, concise description, up to three skill chips and View details. Use one consistent icon style, not ten unrelated emoji. A selected career opens a clearly titled details area or dedicated view with a visible Back to careers action. Include overview, foundational skills and three learning activities. Preserve filter/search state on return. Do not add salaries, demand badges or job listings without sourced functionality.

Zero matches: “No careers match these filters. Try a different keyword or clear filters.”

## 8. Model performance page

This is an academic evidence dashboard, not the student's assessment result. Intro: “How the models were evaluated”. Supporting copy explains that evaluation measures agreement with held-out labels from the recorded data source.

### Overview tab

- Provenance and evaluation-context panel at the top. Synthetic data must be clearly labeled before large performance figures.
- Four concise metric cards: Selected model; Holdout accuracy; Holdout macro-F1; Holdout top-three accuracy. The selected-model card is textual, not a fake numeric KPI.
- Captions specify held-out test partition and actual test sample count. Values come from saved artifacts only; unavailable values use “Unavailable”, never 0% or a mock value.
- Main model-comparison chart: CV macro-F1 mean and standard deviation for all candidates and baseline. Highlight CV-selected model by label plus color. Explain that std is fold variability, not a confidence interval.
- Secondary table: model, CV macro-F1, holdout accuracy, holdout macro-F1, top-three accuracy. Default sorting must not suggest the winner was selected on holdout.

### Error analysis tab

Raw and row-normalized confusion matrices with explicit mode labels. Actual labels on vertical axis; predicted on horizontal. Readable full labels or wrapped labels with a corresponding table. Normalized cells display percentages; count mode displays integers. Add a caption describing what a diagonal cell means. Show per-class precision, recall, F1 and support in a readable table. Avoid unverified textual claims about the largest error: derive them from actual counts.

### Data & run details tab

Show raw/clean row counts, training/test sizes, label distribution, missingness summary, split seed, CV folds, chosen parameters, dataset hash, run ID and package versions. Put hashes and full parameters in a technical disclosure so they do not dominate the overview. All pages must load a consistent run.

No model artifacts: explain that evaluation results are unavailable, show developer setup steps inside an expander and disable affected charts. A source/model mismatch is an error state and must not fall back to stale unrelated metrics.

## 9. About the project — complete content structure

Replace an unstructured project report dump with a short introduction, useful process explanation and expandable technical depth. The initial viewport should establish purpose and boundaries, not show several screens of documentation.

### A. Introduction

Heading: “A clearer starting point for career exploration.”

Body: “Career Compass is a student machine learning project that turns an academic, skills and interests profile into three career fields to explore. It combines a trained classifier with descriptions and learning ideas for a fixed catalog of careers.”

Context chips: “Python project”, “4 team members”, “10 career fields”. Show “15 profile inputs” only while the schema verifies that count. Avoid decorative statistics implying real users or outcomes.

### B. How it works

Present four numbered cards in a two-by-two desktop layout, stacked on mobile:
1. **Build your profile.** Enter subject scores, self-rated skills and work preferences.
2. **Prepare the inputs.** The saved preprocessing pipeline transforms the profile into the format used during training.
3. **Rank career categories.** The selected classifier generates model scores for the ten catalog fields.
4. **Explore your options.** Review three suggestions, career descriptions and practical learning ideas.

These are product explanations, not a claim of live retraining. Do not say the app learns from a student's submission.

### C. Dataset and scope

Use metadata-driven copy. Synthetic default:

“This demonstration uses generated student profiles with labels assigned by documented scoring rules and noise. The model learns those assumptions. Its test results show how well it reproduces synthetic labels, not whether it can determine a real student's ideal career.”

Real-data mode must replace this paragraph with verified source, population, label meaning and limitations from provenance; it must not automatically claim validated advice. Display source, records after cleaning, number of fields and update/run date from actual artifacts. Clearly mark unknown values.

### D. Models and evaluation

Three equal model cards:
- **Decision Tree:** Learns branching rules from the training examples.
- **Random Forest:** Combines multiple decision trees to produce predictions.
- **KNN:** Uses nearby examples in the transformed feature space.

Follow with a brief paragraph: “Models are compared using cross-validation on the training partition. The winner is selected using macro-F1, then evaluated on a separate held-out partition.” Add View model performance. Include the dummy baseline in technical detail rather than implying it is an additional career algorithm offered to users.

### E. What the scores mean

“Scores describe the classifier's output across the catalog categories. They are uncalibrated and should not be read as probabilities of success, employment or personal suitability. Several careers can be worth exploring, even when they are absent from the shortlist.”

### F. Responsible use and privacy

Three brief statements:
- Guidance: “Use suggestions as a starting point alongside reflection, research and advice from qualified people.”
- Coverage: “The catalog includes ten fields and cannot represent every possible career.”
- Privacy: state verified behavior. If confirmed by code/testing: “The app does not save your submitted profile to server files by default. Your current profile remains in this browser session until you reset it.” Do not claim zero data collection if deployment logs, analytics or other code contradict this.

### G. Team contributions

A compact four-card grid: Data preparation, Model development, Application experience, Evaluation & documentation. Show actual names only if supplied; do not invent names or leave “John Doe” in the final UI. Role-only cards are acceptable.

### H. Technical details and references

Use clearly named disclosures: Input schema; Training and selection; Dataset assumptions; Run information; Software references. Keep essential synthetic-data and score limitations outside these disclosures. Reuse the existing model/data cards rather than maintaining contradictory copies. Reference official software docs and actual dataset provenance; do not fabricate academic citations.

End with a modest Start your assessment button. Do not use a giant marketing CTA banner.

## 10. Interaction and system states

| State | Required presentation | Required behavior |
|---|---|---|
| Initial assessment | Step 1 and concise guidance | No results or prediction yet |
| Validation failure | Field-specific messages plus summary | Preserve correct fields |
| Inference pending | Compact status near action | Prevent duplicate submission |
| Success | Populated suggestions tied to profile | Preserve across navigation |
| Draft changed | “Update suggestions” status | Do not silently relabel old result |
| Artifact missing | Calm unavailable panel | Show setup steps in developer disclosure |
| Artifact incompatible | Clear application unavailable message | Disable inference; no silent retraining |
| Search empty | Helpful zero-match text | Offer Clear filters |
| Reset | Inline confirmation when data exists | Clear draft and result together |
| Export failure | Short action-specific error | Keep result and allow retry |

## 11. Responsive and accessibility requirements

| Width | Layout |
|---|---|
| >=1200 px | Expanded sidebar; 1160 px maximum main width; 3-column career grid |
| 768–1199 px | Collapsible sidebar; 24 px main padding; 2-column career grid |
| <768 px | Sidebar collapsed initially; 16 px main padding; single-column inputs/cards |

Use 44 px minimum interactive target height where feasible. Visible labels remain attached to every input; helper text is not a substitute. Heading order is one page H1 followed by logical H2/H3. Normal text contrast should meet 4.5:1; large text and controls need appropriate contrast checks. Keyboard users must reach navigation, fields, steps, cards and download controls with a visible focus indicator and logical order. Use text/rank labels alongside color. Skill controls must announce name and value. Respect reduced motion; use no essential animation. Verify at 200% zoom and a 390 px viewport with no page-wide horizontal scroll. Complex tables may scroll within a labeled container.

## 12. Streamlit implementation constraints

Keep Streamlit for this iteration. Inspect the installed version and its official documentation before choosing navigation, container, form and theme APIs. Use native controls for interactive content. Set wide layout, consistent native theming and shared page/component functions. Centralize design tokens and any CSS.

Suggested files, adapted to the real repository rather than blindly duplicated: `ui/theme.py`, `ui/components.py`, `ui/assessment.py`, `ui/results.py`, `ui/explorer.py`, `ui/performance.py`, `ui/about.py`, plus `.streamlit/config.toml`. Keep inference in the existing service/module.

Avoid fragile generated CSS class selectors and nth-child hacks. Prefer documented native layout controls; where CSS is necessary, scope it narrowly and verify it against the pinned version. Do not inject open HTML wrappers across separate Streamlit calls and assume later widgets become children. Static HTML cards may contain trusted presentation text, but actionable controls must remain native or accessible supported components. Escape any user-controlled text rendered as HTML.

Do not hide Streamlit errors, toolbar functionality or accessibility affordances using blanket CSS. Do not build a fake navigation bar using nonfunctional HTML anchors. Avoid external CDN assets, a new frontend framework and a dependency-heavy component library for this redesign.

Session keys must be stable, namespaced and initialized before widgets. Profile sample/reset actions must update session values in supported callbacks before widget instantiation. Do not mutate widget keys after render. Do not place private student values in global resource caches. Styling changes must not alter prediction input order, values, class-score ordering or selected artifact.

## 13. Implementation phases and priorities

**P0 — Local audit and functional baseline.** Inspect repository instructions and screens. Record app route/page inventory, screenshots, actual theme and widgets, provenance handling and problems observed. Capture predictions for a fixed fixture set and save existing test outcomes. Do not invent observations if app startup fails.

**P1 — Shared foundations.** Implement theme, typography, app shell, navigation and reusable card/status/header functions. Verify desktop and narrow layouts before migrating every page.

**P2 — Primary journey.** Implement three-step assessment, validation, state preservation, submitted-profile semantics and redesigned result cards. Ensure inference results agree with the baseline.

**P3 — Supporting pages.** Implement career explorer, evidence dashboard and complete About content hierarchy with metadata-driven source disclosures.

**P4 — Polish and verification.** Check responsive layouts, keyboard access, chart readability, error/empty/loading states, downloads, privacy statements and run consistency. Run regression tests. Document real checks and any limitations.

Do not change algorithms, invent metrics, add a chatbot, implement login or deploy publicly as part of these phases.

## 14. Acceptance criteria

1. All five destinations use one coherent app shell and token system.
2. Current step, labels and next action are obvious at each form stage.
3. All fifteen schema inputs remain present and map to unchanged keys/categories.
4. Back/Continue, page changes and validation preserve profile values.
5. Predictions and raw scores match baseline fixtures within existing tolerance.
6. The three recommendation cards show real values, complete titles and an adjacent model-score explanation.
7. About has the eight specified sections, concise student-facing text and technical disclosures.
8. The correct provenance is visible on assessment, results, performance, About and export.
9. Performance charts/table come from the same run as inference.
10. No fake scores, sample metrics, invented affiliations or misleading success claims ship.
11. All controls work with keyboard; visible focus and logical heading order are checked.
12. At 1440, 1024, 768 and 390 px the page has no clipping or page-level horizontal scroll.
13. Long career titles, empty search, missing artifacts, prediction errors and draft changes are verified.
14. Downloaded JSON contains the submitted profile and real model/source metadata.
15. Runtime styling does not inject private data into shared caches or server files.
16. Before/after screenshots and an implementation summary identify what was actually verified.

## 15. Handoff evidence required from Claude Code

Deliver a concise `UI_IMPLEMENTATION_REPORT.md` listing changed files, inspected original UI findings, completed sections, actual commands/checks run, known issues and screenshot paths. Separate verified results from unverified checks. Include visual evidence for assessment steps, populated suggestions, career explorer, performance and About, plus at least one narrow-screen view. Do not claim that this specification itself is a tested redesign.
