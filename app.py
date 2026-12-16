"""ChurnGuard - customer churn prediction web app.

Run locally:

    streamlit run app.py

The app loads the fitted Decision Tree pipeline from artifacts/ and never
retrains the model. See README.md for deployment and demo instructions.
"""

from __future__ import annotations

import json
import sys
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
CHART_FONT = "DM Sans, Segoe UI, Arial, sans-serif"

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
STATUS_LABELS = {0: "Active", 1: "Non-active"}

if "result" not in st.session_state:
    st.session_state["result"] = None
for feature_name in RAW_FEATURES:
    if feature_name not in st.session_state:
        st.session_state[feature_name] = DEFAULT_PROFILE[feature_name]


def html(markup: str) -> None:
    """Render trusted HTML markup without Markdown swallowing whitespace."""

    st.markdown(dedent(markup).strip(), unsafe_allow_html=True)


def apply_profile(profile: dict) -> None:
    """Set every input widget to a demo/default profile and clear the old result."""

    for feature_name in RAW_FEATURES:
        value = profile[feature_name]
        if feature_name == "Complains":
            value = bool(value)
        elif feature_name == "Customer Value":
            value = float(value)
        else:
            value = int(value)
        st.session_state[feature_name] = value
    st.session_state["result"] = None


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
    prediction = int(MODEL.predict(frame)[0])
    probability = float(MODEL.predict_proba(frame)[0, 1])
    st.session_state["result"] = {
        "prediction": prediction,
        "probability": probability,
        "profile": profile,
    }


def render_topbar() -> None:
    html(
        """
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
            <span class="cg-brand-tag">Telecom retention lab</span>
          </div>
          <span class="cg-live"><span class="cg-dot"></span>Model online</span>
        </div>
        """
    )


def render_hero() -> None:
    test = META["model"]["test"]
    accuracy = test["accuracy"] * 100
    f1 = test["f1_churn"]
    clean_rows = META["dataset"]["clean_rows"]
    html(
        f"""
        <section class="cg-hero">
          <div class="cg-hero-copy">
            <div class="cg-eyebrow light">Machine learning · customer retention</div>
            <h1>Know who's about to leave, <span class="cg-h1-accent">before they do.</span></h1>
            <p>
              ChurnGuard predicts whether a telecom customer is likely to leave,
              using a saved Decision Tree trained on the Iranian Churn dataset.
              Enter a customer profile and get an instant churn-risk assessment.
            </p>
            <div class="cg-hero-tags">
              <span>No login required</span>
              <span>Saved model · no retraining</span>
              <span>Built for live demo</span>
            </div>
          </div>
          <div class="cg-hero-stats">
            <div class="cg-stat-label">Test accuracy</div>
            <div class="cg-stat-value">{accuracy:.1f}<span>%</span></div>
            <div class="cg-stat-note">on 570 held-out customers</div>
            <div class="cg-hero-stat-row">
              <div>
                <strong>{f1:.3f}</strong>
                <span>churn F1-score</span>
              </div>
              <div>
                <strong>{clean_rows:,}</strong>
                <span>clean customer records</span>
              </div>
            </div>
            <div class="cg-hero-model">
              <b>Decision Tree</b> · 12 raw inputs · model v1.0
            </div>
          </div>
        </section>
        """
    )


def render_section_heading(eyebrow: str, title: str, description: str) -> None:
    html(
        f"""
        <div class="cg-section-heading">
          <div class="cg-eyebrow">{eyebrow}</div>
          <h2>{title}</h2>
          <p>{description}</p>
        </div>
        """
    )


def render_result_placeholder() -> None:
    html(
        """
        <section class="cg-result-empty" aria-label="Prediction placeholder">
          <div class="cg-empty-icon" aria-hidden="true">
            <svg viewBox="0 0 24 24" width="23" height="23" fill="none"
                 stroke="currentColor" stroke-width="1.7" stroke-linecap="round">
              <path d="M4 18V9m5 9V5m5 13v-6m5 6V3"/>
            </svg>
          </div>
          <div>
            <div class="cg-eyebrow">Model output</div>
            <h3>Your risk result will appear here</h3>
            <p>
              Fill in the profile and press <b>Predict churn risk</b>. The saved
              Decision Tree returns a prediction and a churn score.
            </p>
          </div>
        </section>
        """
    )


def render_result(result: dict) -> None:
    prediction = int(result["prediction"])
    probability = float(result["probability"])
    profile = result["profile"]
    churn = prediction == 1
    card_class = "cg-churn" if churn else "cg-stay"
    badge = "Churn predicted" if churn else "Stay predicted"
    heading = "Likely to churn" if churn else "Likely to stay"

    if churn:
        lead = (
            "The model places this customer in the churn class. "
            "This is a screening signal, not a guarantee."
        )
        action = (
            "Review the service experience and consider a proactive "
            "retention check-in."
        )
    else:
        lead = (
            "The model places this customer in the stay class. "
            "Re-check the profile if service experience or usage changes."
        )
        action = "No urgent retention action is suggested by this prediction."

    percent = round(probability * 100)
    bar_width = max(4, min(100, percent))
    frequency = int(profile["Frequency of use"])
    seconds = int(profile["Seconds of Use"])
    value = float(profile["Customer Value"])

    html(
        f"""
        <section class="cg-result {card_class}" aria-live="polite">
          <div class="cg-result-grid">
            <div>
              <span class="cg-result-badge">{badge}</span>
              <h2>{heading}</h2>
              <p class="cg-result-lead">{lead}</p>
            </div>
            <div class="cg-result-prob">
              <div class="cg-prob-label">Estimated churn probability</div>
              <div class="cg-prob-number">{percent}<span>%</span></div>
              <div class="cg-meter-track" aria-hidden="true">
                <div class="cg-meter-fill" style="width: {bar_width}%"></div>
              </div>
              <div class="cg-meter-scale"><span>0%</span><span>50%</span><span>100%</span></div>
            </div>
          </div>
          <div class="cg-result-bottom">
            <div>
              <span class="cg-result-small-label">Suggested next step</span>
              <p>{action}</p>
            </div>
            <div>
              <span class="cg-result-small-label">Profile snapshot</span>
              <p>{frequency} calls · {seconds:,} sec of use · customer value {value:,.0f}</p>
            </div>
          </div>
          <p class="cg-result-footnote">
            Score comes from the Decision Tree's leaf. Tree probabilities are not
            calibrated business risk estimates and can be 0% or 100%.
          </p>
        </section>
        """
    )


def render_predictor() -> None:
    render_section_heading(
        "01 · Live predictor",
        "Customer risk check",
        "Set the profile, press Predict, and read the saved model's decision. "
        "The inputs match the 12 raw features in the Week 4 report.",
    )

    with st.container(key="input_card"):
        html(
            """
            <div class="cg-card-head">
              <div>
                <div class="cg-eyebrow">Customer profile</div>
                <h3>Build a customer record</h3>
                <p>
                  Sliders, drop-downs and a toggle stand in for the customer data.
                  Load a demo profile or enter your own values before predicting.
                </p>
              </div>
              <span class="cg-card-chip">Saved pipeline · no retraining</span>
            </div>
            """
        )
        st.markdown(
            '<div class="cg-preset-label">Exam demo profiles</div>',
            unsafe_allow_html=True,
        )
        low_col, high_col, reset_col = st.columns(3, gap="small")
        with low_col:
            st.button(
                "Low-risk example",
                key="btn_low",
                on_click=apply_profile,
                args=(META["examples"]["low"],),
                width="stretch",
                help="Load a loyal, active customer profile.",
            )
        with high_col:
            st.button(
                "High-risk example",
                key="btn_high",
                on_click=apply_profile,
                args=(META["examples"]["high"],),
                width="stretch",
                help="Load a complaining, non-active customer profile.",
            )
        with reset_col:
            st.button(
                "Reset",
                key="btn_reset",
                on_click=apply_profile,
                args=(DEFAULT_PROFILE,),
                width="stretch",
                help="Return all inputs to the starting profile.",
            )

        with st.form("profile_form", border=False, clear_on_submit=False, enter_to_submit=False):
            customer_col, service_col, usage_col = st.columns(
                [1.0, 1.0, 1.08], gap="large"
            )

            with customer_col:
                html(
                    """
                    <div class="cg-form-section">
                      <span>01</span> Customer profile
                    </div>
                    """
                )
                st.slider(
                    "Subscription Length (months)",
                    min_value=3,
                    max_value=47,
                    step=1,
                    key="Subscription Length",
                    help="Total months of subscription.",
                )
                st.selectbox(
                    "Age Group",
                    options=[1, 2, 3, 4, 5],
                    format_func=lambda value: AGE_GROUP_LABELS[value],
                    key="Age Group",
                    help="Ordered age band: 1 = youngest, 5 = oldest.",
                )
                st.selectbox(
                    "Tariff Plan",
                    options=[0, 1],
                    format_func=lambda value: TARIFF_LABELS[value],
                    key="Tariff Plan",
                    help="Encoded 0 = Pay-as-you-go, 1 = Contractual.",
                )
                st.selectbox(
                    "Status",
                    options=[0, 1],
                    format_func=lambda value: STATUS_LABELS[value],
                    key="Status",
                    help="Encoded 0 = Active, 1 = Non-active.",
                )

            with service_col:
                html(
                    """
                    <div class="cg-form-section">
                      <span>02</span> Service experience
                    </div>
                    """
                )
                st.toggle(
                    "Complains",
                    key="Complains",
                    help="Off = no complaint (0). On = complaint filed (1).",
                )
                st.slider(
                    "Call Failure (failed calls)",
                    min_value=0,
                    max_value=36,
                    step=1,
                    key="Call Failure",
                    help="Number of call failures during the first 9 months.",
                )
                st.slider(
                    "Charge Amount (level)",
                    min_value=0,
                    max_value=10,
                    step=1,
                    key="Charge Amount",
                    help="Ordinal charge level: 0 = lowest, 10 = highest.",
                )
                threshold = META["model"]["high_failure_threshold"]
                html(
                    f"""
                    <div class="cg-form-note">
                      The pipeline also builds <b>High Failure</b> (call failures
                      above the training median of {threshold:.0f}) and
                      <b>Failure Rate</b> (failures ÷ calls) automatically.
                    </div>
                    """
                )

            with usage_col:
                html(
                    """
                    <div class="cg-form-section">
                      <span>03</span> Usage &amp; value
                    </div>
                    """
                )
                st.slider(
                    "Frequency of use (calls)",
                    min_value=0,
                    max_value=255,
                    step=1,
                    key="Frequency of use",
                    help="Total number of calls during the first 9 months.",
                )
                st.slider(
                    "Seconds of Use",
                    min_value=0,
                    max_value=17090,
                    step=10,
                    key="Seconds of Use",
                    help="Total seconds of calls during the first 9 months.",
                )
                st.slider(
                    "Frequency of SMS",
                    min_value=0,
                    max_value=522,
                    step=1,
                    key="Frequency of SMS",
                    help="Total number of text messages.",
                )
                st.slider(
                    "Distinct Called Numbers",
                    min_value=0,
                    max_value=97,
                    step=1,
                    key="Distinct Called Numbers",
                    help="Number of distinct phone numbers called.",
                )
                st.slider(
                    "Customer Value",
                    min_value=0.0,
                    max_value=2500.0,
                    step=5.0,
                    format="%.0f",
                    key="Customer Value",
                    help="Calculated value of the customer in the dataset.",
                )

            html('<div class="cg-form-divider"></div>')
            submitted = st.form_submit_button(
                "Predict churn risk", type="primary", width="stretch"
            )
            html(
                """
                <p class="cg-form-footnote">
                  Predictions run from the saved Decision Tree pipeline.
                  The model is not retrained when you click the button.
                </p>
                """
            )

    if submitted:
        predict(collect_profile())

    result = st.session_state.get("result")
    if result:
        render_result(result)
    else:
        render_result_placeholder()


def make_importance_chart() -> alt.Chart:
    importance_df = pd.DataFrame(META["feature_importance"])
    importance_df["feature_label"] = importance_df["feature"].replace(
        {
            "Subscription Length": "Subscription",
            "Distinct Called Numbers": "Unique Numbers",
            "Frequency of SMS": "SMS frequency",
            "Frequency of use": "Call frequency",
        }
    )
    max_importance = float(importance_df["importance"].max())
    base = alt.Chart(importance_df)
    bars = base.mark_bar(cornerRadiusEnd=4).encode(
        x=alt.X(
            "importance:Q",
            title="Relative importance",
            scale=alt.Scale(domain=[0, max_importance * 1.28]),
            axis=alt.Axis(format=".0%"),
        ),
        y=alt.Y("feature_label:N", title=None, sort="-x"),
        color=alt.condition(
            alt.datum.importance > 0.095,
            alt.value("#e7613d"),
            alt.value("#88b7af"),
        ),
        tooltip=[
            alt.Tooltip("feature:N", title="Feature"),
            alt.Tooltip("importance:Q", title="Importance", format=".3f"),
        ],
    )
    labels = base.mark_text(
        align="left", dx=4, fontSize=10, color="#5c7379"
    ).encode(
        x=alt.X(
            "importance:Q",
            scale=alt.Scale(domain=[0, max_importance * 1.28]),
        ),
        y=alt.Y("feature_label:N", sort="-x"),
        text=alt.Text("importance:Q", format=".0%"),
    )
    chart = (bars + labels).properties(height=405, background="transparent")
    return (
        chart.configure_view(strokeWidth=0)
        .configure_axis(
            grid=False,
            domain=False,
            ticks=False,
            labelFont=CHART_FONT,
            labelColor="#536c72",
            labelFontSize=11,
            titleFont=CHART_FONT,
            titleColor="#819397",
            titleFontSize=10,
        )
        .configure_text(font=CHART_FONT)
    )


def make_rate_chart(rows: list[dict]) -> alt.Chart:
    data = pd.DataFrame(rows)
    labels_order = [row["label"] for row in rows]
    base = alt.Chart(data)
    bars = base.mark_bar(cornerRadiusTopLeft=8, cornerRadiusTopRight=8).encode(
        x=alt.X(
            "label:N",
            sort=labels_order,
            title=None,
            axis=alt.Axis(labelAngle=0, labelPadding=8),
        ),
        y=alt.Y(
            "churn_rate:Q",
            title="Churn rate",
            scale=alt.Scale(domain=[0, 1]),
            axis=alt.Axis(format="%", tickCount=4),
        ),
        color=alt.Color(
            "label:N",
            scale=alt.Scale(
                domain=labels_order,
                range=["#8cbeb6", "#e7613d"],
            ),
            legend=None,
        ),
        tooltip=[
            alt.Tooltip("label:N", title="Group"),
            alt.Tooltip("churn_rate:Q", title="Churn rate", format=".1%"),
            alt.Tooltip("customers:Q", title="Customers", format=","),
        ],
    )
    labels = base.mark_text(
        dy=-10, fontSize=14, fontWeight=700, color="#173a43"
    ).encode(
        x=alt.X("label:N", sort=labels_order),
        y=alt.Y("churn_rate:Q", scale=alt.Scale(domain=[0, 1])),
        text=alt.Text("churn_rate:Q", format=".1%"),
    )
    chart = (bars + labels).properties(height=225, background="transparent")
    return (
        chart.configure_view(strokeWidth=0)
        .configure_axis(
            grid=False,
            domain=False,
            ticks=False,
            labelFont=CHART_FONT,
            labelColor="#536c72",
            labelFontSize=11,
            titleFont=CHART_FONT,
            titleColor="#819397",
            titleFontSize=10,
        )
        .configure_text(font=CHART_FONT)
    )


def comparison_table_html() -> str:
    rows_html = []
    for row in META["comparison"]:
        winner = row["model"] == "Decision Tree"
        row_class = ' class="cg-winner"' if winner else ""
        badge = '<span class="cg-mini-tag">selected</span>' if winner else ""
        rows_html.append(
            f"""
            <tr{row_class}>
              <td>{row["model"]}{badge}</td>
              <td>{row["accuracy"]:.3f}</td>
              <td>{row["precision"]:.3f}</td>
              <td>{row["recall"]:.3f}</td>
              <td>{row["f1"]:.3f}</td>
              <td>{row["cv_f1"]:.3f}</td>
            </tr>
            """.strip()
        )
    return f"""
    <div class="cg-card-title-row">
      <div>
        <div class="cg-card-kicker">Model comparison</div>
        <h4>Why the Decision Tree?</h4>
      </div>
    </div>
    <p class="cg-card-note">
      Same 570-customer test set for all three models. Precision, recall and F1
      refer to churners (Churn = 1).
    </p>
    <div class="cg-table-wrap">
      <table class="cg-table">
        <thead>
          <tr>
            <th>Model</th>
            <th>Accuracy</th>
            <th>Precision</th>
            <th>Recall</th>
            <th>F1</th>
            <th>CV F1</th>
          </tr>
        </thead>
        <tbody>
          {"".join(rows_html)}
        </tbody>
      </table>
    </div>
    <p class="cg-fineprint">
      Highlighted row is the deployed model. CV F1 is the mean of five
      stratified folds on the training set.
    </p>
    """


def render_model_report() -> None:
    render_section_heading(
        "02 · Model report",
        "A small tree with a strong recall story",
        "The Decision Tree was chosen because it found the most customers who "
        "actually churned. These are the reported test-set results from the Week 4 project.",
    )

    test = META["model"]["test"]
    cm = test["confusion_matrix"]
    cards = [
        (
            "Test accuracy",
            f"{test['accuracy'] * 100:.1f}%",
            "570 held-out customers",
            "",
        ),
        (
            "Churn recall",
            f"{test['recall_churn'] * 100:.1f}%",
            f"{cm['tp']} of {cm['tp'] + cm['fn']} churners found",
            "",
        ),
        (
            "Churn precision",
            f"{test['precision_churn'] * 100:.1f}%",
            f"{cm['tp']} correct of {cm['tp'] + cm['fp']} churn flags",
            "",
        ),
        (
            "Churn F1-score",
            f"{test['f1_churn']:.3f}",
            f"CV F1 {META['model']['cv_f1_mean']:.3f} · highest of the three",
            "cg-metric-accent",
        ),
    ]
    card_html = "".join(
        f"""
        <div class="cg-metric {extra_class}">
          <div class="cg-metric-label">{label}</div>
          <div class="cg-metric-value">{value}</div>
          <div class="cg-metric-note">{note}</div>
        </div>
        """.strip()
        for label, value, note, extra_class in cards
    )
    html(f'<div class="cg-metric-grid">{card_html}</div>')

    left_col, right_col = st.columns([1.0, 1.12], gap="large")
    with left_col:
        with st.container(key="comparison_card"):
            html(comparison_table_html())
    with right_col:
        with st.container(key="importance_card"):
            html(
                """
                <div class="cg-card-title-row">
                  <div>
                    <div class="cg-card-kicker">Feature importance</div>
                    <h4>What the tree splits on</h4>
                  </div>
                </div>
                <p class="cg-card-note">
                  Share of the tree's impurity decrease. Higher means the feature
                  shapes more decisions.
                </p>
                """
            )
            st.altair_chart(make_importance_chart(), width="stretch", theme=None)


def render_data_insights() -> None:
    render_section_heading(
        "03 · What the data says",
        "Two signals stand out — and they are not the whole story",
        "The cleaned Iranian Churn dataset contains 2,850 customers after removing "
        "300 exact duplicate rows. The charts show observed churn rates, not model outputs.",
    )
    complaint_rows = META["dataset"]["churn_by_complains"]
    status_rows = META["dataset"]["churn_by_status"]
    complaint_low, complaint_high = complaint_rows[0]["churn_rate"], complaint_rows[1]["churn_rate"]
    status_low, status_high = status_rows[0]["churn_rate"], status_rows[1]["churn_rate"]

    left_col, right_col = st.columns(2, gap="large")
    with left_col:
        with st.container(key="data_complains_card"):
            html(
                f"""
                <div class="cg-card-title-row">
                  <div>
                    <div class="cg-card-kicker">Complaints</div>
                    <h4>Complaints are the loudest signal</h4>
                  </div>
                  <span class="cg-value-pill">{complaint_high:.1%} vs {complaint_low:.1%}</span>
                </div>
                <p class="cg-card-note">
                  Observed churn rate by complaint status · {complaint_rows[1]["customers"]:,}
                  customers with a complaint, {complaint_rows[0]["customers"]:,} without.
                </p>
                """
            )
            st.altair_chart(make_rate_chart(complaint_rows), width="stretch", theme=None)

    with right_col:
        with st.container(key="data_status_card"):
            html(
                f"""
                <div class="cg-card-title-row">
                  <div>
                    <div class="cg-card-kicker">Customer status</div>
                    <h4>Non-active customers churn far more</h4>
                  </div>
                  <span class="cg-value-pill">{status_high:.1%} vs {status_low:.1%}</span>
                </div>
                <p class="cg-card-note">
                  Observed churn rate by status · {status_rows[1]["customers"]:,}
                  non-active customers, {status_rows[0]["customers"]:,} active.
                </p>
                """
            )
            st.altair_chart(make_rate_chart(status_rows), width="stretch", theme=None)

    top_feature = META["feature_importance"][0]
    html(
        f"""
        <div class="cg-callout">
          <b>Read this as association, not proof of cause.</b>
          Customers who complained and non-active customers had much higher observed
          churn rates. The tree combines complaints, usage and status — its most-used
          feature was <b>{top_feature["feature"]}</b> ({top_feature["importance"]:.1%} of
          impurity decrease). A single input never decides the result alone.
        </div>
        """
    )


def render_model_card() -> None:
    test = META["model"]["test"]
    cm = test["confusion_matrix"]
    threshold = META["model"]["high_failure_threshold"]
    with st.expander("Model card · how it works, errors & limitations", expanded=False):
        html(
            f"""
            <div class="cg-modelcard-grid">
              <div>
                <h5>How the prediction is made</h5>
                <p>
                  The saved pipeline takes 12 raw inputs, derives High Failure
                  (training median = {threshold:.0f}) and Failure Rate, applies
                  Yeo–Johnson transforms to nine skewed features, and follows a
                  Decision Tree with depth {META["model"]["tree_depth"]} and
                  {META["model"]["tree_nodes"]} nodes. No StandardScaler is used,
                  matching the report. The model was fitted on
                  {META["model"]["training_rows"]:,} customers and is loaded from disk.
                </p>
              </div>
              <div>
                <h5>Why this model</h5>
                <p>
                  The Decision Tree had the best churn F1 (0.804) and recall
                  (0.831) on the 570-customer test set, ahead of KNN (0.779 / 0.753)
                  and Logistic Regression (0.609 / 0.517). Its five-fold CV F1 was
                  0.811, also the highest of the three.
                </p>
              </div>
              <div>
                <h5>Where it makes mistakes</h5>
                <p>
                  Test confusion matrix: {cm["tn"]} true stays, {cm["fp"]} false
                  alarms, {cm["fn"]} missed churners and {cm["tp"]} true churners.
                  The report found that 35 of the 36 misclassified customers had no
                  recorded complaint, and error groups had lower average activity
                  and customer value.
                </p>
              </div>
              <div>
                <h5>Limitations</h5>
                <ul>
                  <li>One 12-month snapshot from a single Iranian telecom company.</li>
                  <li>Features cover the first 9 months; churn is measured at month 12.</li>
                  <li>Observational data shows associations, not causal effects.</li>
                  <li>Tree leaf scores are not calibrated and can be 0% or 100%.</li>
                  <li>Use as decision support, not as an automatic retention decision.</li>
                </ul>
              </div>
            </div>
            """
        )


def render_footer() -> None:
    html(
        """
        <div class="cg-footer">
          <div>
            <strong>ChurnGuard</strong>
            <span>Introduction to Machine Learning · Week 4 final project</span>
          </div>
          <div>
            Data: <a href="https://archive.ics.uci.edu/dataset/563/iranian+churn+dataset"
                     target="_blank" rel="noopener noreferrer">Iranian Churn Dataset</a>,
            UCI Machine Learning Repository · CC BY 4.0
            <span>Model and reported metrics follow the team's Week 4 report.</span>
          </div>
        </div>
        """
    )


render_topbar()
render_hero()
render_predictor()
render_model_report()
render_data_insights()
render_model_card()
render_footer()
