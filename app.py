import streamlit as st
import joblib
import re

# Load model and vectorizer
model = joblib.load("models/naive_bayes_tfidf_model.pkl")
vectorizer = joblib.load("models/tfidf_vectorizer.pkl")

# Text preprocessing function (same as training)
def clean_text(text):
    text = text.lower()
    text = re.sub(r'http\S+|www\S+', '', text)
    text = re.sub(r'\S+@\S+', '', text)
    text = re.sub(r'\d+', '', text)
    text = re.sub(r'[^\w\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(page_title="SpamShield", page_icon="🛡️", layout="centered")

# ── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Syne:wght@400;600;800&display=swap');

/* ── Reset & base ── */
html, body, [class*="css"] {
    font-family: 'Syne', sans-serif;
}

.stApp {
    background-color: #080C12;
    background-image:
        radial-gradient(ellipse 80% 60% at 50% -10%, rgba(0, 200, 150, 0.08) 0%, transparent 70%),
        repeating-linear-gradient(
            0deg,
            transparent,
            transparent 39px,
            rgba(0, 200, 150, 0.03) 39px,
            rgba(0, 200, 150, 0.03) 40px
        ),
        repeating-linear-gradient(
            90deg,
            transparent,
            transparent 39px,
            rgba(0, 200, 150, 0.03) 39px,
            rgba(0, 200, 150, 0.03) 40px
        );
    min-height: 100vh;
}

/* ── Hide default Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container {
    max-width: 680px;
    padding-top: 3.5rem;
    padding-bottom: 3rem;
}

/* ── Header badge ── */
.badge {
    display: inline-block;
    font-family: 'Space Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: #00c896;
    border: 1px solid rgba(0,200,150,0.35);
    padding: 4px 12px;
    border-radius: 999px;
    margin-bottom: 1.1rem;
    background: rgba(0,200,150,0.06);
}

/* ── Title ── */
.main-title {
    font-size: 2.9rem;
    font-weight: 800;
    line-height: 1.1;
    color: #f0f4f0;
    margin: 0 0 0.5rem 0;
    letter-spacing: -0.02em;
}
.main-title span {
    color: #00c896;
}

/* ── Subtitle ── */
.subtitle {
    font-size: 1rem;
    color: rgba(200,220,210,0.55);
    margin-bottom: 2.4rem;
    line-height: 1.6;
    font-weight: 400;
}

/* ── Card container ── */
.card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 16px;
    padding: 2rem 2rem 1.6rem;
    backdrop-filter: blur(8px);
    margin-bottom: 1.2rem;
}

/* ── Textarea label ── */
.input-label {
    font-family: 'Space Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: rgba(0,200,150,0.7);
    margin-bottom: 0.6rem;
    display: block;
}

/* ── Textarea ── */
.stTextArea textarea {
    background: rgba(0,0,0,0.4) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 10px !important;
    color: #d4ead8 !important;
    font-family: 'Space Mono', monospace !important;
    font-size: 0.88rem !important;
    line-height: 1.7 !important;
    caret-color: #00c896;
    transition: border-color 0.2s ease;
    resize: none !important;
}
.stTextArea textarea:focus {
    border-color: rgba(0,200,150,0.5) !important;
    box-shadow: 0 0 0 3px rgba(0,200,150,0.07) !important;
}
.stTextArea textarea::placeholder {
    color: rgba(180,210,190,0.2) !important;
}

/* ── Button ── */
.stButton > button {
    width: 100%;
    background: #00c896 !important;
    color: #040a07 !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.95rem !important;
    letter-spacing: 0.04em !important;
    padding: 0.75rem 1rem !important;
    cursor: pointer !important;
    transition: background 0.2s ease, transform 0.1s ease, box-shadow 0.2s ease !important;
    box-shadow: 0 4px 24px rgba(0,200,150,0.2) !important;
    margin-top: 0.6rem !important;
}
.stButton > button:hover {
    background: #00e0a8 !important;
    box-shadow: 0 6px 30px rgba(0,200,150,0.35) !important;
    transform: translateY(-1px) !important;
}
.stButton > button:active {
    transform: translateY(0px) !important;
}

/* ── Result boxes ── */
.result-spam {
    background: rgba(255, 60, 80, 0.07);
    border: 1px solid rgba(255, 60, 80, 0.35);
    border-radius: 12px;
    padding: 1.3rem 1.5rem;
    margin-top: 1rem;
}
.result-spam .result-label {
    font-family: 'Space Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: rgba(255,100,110,0.7);
    margin-bottom: 0.3rem;
}
.result-spam .result-text {
    font-size: 1.35rem;
    font-weight: 800;
    color: #ff5a68;
    letter-spacing: -0.01em;
}

.result-ham {
    background: rgba(0, 200, 150, 0.07);
    border: 1px solid rgba(0, 200, 150, 0.35);
    border-radius: 12px;
    padding: 1.3rem 1.5rem;
    margin-top: 1rem;
}
.result-ham .result-label {
    font-family: 'Space Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: rgba(0,200,150,0.7);
    margin-bottom: 0.3rem;
}
.result-ham .result-text {
    font-size: 1.35rem;
    font-weight: 800;
    color: #00c896;
    letter-spacing: -0.01em;
}

/* ── Warning ── */
.stWarning {
    background: rgba(255,180,0,0.07) !important;
    border: 1px solid rgba(255,180,0,0.3) !important;
    border-radius: 10px !important;
    color: #ffb800 !important;
}

/* ── Footer ── */
.footer {
    font-family: 'Space Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.1em;
    color: rgba(255,255,255,0.15);
    text-align: center;
    margin-top: 3rem;
    text-transform: uppercase;
}
.footer span {
    color: rgba(0,200,150,0.35);
}
</style>
""", unsafe_allow_html=True)

# ── Header ───────────────────────────────────────────────────────────────────
st.markdown('<div class="badge">🛡️ &nbsp; AI-Powered Classifier</div>', unsafe_allow_html=True)
st.markdown('<h1 class="main-title">Is it <span>spam</span>?</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Paste any message below — our Naive Bayes model will classify it as spam or legitimate in milliseconds.</p>', unsafe_allow_html=True)

# ── Input card ────────────────────────────────────────────────────────────────
st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown('<span class="input-label">// message input</span>', unsafe_allow_html=True)
user_input = st.text_area(
    label="",
    height=160,
    placeholder="Paste your message here…",
    label_visibility="collapsed"
)
check = st.button("Analyze Message →")
st.markdown('</div>', unsafe_allow_html=True)

# ── Logic (unchanged) ────────────────────────────────────────────────────────
if check:
    if user_input.strip() == "":
        st.warning("⚠️  Please enter a message before analyzing.")
    else:
        cleaned_text = clean_text(user_input)
        vectorized_text = vectorizer.transform([cleaned_text])
        prediction = model.predict(vectorized_text)[0]

        if prediction.lower() in ["spam", "smishing"]:
            st.markdown(f"""
            <div class="result-spam">
                <div class="result-label">// classification result</div>
                <div class="result-text">🚨 &nbsp; {prediction.upper()} Detected</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="result-ham">
                <div class="result-label">// classification result</div>
                <div class="result-text">✅ &nbsp; Looks Legit — HAM</div>
            </div>
            """, unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
    Machine Learning Project &nbsp;<span>·</span>&nbsp; Naive Bayes &nbsp;<span>·</span>&nbsp; TF-IDF Vectorizer
</div>
""", unsafe_allow_html=True)