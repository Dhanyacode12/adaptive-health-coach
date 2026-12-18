"""Text-to-speech with Kokoro (open model, Apache-2.0), on this computer in both AI modes.
Voice: female, soft and warm (Tim, 18 Dec 2026): VOICE_NAME / VOICE_SPEED in src/config.py."""
from __future__ import annotations

import io
import re
from functools import lru_cache

from src import config


@lru_cache(maxsize=1)
def _kokoro():
    from kokoro_onnx import Kokoro
    d = config.MODELS_DIR / "kokoro"
    return Kokoro(str(d / "kokoro-v1.0.onnx"), str(d / "voices-v1.0.bin"))


def _voice():
    k = _kokoro()
    parts = [p.split("*") for p in config.VOICE_NAME.split("+")]  # e.g. "af_heart*0.6+af_nicole*0.4"
    if len(parts) == 1:
        return parts[0][0]
    return sum(float(w) * k.get_voice_style(n) for n, w in parts)


def warm_up() -> None:
    """Loads the voice once (about 3 s), so the first spoken sentence is not slow."""
    if ready():
        speak("Hello.")


def ready() -> bool:
    d = config.MODELS_DIR / "kokoro"
    return (d / "kokoro-v1.0.onnx").exists() and (d / "voices-v1.0.bin").exists()


def for_speech(text: str) -> str:
    """What is spoken: no [1] source markers, no markdown, no bullet signs. The chat keeps the full text."""
    t = re.sub(r"\s*\[\d+\]", "", text or "")
    t = re.sub(r"[*_#`>]+", "", t)
    t = re.sub(r"^\s*[-•]\s*", "", t, flags=re.M)
    return re.sub(r"\s+", " ", t).strip()


def sentences(text: str, max_len: int = 140) -> list[str]:
    """Short pieces, so the first one can be spoken while the next is made."""
    out = []
    for s in re.split(r"(?<=[.!?])\s+", for_speech(text)):
        while len(s) > max_len:
            cut = max(s.rfind(", ", 0, max_len), s.rfind("—", 0, max_len), s.rfind("; ", 0, max_len))
            if cut <= 30:
                cut = s.rfind(" ", 0, max_len)
            cut = cut + 1 if cut > 30 else max_len
            out.append(s[:cut].strip())
            s = s[cut:].strip()
        if s:
            out.append(s)
    return out


def speak(text: str) -> bytes:
    import soundfile as sf
    audio, sr = _kokoro().create(for_speech(text)[:600], voice=_voice(), speed=config.VOICE_SPEED, lang="en-us")
    buf = io.BytesIO()
    sf.write(buf, audio, sr, format="WAV", subtype="PCM_16")
    return buf.getvalue()
