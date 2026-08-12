"""
Converts text to speech using pyttsx3. Runs 100% locally,
no API key needed. Uses the system's built-in speech engine
(SAPI5 on Windows, NSSpeechSynthesizer on macOS).
"""
import pyttsx3

_engine = None


def get_engine():
    global _engine
    if _engine is None:
        _engine = pyttsx3.init()
        _engine.setProperty("rate", 175)     # words per minute (default ~200)
        _engine.setProperty("volume", 0.9)   # volume 0.0 to 1.0

        # Try to use a female voice if available
        voices = _engine.getProperty("voices")
        for voice in voices:
            if "female" in voice.name.lower() or "zira" in voice.name.lower():
                _engine.setProperty("voice", voice.id)
                break
    return _engine


def speak(text):
    """Speaks the given text out loud."""
    engine = get_engine()
    print(f"Speaking: {text}")
    engine.say(text)
    engine.runAndWait()


def list_voices():
    """Shows all available voices on this system."""
    engine = pyttsx3.init()
    voices = engine.getProperty("voices")
    print(f"Available voices ({len(voices)}):\n")
    for i, voice in enumerate(voices):
        print(f"  [{i}] {voice.name}")
        print(f"      ID: {voice.id}")
    engine.stop()


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "--list":
        list_voices()
    else:
        print("=== Text-to-Speech Test ===")
        speak("Hello! I am your voice AI assistant. How can I help you today?")
        print("Done.")