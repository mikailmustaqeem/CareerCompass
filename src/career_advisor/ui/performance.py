"""Model performance: an evidence dashboard built only from saved artifacts."""
from __future__ import annotations

import altair as alt
import pandas as pd
import streamlit as st

from . import components as UI
from . import nav

ORDER = ["Decision Tree", "Random Forest", "KNN", "Logistic Regression", "Dummy baseline"]


# EXPLAIN: Format a metric as a percentage or number.
def _fmt(v, pct: bool = True) -> str:
    if v is None:
        return "Unavailable"
    return f"{v * 100:.1f}%" if pct else f"{v:.3f}"


# EXPLAIN: One headline metric tile.
def _metric_card(col, label: str, value: str, caption: str) -> None:
    with col, st.container(border=True):
        st.caption(label)
        st.html(f'<div class="cc-num">{value}</div>')
        st.caption(caption)


# EXPLAIN: Headline results: accuracy, macro-F1, top-3 and the baseline.
def _overview(m: dict) -> None:
    win = m["winner"]
    h = m["holdout"].get(win, {})
    n = m["split"].get("test_size")
    cap = f"Held-out test partition · n = {n}" if n else "Held-out test partition"
    cols = st.columns(4)
    _metric_card(cols[0], "Selected model", win, "Chosen by cross-validation")
    _metric_card(cols[1], "Holdout accuracy", _fmt(h.get("accuracy")), cap)
    _metric_card(cols[2], "Holdout macro-F1", _fmt(h.get("f1_macro")), cap)
    _metric_card(cols[3], "Holdout top-three accuracy", _fmt(h.get("top3_accuracy")), cap)
    st.header("Cross-validation comparison")
    rows = []
    for name in ORDER:
        cv = m["cv"].get(name)
        if cv:
            rows.append({"Model": name + (" (selected)" if name == win else ""), "mean": cv["cv_f1_macro_mean"], "std": cv["cv_f1_macro_std"],
                         "selected": "Selected by CV" if name == win else "Other"})
    df = pd.DataFrame(rows)
    df["lo"], df["hi"] = (df["mean"] - df["std"]).clip(lower=0), df["mean"] + df["std"]
    base = alt.Chart(df).encode(y=alt.Y("Model:N", sort=None, axis=alt.Axis(labelLimit=220, title=None)))
    bars = base.mark_bar().encode(x=alt.X("mean:Q", scale=alt.Scale(domain=[0, 1]), title="CV macro-F1 (mean, with ± 1 std)"),
                                  color=alt.Color("selected:N", scale=alt.Scale(domain=["Selected by CV", "Other"], range=["#5853F8", "#B9BCC8"]), legend=alt.Legend(title=None)),
                                  tooltip=["Model", alt.Tooltip("mean:Q", format=".3f"), alt.Tooltip("std:Q", format=".3f")])
    err = base.mark_rule(color="#111827").encode(x="lo:Q", x2="hi:Q")
    st.altair_chart(bars + err, width="stretch")
    st.caption("Error bars show the standard deviation across the 5 cross-validation folds. This is fold variability, not a confidence interval. "
               "The cross-validation score for the dummy baseline is the reference point for chance-level behaviour.")
    st.header("Comparison table")
    table = []
    for name in ORDER:
        if name in m["cv"] and name in m["holdout"]:
            hh = m["holdout"][name]
            table.append({"Model": name, "CV macro-F1": round(m["cv"][name]["cv_f1_macro_mean"], 3), "Holdout accuracy": round(hh["accuracy"], 3),
                          "Holdout macro-F1": round(hh["f1_macro"], 3), "Top-three accuracy": round(hh["top3_accuracy"], 3)})
    st.dataframe(table, hide_index=True, width="stretch")
    st.caption("Rows are in a fixed order. The winner was chosen on cross-validation only; holdout columns are descriptive.")


# EXPLAIN: Which careers the model mixes up (confusion matrix).
def _errors(m: dict) -> None:
    cm = m["confusion_matrix"]
    labels = cm["labels"]
    mode = st.radio("Matrix view", ["Counts", "Row-normalized (%)"], horizontal=True)
    norm = mode.startswith("Row")
    mat = cm["row_normalized"] if norm else cm["raw"]
    rows = [{"Actual": labels[i], "Predicted": labels[j], "value": (mat[i][j] * 100 if norm else mat[i][j]),
             "text": (f"{mat[i][j] * 100:.0f}%" if norm else str(int(mat[i][j])))} for i in range(len(labels)) for j in range(len(labels))]
    df = pd.DataFrame(rows)
    base = alt.Chart(df).encode(x=alt.X("Predicted:N", sort=labels, axis=alt.Axis(labelAngle=-40, labelLimit=170, title="Predicted career")),
                                y=alt.Y("Actual:N", sort=labels, axis=alt.Axis(labelLimit=170, title="Actual career")))
    heat = base.mark_rect().encode(color=alt.Color("value:Q", scale=alt.Scale(scheme="blues"), legend=None), tooltip=["Actual", "Predicted", "text"])
    txt = base.mark_text(fontSize=11).encode(text="text:N", color=alt.condition(alt.datum.value > (50 if norm else max(df["value"]) / 2), alt.value("white"), alt.value("#111827")))
    st.altair_chart((heat + txt).properties(height=480), width="stretch")
    st.caption(f"Rows are actual careers and columns are predicted careers for the {m['winner']} on the held-out partition. "
               "A diagonal cell is a correct prediction; off-diagonal cells are mix-ups.")
    off = [(cm["raw"][i][j], labels[i], labels[j]) for i in range(len(labels)) for j in range(len(labels)) if i != j]
    top = max(off)
    if top[0] > 0:
        st.write(f"The most frequent mix-up in this run: **{top[1]}** predicted as **{top[2]}** ({top[0]} holdout profiles).")
    st.header("Per-class results")
    pc = pd.DataFrame(m["holdout"][m["winner"]]["per_class"]).T.rename_axis("Career").reset_index()
    pc.columns = ["Career", "Precision", "Recall", "F1", "Support"]
    st.dataframe(pc.round(3), hide_index=True, width="stretch")


# EXPLAIN: Method details: models compared and settings.
def _details(m: dict, bundle) -> None:
    a, s = m["cleaning_audit"], m["split"]
    st.header("Data and run details")
    c = st.columns(4)
    c[0].metric("Raw rows", a["rows_input"])
    c[1].metric("Clean rows", a["rows_clean"])
    c[2].metric("Training rows", s["train_size"])
    c[3].metric("Test rows", s["test_size"])
    st.write(f"**Source:** {m['dataset_source']} · **Split seed:** {s['random_state']} · **CV:** 5 stratified folds · **Run:** {m['run_id']}")
    st.write(f"Missing cells: {a['missing_cells_total']} ({a['missing_cell_rate']:.2%} of feature cells). "
             f"Duplicates removed: {a['exact_duplicates_removed']}. Conflicting rows removed: {a['conflicting_rows_removed']}.")
    dist = pd.DataFrame({"Career": list(a["class_counts"]), "Rows": list(a["class_counts"].values())})
    st.altair_chart(alt.Chart(dist).mark_bar(color="#5853F8").encode(x=alt.X("Rows:Q", title="Rows after cleaning"),
                    y=alt.Y("Career:N", sort="-x", axis=alt.Axis(labelLimit=240, title=None))), width="stretch")
    with st.expander("Missing values by feature"):
        st.dataframe(pd.Series(a["missing_cells_by_column"], name="Missing cells").rename_axis("Feature").reset_index(), hide_index=True, width="stretch")
    with st.expander("Technical details: parameters, hashes, versions"):
        st.json({"selected_parameters": bundle.metadata["selected_params"], "all_best_parameters": {k: v["best_params"] for k, v in m["cv"].items()},
                 "dataset_sha256": m["dataset_sha256"], "package_versions": bundle.metadata["package_versions"], "trained_at": m["trained_at"]})


# EXPLAIN: Draw the Model performance page (not linked in the app; opens directly at /performance).
def render() -> None:
    bundle, error = nav.get_bundle()
    UI.header(None, "How the models were evaluated",
              "Evaluation measures how well each model agrees with held-out labels from the recorded data source.")
    if bundle is None:
        UI.unavailable(error)
        return
    m = bundle.metrics
    if m["dataset_source"] == "synthetic":
        st.warning("**Synthetic demo data.** These results show how well the models reproduce synthetic labels, not whether they can find a real student’s ideal career.",
                   icon=":material/science:")
    else:
        st.info("Real dataset · see the About page for its stated source and limitations. Results do not by themselves validate career advice.")
    st.caption(f"Run {m['run_id']} · the same run used for suggestions.")
    t1, t2, t3 = st.tabs(["Overview", "Error analysis", "Data & run details"])
    with t1:
        _overview(m)
    with t2:
        _errors(m)
    with t3:
        _details(m, bundle)
