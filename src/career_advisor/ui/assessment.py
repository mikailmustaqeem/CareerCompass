"""Three-step assessment. Draft values live in st.session_state['ca_draft']; each step is its own form."""
from __future__ import annotations

import streamlit as st

from .. import schema as S
from ..inference import recommend
from . import components as UI
from . import nav

STEPS = ["Your subjects", "Your skills", "Your interests"]
MULTI = {"interest_area", "preferred_activity"}
STEP_FIELDS = {1: S.numeric_columns(), 2: S.skill_columns(), 3: S.categorical_columns()}
SKILL_HELP = {"programming_skill": "Writing and understanding code", "analytical_skill": "Breaking a problem into smaller parts",
              "communication_skill": "Expressing ideas clearly", "creativity_skill": "Developing ideas and alternatives",
              "leadership_skill": "Helping organize and guide a group", "teamwork_skill": "Working constructively with others",
              "attention_to_detail": "Checking accuracy and noticing small differences",
              "business_skill": "Understanding customers and organizational needs"}
SUBJECT = {"math_score": "Mathematics", "science_score": "Science", "english_score": "English"}
SAMPLES = {
    "Programming-oriented": dict(math_score=85, science_score=75, english_score=65, programming_skill=5, analytical_skill=4, communication_skill=2,
                                 creativity_skill=3, leadership_skill=2, teamwork_skill=3, attention_to_detail=4, business_skill=2,
                                 interest_area="Technology", preferred_activity="Coding", work_style="Independent", work_environment="Remote"),
    "Creative communicator": dict(math_score=55, science_score=50, english_score=85, programming_skill=2, analytical_skill=3, communication_skill=5,
                                  creativity_skill=5, leadership_skill=3, teamwork_skill=4, attention_to_detail=3, business_skill=3,
                                  interest_area="Creative Arts", preferred_activity="Designing", work_style="Team-based", work_environment="Flexible"),
    "Organizer": dict(math_score=60, science_score=55, english_score=75, programming_skill=2, analytical_skill=3, communication_skill=4,
                      creativity_skill=3, leadership_skill=5, teamwork_skill=5, attention_to_detail=4, business_skill=4,
                      interest_area="Business", preferred_activity="Organizing", work_style="Team-based", work_environment="Office"),
}
LEVELS = "1 Starting out · 2 Basic · 3 Developing · 4 Confident · 5 Strong"


# EXPLAIN: Name of the widget key for a field (draft values are kept separately).
def wk(field: str) -> str:
    return f"w_{field}"


# EXPLAIN: Friendly error text for a field that failed validation (differs for choices, scores and skills).
def _message(field: str) -> str:
    if field in MULTI:
        return f"Choose at least one option for {S.field_label(field)}."
    if field in S.numeric_columns():
        return f"Enter a {SUBJECT[field].lower()} score between 0 and 100."
    if field in S.skill_columns():
        return f"Choose a level from 1 to 5 for {UI.display_label(field)}."
    return f"Choose an option for {S.field_label(field)}."


# EXPLAIN: Read this step's widgets into clean values; returns values and per-field errors.
def _collect(step: int) -> tuple[dict, dict]:
    vals, errors = {}, {}
    for f in STEP_FIELDS[step]:
        raw = st.session_state.get(wk(f))
        try:
            if f in MULTI:
                if not raw:
                    raise ValueError
                extras = st.session_state.get(wk(f) + "_x") or []
                vals[f] = list(dict.fromkeys(S.validate_value(f, x) for x in [raw, *extras]))  # main choice first
                continue
            if raw is None:
                raise ValueError
            vals[f] = S.validate_value(f, raw)
        except ValueError:
            errors[f] = _message(f)
    return vals, errors


# ----- callbacks (run before the next render, so widget state may be changed here) -----
# EXPLAIN: Save the step and move to the next one (only if valid).
def _forward(step: int) -> None:
    vals, errors = _collect(step)
    st.session_state["ca_draft"].update(vals)
    st.session_state["ca_errors"] = errors
    if not errors and step < 3:
        st.session_state["ca_step"] = step + 1
    elif not errors:
        st.session_state["ca_submit_pending"] = True


# EXPLAIN: Save the step and go back without validating.
def _back(step: int) -> None:
    vals, _ = _collect(step)
    st.session_state["ca_draft"].update(vals)
    st.session_state["ca_errors"] = {}
    st.session_state["ca_step"] = max(1, step - 1)


# EXPLAIN: Forget widget state so fields reload from the draft.
def _clear_widgets() -> None:
    for f in S.feature_columns():
        st.session_state.pop(wk(f), None)
        st.session_state.pop(wk(f) + "_x", None)


# EXPLAIN: Fill the whole form from a built-in sample profile.
def _load_sample(sample: dict) -> None:
    st.session_state["ca_draft"] = {k: ([v] if k in MULTI else v) for k, v in sample.items()}
    st.session_state["ca_errors"] = {}
    st.session_state["ca_step"] = 1
    _clear_widgets()


# EXPLAIN: True when the draft differs from the empty default.
def _has_data() -> bool:
    return st.session_state.get("ca_result") is not None or st.session_state["ca_draft"] != nav.default_draft()


# EXPLAIN: Wipe the draft, result and widgets (the saved browser copy is removed too).
def _do_reset() -> None:
    st.session_state["ca_draft"] = nav.default_draft()
    st.session_state["ca_errors"] = {}
    st.session_state["ca_step"] = 1
    st.session_state["ca_result"] = None
    st.session_state["ca_confirm_reset"] = False
    st.session_state["ca_submit_pending"] = False
    _clear_widgets()


# EXPLAIN: Show the reset confirmation.
def _ask_reset() -> None:
    if _has_data():
        st.session_state["ca_confirm_reset"] = True
    else:
        _do_reset()


# EXPLAIN: Dismiss the reset confirmation.
def _cancel_reset() -> None:
    st.session_state["ca_confirm_reset"] = False


# ----- rendering -----
# EXPLAIN: Header text such as 'Step 2 of 3'.
def _step_label(current: int) -> None:
    st.html(f'<p class="cc-eyebrow-step">STEP {current} OF {len(STEPS)} · {STEPS[current - 1].upper()}</p>')


# EXPLAIN: Show the error message under one field.
def _field_error(field: str) -> None:
    msg = st.session_state["ca_errors"].get(field)
    if msg:
        st.html(f'<div class="cc-err" role="alert">{msg}</div>')


# EXPLAIN: Show all errors at the top of a step.
def _error_summary() -> None:
    errs = st.session_state["ca_errors"]
    if errs:
        st.error("Please fix the highlighted fields:\n\n" + "\n".join(f"- {m}" for m in errs.values()))


# EXPLAIN: Put draft values into widgets before they are drawn.
def _seed(fields: list[str]) -> None:
    draft = st.session_state["ca_draft"]
    for f in fields:
        v = draft[f]
        if f in MULTI:
            v = [v] if isinstance(v, str) else (v or [])
            st.session_state.setdefault(wk(f), v[0] if v else None)
            st.session_state.setdefault(wk(f) + "_x", v[1:])
            continue
        st.session_state.setdefault(wk(f), v)


# EXPLAIN: Back / Continue buttons for a step.
def _nav_buttons(step: int, label: str) -> None:
    c1, _, c3 = st.columns([1, 2, 2])
    if step > 1:
        c1.form_submit_button("Back", on_click=_back, args=(step,))
    c3.form_submit_button(label + "  →", type="primary", on_click=_forward, args=(step,), disabled=st.session_state["ca_submit_pending"])


# EXPLAIN: Step 1: the three subject scores.
def _step1(schema: dict) -> None:
    _seed(STEP_FIELDS[1])
    with st.form("assess_step1"):
        st.header("Let’s start with your subjects")
        st.write("Enter percentages from your latest results.")
        st.caption("The starting values of 50 are examples. Please review and change them.")
        _error_summary()
        cols = st.columns(3)
        for col, f in zip(cols, STEP_FIELDS[1]):
            with col:
                st.number_input(f"{SUBJECT[f]} %", min_value=0, max_value=100, step=1, key=wk(f))
                _field_error(f)
        _nav_buttons(1, "Continue")
    with st.expander("I have marks, not percentages"):
        c1, c2 = st.columns(2)
        got = c1.number_input("Marks obtained", min_value=0.0, value=0.0, step=1.0, key="conv_got")
        total = c2.number_input("Total marks", min_value=1.0, value=100.0, step=1.0, key="conv_total")
        pct = got / total * 100
        if got > total:
            st.error("Marks obtained cannot be higher than the total.")
        else:
            st.write(f"That is **{pct:.0f}%**. Type it into the matching subject above.")


# EXPLAIN: Step 2: the self-rated skills.
def _step2(schema: dict) -> None:
    _seed(STEP_FIELDS[2])
    with st.form("assess_step2"):
        st.header("How would you rate your skills?")
        st.write("These are self-ratings, not a test. Choose a level from 1 to 5.")
        st.caption(f"Levels: {LEVELS}")
        _error_summary()
        cols = st.columns(2)
        for i, f in enumerate(STEP_FIELDS[2]):
            with cols[i % 2]:
                st.slider(UI.display_label(f), 1, 5, key=wk(f), help=SKILL_HELP[f])
                st.caption(SKILL_HELP[f])
                _field_error(f)
        _nav_buttons(2, "Continue")


# EXPLAIN: Step 3: interests, activity, work style and environment (multi-select for interest and activity).
def _step3(schema: dict, bundle) -> None:
    _seed(STEP_FIELDS[3])
    with st.form("assess_step3"):
        st.header("What kind of work interests you?")
        st.write("Choose what feels closest today; interests can change. Pick your main interest and activity, then add any others you like. The main choice counts most.")
        _error_summary()
        for f in STEP_FIELDS[3]:
            if f in MULTI:
                label = S.field_label(f)
                st.pills(f"Main {label.lower()}", schema["categorical"][f]["values"], selection_mode="single", key=wk(f))
                st.pills(f"Also interested in (optional)", schema["categorical"][f]["values"], selection_mode="multi", key=wk(f) + "_x")
            else:
                st.pills(S.field_label(f), schema["categorical"][f]["values"], selection_mode="single", key=wk(f))
            _field_error(f)
        st.caption("Work style and work environment are collected for exploration and may have little influence in the demo model.")
        with st.expander("Review my profile"):
            draft = st.session_state["ca_draft"]
            rows = []
            for f in S.feature_columns():
                v = st.session_state.get(wk(f), draft[f]) if f in STEP_FIELDS[3] else draft[f]
                if f in MULTI and f in STEP_FIELDS[3]:
                    main = st.session_state.get(wk(f))
                    v = [main, *[x for x in (st.session_state.get(wk(f) + "_x") or []) if x != main]] if main else None
                rows.append({"Field": UI.display_label(f), "Your value": "Not selected" if v in (None, [], "") else (", ".join(v) if isinstance(v, (list, tuple)) else str(v))})
            st.dataframe(rows, hide_index=True, width="stretch")
        pending = st.session_state["ca_submit_pending"]
        _nav_buttons(3, "See my suggestions")
    if st.session_state.get("ca_submit_error"):
        st.error(st.session_state["ca_submit_error"])


# EXPLAIN: Final submit: validate everything, call recommend() and store the result.
def _run_inference(bundle) -> None:
    st.session_state["ca_submit_error"] = None
    with st.spinner("Finding fields to explore…"):
        try:
            result = recommend(dict(st.session_state["ca_draft"]), bundle)
        except ValueError as exc:
            st.session_state["ca_submit_pending"] = False
            st.session_state["ca_submit_error"] = f"We could not use your profile: {exc} Please check your answers and try again."
            st.rerun()
        except Exception:  # noqa: BLE001 - students never see tracebacks
            st.session_state["ca_submit_pending"] = False
            st.session_state["ca_submit_error"] = "Something went wrong while finding suggestions. Your answers are saved; please try again."
            st.rerun()
    st.session_state["ca_result"] = result
    st.session_state["ca_submit_pending"] = False
    nav.go("suggestions")


# EXPLAIN: Right-hand panel: what happens next, progress, scope notice and privacy note.
def _side_panel(bundle, step: int = 1) -> None:
    import html
    with st.container(key="sidepanel"):
        st.subheader("What happens next?")
        rows = [("tune", "Rate your skills with everyday examples."), ("heart", "Choose what you enjoy."), ("work", "Explore three career suggestions.")]
        st.html("".join(f'<div class="cc-next"><span class="cc-next-ico"><span class="cc-ico cc-ico-{i}" aria-hidden="true"></span></span><span>{t}</span></div>'
                        for i, t in rows))
        items = "".join(f'<li class="{"is-current" if i == step else "is-done" if i < step else ""}"><span class="dot">{"&#10003;" if i < step else i}</span>{name}'
                        f'<span class="cc-sr">{" (current step)" if i == step else ""}</span></li>' for i, name in enumerate(STEPS, start=1))
        st.html(f'<ol class="cc-journey" aria-label="Your steps">{items}</ol>')
        st.html(f'<span class="cc-badge">Educational prototype · {html.escape(UI.provenance_label(bundle))}</span>')
        UI.scope_notice()
        st.caption("Your answers are kept only in this browser, never on a server. Reset profile removes them.")


# EXPLAIN: Draw the assessment page for the current step.
def render() -> None:
    bundle, error = nav.get_bundle()
    UI.hero("Find a direction that feels right.", "Start with your subjects, skills and interests.")
    if bundle is None:
        with st.container(key="card"):
            UI.unavailable(error)
        return
    step = st.session_state["ca_step"]
    schema = S.load_schema()
    with st.container(key="card"):
        left, right = st.columns([2.2, 1], gap="large")
        with left:
            if st.session_state["ca_result"] is not None and not nav.draft_matches_result():
                st.warning("Profile changed — update suggestions to refresh your shortlist.", icon=":material/sync_problem:")
            _step_label(step)
            if step == 1:
                _step1(schema)
            elif step == 2:
                _step2(schema)
            else:
                _step3(schema, bundle)
        with right:
            _side_panel(bundle, step)
    if st.session_state["ca_submit_pending"]:
        _run_inference(bundle)
    with st.expander("Try a sample profile"):
        st.caption("Samples only fill in the form. They illustrate behavior and are not guaranteed outcomes.")
        cols = st.columns(len(SAMPLES))
        for col, (name, sample) in zip(cols, SAMPLES.items()):
            col.button(name, on_click=_load_sample, args=(sample,), width="stretch", key=f"sample_{name}")
    if st.session_state["ca_confirm_reset"]:
        with st.container(border=True):
            st.write("Reset will clear your profile and your current suggestions. Continue?")
            c1, c2, _ = st.columns([1, 1, 3])
            c1.button("Yes, reset", on_click=_do_reset, key="reset_yes")
            c2.button("Keep my profile", on_click=_cancel_reset, key="reset_no")
    else:
        st.button("Reset profile", on_click=_ask_reset, type="tertiary", icon=":material/restart_alt:", key="reset_btn")
