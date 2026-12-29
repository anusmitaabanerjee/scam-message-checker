# 3-minute pitch

**Problem (30 s):** Scam messages about KYC, prizes and OTPs reach people who may not understand why they are dangerous.

**Solution (30 s):** Paste a message or upload a screenshot. Get a risk level, the suspicious parts highlighted, and an explanation you can read or hear in English, Bengali or Hindi.

**Live demo (60 s):**
1. `Your KYC expires today. Update immediately at http://bit.ly/x` (expect High)
2. `See you at 5 pm` (expect Low)
3. Ask a judge to type their own.

**How it works (30 s):** Fixed rules give the score. An AI model reads screenshots and explains. The rules still work for pasted text if the AI fails.

**Limits and next steps (30 s):** It can miss new scams and flag genuine messages. Messages are sent to AI and voice services. Next: more languages, more patterns, proper accuracy testing.

## Likely questions
- **Did you train a model?** No, we use rules and an existing AI model.
- **How is this different from spam filters?** It explains why, in the reader's language.
- **How accurate is it?** Give only numbers you have measured yourselves.
- **Privacy?** The app saves no messages, but sends them to the AI provider, and explanations to Google for voice.
