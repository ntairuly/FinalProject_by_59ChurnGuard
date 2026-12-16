# ChurnGuard — Customer Churn Prediction App

ChurnGuard is a Streamlit web app for the **Introduction to Machine Learning**
final project. It predicts whether a telecom customer is likely to churn using
the saved Decision Tree pipeline from the Week 4 report.

![ChurnGuard home screen](docs/home.png)

![ChurnGuard churn prediction](docs/prediction.png)

The app is built around the final-exam checklist:

- opens from a public link without login;
- has a title and a short explanation of the prediction;
- provides sliders, drop-downs and a toggle for the customer inputs;
- has a **Predict churn risk** button with a clear prediction card;
- loads `artifacts/churn_model.joblib` and never retrains while predicting.

## Quick start (local backup)

Python 3.12 is recommended. From this folder:

Extract the ZIP to a normal folder before starting the app.

On Windows, the easiest option is to double-click **`run_app.bat`**. It finds
Python, installs the requirements on the first run, starts Streamlit and opens
the app in your browser. If the app is already running on port 8501, it just
opens the existing app.

Or run the two commands manually:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the URL printed by Streamlit (`http://localhost:8501` by default).
On Windows, `py -3.12` can be used instead of `python`.

## Deploy a public link (Streamlit Community Cloud)

1. Create a **public** GitHub repository, for example `churnguard-app`.
2. Upload the **contents of this folder** to the repository (not the parent
   folder). Keep the structure:

   ```text
   app.py
   churn_pipeline.py
   styles.css
   requirements.txt
   artifacts/churn_model.joblib
   artifacts/metadata.json
   ```

   The dataset, `train_model.py`, `README.md` and `.streamlit/config.toml` are
   useful extras for the project and for reproducibility. They are not required
   to run the app, but the `.streamlit` folder must be created exactly if you
   want the same local theme settings.

3. Go to <https://share.streamlit.io>, sign in with GitHub and choose
   **Create app → Deploy a public app from GitHub**.
4. Select your repository and branch (`main`). Set **Main file path** to
   `app.py`. In **Advanced settings**, choose Python 3.12.
5. Click **Deploy** and wait for the build to finish. Copy the public URL,
   open it on your phone and verify that it works without logging in.

Official deployment guide:
<https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy>.

The app sleeps after a period of inactivity. Open the link 15–30 minutes before
the demo to wake it up.

## Demo profiles for the live demo

The two buttons above the form load these saved profiles:

| Input | Low-risk example | High-risk example |
| --- | ---: | ---: |
| Subscription Length | 40 months | 18 months |
| Age Group | 3 | 2 |
| Tariff Plan | Pay-as-you-go | Pay-as-you-go |
| Status | Active | Non-active |
| Complains | Off (0) | On (1) |
| Call Failure | 3 | 9 |
| Charge Amount | 1 | 3 |
| Frequency of use | 112 calls | 22 calls |
| Seconds of Use | 7,600 | 850 |
| Frequency of SMS | 140 | 4 |
| Distinct Called Numbers | 38 | 9 |
| Customer Value | 1,180 | 95 |
| **Prediction** | **Likely to stay** | **Likely to churn** |
| **Churn probability** | **0%** | **100%** |

The 0% and 100% scores are expected for this Decision Tree: a leaf can contain
only stayers or only churners. These are leaf scores, not calibrated business
probabilities. This is a good limitation to mention during the questions.

## Three-minute live demo script

**0:00–0:30 — The problem.**
“Customers leaving is expensive for a telecom company. The app predicts churn
probability for one customer using 12 features from the Iranian Churn dataset.
The data was collected over 12 months; the features describe the first 9 months
and the label is measured at month 12.”

**0:30–1:00 — The model.**
“We compared Logistic Regression, KNN and a Decision Tree. The Decision Tree won:
93.7% test accuracy, 0.804 churn F1 and 0.831 recall. It found 74 of the 89
test customers who actually left. The app loads the saved pipeline, so no
retraining happens.”

**1:00–2:00 — Live demo.**

1. Open the public link.
2. Click **Low-risk example**, then **Predict churn risk**. Explain:
   “No complaint, active status, high usage and high customer value — the model
   predicts this customer stays. The score is 0% because the leaf is pure.”
3. Click **High-risk example**, then **Predict churn risk**. Explain:
   “A complaint, non-active status, low usage and low value — the model predicts
   churn. The suggested next step is a retention check-in.”
4. If the examiner gives different inputs, enter them directly and press Predict.

**2:00–2:30 — Wrap up.**
“The main strength is high recall: the tree catches most churners and its split
rules are easy to follow. The main limitation is that this is one historical
dataset, the tree probabilities are not calibrated, and the data only shows
associations — not causes.”

## Short answers for questions

- **What is the target?** `Churn`: 1 = customer left, 0 = stayed. There were
  446 churners out of 2,850 cleaned customers (15.6%), so the classes are
  imbalanced.
- **Why F1 and recall instead of accuracy alone?** Most customers stay, so a
  model can look accurate while missing churners. F1 balances precision and
  recall; recall matters most for finding customers who may leave.
- **What preprocessing happens inside the saved pipeline?**
  Duplicate rows are removed before training. `Age` is dropped because it is
  redundant with `Age Group`. Tariff Plan and Status are encoded as 0/1.
  The pipeline creates `High Failure` (call failures above the training median
  of 6) and `Failure Rate` (call failures divided by frequency of use, 0 when
  there are no calls). It applies Yeo–Johnson to nine skewed features. The tree
  does not use StandardScaler.
- **Why does the tree have no scaling?** Trees split on thresholds; scaling
  would not change the order of values. Logistic Regression and KNN were scaled
  during the comparison.
- **Why did the Decision Tree beat KNN?** Similar F1, but higher recall: it
  detected 74 churners versus 67 for KNN, at the cost of 21 false alarms versus
  16. For retention, missing a leaver is usually more costly than an extra
  check-in.
- **What does the app load?** `artifacts/churn_model.joblib`, a fitted
  scikit-learn `Pipeline` containing feature engineering, the power transforms
  and the Decision Tree. `joblib.load` is cached by `st.cache_resource`.
- **What are the main limitations?** One telecom company, 12 months, observational
  data, 300 exact duplicates removed, and uncalibrated leaf probabilities.
  Predictions should support retention decisions, not replace them.

## Rebuild the saved model (optional)

The exported model is already included. To reproduce it:

```bash
python train_model.py
```

This reads `data/Customer_Churn.csv`, uses `random_state=42` and the report's
stratified 80/20 split, and writes:

- `artifacts/churn_model.joblib`
- `artifacts/metadata.json`

The saved pipeline reproduces the report's test results:

| Metric | Value |
| --- | ---: |
| Accuracy | 93.7% |
| Precision (churn) | 0.779 |
| Recall (churn) | 0.831 |
| F1 (churn) | 0.804 |
| 5-fold CV F1 | 0.811 |
| Confusion matrix | TN 460 · FP 21 · FN 15 · TP 74 |

## Project files

| File | Purpose |
| --- | --- |
| `app.py` | Streamlit user interface, prediction card and model report |
| `churn_pipeline.py` | Feature engineering and saved Pipeline definition |
| `train_model.py` | Reproducible training and artifact export |
| `styles.css` | Custom visual design and mobile layout |
| `artifacts/churn_model.joblib` | Saved fitted model (used by the app) |
| `artifacts/metadata.json` | Metrics, feature importance and demo profiles |
| `data/Customer_Churn.csv` | UCI dataset used for reproducibility |
| `requirements.txt` | Pinned Python dependencies |
| `.streamlit/config.toml` | Streamlit theme and server settings |
| `run_app.bat` | One-click Windows launcher for local backup |
| `docs/` | App screenshots used in this README |

## Data attribution

Iranian Churn dataset, UCI Machine Learning Repository,
<https://archive.ics.uci.edu/dataset/563/iranian+churn+dataset>,
DOI 10.24432/C5JW3Z, CC BY 4.0.

Course project: Introduction to Machine Learning, Week 4 final report.
