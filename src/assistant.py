"""
Voice AI Assistant -- full pipeline:
  1. Listen (microphone -> Whisper speech-to-text)
  2. Think  (text -> LLM brain -> response)
  3. Speak  (response -> pyttsx3 text-to-speech)

Runs in a continuous conversation loop until you say "goodbye" or "exit".

Usage:
    python src/assistant.py
    python src/assistant.py --duration 8    (record for 8 seconds instead of 5)
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from transcriber import listen_and_transcribe
from brain import think
from speaker import speak


def run_assistant(duration=5):
    """Runs the voice assistant in a continuous conversation loop."""
    print("=" * 50)
    print("  Voice AI Assistant")
    print("  Say 'goodbye' or 'exit' to quit")
    print("=" * 50)

    speak("Hello! I'm your voice AI assistant. Ask me anything.")

    conversation_history = []

    while True:
        # 1. Listen
        user_text = listen_and_transcribe(duration=duration)
        print(f"\nYou: {user_text}")

        if not user_text or user_text.strip() == "":
            speak("I didn't catch that. Could you say it again?")
            continue

        # Check for exit commands
        exit_words = ["goodbye", "bye", "exit", "quit", "stop"]
        if any(word in user_text.lower() for word in exit_words):
            speak("Goodbye! Have a great day!")
            print("\nAssistant stopped.")
            break

        # 2. Think
        result = think(user_text, conversation_history)
        response = result["response"]
        print(f"Assistant: {response}")

        # 3. Speak
        speak(response)

        # Save to conversation history for context
        conversation_history.append(("user", user_text))
        conversation_history.append(("assistant", response))

        # Keep history manageable (last 10 exchanges)
        if len(conversation_history) > 20:
            conversation_history = conversation_history[-20:]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--duration", type=int, default=5,
                        help="Recording duration in seconds (default: 5)")
    args = parser.parse_args()
    run_assistant(duration=args.duration)