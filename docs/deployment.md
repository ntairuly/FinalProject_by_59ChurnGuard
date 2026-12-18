# Deployment

ChurnGuard runs locally without credentials. The repository does not list a verified public deployment URL.

## Streamlit Community Cloud

1. In [Streamlit Community Cloud](https://share.streamlit.io/), create an app from the GitHub repository and select the intended branch. Set the entry point to `app.py`.
2. Set the Python runtime in Advanced settings. The current pinned environment was verified locally with Python 3.14.
3. Keep `app.py`, `churn_pipeline.py`, `styles.css`, `requirements.txt`, `.streamlit/config.toml`, `artifacts/churn_model.joblib`, and `artifacts/metadata.json` in their existing locations. The app loads the saved model; it does not need the training CSV or run the training script.
4. After deployment, check all three tabs and run a real prediction in a signed-out browser if the app is meant to be public. Check the link from a phone and rehearse against a local copy as a backup.

See the [official Community Cloud deployment guide](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy).
