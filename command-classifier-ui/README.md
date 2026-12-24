# Command Classifier UI

Streamlit frontend for the Voice/Text Command Classifier. Talks to the FastAPI
backend over HTTP — deploy that first (see the `command-classifier-api` repo),
you'll need its URL for step 5 below.

## Deploy to Streamlit Community Cloud

1. Push this folder to its own GitHub repo (e.g. `command-classifier-ui`).
2. Go to https://share.streamlit.io and sign in with GitHub.
3. Click **Create app** → **Deploy a public app from GitHub**.
4. Fill in:
   - **Repository:** your `command-classifier-ui` repo
   - **Branch:** `main`
   - **Main file path:** `streamlit_app.py`
5. Before deploying, click **Advanced settings** → **Secrets**, and add:
   ```toml
   API_URL = "https://your-api-name.onrender.com"
   ```
   (use the actual URL Render gave you for the backend)
6. Click **Deploy**. Your app will be live at
   `https://[something].streamlit.app` within a couple of minutes.

## Local development
```bash
pip install -r requirements.txt
API_URL=http://localhost:8000 streamlit run streamlit_app.py
```
(defaults to `http://localhost:8000` if `API_URL` isn't set)

## Notes
- This UI has no ML dependencies — it's just `streamlit` + `requests`,
  so it deploys fast and stays within Community Cloud's resource limits.
- If the backend is on Render's free tier, the first request after a period
  of inactivity can take 30-60s while the backend wakes up — the UI will
  just look like it's loading, that's expected.
