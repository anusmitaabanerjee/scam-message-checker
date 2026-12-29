# 🛡️ Scam Message Checker

Spot the trap before you tap. Paste a suspicious SMS or WhatsApp message and see its risk level and why.

## Features
- Low, Medium or High risk rating with suspicious words highlighted
- Checks for shortened, disguised and imitation links
- AI rating, explanation and voice readout in English, Bengali or Hindi
- Screenshot upload
- "Spot the scam" quiz and a WhatsApp warning button

## How it works
Word and link rules give a risk level. If an API key is set, Gemini also rates the message, and the higher rating is shown.

## Tech stack
Python, Streamlit, Google Gemini API, gTTS

## Run it
```
git clone https://github.com/anusmitaabanerjee/scam-message-checker.git
cd scam-message-checker
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
Python 3.13 is recommended.

For AI features, create `.streamlit/secrets.toml` with your own key from Google AI Studio:
```
GEMINI_API_KEY = "your-key"
```
Never commit this file. Without a key, the rule checks and quiz still work.

## Testing
`python test_accuracy.py` checks the rules (not the AI) against `messages.csv`. On the initial set of 20 examples they got 16 right. This is too small to show real-world accuracy.

## Limitations
- It can miss scams and flag genuine messages. "Low" does not mean safe.
- With AI on, messages and screenshots are sent to Google, and explanations go to Google's voice service. Don't paste personal details.

## Credits
Built with AI help.

**Lost money to a scam in India? Call 1930 or visit cybercrime.gov.in.**
