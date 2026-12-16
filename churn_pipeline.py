"""Feature engineering and model definition for ChurnGuard.

The saved scikit-learn Pipeline accepts raw customer records and performs every
preprocessing step that was fitted on the training data. This keeps the
Streamlit app simple and prevents the model from being retrained at runtime.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import PowerTransformer
from sklearn.tree import DecisionTreeClassifier

# Raw inputs shown in the app, using the names from the cleaned project data.
RAW_FEATURES = [
    "Call Failure",
    "Complains",
    "Subscription Length",
    "Charge Amount",
    "Seconds of Use",
    "Frequency of use",
    "Frequency of SMS",
    "Distinct Called Numbers",
    "Age Group",
    "Tariff Plan",
    "Status",
    "Customer Value",
]

# Exact feature order used by the Decision Tree in the Week 4 report. Tree
# tie-breaking is sensitive to feature order, so this order is preserved.
MODEL_FEATURES = [
    "Call Failure",
    "Complains",
    "Subscription Length",
    "Charge Amount",
    "Seconds of Use",
    "Frequency of use",
    "Frequency of SMS",
    "Distinct Called Numbers",
    "Age Group",
    "Tariff Plan",
    "Status",
    "Customer Value",
    "High Failure",
    "Failure Rate",
]

# Nine skewed features that receive the Yeo-Johnson transformation. The tree
# uses transformed values but no StandardScaler, matching the report.
HIGH_SKEW_FEATURES = [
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


class ChurnFeatureEngineer(BaseEstimator, TransformerMixin):
    """Create the two engineered features learned during training.

    ``High Failure`` is 1 when the customer's call failures are above the
    training-set median (strictly greater). ``Failure Rate`` is the ratio of
    call failures to call frequency, set to zero when there are no calls.
    """

    def fit(self, X, y=None):
        frame = pd.DataFrame(X)
        missing = [column for column in RAW_FEATURES if column not in frame.columns]
        if missing:
            raise ValueError(f"Missing required input columns: {missing}")
        self.high_failure_threshold_ = float(frame["Call Failure"].median())
        self.n_features_in_ = frame.shape[1]
        self.feature_names_in_ = np.asarray(frame.columns, dtype=object)
        return self

    def transform(self, X):
        frame = pd.DataFrame(X).copy()
        frame["High Failure"] = (
            frame["Call Failure"] > self.high_failure_threshold_
        ).astype(int)
        frame["Failure Rate"] = np.where(
            frame["Frequency of use"] > 0,
            frame["Call Failure"] / frame["Frequency of use"],
            0.0,
        )
        return frame[MODEL_FEATURES]


def _feature_preprocessor() -> ColumnTransformer:
    """Apply Yeo-Johnson per skewed feature while preserving report order."""

    transformers = []
    for position, column in enumerate(MODEL_FEATURES):
        safe_name = f"f{position}_{column.lower().replace(' ', '_')}"
        if column in HIGH_SKEW_FEATURES:
            transformers.append(
                (
                    f"yj_{safe_name}",
                    PowerTransformer(method="yeo-johnson", standardize=False),
                    [column],
                )
            )
        else:
            transformers.append((f"keep_{safe_name}", "passthrough", [column]))
    return ColumnTransformer(transformers=transformers, remainder="drop")


def build_churn_pipeline() -> Pipeline:
    """Return the fitted-by-train_model.py Decision Tree pipeline."""

    return Pipeline(
        [
            ("features", ChurnFeatureEngineer()),
            ("preprocessing", _feature_preprocessor()),
            ("model", DecisionTreeClassifier(random_state=42)),
        ]
    )
