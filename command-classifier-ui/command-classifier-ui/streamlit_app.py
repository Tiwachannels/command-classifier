"""
Streamlit demo UI for the Voice/Text Command Classifier.

This talks to the FastAPI backend over HTTP — it does NOT load any ML models
itself, so it stays lightweight and deploys quickly on Streamlit Community
Cloud without needing Whisper/PyTorch installed here.

Set the API_URL secret/env var to your deployed backend's URL
(e.g. https://command-classifier-api.onrender.com).
"""
import os
import streamlit as st
import requests

API_URL = st.secrets.get("API_URL", os.environ.get("API_URL", "http://localhost:8000"))

st.set_page_config(page_title="Command Classifier", page_icon="📞", layout="centered")
st.title("📞 Telecom Voice/Text Command Classifier")
st.caption("Type a command or upload a short voice recording to see it classified.")
st.caption(f"Connected backend: `{API_URL}`")

tab_text, tab_voice, tab_intents = st.tabs(["💬 Text", "🎙️ Voice", "📋 Supported Intents"])


def render_result(result: dict):
    intent = result["intent"]
    confidence = result["confidence"]
    transcript = result.get("transcript")

    if transcript:
        st.markdown(f"**Transcript:** _{transcript}_")

    if intent == "unrecognized":
        st.warning(f"⚠️ Not confident about this one (top guess confidence: {confidence:.0%}). "
                    f"Try rephrasing, or this may be an unsupported command.")
    else:
        st.success(f"**Predicted intent:** `{intent}`  \n**Confidence:** {confidence:.0%}")

    with st.expander("See all scores"):
        st.bar_chart(result["all_scores"])


with tab_text:
    st.subheader("Type a command")
    text_input = st.text_input(
        "e.g. 'abeg recharge my line with 500 naira' or 'block my sim I lost my phone'",
        key="text_input",
    )
    if st.button("Classify text", key="text_btn") and text_input.strip():
        try:
            resp = requests.post(f"{API_URL}/predict/text", json={"text": text_input}, timeout=15)
            resp.raise_for_status()
            render_result(resp.json())
        except requests.exceptions.ConnectionError:
            st.error(f"Can't reach the API at {API_URL}. Is the backend running/awake?")
        except Exception as e:
            st.error(f"Error: {e}")

with tab_voice:
    st.subheader("Upload a voice recording")
    st.caption("Short audio clips work best (wav/mp3/m4a). Speech is transcribed with Whisper, then classified.")
    st.caption("Note: on a free-tier backend, the first request after inactivity may take 30-60s to wake up.")
    audio_file = st.file_uploader("Upload audio", type=["wav", "mp3", "m4a", "ogg"])
    if audio_file is not None and st.button("Classify audio", key="audio_btn"):
        with st.spinner("Transcribing and classifying..."):
            try:
                files = {"file": (audio_file.name, audio_file.getvalue())}
                resp = requests.post(f"{API_URL}/predict/audio", files=files, timeout=90)
                resp.raise_for_status()
                render_result(resp.json())
            except requests.exceptions.ConnectionError:
                st.error(f"Can't reach the API at {API_URL}. Is the backend running/awake?")
            except Exception as e:
                st.error(f"Error: {e}")

with tab_intents:
    st.subheader("Currently supported intents")
    try:
        resp = requests.get(f"{API_URL}/intents", timeout=10)
        resp.raise_for_status()
        intents = resp.json()["intents"]
        for i in intents:
            st.markdown(f"- `{i}`")
    except Exception:
        st.info("Connect to the API to see the live intent list.")
