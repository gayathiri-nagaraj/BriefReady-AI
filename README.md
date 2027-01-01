# BriefReady AI — Team Aevora

**Turn vague ideas into development-ready briefs.**

## Round 2 Streamlit build

### Wow features
- Premium dashboard-style interface with custom visual theme.
- Project clarity score (heuristic indicator, not a validated metric).
- Confirmed requirements with source evidence.
- Ambiguity alerts and missing-scope map.
- Prioritised questions to ask the client.
- Editable action checklist with completion progress.
- Downloadable Markdown brief and JSON analysis.
- Gemini AI mode with a clearly labelled rule-based demo fallback.

## Run locally (Windows)
1. Install Python 3.10 or later.
2. Extract this folder.
3. Open Command Prompt in the folder.
4. Create environment: `py -m venv .venv`
5. Activate: `.venv\Scripts\activate`
6. Install: `pip install -r requirements.txt`
7. Run: `streamlit run streamlit_app.py`
8. Open the local URL shown in Command Prompt (normally `http://localhost:8501`).

Without a Gemini key, the app runs in clearly labelled demo mode.

## Enable Gemini
For local use, set the `GEMINI_API_KEY` environment variable before running Streamlit, or configure `.streamlit/secrets.toml` using `.streamlit/secrets.toml.example` as a guide. Never commit your real secrets file.

Default model: `gemini-2.5-flash`. If unavailable for your API account, change `GEMINI_MODEL` to a model currently available in Google AI Studio.

## Deploy on Streamlit Community Cloud
1. Create a GitHub repository and push the project files.
2. Open https://share.streamlit.io and sign in with GitHub.
3. Select **Create app**.
4. Choose your repository, branch (`main`) and main file path (`streamlit_app.py`).
5. Before deploying, open the app's **Advanced settings / Secrets** and add:
   ```toml
   GEMINI_API_KEY = "YOUR_PRIVATE_GEMINI_API_KEY"
   GEMINI_MODEL = "gemini-2.5-flash"
   ```
6. Click **Deploy**.
7. Test the deployed public URL with multiple sample requests.

Streamlit Community Cloud uses the GitHub repository and the selected entrypoint file. Pushing updates to the repository updates the deployed app.

## Test plan
Run at least five different project requests. Record actual output, expected output, pass/fail and screenshots. Do not claim unperformed tests.

## Privacy and limitations
The prototype does not persist requests to a database. When Gemini mode is enabled, request text is sent to Google's Gemini API for processing. Do not enter confidential client information, passwords or payment details. AI output may be incorrect; human review is required. The clarity score is a heuristic, not a validated project-quality measurement.
