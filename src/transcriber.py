"""
Records audio from the microphone and transcribes it to text
using OpenAI's Whisper model. Runs 100% locally -- no API key needed.
"""
import sys

import numpy as np
import sounddevice as sd
import whisper

_model = None
MODEL_SIZE = "base"


def get_model():
    global _model
    if _model is None:
        print("Loading Whisper model (first time only)...")
        _model = whisper.load_model(MODEL_SIZE)
        print("Whisper model loaded.")
    return _model


def record_audio(duration=5, sample_rate=16000):
    """Records audio from the default microphone."""
    print(f"\nRecording for {duration} seconds... Speak now!")
    audio = sd.rec(int(duration * sample_rate), samplerate=sample_rate,
                    channels=1, dtype="float32")
    sd.wait()
    print("Recording complete.")
    return audio.flatten(), sample_rate


def transcribe_audio(audio, sample_rate=16000):
    """Transcribes a numpy audio array to text using Whisper.
    Passes audio directly as a numpy array -- no ffmpeg needed."""
    model = get_model()

    audio = audio.astype(np.float32)
    audio = whisper.pad_or_trim(audio)
    mel = whisper.log_mel_spectrogram(audio, n_mels=model.dims.n_mels).to(model.device)

    options = whisper.DecodingOptions(language="en", fp16=False)
    result = whisper.decode(model, mel, options)

    return result.text.strip()


def listen_and_transcribe(duration=5):
    """Records from mic and returns the transcribed text."""
    audio, sr = record_audio(duration=duration)
    text = transcribe_audio(audio, sr)
    return text


if __name__ == "__main__":
    duration = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    print("=== Whisper Speech-to-Text Test ===")
    text = listen_and_transcribe(duration=duration)
    print(f'\nYou said: "{text}"')
