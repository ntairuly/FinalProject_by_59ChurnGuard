"""ChurnGuard - customer churn prediction web app.

Run locally:

    streamlit run app.py

The app loads the fitted Decision Tree pipeline from artifacts/ and never
retrains the model. See README.md for deployment and demo instructions.
"""

from __future__ import annotations

import json
import sys
from base64 import b64encode
from pathlib import Path
from textwrap import dedent

import altair as alt
import joblib
import pandas as pd
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from churn_pipeline import RAW_FEATURES  # noqa: E402

MODEL_PATH = BASE_DIR / "artifacts" / "churn_model.joblib"
METADATA_PATH = BASE_DIR / "artifacts" / "metadata.json"
CSS_PATH = BASE_DIR / "styles.css"
CHART_FONT = "system-ui, Segoe UI, sans-serif"

st.set_page_config(
    page_title="ChurnGuard | Customer Churn Predictor",
    page_icon="📡",
    layout="wide",
    initial_sidebar_state="collapsed",
)


@st.cache_resource(show_spinner=False)
def load_model():
    return joblib.load(MODEL_PATH)


def load_metadata() -> dict:
    return json.loads(METADATA_PATH.read_text(encoding="utf-8"))


def load_css() -> str:
    return CSS_PATH.read_text(encoding="utf-8")


try:
    MODEL = load_model()
    META = load_metadata()
    CSS = load_css()
except Exception as exc:  # pragma: no cover - shown only for broken artifacts
    st.error(
        "ChurnGuard could not load its saved model. Make sure `artifacts/` "
        "contains `churn_model.joblib` and `metadata.json`."
    )
    st.caption(f"Technical detail: {exc}")
    st.stop()

st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)

DEFAULT_PROFILE = {
    "Call Failure": 4,
    "Complains": False,
    "Subscription Length": 33,
    "Charge Amount": 1,
    "Seconds of Use": 4200,
    "Frequency of use": 65,
    "Frequency of SMS": 35,
    "Distinct Called Numbers": 22,
    "Age Group": 3,
    "Tariff Plan": 0,
    "Status": 0,
    "Customer Value": 420.0,
}

AGE_GROUP_LABELS = {
    1: "Group 1 · youngest",
    2: "Group 2",
    3: "Group 3",
    4: "Group 4",
    5: "Group 5 · oldest",
}
TARIFF_LABELS = {0: "Pay-as-you-go", 1: "Contractual"}
STATUS_LABELS = {0: "Active", 1: "Inactive"}

if "prediction_history" not in st.session_state:
    st.session_state["prediction_history"] = []
for feature_name in RAW_FEATURES:
    if feature_name not in st.session_state:
        st.session_state[feature_name] = DEFAULT_PROFILE[feature_name]


def html(markup: str) -> None:
    """Render trusted, app-authored markup without Markdown parsing."""

    st.html(dedent(markup).strip())


ICON_PATHS = {
    "dataset": '<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 4 16 4 16 0V5M4 12c0 4 16 4 16 0"/>',
    "clean": '<path d="M4 6h16M4 12h9M4 18h5m5-1 3 3 5-6"/>',
    "split": '<path d="M5 12h14m-5-5 5 5-5 5M5 12v-6m0 6v6"/>',
    "tree": '<path d="M12 8v4m-6 4v-4h12v4"/><rect x="9" y="2" width="6" height="6" rx="1"/><rect x="3" y="16" width="6" height="6" rx="1"/><rect x="15" y="16" width="6" height="6" rx="1"/>',
    "check": '<circle cx="12" cy="12" r="9"/><path d="m8 12 2.5 2.5L16 9"/>',
    "warning": '<path d="M10.3 4 2.7 18a1.5 1.5 0 0 0 1.3 2h16a1.5 1.5 0 0 0 1.3-2L13.7 4a2 2 0 0 0-3.4 0ZM12 9v4m0 3h.01"/>',
    "pulse": '<path d="M3 12h4l3-7 4 14 3-7h4"/>',
}


def icon(name: str, color: str = "#103D3A") -> str:
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" '
        f'stroke="{color}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">'
        f'{ICON_PATHS[name]}</svg>'
    )
    return f'<img class="cg-icon" alt="" src="data:image/svg+xml;base64,{b64encode(svg.encode()).decode()}">'



def apply_profile(profile: dict) -> None:
    """Load form values without changing submitted predictions."""

    for feature_name in RAW_FEATURES:
        value = profile[feature_name]
        if feature_name == "Complains":
            value = bool(value)
        elif feature_name == "Customer Value":
            value = float(value)
        else:
            value = int(value)
        st.session_state[feature_name] = value


def reset_profile() -> None:
    apply_profile(DEFAULT_PROFILE)
    st.session_state["prediction_history"] = []
    st.session_state["loaded_preset"] = None
    st.session_state["what_if_loaded"] = False


def load_preset(name: str) -> None:
    apply_profile(META["examples"][name])
    st.session_state["loaded_preset"] = name
    st.session_state["what_if_loaded"] = False


def load_complaint_scenario() -> None:
    profile = st.session_state["prediction_history"][-1]["profile"].copy()
    profile["Complains"] = 1 - profile["Complains"]
    apply_profile(profile)
    st.session_state["loaded_preset"] = None
    st.session_state["what_if_loaded"] = True


def collect_profile() -> dict:
    profile = {feature_name: st.session_state[feature_name] for feature_name in RAW_FEATURES}
    profile["Complains"] = int(bool(profile["Complains"]))
    profile["Customer Value"] = float(profile["Customer Value"])
    for feature_name in RAW_FEATURES:
        if feature_name not in {"Complains", "Customer Value"}:
            profile[feature_name] = int(profile[feature_name])
    return profile


def predict(profile: dict) -> None:
    """Score one customer with the saved pipeline (no fitting happens here)."""

    frame = pd.DataFrame([profile], columns=RAW_FEATURES)
    result = {"prediction": int(MODEL.predict(frame)[0]), "profile": profile.copy()}
    st.session_state["prediction_history"] = [
        *st.session_state["prediction_history"][-1:], result
    ]


def render_topbar() -> None:
    # Keep the existing inline shield, which the HTML sanitizer strips.
    markup = """
        <div class="cg-topbar">
          <div class="cg-brand">
            <span class="cg-logo" aria-hidden="true">
              <svg viewBox="0 0 24 24" width="22" height="22" fill="none"
                   stroke="currentColor" stroke-width="1.8"
                   stroke-linecap="round" stroke-linejoin="round">
                <path d="M12 3 4.7 5.9v5.2c0 4.4 3.1 7.5 7.3 9.1 4.2-1.6 7.3-4.7 7.3-9.1V5.9L12 3Z"/>
                <path d="m8.7 11.9 2.2 2.2 4.5-4.8"/>
              </svg>
            </span>
            <span class="cg-brand-name">ChurnGuard</span>
          </div>
        </div>
        """
    st.markdown(dedent(markup).strip(), unsafe_allow_html=True)


CLASS_LABELS = {0: "Likely to stay", 1: "Likely to leave"}
FIELD_LABELS = {
    "Complains": "Complaint filed?",
    "Status": "Customer status",
    "Call Failure": "Failed calls",
    "Frequency of use": "Calls",
    "Seconds of Use": "Call duration (seconds)",
    "Frequency of SMS": "Text messages",
    "Distinct Called Numbers": "Distinct numbers called",
    "Subscription Length": "Subscription (months)",
    "Charge Amount": "Charge level",
    "Age Group": "Age group",
    "Tariff Plan": "Tariff plan",
    "Customer Value": "Customer value",
}
CATEGORY_LABELS = {
    "Complains": {0: "No", 1: "Yes"},
    "Status": STATUS_LABELS,
    "Tariff Plan": TARIFF_LABELS,
    "Age Group": AGE_GROUP_LABELS,
}


def display_value(field: str, value: int | float) -> str:
    if field in CATEGORY_LABELS:
        return CATEGORY_LABELS[field][value]
    return f"{value:,.3f}".rstrip("0").rstrip(".") if field == "Customer Value" else f"{value:,}"


def submit_profile() -> None:
    profile = collect_profile()
    preset = st.session_state.get("loaded_preset")
    if preset and profile != META["examples"][preset]:
        st.session_state["loaded_preset"] = None
    st.session_state["what_if_loaded"] = False
    predict(profile)


def comparison_table(fields: list[str], old: dict, new: dict) -> str:
    rows = "".join(
        f'<tr><th scope="row">{FIELD_LABELS[field]}</th>'
        f'<td>{display_value(field, old[field])}</td><td>{display_value(field, new[field])}</td></tr>'
        for field in fields
    )
    return (
        '<div class="cg-table-wrap"><table class="cg-table"><thead><tr>'
        '<th scope="col">Feature</th><th scope="col">Previous</th><th scope="col">Current</th>'
        f'</tr></thead><tbody>{rows}</tbody></table></div>'
    )


def render_comparison(previous: dict, current: dict) -> None:
    old, new = previous["profile"], current["profile"]
    changed = [field for field in FIELD_LABELS if old[field] != new[field]]
    count = len(changed)
    if not changed:
        details = "<p>No inputs changed.</p>"
    elif count == 1:
        field = changed[0]
        details = (
            f"<p><strong>{FIELD_LABELS[field]}</strong> "
            f"{display_value(field, old[field])} → {display_value(field, new[field])}</p>"
        )
        if field == "Complains" and previous["prediction"] == current["prediction"]:
            details += '<p class="cg-note">The prediction stayed the same. Other customer characteristics also matter.</p>'
    else:
        preview_limit = 3
        details = comparison_table(changed[:preview_limit], old, new)
        if count > preview_limit:
            remaining = count - preview_limit
            suffix = "change" if remaining == 1 else "changes"
            details += (
                f'<details class="cg-disclosure cg-all-changes"><summary>'
                f'View {remaining} more {suffix}</summary>'
                f'{comparison_table(changed[preview_limit:], old, new)}</details>'
            )
    previous_tone = "cg-risk" if previous["prediction"] else "cg-stay"
    current_tone = "cg-risk" if current["prediction"] else "cg-stay"
    html(
        f"""
        <section class="cg-card cg-comparison">
          <div class="cg-comparison-heading"><h2>Prediction comparison</h2>
            <span>{count} of {len(RAW_FEATURES)} inputs changed</span></div>
          <div class="cg-comparison-pair">
            <div class="{previous_tone}">Previous<strong>{CLASS_LABELS[previous['prediction']]}</strong></div>
            <span aria-hidden="true">→</span>
            <div class="{current_tone}">Current<strong>{CLASS_LABELS[current['prediction']]}</strong></div>
          </div>
          {details}
        </section>
        """
    )


def render_feature_details(profile: dict) -> None:
    engineer = MODEL.named_steps["features"]
    inputs = pd.DataFrame([profile], columns=RAW_FEATURES)
    derived = engineer.transform(inputs).iloc[0]
    failures, calls = profile["Call Failure"], profile["Frequency of use"]
    rate = derived["Failure Rate"]
    threshold = engineer.high_failure_threshold_
    rate_detail = (
        f"{failures} ÷ {calls} = {rate:.3f}" if calls
        else f"{rate:.3f} by rule: {failures} failures and 0 calls (no division)."
    )
    high = bool(derived["High Failure"])
    high_detail = f"{failures} {'>' if high else '≤'} {threshold:g} → {'Yes (1)' if high else 'No (0)'}"
    html(
        f"""
        <details class="cg-disclosure cg-feature-details">
          <summary>How the model uses 12 inputs</summary>
          <p>The fitted pipeline adds two features before applying power transformations.
            The 12 submitted inputs become 14 model features.</p>
          <dl>
            <dt>Failure Rate</dt><dd>{rate_detail}</dd>
            <dt>High Failure</dt><dd>{high_detail}. Yes only when failures exceed the training median.</dd>
          </dl>
        </details>
        """
    )


def render_result(history: list[dict]) -> None:
    if not history:
        html(
            f"""
            <section class="cg-card cg-empty">
              <span class="cg-result-icon">{icon("pulse")}</span>
              <h2>Ready for a prediction</h2>
              <p>Load a profile or edit the inputs, then click Predict.</p>
            </section>
            """
        )
        return

    current = history[-1]
    profile = current["profile"]
    churn = current["prediction"] == 1
    suggestion = (
        "Consider a service review to understand their concerns."
        if churn else "Continue routine service and monitor for changes."
    )
    summary = (
        f"{STATUS_LABELS[profile['Status']]} · {profile['Subscription Length']} months · "
        f"{profile['Frequency of use']:,} calls · "
        f"{'Complaint filed' if profile['Complains'] else 'No complaint'}"
    )
    html(
        f"""
        <section class="cg-result {'cg-risk' if churn else 'cg-stay'}" aria-live="polite">
          <span class="cg-result-icon">{icon("warning", "#873a23") if churn else icon("check")}</span>
          <div>
            <span class="cg-result-label">Last submitted prediction</span>
            <h2>{CLASS_LABELS[current['prediction']]}</h2>
            <p>{suggestion}</p>
            <p class="cg-submitted-profile">{summary}</p>
          </div>
        </section>
        """
    )
    transition = "Yes → No" if profile["Complains"] else "No → Yes"
    with st.container(key="complaint_scenario", gap="xxsmall"):
        st.button(f"What if · Complaint filed? {transition}", key="what_if",
                  icon=":material/swap_horiz:", on_click=load_complaint_scenario, width="stretch")
        html('<p class="cg-note">Uses the last submitted profile. Replaces unsaved edits. Click Predict to compare.</p>')
    if len(history) == 2:
        render_comparison(history[0], current)
    render_feature_details(profile)


def render_predictor() -> None:
    html('<h1 class="cg-title">Check a customer’s churn risk</h1>')
    inputs, output = st.columns([1.12, 1])
    with inputs, st.container(key="input_card", gap="small"):
        with st.container(key="presets"):
            a, b, reset = st.columns([2, 2, 0.85], gap="small")
            for column, key, title in (
                (a, "low", "Customer A — Active subscriber"),
                (b, "high", "Customer B — Low-usage subscriber"),
            ):
                profile = META["examples"][key]
                complaint = "Complaint filed" if profile["Complains"] else "No complaint"
                caption = f"{profile['Subscription Length']} mo · {profile['Frequency of use']} calls · {complaint}"
                selected = st.session_state.get("loaded_preset") == key
                marker = " · Loaded" if selected else ""
                column.button(
                    f"**{title}**\n\n{caption}{marker}", key=f"preset_{key}",
                    icon=":material/person:", type="primary" if selected else "secondary",
                    on_click=load_preset, args=(key,), width="stretch",
                )
            reset.button("Reset", key="btn_reset", on_click=reset_profile, width="stretch")

        if st.session_state.get("what_if_loaded"):
            html('<p class="cg-what-if-loaded" role="status">Complaint scenario loaded from the last submission. Click Predict to test it.</p>')

        with st.form("profile_form", border=False, enter_to_submit=False):
            with st.container(key="visible_inputs", gap="small"):
                service, usage = st.columns(2)
                with service:
                    st.toggle(FIELD_LABELS["Complains"], key="Complains")
                    st.selectbox(FIELD_LABELS["Status"], [0, 1], format_func=STATUS_LABELS.get, key="Status")
                    st.number_input(FIELD_LABELS["Subscription Length"], 3, 47, step=1, key="Subscription Length")
                with usage:
                    st.number_input(FIELD_LABELS["Call Failure"], 0, 36, step=1, key="Call Failure")
                    st.number_input(FIELD_LABELS["Frequency of use"], 0, 255, step=1, key="Frequency of use")
                    st.number_input(FIELD_LABELS["Seconds of Use"], 0, 17090, step=1, key="Seconds of Use")

            with st.expander("Additional inputs (6)"):
                customer, details = st.columns(2)
                with customer:
                    st.selectbox(FIELD_LABELS["Age Group"], [1, 2, 3, 4, 5], format_func=AGE_GROUP_LABELS.get, key="Age Group")
                    st.selectbox(FIELD_LABELS["Tariff Plan"], [0, 1], format_func=TARIFF_LABELS.get, key="Tariff Plan")
                    st.number_input(FIELD_LABELS["Charge Amount"], 0, 10, step=1, key="Charge Amount")
                with details:
                    st.number_input(FIELD_LABELS["Frequency of SMS"], 0, 522, step=1, key="Frequency of SMS")
                    st.number_input(FIELD_LABELS["Distinct Called Numbers"], 0, 97, step=1, key="Distinct Called Numbers")
                    st.number_input(FIELD_LABELS["Customer Value"], 0.0, 2500.0, step=1.0, format="%.3f", key="Customer Value")

            st.form_submit_button("Predict", type="primary", width="stretch", on_click=submit_profile)

    with output, st.container(gap="small"):
        render_result(st.session_state["prediction_history"])


def make_importance_chart() -> alt.Chart:
    importance = pd.DataFrame(META["feature_importance"]).nlargest(5, "importance")
    importance["feature"] = importance["feature"].replace({"Complains": "Complaints"})
    base = alt.Chart(importance).encode(
        x=alt.X("importance:Q", title=None, scale=alt.Scale(domain=[0, 0.36]),
                axis=alt.Axis(format=".0%", tickCount=4)),
        y=alt.Y("feature:N", title=None, sort="-x", axis=alt.Axis(labelLimit=185)),
        tooltip=[alt.Tooltip("feature:N"), alt.Tooltip("importance:Q", format=".2%")],
    )
    bars = base.mark_bar(cornerRadiusEnd=4, size=15).encode(
        color=alt.when(alt.datum.feature == "Complaints")
        .then(alt.value("#08766f")).otherwise(alt.value("#80b5ae")),
    )
    labels = base.mark_text(align="left", dx=5, color="#123039", fontSize=15).encode(
        text=alt.Text("importance:Q", format=".1%"),
    )
    return (
        (bars + labels).properties(height=129, background="transparent")
        .configure_view(strokeWidth=0)
        .configure_axis(labelFont=CHART_FONT, labelFontSize=15, labelColor="#526570",
                        domain=False, ticks=False, grid=False)
    )


METRICS = {"Accuracy": "accuracy", "Precision": "precision", "Recall": "recall", "F1-score": "f1"}


def make_comparison_chart(metric: str) -> alt.Chart:
    key = METRICS[metric]
    data = pd.DataFrame(META["comparison"])
    selected = META["model"]["name"]
    data["label"] = data["model"].replace({selected: f"{selected} (selected)"})
    number_format = ".3f" if key == "f1" else ".1%"
    base = alt.Chart(data).encode(
        x=alt.X(f"{key}:Q", title=None, scale=alt.Scale(domain=[0, 1]),
                axis=alt.Axis(format=".1f" if key == "f1" else ".0%", values=[0, 0.5, 1])),
        y=alt.Y("label:N", title=None, sort="-x", axis=alt.Axis(labelLimit=183)),
        tooltip=[alt.Tooltip("model:N", title="Model"),
                 alt.Tooltip(f"{key}:Q", title=metric, format=number_format)],
    )
    bars = base.mark_bar(cornerRadiusEnd=4, size=17).encode(
        color=alt.when(alt.datum.model == selected)
        .then(alt.value("#103d3a")).otherwise(alt.value("#526570")),
    )
    best_value = float(data[key].max())
    values = base.mark_text(align="left", dx=5, fontSize=14).encode(
        text=alt.Text(f"{key}:Q", format=number_format),
        color=alt.when(alt.datum[key] == best_value)
        .then(alt.value("#08635a")).otherwise(alt.value("#526570")),
    )
    return (
        (bars + values).properties(
            height=92, background="transparent",
            padding={"left": 2, "right": 48, "top": 2, "bottom": 2},
        )
        .configure_view(strokeWidth=0)
        .configure_axis(labelFont=CHART_FONT, labelFontSize=14, labelColor="#526570",
                        domain=False, ticks=False, grid=False)
    )


def hero_metric_html(cm: dict, metric: str) -> str:
    if metric == "Precision":
        right, wrong = cm["tp"], cm["fp"]
        caption, right_label, wrong_label = "Churn flags that were correct", "correct flags", "false alarms"
    elif metric == "Accuracy":
        right, wrong = cm["tn"] + cm["tp"], cm["fp"] + cm["fn"]
        caption, right_label, wrong_label = "Held-out records classified correctly", "correct", "incorrect"
    else:
        metric = "Recall"
        right, wrong = cm["tp"], cm["fn"]
        caption, right_label, wrong_label = "Actual churners identified", "detected", "missed"

    if metric == "Accuracy":
        graphic = (
            '<div class="cg-accuracy-track" aria-hidden="true"><div class="cg-accuracy-bar">'
            f'<span style="flex: {right}"></span><span style="flex: {wrong}"></span></div></div>'
        )
    else:
        dots = '<i class="cg-detected"></i>' * right + '<i class="cg-missed"></i>' * wrong
        graphic = f'<div class="cg-dots" aria-hidden="true">{dots}</div>'
    total = right + wrong
    return f"""
    <figure class="cg-recall">
      <figcaption>
        <strong>{right} / {total}</strong>
        <span>{caption}</span>
        <b>{right / total:.1%} {metric}</b>
      </figcaption>
      <div class="cg-recall-plot">
        {graphic}
        <div class="cg-dot-legend">
          <span><i class="cg-detected" aria-hidden="true"></i>{right} {right_label}</span>
          <span><i class="cg-missed" aria-hidden="true"></i>{wrong} {wrong_label}</span>
        </div>
      </div>
    </figure>
    """


def render_overview() -> None:
    model, data = META["model"], META["dataset"]
    test = model["test"]
    cm = test["confusion_matrix"]
    detected, missed = cm["tp"], cm["fn"]
    hero_metric = st.session_state.get("comparison_metric", "Recall")
    stages = [
        ("dataset", "UCI Iranian Churn dataset", f"{data['raw_rows']:,} raw records"),
        ("clean", f"{data['clean_rows']:,} cleaned records", f"{data['removed_duplicates']:,} duplicates removed"),
        ("split", "Stratified 80/20 split", f"{model['training_rows']:,} train · {model['test_rows']:,} test"),
        ("tree", model["name"], "Churn classification"),
    ]
    flow = "".join(
        f"<li>{icon(symbol)}<div><strong>{name}</strong><span>{detail}</span></div></li>"
        for symbol, name, detail in stages
    )
    metrics = [
        ("Test accuracy", f"{test['accuracy']:.1%}", "Correct across both classes"),
        ("Churn precision", f"{test['precision_churn']:.1%}",
         f"{detected} of {detected + cm['fp']} churn flags were correct"),
        ("Churn F1", f"{test['f1_churn']:.3f}", "Balances precision and recall"),
    ]
    stats = "".join(
        f'<div class="cg-metric"><strong>{value}</strong><div><b>{label}</b><small>{note}</small></div></div>'
        for label, value, note in metrics
    )
    no, yes = data["churn_by_complains"]
    html(
        f"""
        <section class="cg-hero">
          <div class="cg-hero-copy">
            <p class="cg-eyebrow">Telecom analytics · Machine learning</p>
            <h1 class="cg-title">Will this customer leave?</h1>
            <p>ChurnGuard predicts telecom customer churn using a Decision Tree, helping companies
              identify customers who may need retention support.</p>
          </div>
          {hero_metric_html(cm, hero_metric)}
        </section>
        <ol class="cg-flow" aria-label="Dataset to model">{flow}</ol>
        <div class="cg-metric-grid">{stats}</div>
        """
    )
    left, right = st.columns(2)
    with left, st.container(key="comparison_card", gap="xxsmall"):
        html("<h2>Model comparison</h2>")
        metric = st.segmented_control(
            "Comparison metric", list(METRICS), default="Recall",
            key="comparison_metric", label_visibility="collapsed", required=True,
        )
        st.altair_chart(make_comparison_chart(metric), theme=None, width="stretch")
        leader = max(META["comparison"], key=lambda row: row[METRICS[metric]])
        insight = (
            "The Decision Tree identified seven more churners than KNN."
            if metric == "Recall" else f"{leader['model']} leads on {metric.lower()}."
        )
        always_stay = (cm["tn"] + cm["fp"]) / model["test_rows"]
        html(
            f"""
            <p class="cg-note">{insight}</p>
            <p class="cg-note">Always predicting Stay gives <strong>{always_stay:.1%}</strong>
              accuracy but catches <strong>0 of {detected + missed}</strong> churners.</p>
            <details class="cg-disclosure">
              <summary>5-fold stratified cross-validation · Mean churn F1
                {model['cv_f1_mean']:.3f} ± {model['cv_f1_std']:.3f}</summary>
              <p>Mean and standard deviation across five training-set folds.
                The separate held-out churn F1 is {test['f1_churn']:.3f}.</p>
            </details>
            """
        )
    with right, st.container(key="importance_card", gap="xxsmall"):
        html("<h2>Top five features</h2>")
        st.altair_chart(make_importance_chart(), theme=None, width="stretch")
        html(
            f"""
            <p class="cg-note">Observed churn: <strong>{yes['churn_rate']:.1%}</strong> with a complaint
              vs <strong>{no['churn_rate']:.1%}</strong> without. Association only.</p>
            """
        )


def render_evaluation() -> None:
    model = META["model"]
    cm = model["test"]["confusion_matrix"]
    outcomes = [
        ("correct", cm["tn"] + cm["tp"], "correct"),
        ("fp", cm["fp"], "false positives"),
        ("fn", cm["fn"], "false negatives"),
    ]
    segments = "".join(
        f'<span class="cg-segment cg-{kind}" style="flex: {count}"></span>'
        for kind, count, _ in outcomes
    )
    legend = "".join(
        f'<li><i class="cg-segment cg-{kind}" aria-hidden="true"></i><strong>{count}</strong> {label}</li>'
        for kind, count, label in outcomes
    )
    html(
        f"""
        <h1 class="cg-title">Where does our model succeed and fail?</h1>
        <section class="cg-performance" aria-label="Held-out test results">
          <div class="cg-performance-label">{model['test_rows']} held-out test records</div>
          <div class="cg-performance-bar" aria-hidden="true">{segments}</div>
          <ul class="cg-performance-legend">{legend}</ul>
        </section>
        """
    )
    matrix, examples = st.columns([2, 3])
    with matrix, st.container(key="matrix_card", gap="xxsmall"):
        html("<h2>Confusion matrix</h2>")
        view = st.segmented_control(
            "Confusion matrix display", ["Counts", "Row percentages"], default="Counts",
            key="matrix_view", label_visibility="collapsed", required=True,
        )
        percentages = view == "Row percentages"
        stayed = cm["tn"] + cm["fp"]
        churned = cm["fn"] + cm["tp"]
        stayed_label = f"Stayed ({stayed})" if percentages else "Stayed"
        churned_label = f"Churned ({churned})" if percentages else "Churned"
        tn, fp = (f"{cm['tn'] / stayed:.1%}", f"{cm['fp'] / stayed:.1%}") if percentages else (cm["tn"], cm["fp"])
        fn, tp = (f"{cm['fn'] / churned:.1%}", f"{cm['tp'] / churned:.1%}") if percentages else (cm["fn"], cm["tp"])
        caption = '<caption>Percent of each actual class</caption>' if percentages else ""
        html(
            f"""
            <table class="cg-matrix">
              {caption}
              <thead><tr><th scope="col">Actual / Predicted</th>
                <th scope="col">Stay</th><th scope="col">Churn</th></tr></thead>
              <tbody>
                <tr><th scope="row">{stayed_label}</th>
                  <td class="cg-correct">{tn}<small>True negative</small></td>
                  <td class="cg-error cg-fp">{fp}<small>False positive</small></td></tr>
                <tr><th scope="row">{churned_label}</th>
                  <td class="cg-error cg-fn">{fn}<small>False negative</small></td>
                  <td class="cg-correct">{tp}<small>True positive</small></td></tr>
              </tbody>
            </table>
            """
        )

    # Historical examples from the Week 4 notebook, not inputs to the live model.
    cases = [
        (466, "fp", "False positive", "Churn", "Stayed", 4, 24, "161.955",
         "Potentially unnecessary retention expenses."),
        (76, "fn", "False negative", "Stay", "Churned", 12, 44, "179.760",
         "Missed opportunity to retain a customer."),
    ]
    case_cards = "".join(
        f"""
        <article class="cg-case cg-{kind}">
          <h3>Customer {customer}</h3>
          <p class="cg-case-kind">{error} · one of {cm[kind]}</p>
          <p class="cg-outcome">Predicted <strong>{predicted}</strong> · Actual <strong>{actual}</strong></p>
          <p>No complaint · 37 months<br>{failures} failed calls / {calls} calls · Customer value {value}</p>
          <p class="cg-impact"><strong>Impact:</strong> {impact}</p>
        </article>
        """
        for customer, kind, error, predicted, actual, failures, calls, value, impact in cases
    )
    with examples:
        html(f'<h2 class="cg-cases-title">Two real mistakes</h2><div class="cg-cases">{case_cards}</div>')


def render_wrap_up() -> None:
    test = META["model"]["test"]
    cm = test["confusion_matrix"]
    html(
        f"""
        <section class="cg-wrap-up" aria-labelledby="wrap-up-title">
          <h2 id="wrap-up-title">Wrap-up</h2>
          <div class="cg-wrap-up-grid">
            <div class="cg-wrap-up-card cg-stay">
              <h3>{icon("check")} Strength</h3>
              <p>Churn recall is <strong>{test['recall_churn']:.3f}</strong> — the Decision Tree found
                <strong>{cm['tp']} of the {cm['tp'] + cm['fn']}</strong> customers who actually churned.
                Churn F1 is <strong>{test['f1_churn']:.3f}</strong>, the best of the three models.</p>
            </div>
            <div class="cg-wrap-up-card cg-risk">
              <h3>{icon("warning", "#873a23")} Limitation</h3>
              <p>The model was trained on one <strong>12-month dataset from a single telecom company</strong>,
                so it may not generalize to other companies or future periods.</p>
            </div>
          </div>
          <div class="cg-bottom-line">
            <h3>Bottom line</h3><p>It is a useful screening tool, not a guarantee.</p>
          </div>
        </section>
        """
    )


def render_footer() -> None:
    html(
        """
        <footer class="cg-footer">
          <span><strong>ChurnGuard</strong> · Introduction to Machine Learning · Week 4 final project</span>
          <div>
            Data: <a href="https://archive.ics.uci.edu/dataset/563/iranian+churn+dataset"
                     target="_blank" rel="noopener noreferrer">Iranian Churn Dataset</a>,
            UCI Machine Learning Repository · CC BY 4.0
          </div>
        </footer>
        """
    )



with st.container(key="dashboard"):
    with st.container(key="brand"):
        render_topbar()
    overview, live, evaluation = st.tabs(
        ["01 Project Overview", "02 Live Prediction", "03 Model Evaluation"]
    )
    with overview:
        render_overview()
    with live:
        render_predictor()
    with evaluation:
        render_evaluation()
        render_wrap_up()
    render_footer()
