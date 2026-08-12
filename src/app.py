"""
Streamlit interface for the Voice AI Assistant.
Provides a visual chat interface with record/play controls.

Run with: streamlit run src/app.py --server.fileWatcherType none
"""
import sys
import time
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent))


@st.cache_resource(show_spinner="Loading AI models (first time only)...")
def load_modules():
    from transcriber import listen_and_transcribe, record_audio, transcribe_audio
    from brain import think
    from speaker import speak
    return listen_and_transcribe, record_audio, transcribe_audio, think, speak


def main():
    st.set_page_config(page_title="Voice AI Assistant", page_icon="🎙️", layout="centered")

    st.title("Voice AI Assistant")
    st.caption("Speak into your mic, get spoken answers back. Powered by Whisper + LLM.")

    listen_and_transcribe, record_audio, transcribe_audio, think, speak = load_modules()

    # Sidebar settings
    with st.sidebar:
        st.header("Settings")
        duration = st.slider("Recording duration (seconds)", 3, 15, 5)
        speak_responses = st.checkbox("Speak responses aloud", value=True)
        st.divider()
        st.markdown("**How it works:**")
        st.markdown("1. Click **Record** and speak")
        st.markdown("2. Whisper transcribes your speech")
        st.markdown("3. LLM generates a response")
        st.markdown("4. Response is spoken back to you")
        st.divider()
        if st.button("Clear conversation"):
            st.session_state.messages = []
            st.session_state.history = []
            st.rerun()

    # Initialize state
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "history" not in st.session_state:
        st.session_state.history = []

    # Display chat history
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Two input modes: voice and text
    col1, col2 = st.columns([1, 1])

    with col1:
        record_clicked = st.button("🎤 Record", use_container_width=True, type="primary")

    with col2:
        text_input = st.chat_input("Or type your message...")

    # Handle voice input
    if record_clicked:
        with st.chat_message("user"):
            with st.spinner(f"Recording for {duration} seconds..."):
                audio, sr = record_audio(duration=duration)
            with st.spinner("Transcribing..."):
                user_text = transcribe_audio(audio, sr)
            st.markdown(user_text)

        st.session_state.messages.append({"role": "user", "content": user_text})

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                result = think(user_text, st.session_state.history)
            st.markdown(result["response"])
            if speak_responses:
                speak(result["response"])

        st.session_state.messages.append({"role": "assistant", "content": result["response"]})
        st.session_state.history.append(("user", user_text))
        st.session_state.history.append(("assistant", result["response"]))
        st.rerun()

    # Handle text input
    if text_input:
        st.session_state.messages.append({"role": "user", "content": text_input})

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                result = think(text_input, st.session_state.history)
            st.markdown(result["response"])
            if speak_responses:
                speak(result["response"])

        st.session_state.messages.append({"role": "assistant", "content": result["response"]})
        st.session_state.history.append(("user", text_input))
        st.session_state.history.append(("assistant", result["response"]))
        st.rerun()


if __name__ == "__main__":
    main()