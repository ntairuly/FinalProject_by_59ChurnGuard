# ChurnGuard demo guide

## Demo profiles for the live demo

The two profile cards above the form load these saved profiles without submitting a prediction.

| Input | Customer A — Active subscriber | Customer B — Low-usage subscriber |
| --- | ---: | ---: |
| Subscription Length | 40 months | 18 months |
| Age Group | 3 | 2 |
| Tariff Plan | Pay-as-you-go | Pay-as-you-go |
| Status | Active | Inactive |
| Complains | Off (0) | On (1) |
| Call Failure | 3 | 9 |
| Charge Amount | 1 | 3 |
| Frequency of use | 112 calls | 22 calls |
| Seconds of Use | 7,600 | 850 |
| Frequency of SMS | 140 | 4 |
| Distinct Called Numbers | 38 | 9 |
| Customer Value | 1,180 | 95 |
| **Prediction** | **Likely to stay** | **Likely to leave** |

The live app shows the class, not a probability. Tree leaf scores are not calibrated business probabilities.

## Three-minute live demo script

**0:00–0:55 — Project Overview.** Introduce the churn problem, point to the
UCI dataset and 80/20 split, then compare the models on the default **Recall**
view. Always predicting Stay gets 84.4% accuracy but finds none of the 89
leavers; the Decision Tree finds 74.

**0:55–1:50 — Live Prediction.** Press **Reset**, confirm **Complaint filed?**
is off, then press **Predict**: **Likely to stay**. Click **What if · Complaint
filed? No → Yes**, then press **Predict** again: **Likely to leave**. Point to
the single changed input. The comparison shows the model's response, not that
a complaint causes churn.

**1:50–2:45 — Model Evaluation.** Keep **Counts** selected. Point out 534
correct predictions, 21 false alarms and 15 missed leavers. Explain one real
mistake (Customer 76), then use the on-screen **Wrap-up** from 2:20 to 2:45.

**2:45–3:00 — Buffer.** Allow for transitions and slow responses. Save the
alternate views and technical disclosures for Q&A.

## Short answers for questions

- **What is the target?** `Churn`: 1 = customer left, 0 = stayed. There were
  446 churners out of 2,850 cleaned customers (15.6%), so the classes are
  imbalanced.
- **Why F1 and recall instead of accuracy alone?** Most customers stay, so a
  model can look accurate while missing churners. F1 balances precision and
  recall; recall matters most for finding customers who may leave.
- **What preprocessing happens inside the saved pipeline?**
  Duplicate rows are removed during dataset preparation, not during inference. `Age` is dropped because it is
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

## Rehearsal and backup

- Keep Recall and Counts selected. Leave technical details closed until Q&A.
- Rehearse aloud with a stopwatch. Target 2:45 of narration, leaving 15 seconds for transitions.
- Launch the app locally before the exam and run the complaint what-if once. Use Reset before presenting.
- If using a hosted link, verify it in a signed-out browser and keep a local copy of the project, including both files in the artifacts folder. On Windows, use the launcher if needed.
