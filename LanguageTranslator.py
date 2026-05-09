import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import os
import base64

# ---------- Page Config ----------
st.set_page_config(
    page_title="Language Translator",
    page_icon="🌐",
    layout="centered"
)

# ---------- Custom CSS ----------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Sora:wght@300;400;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Sora', sans-serif;
    }

    .main {
        background-color: #6a0dad;
        color: #000000;
    }

    .stApp {
        background: linear-gradient(135deg, #6a0dad 0%, #8b00ff 50%, #9b30ff 100%);
    }

    .title-text {
        text-align: center;
        font-size: 2.8rem;
        font-weight: 700;
        color: #ff69b4;
        margin-bottom: 0.2rem;
    }

    .subtitle-text {
        text-align: center;
        color: #000000;
        font-size: 1rem;
        margin-bottom: 2rem;
        font-weight: 500;
    }

    .card {
        background: rgba(255,255,255,0.05);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 16px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        backdrop-filter: blur(10px);
    }

    .result-box {
        background: rgba(255,255,255,0.25);
        border: 1px solid rgba(255,105,180,0.5);
        border-radius: 16px;
        padding: 1.5rem;
        margin-top: 1rem;
        font-size: 1.2rem;
        color: #000000;
        line-height: 1.6;
    }

    .lang-badge {
        display: inline-block;
        background: rgba(255,105,180,0.3);
        border: 1px solid #ff69b4;
        border-radius: 20px;
        padding: 4px 14px;
        font-size: 0.8rem;
        color: #000000;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }

    .stButton > button {
        width: 100%;
        background: linear-gradient(90deg, #00d4ff, #7b2ff7);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.75rem 2rem;
        font-size: 1rem;
        font-weight: 600;
        font-family: 'Sora', sans-serif;
        cursor: pointer;
        transition: all 0.3s ease;
        margin-top: 0.5rem;
    }

    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(0, 212, 255, 0.35);
    }

    .stTextArea textarea {
        background: #ffffff !important;
        border: 2px solid #ff69b4 !important;
        border-radius: 12px !important;
        color: #000000 !important;
        font-family: 'Sora', sans-serif !important;
        font-size: 1rem !important;
        caret-color: #000000 !important;
        -webkit-text-fill-color: #000000 !important;
    }

    .stTextArea textarea::placeholder {
        color: #888888 !important;
        -webkit-text-fill-color: #888888 !important;
    }

    .stTextArea textarea:focus {
        color: #000000 !important;
        -webkit-text-fill-color: #000000 !important;
        border-color: #ff1493 !important;
        box-shadow: 0 0 0 3px rgba(255,105,180,0.3) !important;
    }

    .stSelectbox > div > div {
        background: rgba(255,255,255,0.9) !important;
        border: 1px solid #ff69b4 !important;
        border-radius: 12px !important;
        color: #000000 !important;
    }

    label {
        color: #000000 !important;
        font-size: 0.85rem !important;
        font-weight: 600 !important;
    }

    .char-counter {
        text-align: right;
        color: #000000;
        font-size: 0.78rem;
        margin-top: -0.5rem;
        margin-bottom: 0.5rem;
    }

    .audio-section {
        margin-top: 1rem;
        padding: 1rem;
        background: rgba(255,105,180,0.2);
        border-radius: 12px;
        border: 1px solid rgba(255,105,180,0.5);
        color: #000000;
    }
</style>
""", unsafe_allow_html=True)

# ---------- Language Map ----------
LANGUAGES = {
    "Auto Detect": "auto",
    "English": "en",
    "Hindi": "hi",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Chinese (Simplified)": "zh-CN",
    "Japanese": "ja",
    "Korean": "ko",
    "Arabic": "ar",
    "Portuguese": "pt",
    "Russian": "ru",
    "Italian": "it",
    "Dutch": "nl",
    "Turkish": "tr",
    "Polish": "pl",
    "Swedish": "sv",
    "Bengali": "bn",
    "Tamil": "ta",
    "Telugu": "te",
    "Urdu": "ur",
    "Marathi": "mr",
    "Gujarati": "gu",
}

TARGET_LANGUAGES = {k: v for k, v in LANGUAGES.items() if k != "Auto Detect"}

# ---------- Helper: Text to Speech ----------
def text_to_speech(text, lang_code):
    try:
        import tempfile
        tts = gTTS(text=text, lang=lang_code, slow=False)
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp_file:
            audio_path = tmp_file.name
        tts.save(audio_path)
        with open(audio_path, "rb") as f:
            audio_bytes = f.read()
        os.unlink(audio_path)
        return base64.b64encode(audio_bytes).decode()
    except Exception:
        return None

# ---------- UI ----------
st.markdown('<div class="title-text">💜 Zuki Translator</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle-text">Powered by Google Translate · Supports 20+ Languages</div>', unsafe_allow_html=True)

# Language selection row
col1, col2 = st.columns(2)
with col1:
    source_lang = st.selectbox("📥 Source Language", list(LANGUAGES.keys()), index=0)
with col2:
    target_lang = st.selectbox("📤 Target Language", list(TARGET_LANGUAGES.keys()), index=1)

# Input text area
input_text = st.text_area(
    "✏️ Enter text to translate",
    height=160,
    placeholder="Type or paste your text here...",
    max_chars=3000
)

char_count = len(input_text)
st.markdown(f'<div class="char-counter">{char_count} / 3000 characters</div>', unsafe_allow_html=True)

# Translate button
translate_clicked = st.button("🚀 Translate Now")

# ---------- Translation Logic ----------
if translate_clicked:
    if not input_text.strip():
        st.warning("⚠️ Please enter some text to translate.")
    elif source_lang != "Auto Detect" and LANGUAGES[source_lang] == TARGET_LANGUAGES[target_lang]:
        st.warning("⚠️ Source and target languages are the same!")
    else:
        with st.spinner("Translating..."):
            try:
                src_code = LANGUAGES[source_lang]
                tgt_code = TARGET_LANGUAGES[target_lang]

                translator = GoogleTranslator(source=src_code, target=tgt_code)
                translated = translator.translate(input_text)

                st.success("✅ Translation complete!")

                st.markdown(f'<div class="lang-badge">🔤 {source_lang} → {target_lang}</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="result-box">{translated}</div>', unsafe_allow_html=True)

                # Copy hint
                st.code(translated, language=None)

                # Text to Speech
                st.markdown('<div class="audio-section">', unsafe_allow_html=True)
                st.markdown("🔊 **Listen to Translation**")
                audio_b64 = text_to_speech(translated, tgt_code)
                if audio_b64:
                    audio_html = f'<audio controls autoplay style="width:100%;margin-top:8px;"><source src="data:audio/mp3;base64,{audio_b64}" type="audio/mp3"></audio>'
                    st.markdown(audio_html, unsafe_allow_html=True)
                else:
                    st.info("Audio not available for this language.")
                st.markdown('</div>', unsafe_allow_html=True)

            except Exception as e:
                st.error(f"❌ Translation failed: {str(e)}")
                st.info("Make sure you have an internet connection.")

# ---------- Footer ----------
st.markdown("---")
st.markdown(
    '<p style="text-align:center; color:#000000; font-size:0.8rem;">CodeAlpha AI Internship · Task 1 · Language Translation Tool</p>',
    unsafe_allow_html=True
)