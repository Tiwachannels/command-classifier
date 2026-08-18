"""
Speech-to-text wrapper using OpenAI Whisper.

NOTE: Whisper downloads its model weights on first use from OpenAI's CDN.
This requires normal outbound internet access on whatever machine runs it
(your laptop, or the deployed server) — it does not require an API key,
Whisper runs fully locally once the weights are cached.

We use the 'base' model as a speed/accuracy tradeoff for short commands.
Swap to 'tiny' for faster/lower-accuracy, or 'small'/'medium' for better
accuracy at the cost of speed and memory.
"""
import whisper
import tempfile
import os

import os

_model = None
# 'tiny' by default — fits comfortably in low-memory free-tier hosting (e.g.
# Render's 512MB free instances). Override with the WHISPER_MODEL_SIZE env
# var (e.g. 'base' or 'small') if you're deploying somewhere with more RAM.
MODEL_SIZE = os.environ.get("WHISPER_MODEL_SIZE", "tiny")


def _load_model():
    global _model
    if _model is None:
        _model = whisper.load_model(MODEL_SIZE)
    return _model


def transcribe_audio_bytes(audio_bytes: bytes, filename_hint: str = "audio.wav") -> dict:
    """
    Accepts raw audio bytes (wav/mp3/m4a/etc — whatever ffmpeg can decode),
    writes to a temp file, and returns Whisper's transcription result.
    """
    model = _load_model()
    suffix = os.path.splitext(filename_hint)[1] or ".wav"

    with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as tmp:
        tmp.write(audio_bytes)
        tmp_path = tmp.name

    try:
        result = model.transcribe(tmp_path, fp16=False)
        return {
            "text": result["text"].strip(),
            "language": result.get("language", "unknown"),
        }
    finally:
        os.remove(tmp_path)
