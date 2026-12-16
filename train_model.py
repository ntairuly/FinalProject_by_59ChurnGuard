"""Train and export the ChurnGuard Decision Tree pipeline.

Run from the project folder:

    python train_model.py

The script reproduces the preprocessing and train/test split from the Week 4
report, saves ``artifacts/churn_model.joblib`` and writes the numbers used by
the app to ``artifacts/metadata.json``. The app itself never runs this file.
"""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.compose import ColumnTransformer
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
)
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import PowerTransformer
from sklearn.tree import DecisionTreeClassifier

from churn_pipeline import (
    MODEL_FEATURES,
    RAW_FEATURES,
    build_churn_pipeline,
)

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "Customer_Churn.csv"
ARTIFACTS_DIR = BASE_DIR / "artifacts"
MODEL_PATH = ARTIFACTS_DIR / "churn_model.joblib"
METADATA_PATH = ARTIFACTS_DIR / "metadata.json"
SEED = 42

ORIGINAL_COLUMNS = [
    "Call  Failure",
    "Complains",
    "Subscription  Length",
    "Charge  Amount",
    "Seconds of Use",
    "Frequency of use",
    "Frequency of SMS",
    "Distinct Called Numbers",
    "Age Group",
    "Tariff Plan",
    "Status",
    "Age",
    "Customer Value",
    "Churn",
]


class ReportHighFailureFlag(BaseEstimator, TransformerMixin):
    """High Failure flag used by the report's cross-validation pipeline."""

    def fit(self, X, y=None):
        self.threshold_ = X["Call Failure"].median()
        return self

    def transform(self, X):
        frame = X.copy()
        frame["High Failure"] = (frame["Call Failure"] > self.threshold_).astype(int)
        return frame


def build_report_cv_pipeline() -> Pipeline:
    """Recreate the exact pipeline used for the report's 5-fold CV.

    The CV pipeline had a different transformer order from the final tree,
    which is why the reported CV F1 (0.811) is slightly higher than the CV F1
    obtained with the final feature order. The saved deployment pipeline always
    uses the report's final Decision Tree order.
    """

    binary_columns = ["Complains", "Tariff Plan", "Status", "High Failure"]
    skewed_columns = [
        "Subscription Length",
        "Charge Amount",
        "Seconds of Use",
        "Frequency of use",
        "Distinct Called Numbers",
        "Customer Value",
        "Call Failure",
        "Frequency of SMS",
        "Failure Rate",
    ]
    preprocessing = ColumnTransformer(
        [
            (
                "skewed",
                PowerTransformer(method="yeo-johnson", standardize=False),
                skewed_columns,
            ),
            ("age_group", "passthrough", ["Age Group"]),
            ("binary", "passthrough", binary_columns),
        ]
    )
    return Pipeline(
        [
            ("high_failure", ReportHighFailureFlag()),
            ("preprocessing", preprocessing),
            ("model", DecisionTreeClassifier(random_state=42)),
        ]
    )


def load_clean_data() -> pd.DataFrame:
    """Load the UCI file, remove duplicates, and apply report preprocessing."""

    raw = pd.read_csv(DATA_PATH, usecols=ORIGINAL_COLUMNS)
    clean = (
        raw.drop_duplicates()
        .rename(
            columns={
                "Call  Failure": "Call Failure",
                "Subscription  Length": "Subscription Length",
                "Charge  Amount": "Charge Amount",
            }
        )
        .drop(columns=["Age"])
        .copy()
    )
    # The report maps 1 -> 0 and 2 -> 1: Tariff Plan 1 means contractual and
    # Status 1 means non-active after encoding.
    clean["Tariff Plan"] = clean["Tariff Plan"].map({1: 0, 2: 1})
    clean["Status"] = clean["Status"].map({1: 0, 2: 1})
    return clean


def get_examples() -> dict[str, dict[str, float | int]]:
    """Two realistic, anonymized profiles used for the live demo."""

    return {
        "low": {
            "Call Failure": 3,
            "Complains": 0,
            "Subscription Length": 40,
            "Charge Amount": 1,
            "Seconds of Use": 7600,
            "Frequency of use": 112,
            "Frequency of SMS": 140,
            "Distinct Called Numbers": 38,
            "Age Group": 3,
            "Tariff Plan": 0,
            "Status": 0,
            "Customer Value": 1180.0,
        },
        "high": {
            "Call Failure": 9,
            "Complains": 1,
            "Subscription Length": 18,
            "Charge Amount": 3,
            "Seconds of Use": 850,
            "Frequency of use": 22,
            "Frequency of SMS": 4,
            "Distinct Called Numbers": 9,
            "Age Group": 2,
            "Tariff Plan": 0,
            "Status": 1,
            "Customer Value": 95.0,
        },
    }


def main() -> None:
    ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)

    clean = load_clean_data()
    X = clean[RAW_FEATURES]
    y = clean["Churn"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=SEED, stratify=y
    )

    pipeline = build_churn_pipeline()
    pipeline.fit(X_train, y_train)
    predictions = pipeline.predict(X_test)

    report = classification_report(
        y_test, predictions, labels=[0, 1], output_dict=True, zero_division=0
    )
    cm = confusion_matrix(y_test, predictions, labels=[0, 1])
    tn, fp, fn, tp = cm.ravel().tolist()

    # Cross-validation on the training set only (same folds and pipeline as
    # the report). Failure Rate existed as a feature before the split there.
    cv_frame = X_train.copy()
    cv_frame["Failure Rate"] = np.where(
        cv_frame["Frequency of use"] > 0,
        cv_frame["Call Failure"] / cv_frame["Frequency of use"],
        0.0,
    )
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)
    cv_scores = cross_val_score(
        build_report_cv_pipeline(),
        cv_frame,
        y_train,
        cv=cv,
        scoring="f1",
        error_score="raise",
    )

    tree = pipeline.named_steps["model"]
    transformed_names = pipeline.named_steps["preprocessing"].get_feature_names_out()
    importances = [
        {"feature": name, "importance": round(float(value), 4)}
        for name, value in zip(MODEL_FEATURES, tree.feature_importances_)
    ]
    importances.sort(key=lambda item: item["importance"], reverse=True)

    # The comparison figures are the Week 4 report's test-set results for the
    # three models trained on the same stratified split.
    comparison = [
        {
            "model": "Logistic Regression",
            "accuracy": 0.896,
            "precision": 0.742,
            "recall": 0.517,
            "f1": 0.609,
            "cv_f1": 0.622,
        },
        {
            "model": "KNN",
            "accuracy": 0.933,
            "precision": 0.807,
            "recall": 0.753,
            "f1": 0.779,
            "cv_f1": 0.756,
        },
        {
            "model": "Decision Tree",
            "accuracy": 0.937,
            "precision": 0.779,
            "recall": 0.831,
            "f1": 0.804,
            "cv_f1": 0.811,
        },
    ]

    churn_by_complains = []
    for value, label in [(0, "No complaint"), (1, "Complaint filed")]:
        group = clean[clean["Complains"] == value]
        churn_by_complains.append(
            {
                "label": label,
                "customers": int(len(group)),
                "churn_rate": round(float(group["Churn"].mean()), 4),
            }
        )
    churn_by_status = []
    for value, label in [(0, "Active"), (1, "Non-active")]:
        group = clean[clean["Status"] == value]
        churn_by_status.append(
            {
                "label": label,
                "customers": int(len(group)),
                "churn_rate": round(float(group["Churn"].mean()), 4),
            }
        )

    # Evaluate the two demo profiles so README and UI expectations stay in
    # sync if the model is ever regenerated.
    examples = get_examples()
    example_predictions = {}
    for name, profile in examples.items():
        frame = pd.DataFrame([profile])[RAW_FEATURES]
        example_predictions[name] = {
            "prediction": int(pipeline.predict(frame)[0]),
            "churn_probability": round(
                float(pipeline.predict_proba(frame)[0, 1]), 4
            ),
        }

    metadata = {
        "generated_at": date.today().isoformat(),
        "model": {
            "name": "Decision Tree",
            "estimator": "DecisionTreeClassifier(random_state=42)",
            "training_rows": int(len(X_train)),
            "test_rows": int(len(X_test)),
            "feature_count": len(MODEL_FEATURES),
            "raw_feature_count": len(RAW_FEATURES),
            "tree_depth": int(tree.get_depth()),
            "tree_nodes": int(tree.tree_.node_count),
            "high_failure_threshold": float(
                pipeline.named_steps["features"].high_failure_threshold_
            ),
            "cv_f1_mean": round(float(cv_scores.mean()), 6),
            "cv_f1_std": round(float(cv_scores.std()), 6),
            "test": {
                "accuracy": round(float(accuracy_score(y_test, predictions)), 6),
                "precision_churn": round(float(report["1"]["precision"]), 6),
                "recall_churn": round(float(report["1"]["recall"]), 6),
                "f1_churn": round(float(report["1"]["f1-score"]), 6),
                "confusion_matrix": {"tn": int(tn), "fp": int(fp), "fn": int(fn), "tp": int(tp)},
            },
        },
        "comparison": comparison,
        "feature_importance": importances,
        "dataset": {
            "raw_rows": 3150,
            "clean_rows": int(len(clean)),
            "removed_duplicates": 300,
            "stayed": int((clean["Churn"] == 0).sum()),
            "churned": int((clean["Churn"] == 1).sum()),
            "churn_rate": round(float(clean["Churn"].mean()), 4),
            "churn_by_complains": churn_by_complains,
            "churn_by_status": churn_by_status,
        },
        "examples": examples,
        "example_predictions": example_predictions,
        "metric_source": "Week 4 final report (test set, random_state=42)",
    }

    joblib.dump(pipeline, MODEL_PATH, compress=3)
    METADATA_PATH.write_text(
        json.dumps(metadata, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    print("Saved:", MODEL_PATH)
    print("Metrics:", json.dumps(metadata["model"]["test"], indent=2))
    print("CV F1:", metadata["model"]["cv_f1_mean"], "+/-", metadata["model"]["cv_f1_std"])
    print("Example predictions:", json.dumps(example_predictions, indent=2))
    print("Feature transform names:", len(transformed_names))
    print("Top features:", importances[:5])


if __name__ == "__main__":
    main()
