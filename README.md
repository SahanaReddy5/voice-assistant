# Voice AI Assistant

A voice-powered AI assistant that listens to your speech, understands your question, and speaks the answer back. Runs locally with no API keys required.

**Stack:** Python, OpenAI Whisper, LangChain, pyttsx3, Streamlit.

## Architecture

```
    You speak into the mic
            |
            v
    +------------------+
    | SPEECH-TO-TEXT   |  OpenAI Whisper (runs locally)
    | (transcriber.py) |  Converts speech to text
    +--------+---------+
             |
             v
    +------------------+
    | LLM BRAIN        |  Understands the question and
    | (brain.py)       |  generates a response (OpenAI/mock)
    +--------+---------+
             |
             v
    +------------------+
    | TEXT-TO-SPEECH   |  pyttsx3 (runs locally)
    | (speaker.py)     |  Reads the answer aloud
    +--------+---------+
             |
             v
    You hear the response
```

### Design Choices

**Local-first:** Speech recognition (Whisper) and text-to-speech (pyttsx3) both run entirely on your machine. No audio is sent to any server. Only the LLM processing optionally uses an API.

**Whisper base model:** 140MB, runs on CPU, good accuracy for English. Can be swapped to tiny (faster, less accurate) or small/medium (slower, more accurate) by changing one line.

**Mock LLM fallback:** The assistant works without any API key using rule-based responses for common queries (time, date, greetings, jokes). Add an OpenAI key for full conversational AI.

**Conversation history:** The brain maintains context across turns so you can have multi-turn conversations like "Tell me about Python" followed by "What about its history?"

## File Structure

```
src/transcriber.py   Speech-to-text using Whisper (local, no API key)
src/brain.py         LLM processing with OpenAI/mock fallback
src/speaker.py       Text-to-speech using pyttsx3 (local)
src/assistant.py     CLI: continuous voice conversation loop
src/app.py           Streamlit UI with record button and chat history
```

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env   # optionally add OPENAI_API_KEY
```

## Run (CLI mode)

```bash
python src/assistant.py
```

Starts a continuous conversation loop. Speak after each prompt, say "goodbye" to exit.

## Run (Streamlit UI)

```bash
streamlit run src/app.py --server.fileWatcherType none
```

Opens a browser with a Record button and chat interface.

## With OpenAI (optional)

Add your key to `.env`:

```
OPENAI_API_KEY=sk-proj-your-real-key
```

This enables GPT-4o-mini for richer, contextual responses instead of the rule-based mock mode.
