import streamlit as st
import requests
import os

API_KEY = os.environ.get("ELEVENLABS_API_KEY")

VOICES = {
    "Energetic (Adam)": "pNInz6obpgDQGcFmaJgB",
    "Calm (Bella)": "EXAVITQu4vr4xnSDxMaL",
}

TONES = {
    "Conversational": {"stability": 0.5, "style": 0.4},
    "Energetic": {"stability": 0.3, "style": 0.65},
    "Calm": {"stability": 0.75, "style": 0.15},
    "Urgent": {"stability": 0.2, "style": 0.7},
}

st.title("AI Voiceover Generator for UGC Ads")
script = st.text_area("Paste your ad script", height=150)
voice_name = st.selectbox("Voice", list(VOICES.keys()))
tone_name = st.selectbox("Tone", list(TONES.keys()))
speed = st.slider("Pace", min_value=0.7, max_value=1.2, value=1.0, step=0.05,
                   help="Below 1.0 = slower, above 1.0 = faster")

if st.button("Generate Voiceover") and script:
    with st.spinner("Generating..."):
        url = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICES[voice_name]}"
        headers = {"xi-api-key": API_KEY, "Content-Type": "application/json"}
        payload = {
            "text": script,
            "model_id": "eleven_multilingual_v2",
            "voice_settings": {
                "stability": TONES[tone_name]["stability"],
                "similarity_boost": 0.75,
                "style": TONES[tone_name]["style"],
                "use_speaker_boost": True,
                "speed": speed,
            },
        }
        r = requests.post(url, json=payload, headers=headers)
        if r.status_code == 200:
            st.audio(r.content, format="audio/mp3")
            st.download_button("Download MP3", r.content, "voiceover.mp3")
        else:
            st.error(f"Error: {r.text}")
