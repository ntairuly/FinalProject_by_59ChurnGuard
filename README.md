<h1 align="center">ChurnGuard</h1>

<p align="center"><strong>Telecom Customer Churn Prediction with Machine Learning</strong></p>

<p align="center">An end-to-end classification project that uses a fitted Decision Tree to help telecom retention teams identify customers who may leave.</p>

<p align="center">
  <img alt="Python 3.14 (verified runtime)" src="https://img.shields.io/badge/Python-3.14-3776AB?logo=python&amp;logoColor=white">
  <img alt="Streamlit 1.68.0" src="https://img.shields.io/badge/Streamlit-1.68.0-FF4B4B?logo=streamlit&amp;logoColor=white">
  <img alt="scikit-learn 1.10.0" src="https://img.shields.io/badge/scikit--learn-1.10.0-F7931E?logo=scikitlearn&amp;logoColor=white">
  <img alt="pandas 3.0.1" src="https://img.shields.io/badge/pandas-3.0.1-150458?logo=pandas&amp;logoColor=white">
  <img alt="Machine learning: binary classification" src="https://img.shields.io/badge/Machine%20Learning-Binary%20Classification-0F766E">
</p>

![ChurnGuard Project Overview in Streamlit with Recall selected, 74 of 89 churners detected, dataset processing stages, and model and feature charts](docs/screenshots/overview.png)

## Project overview

Customer churn occurs when a customer stops using a service. A retention team can use churn predictions to decide which accounts may warrant a service review. ChurnGuard treats this as binary classification: **Stay** (`0`) or **Churn** (`1`). The prediction is a screening signal, not a guarantee or a reason to take action without review.

## Key results

| Measure | Result |
| --- | ---: |
| Test accuracy | **93.7%** |
| Churn precision | **77.9%** |
| Churn recall | **83.1%** |
| Churn F1-score | **0.804** |
| Mean 5-fold stratified CV F1 | **0.811** |
| Held-out test customers | 570 |
| Correct predictions | 534 |
| Actual churners detected | **74 of 89** |

Only 15.6% of cleaned records represent churners. On the test set, an **always-Stay** rule would be correct for 481 of 570 customers (**84.4% accuracy**) and detect **0 of 89 churners**. Recall matters because it measures how many actual leavers were found. The Decision Tree caught 74, while 21 of its 95 churn flags were false alarms. Cross-validation was performed separately on training data; the fold standard deviation was 0.029.

## Application preview

### 01 · Project Overview

The opening screenshot shows the default **Recall** view: the 89 actual churners, the dataset processing stages, and comparisons of the three models and the tree’s top five features.

### 02 · Live Prediction

The two saved presets load editable inputs; the model runs only when **Predict** is clicked.

| Customer A · Likely to stay | Customer B · Likely to leave |
| --- | --- |
| [![Active subscriber preset scored Likely to stay](docs/screenshots/prediction-stay.png)](docs/screenshots/prediction-stay.png) | [![Low-usage subscriber preset scored Likely to leave](docs/screenshots/prediction-churn.png)](docs/screenshots/prediction-churn.png) |

The controlled what-if starts from the most recent submitted profile. On the reset profile, changing only the complaint flag from **No** to **Yes** changes the model result from **Likely to stay** to **Likely to leave**. This is a model response, not evidence that a complaint causes churn.

![Two submitted predictions compared, showing Complaint filed as the only change](docs/screenshots/what-if-analysis.png)

### 03 · Model Evaluation

The default Counts view presents the held-out confusion matrix, two historical errors, and the final Wrap-up. The matrix also supports row percentages.

![Model Evaluation with 534 correct predictions, 21 false positives, 15 false negatives, both historical cases, and the Wrap-up](docs/screenshots/evaluation.png)

<details>
<summary>Feature engineering and mobile views</summary>

**Submitted-profile calculations.** The explanation uses the last scored input snapshot. For Customer B, the app shows `9 ÷ 22 = 0.409` and `9 > 6 → Yes (1)`.

![Expanded feature engineering explanation for Customer B](docs/screenshots/feature-engineering.png)

**Mobile.** The responsive layout stacks content and keeps all three tabs available.

<img src="docs/screenshots/mobile.png" alt="ChurnGuard Overview on a phone-sized viewport" width="390">

</details>

## Application features

- **Editable predictions:** 12 customer inputs, two saved presets, Reset, and predictions from the fitted Decision Tree pipeline, with no retraining during inference.
- **What-if analysis:** Flip the complaint flag on the last submitted profile, review the inputs, and explicitly predict again. Compare the last two submissions, with at most three change rows initially visible.
- **Model comparison and interpretation:** Switch between Accuracy, Precision, Recall, and F1. The app shows global feature importance and the two engineered values for a submitted profile; global importance is not an explanation of an individual prediction.
- **Error review:** Inspect counts or row percentages in the confusion matrix and read two real misclassifications. The interface adapts to desktop and mobile.

## Dataset and preprocessing

The [UCI Iranian Churn dataset](https://archive.ics.uci.edu/dataset/563/iranian+churn+dataset) contains customer records from one Iranian telecom company. Predictors summarize the first nine months; the churn label is measured at the end of month 12.

| Stage | Records |
| --- | ---: |
| Original rows | 3,150 |
| Exact duplicate rows removed | 300 |
| Cleaned rows | 2,850 |
| Class distribution after cleaning | 446 churned · 2,404 retained |
| Stratified 80/20 split | 2,280 training · 570 test |

**Training-time preparation.** The [training script](train_model.py) removes exact duplicates, normalizes three column names, drops `Age` in favor of `Age Group`, and maps tariff plan and status from `1/2` to `0/1`. It separates the target and splits the cleaned data before fitting the exported pipeline.

**Inference-time transformations.** The app supplies the same 12 fields in the expected order. The fitted pipeline computes the two derived fields below, applies previously fitted Yeo–Johnson transformations to nine skewed numeric features, and passes the other fields through. It does not apply standard scaling to the deployed tree.

**Raw inputs (12):** Call Failure, Complains (complaint flag), Subscription Length, Charge Amount, Seconds of Use, Frequency of use (call count), Frequency of SMS, Distinct Called Numbers, Age Group, Tariff Plan, Status, and Customer Value.

| Engineered feature | Rule |
| --- | --- |
| High Failure | `1` only when failed calls exceed the fitted training median of **6**; otherwise `0`. |
| Failure Rate | Failed calls divided by call count; **0** when call count is zero. |

The two derived fields extend the 12 raw inputs to **14 model features**.

## Machine learning workflow

```mermaid
flowchart LR
    A[UCI dataset] --> B[Data cleaning] --> C[Exploratory data analysis] --> D[Stratified train/test split]
    D -->|Training rows| E[Feature engineering] --> F[Fit preprocessing] --> G[Model training]
    G --> H[Model evaluation]
    D -->|Held-out rows: fitted transforms only| H
    H --> I[Model selection: Decision Tree] --> J[Saved fitted pipeline]
    J --> K[Streamlit application] --> L[Prediction]
```

The held-out set is scored with the fitted transformations and is not used to fit the model or preprocessing. Five-fold stratified cross-validation uses training data only. The Week 4 notebook documents the three-model comparison; [`train_model.py`](train_model.py) reproduces the exported tree and its evaluation. Running it is not required to use the app.

## Model comparison

Precision, recall, and F1 refer to the Churn class. CV F1 is the mean training-set cross-validation F1.

| Model | Accuracy | Precision | Recall | F1 | CV F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Logistic Regression | 0.896 | 0.742 | 0.517 | 0.609 | 0.622 |
| KNN | 0.933 | **0.807** | 0.753 | 0.779 | 0.756 |
| **Decision Tree · selected** | **0.937** | 0.779 | **0.831** | **0.804** | **0.811** |

The Decision Tree had the highest churn recall, test F1, and mean CV F1. KNN had higher precision and raised fewer false alarms, but detected **67 of 89** actual churners, seven fewer than the tree.

## Error analysis

| Actual class | Predicted Stay | Predicted Churn |
| --- | ---: | ---: |
| Stay | 460 true negatives | 21 false positives |
| Churn | 15 false negatives | 74 true positives |

True negatives are correctly cleared stayers; true positives are correctly flagged leavers. A false positive can lead to unnecessary outreach, while a false negative can leave a retention opportunity unnoticed.

| Historical case | What happened | Potential implication |
| --- | --- | --- |
| **Customer 466 · false positive** | Predicted Churn; actually Stayed. No complaint, 37 months subscribed, 4 failed calls out of 24. | The team might spend time reviewing an account that was not going to leave. |
| **Customer 76 · false negative** | Predicted Stay; actually Churned. No complaint, 37 months subscribed, 12 failed calls out of 44. | The team might miss a chance to review a customer who ultimately left. |

These are held-out examples, not estimates of financial impact.

## Project structure

```text
.
├── .streamlit/config.toml
├── AGENTS.md
├── AGENTS_for_README.md
├── README.md
├── app.py
├── churn_pipeline.py
├── train_model.py
├── styles.css
├── requirements.txt
├── run_app.bat
├── 59_Week2_EDA_Preprocessing.ipynb
├── 59_Week3_Modelling.ipynb
├── 59_Week4_Modelling.ipynb
├── artifacts/
│   ├── churn_model.joblib
│   └── metadata.json
├── data/Customer_Churn.csv
└── docs/
    ├── demo-guide.md
    ├── deployment.md
    └── screenshots/
        ├── overview.png
        ├── prediction-stay.png
        ├── prediction-churn.png
        ├── what-if-analysis.png
        ├── feature-engineering.png
        ├── evaluation.png
        └── mobile.png
```

## Run locally

The pinned dependencies were verified with **Python 3.14**. From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL printed by Streamlit (normally `http://localhost:8501`). On Windows, double-click [`run_app.bat`](run_app.bat) or use `py -3.14 -m venv .venv` and activate it with `.\.venv\Scripts\Activate.ps1` in PowerShell before running the installation and launch commands.

See the [demo and examiner guide](docs/demo-guide.md) and the [deployment guide](docs/deployment.md).

## Limitations

- The data comes from one telecom company and one 12-month observation period. Performance may not generalize to other companies, regions, or time periods.
- Churn is the minority class. The model produces both false alarms and missed leavers, so accuracy alone is not enough.
- Decision Tree leaf probabilities are not calibrated, and the app reports a class rather than presenting a score as a reliable probability.
- Observational relationships do not establish causality. Use ChurnGuard for screening and decision support, not automated retention decisions.

## Team and contributions

Roles follow the [Week 4 project notebook](59_Week4_Modelling.ipynb).

| Team member | Responsibility |
| --- | --- |
| Tairuly Nursat | Exploratory Data Analysis |
| Gaukarbek Akmaral | Machine Learning and Modelling |
| Bayandiev Alibek | Reporting and Presentation |

## Data attribution

[Iranian Churn](https://archive.ics.uci.edu/dataset/563/iranian+churn+dataset) (2020), UCI Machine Learning Repository. DOI: [10.24432/C5JW3Z](https://doi.org/10.24432/C5JW3Z). The dataset is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); that attribution applies to the dataset, not the application source code.
