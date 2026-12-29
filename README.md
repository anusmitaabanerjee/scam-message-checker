# Scam Message Checker

## Run it
1. `pip install -r requirements.txt`
2. Optional, for AI explanations: set your API key (free tier, from Google AI Studio)
   - Windows PowerShell: `$env:GEMINI_API_KEY="your-key"`
   - Mac/Linux: `export GEMINI_API_KEY="your-key"`
3. `streamlit run app.py`

Never put the key in the code or on GitHub.

## Files
- `rules.py`: warning patterns and scoring
- `ai.py`: AI explanation
- `app.py`: the web page

The language menu changes the AI explanation and voice; the rest of the page is in English.

## Put it online
Push these files to GitHub, deploy `app.py` on Streamlit Community Cloud, and add `GEMINI_API_KEY = "your-key"` in the app secrets. Anyone with the link uses up your quota.
