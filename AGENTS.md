# ChurnGuard | Three-minute exam demo

## Phase 3 — Active improvements and rehearsal

**Start here. The team has completed Phases 1 and 2. Continue from the existing app.** The only active checklist is Phase 3. The archived specifications at the end preserve the model contract, data, examples and exact Wrap-up. Phase 3 overrides earlier instructions wherever they differ, including the three-row comparison limit. Do not recreate earlier screens, redo old checklists or redesign the project from scratch.

The goal is to help the audience understand three things quickly. Why does recall matter? How does the saved model respond to a changed input? What happens when it makes a mistake? Keep the current visual identity, exactly three tabs and an English interface. The presentation lasts **at most 180 seconds**, followed by a separate three-minute Q&A.

### Demo path and timing budget

Use this table for development and rehearsal only. Keep timers, speaker notes and exam instructions out of the UI. Target **2:45 for the spoken walkthrough**, leaving 15 seconds for navigation, prediction latency and handoffs. Keep all three tabs usable without opening technical details.

| Elapsed time | Screen | Action |
| --- | --- | --- |
| 0:00–0:15 | Project Overview | Explain who might leave and why retention teams care. |
| 0:15–0:30 | Project Overview | Point to the UCI data, cleaning and 80/20 split. |
| 0:30–0:45 | Project Overview | Compare the three models on recall and identify the Decision Tree. |
| 0:45–0:55 | Project Overview | Contrast the 84.4% always-Stay baseline with 74 of 89 leavers detected. |
| 0:55–1:15 | Live Prediction | Load the verified starting profile, confirm the complaint status and click Predict. |
| 1:15–1:35 | Live Prediction | Use the complaint what-if control and click Predict again. |
| 1:35–1:50 | Live Prediction | Point to the one changed field and explain the two actual results. |
| 1:50–2:10 | Model Evaluation | Point out 534 correct predictions, 21 false alarms and 15 missed leavers. |
| 2:10–2:20 | Model Evaluation | Explain one real mistake, preferably Customer 76. |
| 2:20–2:45 | Model Evaluation | Present the exact Strength, Limitation and Bottom line from the archived Wrap-up. |
| 2:45–3:00 | Shared buffer | Allow for transitions and slow responses. Finish early if possible. |

**Default view:** Recall selected, confusion matrix in counts, explanations closed, comparison compact and the Wrap-up visible. Never require a metric switch, tooltip, extra page or expander for the main talk. Reserve feature calculations, decision rules, cross-validation details, percentage views and optional cost scenarios for questions. Do not add loading delays.

### How to work and resume

1. Inspect the working tree, relevant source files, metadata, current saved pipeline and latest progress notes. Preserve user edits. Keep a recoverable copy of the working version, including uncommitted changes, outside the deployable app before editing code. Reuse an up-to-date backup when resuming.
2. Check whether each improvement is already present. Verify and reuse it, then start at the first open Phase 3 item. Make targeted edits to the current components. Do not reset the repository, retrain, modify artifacts, change feature encodings, add unrelated dependencies or deploy automatically.
3. Continue through the checklist, focused tests and the final handoff. After each milestone update only the Phase 3 checklist and resume notes. Mark verified requirements with `[x]`. Leave blocked checks open, record the precise reason and continue independent work. For optional features, a documented decision to skip is enough.
4. Preserve the user's three-minute limit if space or time is tight. First remove duplicate copy, then collapse extra explanations and defer optional controls. Never hide Predict, the live result, the comparison summary or the conclusion. Keep type readable at 100% zoom.

### Phase 3 checklist

- [x] P3.1 — Inspect the existing Phase 2 app, preserve the current state and identify which Phase 3 improvements already work.
- [x] P3.2 — Add the always-Stay comparison and verified cross-validation summary. Refine chart labels and spacing.
- [x] P3.3 — Add the submitted-profile feature calculations with correct zero-call and threshold behavior.
- [x] P3.4 — Polish the presets, Predict and what-if controls. Limit the comparison preview to three rows and verify state handling.
- [x] P3.5 — Add the compact metric visualization and row-percentage switch while preserving the default demo views.
- [x] P3.6 — Review the real decision path and optional enhancements. Implement reliable additions or record the reason for deferral.
- [x] P3.7 — Test the saved pipeline, data displays, comparison and layout. Fix regressions and repeat affected checks.
- [x] P3.8 — Rehearse the full three-tab flow, report timings honestly and provide a concise final handoff.

### Phase 3 resume notes

- **Current status:** Phase 3 complete. Reset → Predict returned Stay; complaint No → Yes → Predict returned Leave with exactly one changed input. Reverse returned Stay; Customer A stayed and Customer B left. Local browser walkthrough and visuals passed at 1366×768, 1440×900, 1920×1080 and 390×844.
- **Next action:** Use the out-of-app 2:45 narration target and 15-second buffer. Measured warm browser interactions took 2.8–3.3 seconds without speech; a full timed spoken rehearsal and public deployment were not performed.
- **Last verified result, backup, blockers and optional deferrals:** Verified backup: /tmp/vscode-agent-codex-sandbox-jxTFj0/churnguard-p3.3mvDm1/workspace.tar.gz. Saved model hash unchanged. Decision path deferred because transformed thresholds need validated inversion for an original-unit explanation; hypothetical cost simulator deferred to keep the demo focused; use browser fullscreen instead of custom presentation mode.

### 01 Project Overview

**Always-Stay baseline — required.** In the existing Model comparison area, add one short, readable sentence instead of another card.

> Always predicting Stay gives 84.4% accuracy but catches 0 of 89 churners.

Derive the reference from the held-out set. There are 460 + 21 = 481 actual stayers among 570 records. The baseline scores 481/570 accuracy and 0/89 churn recall. It is a simple reference rule, separate from the three trained models. Keep the Decision Tree's test accuracy of 93.7% and recall of 74/89 (83.1%) easy to compare. Default to Recall on a fresh session. Preserve the user's selection across unrelated reruns.

**Cross-validation — required, secondary.** Use one unobtrusive detail line or an accessible disclosure inside the current comparison area. Verify the reported values in metadata or the Week 4 notebook before using them.

> 5-fold stratified cross-validation · Mean churn F1 0.811 ± 0.029

Explain on request that the figures are the mean and standard deviation across five training-set folds. Keep the held-out F1 of 0.804 clearly distinct. Do not run training or cross-validation in the app. If a source differs, investigate and report the discrepancy.

**Hero metric switch — for questions.** Retain the existing recall dot matrix as the initial view. Allow a compact Recall / Precision / Accuracy choice within the same space. Reuse the existing comparison selector if it simplifies the page. If shared, keep F1 available in the comparison and clearly label the hero metric at all times. Derive counts from the saved confusion matrix, include a text equivalent and keep the panel height stable.

| View | Numerator and denominator | Graphic and labels |
| --- | --- | --- |
| Recall | 74/89 = 83.1% | 74 detected and 15 missed among actual leavers |
| Precision | 74/95 = 77.9% | 74 correct flags and 21 false alarms among flagged customers |
| Accuracy | 534/570 = 93.7% | Proportional bar with 534 correct and 36 incorrect |

Use exactly 89 or 95 dots for the first two views. Use a bar for accuracy. Do not change the submitted profile, reset history or force the presenter to switch metrics.

**Projector polish.** Give the chart labels roughly 2–3 px more size where space allows. Align values outside the bars and reserve room so no labels clip. Reduce empty space above captions. Keep the hero compact, balance its two sides and retain legible icons and counts in the data flow. Use a slim selected-tab underline and a visible keyboard focus indicator. Display a team number only if confirmed by the team.

### 02 Live Prediction

**Feature engineering — required for Q&A.** Add a collapsed “How the model uses 12 inputs” section below the submitted result or inside the existing explanation. Use the last submitted snapshot and the actual fitted pipeline's feature engineering before power transformations. Never mix unsubmitted edits with a previously scored prediction. Explain that 12 raw inputs become 14 model features.

| Added feature | Actual rule | Example with 9 failures and 22 calls |
| --- | --- | --- |
| Failure Rate | Failures divided by call count. Set to 0 when call count is 0. | 9 ÷ 22 = 0.409 |
| High Failure | 1 only when failures exceed the fitted training median of 6. | 9 > 6 → Yes |

Display the submitted values, formula and result dynamically. Show the ratio as a decimal, without clipping it to 1. For zero calls, explain the fallback without displaying division by zero. Read the threshold from the fitted transformer when available. Do not fit it again. Clear the panel on Reset. Confirm that 6 failures yields No and 7 yields Yes.

**Inputs and what-if — required.** Make the two existing customer cards shorter and use a compact, clearly labeled Reset control. Prefer “Call duration (seconds)”, “Inactive” and “Additional inputs (6)” for display. Preserve internal names and values. Keep all 12 fields editable. Retain precise numeric entry, a prominent Predict button and the current class-first result.

Make the existing complaint what-if action easy to find. Show “Complaint filed? No → Yes” or the reverse and a short hint such as “Uses the last submitted profile. Replaces unsaved edits. Click Predict to compare.” Avoid an additional modal or automatic prediction. Copy the most recent submitted snapshot, change only the complaint flag and wait for Predict. The other 11 inputs must remain identical. If both predictions agree, show that honestly. Do not imply that filing a complaint causes churn.

**Prediction comparison — required.** Replace “Compare submissions” with “Prediction comparison”. Display the previous and current classes side by side with distinct text and color. Show the actual number of changed inputs out of 12. For one change, show a single line. For zero changes, say “No inputs changed”. For multiple changes, show up to **three** compact rows. If N exceeds 3, put only the remaining rows behind “View N−3 more changes”, using the calculated number. For 11 changes, show three rows and “View 8 more changes”. Do not repeat rows or leave a second table visible when collapsed. Preserve the last two submissions across reruns and tab switches.

**Actual decision path — for questions, if reliable.** Reuse or extend the current “How did the model decide?” disclosure. Compute the path for the last submitted profile with the fitted preprocessing and tree's `decision_path()`. Show a compact sequence of real tested features, branches and the final class. Mark any omitted steps. Show raw thresholds only after verified inversion of transformations. Never compare a raw input with a transformed threshold. If reliable display is impractical, retain the factual feature summary and document the limitation. Global importance does not explain a particular customer's prediction.

### 03 Model Evaluation

**Counts / Row percentages — for questions.** Keep counts selected initially. Preserve actual classes in rows, predicted classes in columns, and the existing labels and linked historical examples. Calculate each percentage using its own actual-class row total. Label the view “Percent of each actual class”. Keep the overall summary bar in counts.

| Actual class | Predicted Stay | Predicted Churn |
| --- | ---: | ---: |
| Stayed (481) | 460 / 481 = 95.6% | 21 / 481 = 4.4% |
| Churned (89) | 15 / 89 = 16.9% | 74 / 89 = 83.1% |

Keep both real cases visible. During the talk, explain only one. Keep the three exact Wrap-up statements from Phase 1 unchanged and visible as the last substantive content. Do not duplicate them in a new section.

### Optional only after the main demo passes

- **Business impact simulator.** If useful and space permits, put it inside a closed Q&A disclosure before the Wrap-up. Two nonnegative hypothetical inputs estimate cost per false alarm and per missed leaver. Use the actual error counts. For $10 and $100, show 21 × $10 = $210 and 15 × $100 = $1,500, totaling $1,710. Label it “Illustrative scenario based on hypothetical costs. Actual business costs were unavailable.” Do not present this as measured savings or an established business loss.
- **Presentation mode.** Skip this if ordinary browser fullscreen already works. Otherwise offer a compact toggle that hides only nonessential hints and footer content, preserves required attribution access and improves chart readability. Keep navigation, inputs, predictions, comparisons and conclusion available. Preserve all state when toggling. Never add a fourth page.

### Verification and handoff

- Run locally with the existing saved model. Verify both presets, Reset, precise manual input, zero calls, 6 versus 7 failed calls, identical submissions and comparisons with 1, 3, 4 and 11 changes. Check the complaint experiment in both directions, stale results, switching tabs, metric toggles and reset behavior.
- Rehearse Reset → Predict → toggle complaint via what-if → Predict. Record the real classes and confirm exactly one field changed. A previous reproduction suggested Stay → Churn. Never hardcode this. If the class stays the same, preserve that outcome and give the team a second verified example with clear steps.
- Validate the baseline, metric denominators, CV labels, matrix orientation, exact Wrap-up and any optional calculations. Review all three tabs at 1366×768 and 1440×900 at 100% zoom, then check wide desktop and a phone layout where possible. Check keyboard access, legibility, clipping and scrolling. Keep Predict and the result visible together on a laptop.
- Time the main path including two actual predictions, transitions and spoken explanation if possible. If it exceeds 180 seconds, simplify the default view and retest. Distinguish measured UI time, an estimated narration budget and a full spoken rehearsal. Never claim a timed pass based on estimates alone.
- Report changes, backup location, verified inputs and outcomes, timings, checks that could not run and any skipped options. Update the Phase 3 notes. Do not publish or push the app.

---

## Phase 2 — Completed design and UX update (reference only)

The team confirmed completion. The following material documents the existing design and behavior. Do not reopen this phase or treat older action language as unfinished work. Use Phase 3 for current scope, priorities, timing, resume notes and acceptance checks.

### Design direction and constraints

Create one polished, distinctive telecom retention dashboard. Take inspiration from the clear hierarchy of Stripe Dashboard, Linear and Vercel while retaining the ChurnGuard shield and original identity. Use English throughout the app. The exam presentation lasts **three minutes**, followed by three minutes of questions. Keep exactly three main tabs and budget 60 seconds for each. Keep optional details closed by default. The main story must work without extra clicks beyond navigation and the live predictions.

The reference screenshots show a two-row header, orange outlines around tabs and content, four similar metric cards, a long dataset sentence, an eleven-item comparison list and uneven spacing beside the examples. Address those specific problems through layout, hierarchy and interactions. A color-only refresh is insufficient. If screenshots are unavailable, inspect the running app and use this description.

**Priorities**

1. Preserve reliable predictions and state. Fix navigation and focus, improve legibility, add the compact hero and make the result and comparison easy to scan.
2. Deliver the recall visualization, model metric selector, profile cards, complaint experiment, evaluation layout and segmented results bar.
3. Add interactive matrix cells, a genuine decision path and subtle motion only if dependable. Avoid unrelated refactors, new services, fragile CSS, extra dependencies and competing design variants. Stay within the team's usage budget.

### Shared visual design

- Use deep navy teal `#0B2933` for the hero, dark teal `#103D3A` for headings, emerald `#0D9488` for positive indicators, coral `#F46A44` for emphasis, warm white `#F8F7F3` for the canvas, soft mint `#E5F5F0` and soft peach `#FFF0E8` for tinted surfaces, and slate `#526570` for secondary text. Adjust foreground colors as needed for accessible contrast.
- Use one modern typeface such as Plus Jakarta Sans, Manrope or Inter with reliable local or system fallbacks. Use tabular numerals, an 8 px spacing rhythm, aligned labels, modest radii and understated shadows. Use consistent Lucide-style SVG icons with text labels. Avoid decorative emojis, heavy effects, repetitive containers and marketing filler.
- Mix a dark focal area, open whitespace and grouped light panels. Keep the primary action distinct. Give controls clear hover, active and keyboard-focus states. Optional 150–250 ms transitions must respect reduced-motion preferences and never delay predictions.
- On desktop, place the shield and ChurnGuard name on the left and the three tabs on the same horizontal row where practical. Use a restrained underline or background for the selected tab. Remove unintended coral outlines around tabs and entire content panels. Keep visible keyboard focus with scoped `:focus-visible` styling. Never suppress focus globally or rely on generated class names.
- Use native Streamlit controls, current charting libraries and lightweight SVGs. Keep the existing app and deployment configuration. Design for 1366×768, 1440×900 and 1920×1080 at 100% zoom, plus mobile. Aim for one viewport per tab with minimal scrolling. Never crop content or shrink text to force it into a fixed height.

### 01 Project Overview — 60 seconds

**Hero.** Use a compact dark teal section with a restrained gradient and optional subtle telecom network or tree pattern. Keep the page controls and charts within easy view. On the left use the small label “TELECOM ANALYTICS · MACHINE LEARNING”, the headline **Will this customer leave?** and this description.

> ChurnGuard predicts telecom customer churn using a Decision Tree, helping companies identify customers who may need retention support.

**Recall.** On the right show **74 / 89**, “Actual churners identified” and **83.1% Recall**. Generate a compact dot matrix from the actual confusion matrix. Show exactly 74 detected and 15 missed churners, with a small legend, text equivalent and a visual distinction beyond color. Do not add filler dots. The denominator is the 89 actual churners.

**Data flow.** Replace the long sentence with four compact stages, consistent SVG icons and short labels. Identify the UCI Iranian Churn dataset. Show 3,150 raw records → 2,850 cleaned records after removing 300 duplicates → stratified 80/20 split with 2,280 training and 570 test records → Decision Tree classification.

**Secondary metrics.** Place **93.7% test accuracy**, **77.9% churn precision** and **0.804 churn F1** in a compact grouped summary with short captions. Recall already occupies the hero. This replaces the four equal metric cards.

**Model comparison.** Replace the static comparison table with an interactive horizontal bar chart. Provide Accuracy, Precision, Recall and F1-score controls. Default to Recall. Highlight the selected Decision Tree separately from the best value for the current metric. Label KNN as the precision leader. Use a common zero-based scale and consistent units. Read the existing metrics from metadata and validate against these reference values.

| Model | Accuracy | Precision | Recall | F1 |
| --- | ---: | ---: | ---: | ---: |
| Logistic Regression | 0.896 | 0.742 | 0.517 | 0.609 |
| KNN | 0.933 | 0.807 | 0.753 | 0.779 |
| Decision Tree | 0.937 | 0.779 | 0.831 | 0.804 |

For Recall include the insight “The Decision Tree identified seven more churners than KNN.” Keep the selection stable through unrelated reruns.

**Feature importance.** Keep the five original features and their actual, unrenormalized importance values. Emphasize Complaints, align larger labels and values, and remove excess gridlines and padding. Retain the 82.6% versus 9.8% observed churn insight and its association caveat. Consolidate repeated captions if space is tight.

### 02 Live Prediction — 60 seconds

**Workspace.** Keep two balanced desktop columns with the form on the left and result, comparison and optional details on the right. On mobile put the result directly below Predict. Keep the complaint control, Predict button and result together on a laptop.

**Selectable profiles.** Replace the ordinary preset buttons with compact selectable cards or accessible equivalents. Use an understated profile icon, a clear selected state and the actual data from the existing presets. Show **Customer A — Active subscriber** with 40 months, 112 calls and no complaint, and **Customer B — Low-usage subscriber** with 18 months, 22 calls and a complaint. Keep Reset accessible. Never reveal the predicted outcome in the profile title. Loading a profile only fills the form.

**Inputs.** Show complaint, customer status, subscription length, failed calls, call count and call duration in seconds when space permits. Put the other six editable inputs in a clearly labeled expander. Preserve every field, range, unit and registered pipeline name from Phase 1. Support precise examiner-entered values.

**Result.** Provide an initial prompt to load or edit a profile and click Predict. After submission, show a small prediction label, meaningful status icon, large “Likely to stay” or “Likely to leave” text, a short interpretation, suggested service action and compact submitted-profile summary. Use teal for Stay and warm coral for Churn. Keep stale results clearly labeled. Omit misleading confidence gauges, artificial delays and invented explanations.

**What-if interaction.** After a submission, offer “What if this customer files a complaint?” or “What if this customer had no complaint?” as appropriate. Use a copy of the last submitted profile as the starting point. Change only `Complains`, preserve the other 11 inputs and load that copy into the editable form. Make the starting point clear if there are unsaved edits. Wait for an explicit Predict click. Only a real submission advances history. If the class stays the same, explain that the other characteristics also matter. Never assume or force a class change.

**Comparison.** Replace the long bullet list with Previous → Current status labels and the actual changed-input count out of 12. For one change, show the exact field and values, for example “Complaint filed? No → Yes”. For several changes, show a Feature / Previous / Current table with at most four changes initially visible. Add “View all N changes” only when more remain. Derive N from the actual comparison. Handle identical submissions explicitly. Keep the last two independent snapshots and the Phase 1 Reset behavior.

**Optional explanation.** Under “How did the model decide?” use the saved pipeline's fitted transformations and actual `decision_path()`. Show real nodes and the final class in a short connected flow. Label omitted steps and allow expansion of long paths. Display original-unit thresholds only when correctly converted. If a faithful path is impractical, keep the factual profile summary and record the omission. Never invent rules or interpret global feature importance as a local explanation.

### 03 Model Evaluation — 60 seconds

**Performance summary.** Add a compact, proportional horizontal bar for all 570 held-out records with labeled counts for 534 correct, 21 false positives and 15 false negatives. Use the actual counts to determine segment widths.

**Matrix and error cases.** Preserve the Phase 1 matrix orientation and historical records. Use large, legible values, consistent cells and clear row and column labels. Visually link 21 false positives with Customer 466 and 15 false negatives with Customer 76. Distinguish predicted and actual outcomes, keep the verified profile details and give business impact its own line. Align both cards and eliminate wasted vertical space.

**Optional interaction.** Selecting 21 highlights Customer 466. Selecting 15 highlights Customer 76. Selecting 74 explains true positives and selecting 460 explains true negatives. Use accessible controls if practical. Keep the main findings and both mistakes understandable without interaction.

**Wrap-up.** Reserve the final 20–30 seconds for the **exact three English statements in the Phase 1 Wrap-up section below**. Use that text as the single source of truth, including the bold values. Keep balanced soft mint and peach cards with checkmark and warning icons and a full-width dark teal conclusion banner with white text. The Wrap-up remains visible, followed only by the minimal attribution footer.

---

## Phase 1 — Reference for the existing implementation

The following baseline is retained for data, functionality, verification and exact copy. It is not a second task list. Apply Phase 3 first and retain the completed Phase 2 layout elsewhere. In particular, use its compact hero, grouped secondary metrics, interactive comparison and profile cards. Do not restore older UI elements or start a new project.

## Technical boundaries

- Inspect `app.py`, `styles.css`, `churn_pipeline.py`, `artifacts/metadata.json`, the saved model, `requirements.txt` and the existing launch instructions where available. Consult the supplied Week 4 notebook, screenshots and exam guide if accessible. They are references. This file contains the requested design and content.
- Keep Streamlit and preserve compatibility with Streamlit Community Cloud. The public app must work without login on laptops and phones. Do not publish, push or deploy automatically.
- Load the existing fitted Decision Tree pipeline from `artifacts/churn_model.joblib` using the current trusted loading code. Cache it with `st.cache_resource` where appropriate. Never retrain, refit, replace or modify the model, dataset or preprocessing. Preserve compatible dependencies, feature order, names, ranges and category encoding.
- Preserve the two derived features. **High Failure** is 1 when failed calls exceed the training median of 6. **Failure Rate** is failed calls divided by call count, with zero used for zero calls. Let the existing pipeline compute both.
- Use the saved pipeline for every live result, including presets. Never hardcode predictions, manufacture explanations or alter inputs silently to obtain a desired class.
- Use existing metadata for reported metrics and charts where available. Cross-check against the reference values below. If sources conflict, investigate and report any unresolved difference instead of inventing a reconciliation.
- Keep dependencies minimal. No external APIs, authentication, database, chatbot or separate slide deck.

## Presentation and layout

Use exactly **three main tabs** in this order. These times are rehearsal targets. Do not display timers, speaker notes or exam instructions in the app.

| Tab | Time | What the audience should understand |
| --- | --- | --- |
| 01 Project Overview | 0:00–1:00 | First 30 seconds for the problem and data, next 30 for model choice and results |
| 02 Live Prediction | 1:00–2:00 | Two live predictions, what changed and what the predictions mean |
| 03 Model Evaluation | 2:00–3:00 | Errors and real cases, then 20–30 seconds for the Wrap-up |

Use a compact header with the ChurnGuard shield, name and clearly highlighted active tab. Preserve dark teal, warm orange, cream backgrounds, rounded cards, restrained shadows and readable typography. Use consistent spacing and strong contrast for a classroom projector. Pair colors with labels or icons.

Design for 1366×768 and 1440×900 at 100% zoom. Aim for one screen per tab with minimal scrolling. Prioritize readable text over forcing everything into a fixed height. Keep the main demo visible without opening optional technical details. Stack columns on mobile and avoid horizontal overflow.

Remove the oversized hero, repeated pipeline explanations, redundant charts and statistics, excessive whitespace, long technical paragraphs and large empty placeholders. Remove the “No login required”, “Saved model · no retraining” and “Built for live demo” badges. Avoid decorative animations and marketing filler.

## 01 Project Overview

Use the headline **Will this customer leave?**

Use this concise introduction.

> ChurnGuard predicts telecom customer churn using machine learning, helping companies identify customers who may need retention support.

Identify the **UCI Iranian Churn dataset**. Show a compact flow with 3,150 original records → 300 duplicates removed → 2,850 cleaned records → 2,280 training / 570 testing → Decision Tree.

Show four small cards with **93.7% test accuracy**, **83.1% churn recall**, **77.9% churn precision** and **0.804 churn F1**. Add short, meaningful captions such as “74 of 89 actual churners identified” and “74 of 95 churn flags were correct”.

Below the cards, use two columns.

**Left — Model comparison**  
Highlight the selected Decision Tree and explain that it had the highest churn recall and F1 among the three models.

| Model | Test accuracy | Churn recall | Churn F1 |
| --- | ---: | ---: | ---: |
| Logistic Regression | 89.6% | 51.7% | 0.609 |
| KNN | 93.3% | 75.3% | 0.779 |
| Decision Tree | 93.7% | 83.1% | 0.804 |

**Right — Top five features**  
Use a compact horizontal bar chart with actual model or metadata importances. The expected features are Complaints, Seconds of Use, Status, Subscription Length and Failure Rate. Use readable display names. Keep the original importance scale without renormalizing the top five.

Add one short observation. In the cleaned data, 82.6% of customers who filed a complaint churned, compared with 9.8% of those who did not. This is an association. It does not establish causation.

## 02 Live Prediction

Use roughly 60% of the width for inputs and 40% for the result and comparison. On a laptop, the complaint toggle, Predict button and result should be visible together. On mobile, place the result directly below Predict.

### Inputs and controls

Keep all 12 raw inputs editable, with clear labels and units. The examiner may request exact numbers. Prefer compact number inputs for large ranges and use toggles or dropdowns for categories. Group fields logically. Keep frequent controls visible and allow less common fields in a clearly labeled expander with their values preserved.

Use these existing reset values for the controlled demonstration. The internal feature names must remain unchanged.

| Pipeline feature | Reset value |
| --- | --- |
| Subscription Length | 33 months |
| Age Group | 3 |
| Tariff Plan | Pay-as-you-go (0) |
| Status | Active (0) |
| Complains | No (0) |
| Call Failure | 4 |
| Charge Amount | 1 |
| Frequency of use | 65 calls |
| Seconds of Use | 4,200 |
| Frequency of SMS | 35 |
| Distinct Called Numbers | 22 |
| Customer Value | 420 |

Add **Customer A — Active user**, **Customer B — Low usage** and **Reset** above the form. Reuse the existing low-risk and high-risk profiles respectively without revealing their predicted outcomes in the labels. Loading a profile fills the fields. The user must still click **Predict**. Reset restores the defaults and clears results and comparison history.

### Results and comparison

- Show **Likely to stay** in teal or **Likely to leave** in warm orange with a short, appropriate service suggestion. Keep the predicted class dominant. A service review is a suggestion, never a guaranteed intervention.
- Avoid a large percentage gauge. If showing an optional probability, explain that an uncalibrated tree leaf score can be 0% or 100% and does not guarantee an individual outcome.
- Use `st.session_state` to preserve the last two submitted profiles and their actual predictions. Store independent snapshots. Loading a preset, editing a field, rerunning Streamlit or switching tabs must not count as a prediction or destroy the previous submitted result.
- After the first submission, show the result. After the second, show **Previous** and **Current** predictions and only the changed fields with their old and new values. Handle unchanged inputs and multiple changes compactly. Each further submission advances the pair by one.
- When inputs are edited, label the existing result as the last submitted prediction or mark it stale. Never imply that edited values have already been scored. A visible “Last submitted prediction” label is suitable for a Streamlit form.
- If practical, include **How did the model decide?** in a collapsed section. Use the actual tree's `decision_path()` after fitted preprocessing. Translate thresholds to original units only if correct. Otherwise show a factual profile summary. Global feature importance cannot explain a specific prediction by itself.

### Required live rehearsal

1. Press Reset, confirm Complains is off, then click Predict.
2. Change only Complains to Yes and click Predict again.
3. Verify the comparison shows exactly one change, “Complaint filed? No → Yes”.
4. A local reproduction suggested Stay → Churn. Check both outputs with the actual saved pipeline. If different, retain the genuine predictions and identify a verified alternative pair for the demo, preferably changing just one input. Report the steps.
5. Also score both existing presets. Verify that switching between them preserves the previous submitted result until Reset.

## 03 Model Evaluation

Use the heading **Where does our model succeed and fail?** Keep this tab compact enough to present the errors and conclusion together.

**Left — Confusion matrix**  
Label rows as actual and columns as predicted. Use teal for correct predictions and warm orange for errors. Show readable counts and labels.

| Actual / Predicted | Stay | Churn |
| --- | ---: | ---: |
| Stayed | 460 | 21 |
| Churned | 15 | 74 |

Summarize **534 correct**, **21 false positives** and **15 false negatives** out of 570 test records.

**Right — Two real mistakes**  
Use two compact cards from the Week 4 notebook. These are historical test examples. Do not submit partial records to the live model or invent missing inputs.

| Detail | Customer 466 | Customer 76 |
| --- | --- | --- |
| Error | False positive | False negative |
| Subscription | 37 months | 37 months |
| Complaint | No | No |
| Failed calls | 4 | 12 |
| Calls | 24 | 44 |
| Customer Value | 161.955 | 179.760 |
| Predicted | Churn | Stay |
| Actual | Stayed | Churned |
| Business impact | Potentially unnecessary retention expenses | Missed opportunity to retain a customer |

### Wrap-up

Make **Wrap-up** the last meaningful section on the Model Evaluation tab. It replaces any earlier generic conclusion. Do not hide it in an expander or add a fourth tab. Use the following English text exactly, including the highlighted values.

**Strength:** Churn recall is **0.831** — the Decision Tree found **74 of the 89** customers who actually churned. Churn F1 is **0.804**, the best of the three models.

**Limitation:** The model was trained on one **12-month dataset from a single telecom company**, so it may not generalize to other companies or future periods.

**Bottom line:** It is a useful screening tool, not a guarantee.

Place Strength and Limitation in balanced side-by-side cards. Use soft teal with a checkmark for Strength and soft orange with a warning icon for Limitation. Put the Bottom line in a full-width dark teal banner with white text underneath. Keep the text readable from a projector and short enough to present in 20–30 seconds. Follow it only with a minimal footer carrying the existing dataset attribution and project information.

## Final acceptance checks

Run the app locally with the existing environment. Perform the following checks using the actual saved model and the browser where available.

1. All three tabs open without errors. The app loads the saved pipeline and performs no training. No extra main pages appear.
2. Test both presets, Reset, manual entry, a zero-call profile, repeated identical submissions, the complaint toggle scenario and a multi-field change. Confirm the current result, history and comparison stay consistent across tab switches.
3. Verify the metric cards, model comparison, chart values, matrix orientation and totals, historical examples and all three exact Wrap-up statements.
4. Visually inspect the two target laptop sizes and a phone layout. Check for clipped labels, tiny text, excessive scrolling, overlaps and horizontal overflow. Verify the key controls and result are visible together on laptop.
5. Rehearse the complete main flow in order. Allow 60 seconds per tab, including two actual predictions and the final conclusion. Simplify lower-priority content if the walkthrough is too long. Keep all required facts and controls. Distinguish estimated timing from an actual timed run.
6. Check deployment readiness without publishing changes. If browser, model or public-link testing is unavailable, identify what was left unverified. Do not mark untested behavior as passed.

Finish with a concise report listing changed files, backup location, tests passed, verified demo inputs and outputs, and remaining issues. If work was interrupted, leave enough detail in **Phase 3 resume notes** for the next session to continue from the first unfinished item.
