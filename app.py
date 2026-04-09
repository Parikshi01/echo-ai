import streamlit as st
import os
from personality_engine import get_answer
from voice_engine import text_to_speech

st.set_page_config(
    page_title="ECHO AI",
    page_icon="🧠",
    layout="centered"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;1,400&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [data-testid="stAppViewContainer"] {
    background: #0e0c0a !important;
    color: #f0ebe3 !important;
    font-family: 'DM Sans', sans-serif !important;
}

[data-testid="stAppViewContainer"] {
    background:
        radial-gradient(ellipse 80% 60% at 50% -10%, rgba(180,130,60,0.18) 0%, transparent 70%),
        radial-gradient(ellipse 60% 40% at 80% 90%, rgba(120,80,30,0.12) 0%, transparent 60%),
        #0e0c0a !important;
}

[data-testid="stHeader"] { display: none !important; }
#MainMenu { display: none !important; }
footer { display: none !important; }

.block-container {
    max-width: 800px !important;
    padding: 2rem !important;
}

.hero-title {
    font-family: 'Playfair Display', serif;
    font-size: 3.5rem;
    font-weight: 700;
    color: #f5ede0;
    text-align: center;
    margin-bottom: 0.5rem;
    letter-spacing: -0.02em;
}

.hero-title em {
    font-style: italic;
    color: #c8973a;
}

.hero-subtitle {
    font-size: 1rem;
    color: rgba(240,235,227,0.5);
    text-align: center;
    margin-bottom: 2rem;
}

.divider {
    width: 60px;
    height: 1px;
    background: linear-gradient(90deg, transparent, #c8973a, transparent);
    margin: 1.5rem auto 2rem;
}

.answer-box {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(200,151,58,0.2);
    border-radius: 8px;
    padding: 2rem;
    font-size: 1rem;
    line-height: 1.85;
    color: rgba(240,235,227,0.85);
    margin-top: 1.5rem;
}

.personality-label {
    font-size: 0.7rem;
    font-weight: 500;
    letter-spacing: 0.25em;
    text-transform: uppercase;
    color: #c8973a;
    margin-bottom: 0.5rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}

.personality-label::after {
    content: '';
    flex: 1;
    height: 1px;
    background: linear-gradient(90deg, rgba(200,151,58,0.3), transparent);
}

.app-footer {
    text-align: center;
    margin-top: 4rem;
    font-size: 0.7rem;
    color: rgba(240,235,227,0.18);
    letter-spacing: 0.1em;
}
</style>
""", unsafe_allow_html=True)

# Hero
st.markdown("""
<div style="text-align:center; padding: 3rem 0 1rem">
    <div style="font-size:0.7rem; font-weight:500; letter-spacing:0.3em;
                text-transform:uppercase; color:#c8973a; margin-bottom:1rem">
        ✦ Voices From History ✦
    </div>
    <div class="hero-title">Ask <em>History's</em><br>Greatest Minds</div>
    <div class="hero-subtitle">
        Describe any problem — get wisdom from the greatest thinkers who ever lived
    </div>
</div>
<div class="divider"></div>
""", unsafe_allow_html=True)

PERSONALITIES = [
    "Abraham Lincoln",
    "Albert Einstein",
    "Aristotle",
    "Mahatma Gandhi",
    "Sigmund Freud",
    "Winston Churchill",
    "Napoleon Bonaparte",
    "Isaac Newton",
    "Karl Marx",
    "Nikola Tesla",
]

# Controls
col1, col2 = st.columns([2, 1])
with col1:
    personality = st.selectbox("Choose a personality", PERSONALITIES)
with col2:
    enable_voice = st.checkbox("🔊 Enable Voice", value=True)

# Question input
question = st.text_area(
    "What problem do you want them to solve?",
    placeholder="e.g. How would you solve the Russia Ukraine war?",
    height=120
)

# Get answer
if st.button("Get Answer 🎯") and question.strip():
    with st.spinner(f"Consulting {personality}..."):
        answer = get_answer(personality, question.strip())

    st.markdown(
        f'<div class="personality-label">✦ &nbsp; {personality} says</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        f'<div class="answer-box">{answer}</div>',
        unsafe_allow_html=True
    )

    if enable_voice:
        with st.spinner("Generating voice..."):
            try:
                audio_path = text_to_speech(answer, personality)
                st.audio(audio_path, format="audio/mp3")
                st.success("🔊 Click play to hear the answer!")
            except Exception as e:
                st.warning(f"Voice generation failed: {str(e)}")

st.markdown("""
<div class="app-footer">
    ECHO AI &nbsp;·&nbsp; 10 Historical Personalities &nbsp;·&nbsp; Powered by LLaMA 3
</div>
""", unsafe_allow_html=True)