"""About the project."""
from __future__ import annotations

import streamlit as st

from .. import schema as S
from . import components as UI
from . import nav

REFS = [("scikit-learn: common pitfalls", "https://scikit-learn.org/stable/common_pitfalls.html"),
        ("scikit-learn: pipelines and composite estimators", "https://scikit-learn.org/stable/modules/compose.html"),
        ("scikit-learn: grid search", "https://scikit-learn.org/stable/modules/grid_search.html"),
        ("scikit-learn: model persistence", "https://scikit-learn.org/stable/model_persistence.html"),
        ("Streamlit: st.cache_resource", "https://docs.streamlit.io/develop/api-reference/caching-and-state/st.cache_resource")]
TEAM = [("Data preparation", "Synthetic data generator, schema, cleaning and the data card."),
        ("Model development", "Preprocessing pipelines, cross-validated model comparison and the saved model."),
        ("Application experience", "The Streamlit interface, results and career explorer."),
        ("Evaluation & documentation", "Evaluation, tests, the project report and the presentation.")]


# EXPLAIN: About-page section: data source, size, accuracy caveat and scope notice.
def _dataset(bundle) -> None:
    st.header("Dataset and scope")
    if bundle is None:
        st.info("Dataset details are unavailable until the model files exist.")
        return
    m = bundle.metrics
    if m["dataset_source"] == "synthetic":
        st.write("This demonstration uses generated student profiles with labels assigned by documented scoring rules and noise. "
                 "The model learns those assumptions. Its test results show how well it reproduces synthetic labels, not whether it can "
                 "determine a real student's ideal career.")
    else:
        p = m["provenance"]
        st.write(f"**Source:** {p.get('source_url_or_collection_method', 'unknown')}  \n**Population:** {p.get('population', 'unknown')}  \n"
                 f"**What the labels mean:** {p.get('label_meaning', 'unknown')}  \n**Limitations:** {p.get('limitations', 'unknown')}")
        st.caption("These statements come from the provenance file supplied with the data. They do not by themselves validate the advice.")
    with st.container(border=True):
        st.subheader("How to read the accuracy figure")
        st.write("The held-out accuracy is high because the synthetic labels follow clear scoring rules with low random noise, so the task is relatively easy. "
                 "An earlier version with more noise scored about 62%. In development checks, adding more label noise lowered accuracy to roughly 65% and then 42%, "
                 "and labels shuffled at random scored about chance. The figure shows how well the model recovers the generator's rules, not how well it would advise real students.")
    UI.scope_notice()
    c = st.columns(4)
    c[0].metric("Source", m["dataset_source"].capitalize())
    c[1].metric("Records after cleaning", m["cleaning_audit"]["rows_clean"])
    c[2].metric("Profile inputs", len(S.feature_columns()))
    c[3].metric("Run date", m["trained_at"][:10])


# EXPLAIN: Draw the About page: purpose, how it works, dataset, models and limitations.
def render() -> None:
    bundle, _ = nav.get_bundle()
    UI.header(None, "A clearer starting point for career exploration.")
    st.write("Career Compass is a student machine learning project that turns an academic, skills and interests profile into three career fields "
             "to explore. It combines a trained classifier with descriptions and learning ideas for a fixed catalog of careers.")
    chips = ["Python project", "4 team members", f"{len(S.career_names())} career fields"]
    if len(S.feature_columns()) == 15:
        chips.append("15 profile inputs")
    UI.chips(chips)

    st.header("How it works")
    steps = [("Build your profile", "Enter subject scores, self-rated skills and work preferences."),
             ("Prepare the inputs", "The saved preprocessing pipeline transforms the profile into the format used during training."),
             ("Rank career categories", "The selected classifier generates model scores for the ten catalog fields."),
             ("Explore your options", "Review three suggestions, career descriptions and practical learning ideas.")]
    for row in (steps[:2], steps[2:]):
        cols = st.columns(2)
        for col, (title, text) in zip(cols, row):
            with col, st.container(border=True):
                n = steps.index((title, text)) + 1
                st.subheader(f"{n}. {title}")
                st.write(text)
    st.caption("The app does not learn from your submission or retrain.")

    _dataset(bundle)

    st.header("Models and evaluation")
    cols = st.columns(4)
    for col, (n, t) in zip(cols, [("Decision Tree", "Learns branching rules from the training examples."),
                                  ("Random Forest", "Combines multiple decision trees to produce predictions."),
                                  ("KNN", "Uses nearby examples in the transformed feature space."),
                                  ("Logistic Regression", "Weighs each input with a learned coefficient to score every career.")]):
        with col, st.container(border=True):
            st.subheader(n)
            st.write(t)
    st.write("Models are compared using cross-validation on the training partition. The winner is selected using macro-F1, then evaluated on a separate held-out partition.")

    st.header("What the scores mean")
    st.write("Scores describe the classifier's output across the catalog categories. They are uncalibrated and should not be read as probabilities of success, "
             "employment or personal suitability. Several careers can be worth exploring, even when they are absent from the shortlist.")

    st.header("Responsible use and privacy")
    st.write("- **Guidance:** Use suggestions as a starting point alongside reflection, research and advice from qualified people.")
    st.write("- **Coverage:** The catalog includes ten fields and cannot represent every possible career.")
    st.write("- **Privacy:** The app does not save your submitted profile to server files by default. Your current profile remains in this browser session until you reset it.")

    st.header("Team contributions")
    cols = st.columns(4)
    for col, (t, d) in zip(cols, TEAM):
        with col, st.container(border=True):
            st.subheader(t)
            st.write(d)

    st.header("Technical details and references")
    with st.expander("Input schema"):
        st.dataframe([{"Field": f, "Label": S.field_label(f)} for f in S.feature_columns()], hide_index=True, width="stretch")
    with st.expander("Training and selection"):
        st.write("80/20 stratified split, 5-fold cross-validation, macro-F1 selection with a simplicity tie-break, and a dummy baseline for reference. "
                 "The preprocessing is fitted only on training folds.")
        if bundle:
            st.write(bundle.metrics["selection_rule"])
    with st.expander("Dataset assumptions"):
        p = S.ROOT / "DATA_CARD.md"
        st.markdown(p.read_text(encoding="utf-8") if p.exists() else "Data card not found.")
    with st.expander("Model card"):
        p = S.ROOT / "MODEL_CARD.md"
        st.markdown(p.read_text(encoding="utf-8") if p.exists() else "Model card not found.")
    with st.expander("Run information"):
        if bundle:
            st.json({"run_id": bundle.run_id, "model": bundle.metadata["model_name"], "package_versions": bundle.metadata["package_versions"]})
    with st.expander("Software references"):
        for label, url in REFS:
            st.markdown(f"- [{label}]({url})")
    st.button("Start your assessment", on_click=nav.go, args=("assessment",), key="about_start")
