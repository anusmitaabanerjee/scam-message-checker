import html
import io
import os
from urllib.parse import quote

import streamlit as st
from gtts import gTTS

import ai
from rules import assess
from text import LANGS, tr

st.set_page_config(page_title="Scam Message Checker", page_icon="🛡️")
try:
    os.environ["GEMINI_API_KEY"] = st.secrets["GEMINI_API_KEY"]
except Exception:
    pass

COLOURS = {"Low": ("#2e7d32", 1), "Medium": ("#a85d00", 2), "High": ("#c62828", 3)}
RANK = list(COLOURS)
EXAMPLES = {
    "Fake KYC": "Your KYC expires today. Update immediately at http://bit.ly/x",
    "Prize trap": "You won a lottery prize! Send your OTP and pay now to claim.",
    "Normal chat": "See you at 5 pm near the library.",
}
QUIZ = [  # (message, is it a scam?)
    ("Your electricity will be cut tonight. Call this number immediately.", True),
    ("Your OTP is 4821. Do not share it with anyone.", False),
    ("Congratulations! Pay a small processing fee to receive your reward.", True),
    ("Class is moved to 11 am tomorrow.", False),
    ("Dad, this is my new number. Send money urgently, don't call.", True),
]

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Hind+Siliguri:wght@400;600;700&display=swap');
.stApp h1, .stApp p, .stApp textarea, .stApp button, .hero, .card {font-family: 'Hind Siliguri', sans-serif;}
.hero {background: linear-gradient(135deg, #102a43, #0b6e69); color: #fff; border-radius: 18px;
       padding: 26px; display: flex; gap: 18px; align-items: center;}
.hero b {font-size: 2rem; display: block; line-height: 1.2;}
.shield {font-size: 3.2rem;}
.card {background: #fff; color: #102a43; border-radius: 14px; padding: 16px 18px;
       border: 1px solid #d9e2ec; margin-bottom: 4px;}
.meter {display: flex; gap: 6px; margin: 10px 0 2px;}
.meter i {flex: 1; height: 14px; border-radius: 7px; background: #e4e9ef;}
.bubble {background: #e3f4ea; border-radius: 4px 18px 18px 18px; white-space: pre-wrap;
         overflow-wrap: anywhere;}
.bubble mark {background: #ffd5d5; color: #8e1b1b; border-radius: 4px; padding: 0 3px;}
.sign {border-left: 5px solid #c62828;}
</style>
"""


def highlight(message, spans):
    out, last = "", 0
    for start, end in spans:
        if start < last:
            continue
        out += html.escape(message[last:start])
        out += f"<mark>{html.escape(message[start:end])}</mark>"
        last = end
    return out + html.escape(message[last:])


def meter(risk, label):
    colour, filled = COLOURS[risk]
    bars = "".join(f"<i style='background:{colour}'></i>" if n < filled else "<i></i>" for n in range(3))
    return (f"<div class='card'><b style='color:{colour};font-size:1.4rem'>{label}</b>"
            f"<div class='meter'>{bars}</div></div>")


def use_example(text):
    st.session_state.message = text


lang = st.radio("Language / ভাষা / भाषा", LANGS, horizontal=True)
english_name = ["English", "Bengali", "Hindi"][LANGS.index(lang)]
st.html(CSS)
st.html(f"<div class='hero'><span class='shield'>🛡️</span><div><b>{tr('title', lang)}</b>{tr('tagline', lang)}</div></div>")
check_tab, quiz_tab = st.tabs([tr("check_tab", lang), tr("quiz_tab", lang)])

with check_tab:
    for column, (name, sample) in zip(st.columns(3), EXAMPLES.items()):
        column.button(name, on_click=use_example, args=(sample,), use_container_width=True)
    message = st.text_area(tr("paste", lang), height=140, key="message")
    shot = st.file_uploader(tr("upload", lang), type=["png", "jpg", "jpeg"]) if ai.available() else None

    if st.button(tr("button", lang), type="primary", use_container_width=True):
        if shot:
            try:
                message = ai.read_screenshot(shot.getvalue(), shot.type)
            except Exception:
                st.error(tr("ai_fail", lang))
                st.stop()
        if not message.strip():
            st.info(tr("empty", lang))
        else:
            risk, warnings, spans = assess(message)
            explanation = ""
            if ai.available():
                try:
                    with st.spinner("AI..."):
                        ai_risk, explanation = ai.analyse(message, english_name)
                    if ai_risk in RANK:  # keep the higher of the two ratings
                        risk = max(risk, ai_risk, key=RANK.index)
                except Exception:
                    st.warning(tr("ai_fail", lang))
            st.html(meter(risk, tr(risk, lang)))
            st.html(f"<div class='card bubble'>{highlight(message, spans)}</div>")
            for warning in warnings:
                st.html(f"<div class='card sign'>⚠️ {tr(warning, lang)}</div>")
            if explanation:
                st.write(explanation)
                try:
                    audio = io.BytesIO()
                    gTTS(explanation, lang=["en", "bn", "hi"][LANGS.index(lang)]).write_to_fp(audio)
                    st.audio(audio.getvalue(), format="audio/mp3")
                except Exception:
                    pass
            st.write(f"**{tr('help', lang)}**")
            if risk != "Low":
                st.link_button(tr("share", lang), "https://wa.me/?text=" + quote(tr("alert", lang)))

with quiz_tab:
    for number, (sample, is_scam) in enumerate(QUIZ):
        answer = st.radio(sample, [tr("scam", lang), tr("genuine", lang)],
                          index=None, key=f"quiz{number}{lang}")
        if answer:
            if (answer == tr("scam", lang)) == is_scam:
                st.success(tr("right", lang))
            else:
                st.error(tr("wrong", lang))

with st.expander("Been scammed? Do this now"):
    st.markdown(
        "1. Call **1930**, the cyber crime helpline.\n"
        "2. Call your bank and block the card or account.\n"
        "3. File a complaint at https://cybercrime.gov.in\n"
        "4. Keep screenshots and transaction IDs."
    )
