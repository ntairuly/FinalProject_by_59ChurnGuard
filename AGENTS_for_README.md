I want you to completely rewrite and modernize the existing
README.md for our ChurnGuard machine learning project.

The current README is outdated and contains screenshots
from an earlier single-page prototype.

The application has already been redesigned and now has
three main tabs with additional machine learning features.

This task is focused on DOCUMENTATION AND SCREENSHOTS.

Do not redesign the application again.
Do not restart previous development phases.
Do not retrain or modify the machine learning model.

==================================================
1. INSPECT THE CURRENT PROJECT
==================================================

Read the existing AGENTS.md as project context.

Inspect the actual current implementation, including:

- app.py
- churn_pipeline.py
- styles.css
- requirements.txt
- artifacts/metadata.json
- train_model.py
- Existing README.md
- Existing docs directory
- Other relevant project files

Understand which features have actually been implemented.

The existing application and verified project artifacts
are the source of truth.

Do not describe planned or unfinished features as completed.

==================================================
2. MANDATORY: CAPTURE NEW REAL SCREENSHOTS
==================================================

You must personally capture NEW screenshots of the
CURRENT running application.

Do not simply provide instructions telling me how to
take screenshots.

Start the existing Streamlit application locally using
the appropriate Python environment.

For example:

python -m streamlit run app.py

Open the actual running application in a browser.

Use available browser automation and screenshot tools,
such as the built-in browser or Playwright when available.

Interact with the actual application and capture screenshots
of its different tabs, predictions and interactive states.

Save real PNG image files inside:

docs/screenshots/

IMPORTANT:

- Do not reuse screenshots from the previous prototype.
- Do not generate artificial screenshots.
- Do not use AI image generation.
- Do not create HTML mockups of the interface.
- Do not fake predictions or model results.
- Do not insert placeholder images.
- Do not permanently modify the application to improve
  its appearance in screenshots.

If one screenshot method fails, try another available
browser-based method before declaring a blocker.

Do not add browser automation dependencies to the production
requirements.txt.

==================================================
3. REQUIRED SCREENSHOTS
==================================================

Capture the following screenshots where the corresponding
features exist.

01. overview.png

Open Project Overview.

Show:
- ChurnGuard navigation and branding
- Hero section
- Recall visualization
- Dataset processing stages
- Performance metrics
- Model comparison
- Feature importance

Use Recall as the selected comparison metric.

02. prediction-stay.png

Open Live Prediction.

Load a verified customer profile that produces
"Likely to stay".

Click Predict and capture the completed prediction.

03. prediction-churn.png

Load a verified customer profile that produces
"Likely to leave".

Click Predict and capture the completed prediction.

04. what-if-analysis.png

Reset the customer profile.

Generate the first prediction.

Change only the complaint status using the existing
what-if functionality.

Generate the second prediction.

Capture the actual before-and-after comparison,
including the changed input and resulting predictions.

05. feature-engineering.png

If the application includes feature engineering explanations,
expand the relevant section.

Show the actual calculated Failure Rate and High Failure
features for a submitted customer.

If a real Decision Tree decision-path visualization exists,
capture it as an additional screenshot.

06. evaluation.png

Open Model Evaluation.

Capture:
- Overall prediction statistics
- Confusion matrix
- False positive example
- False negative example
- Strength and limitation
- Final Wrap-up

07. mobile.png

Use an appropriate mobile browser viewport,
approximately 390x844 or 393x852.

Capture a clean mobile view of the actual application.

==================================================
4. SCREENSHOT QUALITY REQUIREMENTS
==================================================

Use consistent desktop viewport dimensions.

Recommended:
- 1600x1000
- 1440x900
- 1920x1080

Choose the resolution that presents the application
most clearly.

Use a high device pixel ratio if supported.

Before capturing each screenshot:

- Wait until Streamlit finishes rendering.
- Wait until all charts and fonts are loaded.
- Ensure there are no loading indicators.
- Close temporary dropdowns and irrelevant tooltips.
- Avoid accidental hover and focus states.
- Ensure important content is visible.
- Avoid capturing browser toolbars, address bars,
  operating system elements or development tools.
- Avoid large areas of empty whitespace.
- Do not include personal information or local file paths.
- Ensure text remains readable when displayed on GitHub.

Use full-page or targeted element screenshots when
appropriate.

Visually inspect every captured image.

Retake screenshots if they contain clipping, incomplete
charts, incorrect states or poor framing.

==================================================
5. COMPLETELY REWRITE README.MD
==================================================

Create a polished, professional, portfolio-quality GitHub
README written entirely in English.

The README should present our work as a complete
end-to-end machine learning project.

Use clear GitHub-compatible Markdown and tasteful HTML
where appropriate.

Use concise academic and professional language.

Avoid excessive emojis, marketing language, repetitive
paragraphs and unnecessary technical clutter.

The README should be attractive when viewed directly
on GitHub.

Use the following structure.

--------------------------------------------------
A. PROJECT HEADER
--------------------------------------------------

Create a centered project header.

Title:

ChurnGuard

Subtitle:

Telecom Customer Churn Prediction
with Machine Learning

Include a short professional project description.

Add tasteful, accurate technology badges for:

- Python
- Streamlit
- Scikit-learn
- Pandas
- Machine Learning

Use verified technology versions where appropriate.

Add a prominent "Live Demo" link if a verified public
application URL exists in the project or is provided
by the user.

Never invent a deployment URL.

Place the new overview screenshot directly below
the introduction.

--------------------------------------------------
B. PROJECT OVERVIEW
--------------------------------------------------

Explain:

- What customer churn means.
- Why predicting churn is useful.
- The business problem.
- The binary classification objective.
- How ChurnGuard supports retention decisions.

Keep this section concise and understandable
for non-technical readers.

--------------------------------------------------
C. KEY RESULTS
--------------------------------------------------

Create a visually clear performance summary.

Use the verified project metrics:

Test Accuracy: 93.7%
Churn Precision: 77.9%
Churn Recall: 83.1%
Churn F1-score: 0.804
Mean 5-fold CV F1: 0.811
Test customers: 570
Correct predictions: 534
Actual churners detected: 74 of 89

Explain why recall matters in this imbalanced
classification problem.

Include the always-Stay baseline of 84.4% accuracy
and zero churn recall.

--------------------------------------------------
D. APPLICATION PREVIEW
--------------------------------------------------

Present the actual three main application tabs:

01 Project Overview
02 Live Prediction
03 Model Evaluation

Embed the newly captured screenshots using relative
repository paths.

Use meaningful captions.

Display Stay and Churn predictions side by side
where GitHub readability permits.

Include the what-if analysis screenshot.

Place additional technical and mobile screenshots
inside collapsible details sections if appropriate.

Avoid turning the README into an excessively long
gallery of nearly identical screenshots.

--------------------------------------------------
E. APPLICATION FEATURES
--------------------------------------------------

Describe only implemented functionality, including
where available:

- Interactive customer profiles
- 12 editable customer inputs
- Saved Decision Tree pipeline
- Real-time predictions
- Customer profile presets
- What-if analysis
- Prediction comparison
- Automatic feature engineering
- Interactive model comparison
- Confusion matrix
- Real misclassification examples
- Responsive layout
- Model interpretability features

Do not claim that optional features exist without
verifying them.

--------------------------------------------------
F. DATASET AND PREPROCESSING
--------------------------------------------------

Document the UCI Iranian Churn dataset.

Include:

- 3,150 original records
- 300 exact duplicate rows removed
- 2,850 cleaned records
- 2,280 training records
- 570 test records
- Stratified 80/20 split
- 446 churned customers
- 2,404 retained customers

Explain the preprocessing steps based on the actual
training implementation.

Clearly distinguish training-time data cleaning from
inference-time transformations.

Document the 12 raw input features and two engineered
features.

Include a concise feature engineering table explaining:

High Failure:
Call failures above the training median of 6.

Failure Rate:
Call failures divided by call frequency, with zero
used when the call count is zero.

Explain why the model receives 14 features.

--------------------------------------------------
G. MACHINE LEARNING WORKFLOW
--------------------------------------------------

Create a GitHub-compatible Mermaid flowchart showing
the actual end-to-end workflow.

Include:

Dataset
Data Cleaning
Exploratory Data Analysis
Train/Test Split
Feature Engineering
Preprocessing
Model Training
Model Evaluation
Model Selection
Saved Pipeline
Streamlit Application
Prediction

Ensure the diagram accurately reflects the implemented
workflow and prevents any suggestion of data leakage.

Make the diagram compact and easy to understand.

--------------------------------------------------
H. MODEL COMPARISON
--------------------------------------------------

Use the verified performance metrics.

Model | Accuracy | Precision | Recall | F1 | CV F1

Logistic Regression:
0.896 | 0.742 | 0.517 | 0.609 | 0.622

KNN:
0.933 | 0.807 | 0.753 | 0.779 | 0.756

Decision Tree:
0.937 | 0.779 | 0.831 | 0.804 | 0.811

Highlight the selected Decision Tree.

Explain the model selection trade-off.

The Decision Tree achieved the highest churn recall,
F1-score and mean cross-validation F1.

KNN achieved higher precision.

Explain that the Decision Tree identified seven more
actual churners than KNN.

--------------------------------------------------
I. ERROR ANALYSIS
--------------------------------------------------

Include the actual confusion matrix.

                  Predicted Stay   Predicted Churn
Actual Stay             460              21
Actual Churn             15              74

Explain:

- True negatives
- True positives
- False positives
- False negatives

Include concise descriptions of the actual Customer 466
and Customer 76 misclassification examples.

Explain their potential business implications without
inventing financial losses.

--------------------------------------------------
J. PROJECT STRUCTURE
--------------------------------------------------

Generate an accurate repository tree based on the
actual project files.

Include the new docs/screenshots directory.

Exclude temporary files, virtual environments,
cache directories and machine-specific files.

--------------------------------------------------
K. INSTALLATION AND LOCAL EXECUTION
--------------------------------------------------

Provide concise, verified instructions for running
the application locally.

Include:

- Supported Python version
- Virtual environment setup
- Dependency installation
- Streamlit launch command
- Windows launcher if available

Use properly formatted code blocks.

Keep deployment instructions concise.

Move detailed deployment instructions into a separate
docs/deployment.md file if appropriate.

--------------------------------------------------
L. LIMITATIONS
--------------------------------------------------

Include the following verified limitations:

- Data from one telecommunications company.
- A single 12-month observation period.
- Potential generalization issues.
- Class imbalance.
- False positive and false negative predictions.
- Uncalibrated Decision Tree leaf probabilities.
- Observational relationships do not establish causality.

Explain that ChurnGuard is a screening and decision-support
tool.

--------------------------------------------------
M. TEAM AND CONTRIBUTIONS
--------------------------------------------------

If confirmed by project documentation, include:

| Team member | Responsibility |
|-------------|----------------|
| Tairuly Nursat | Exploratory Data Analysis |
| Gaukarbek Akmaral | Machine Learning and Modelling |
| Bayandiev Alibek | Reporting and Presentation |

Verify spelling against available project materials.

Do not publish student ID numbers or private information.

--------------------------------------------------
N. DATA ATTRIBUTION
--------------------------------------------------

Preserve accurate attribution for the Iranian Churn
dataset from the UCI Machine Learning Repository.

Include the dataset URL, DOI and applicable dataset
license.

Do not automatically assign the dataset license
to the application's source code.

==================================================
6. ORGANIZE THE DOCUMENTATION
==================================================

The existing README contains exam preparation materials,
a presentation script and examiner questions.

Preserve useful information, but move these sections
into separate documentation files.

Suggested documentation structure:

README.md

docs/
    deployment.md
    demo-guide.md
    screenshots/
        overview.png
        prediction-stay.png
        prediction-churn.png
        what-if-analysis.png
        feature-engineering.png
        evaluation.png
        mobile.png

Use docs/demo-guide.md for:

- Three-minute presentation script
- Demonstration profiles
- Examiner questions and answers
- Backup and rehearsal instructions

Keep the main README focused on the project,
application and machine learning results.

Link additional documentation from README.md.

Do not leave references to the earlier single-page
prototype.

Do not delete existing unrelated documentation.

==================================================
7. FINAL VERIFICATION
==================================================

Before finishing:

1. Confirm the new README accurately describes the
   current application.

2. Confirm that every embedded screenshot is a real
   image captured from the current running application.

3. Verify that every referenced image file exists
   and contains a valid, non-empty PNG.

4. Check all relative paths and filename capitalization
   for GitHub compatibility.

5. Verify Markdown tables and Mermaid syntax.

6. Verify all model metrics against actual metadata.

7. Confirm there are no placeholder links or invented
   functionality.

8. Inspect the visual appearance of the screenshots
   and rendered documentation where possible.

9. Confirm that the existing application and trained
   model remain unchanged.

10. Provide a concise summary of created files,
    updated files, captured screenshots and any
    remaining limitations.

Show me previews of the newly captured screenshots
in your final response if supported.

Do not commit, push, publish or deploy automatically.

This task is documentation only.

Do not stop after rewriting the README.
Capturing and embedding the new screenshots is an
essential part of this task.

If screenshot capture is genuinely blocked after
trying available methods, explain the exact blocker
and complete all remaining documentation work.
Never claim that screenshots were captured if they
were not.

Work efficiently within my remaining usage budget.