"""Speech recognition. Follows the AI mode: local mode → Whisper "base" on this computer (faster-whisper);
cloud mode → Whisper on Groq. Audio is used once and never stored."""
from __future__ import annotations

import io
from functools import lru_cache

from src import config, llm

GROQ_STT_MODEL = "whisper-large-v3-turbo"
# Words Whisper should expect (it otherwise hears "PCOS" as "P-CAUSE").
VOCAB = "PCOS, PMOS, Ovelia, Lena, Anna, quark, spaetzle, Vollkornbrot, dal, paneer, raita, metformin, inositol."


@lru_cache(maxsize=1)
def _local_model():
    from faster_whisper import WhisperModel
    return WhisperModel(config.WHISPER_LOCAL_MODEL, device="cpu", compute_type="int8",
                        download_root=str(config.MODELS_DIR / "whisper"))


def _decode(audio: bytes):
    """Browser audio (webm/opus, mp4 or wav) → 16 kHz mono float32, in memory."""
    import av
    import numpy as np
    out = []
    with av.open(io.BytesIO(audio), mode="r") as container:
        res = av.AudioResampler(format="s16", layout="mono", rate=16000)
        for frame in container.decode(audio=0):
            for f in res.resample(frame):
                out.append(f.to_ndarray().reshape(-1))
        for f in res.resample(None):
            out.append(f.to_ndarray().reshape(-1))
    return (np.concatenate(out).astype(np.float32) / 32768.0) if out else np.zeros(1600, dtype=np.float32)


def where() -> str:
    return "local" if llm.get_mode() == "local" else "groq"


def transcribe(audio: bytes, filename: str = "speech.webm") -> tuple[str, str]:
    """Returns (text, model label)."""
    if where() == "local":
        segs, _info = _local_model().transcribe(_decode(audio), language="en", beam_size=1, vad_filter=True, initial_prompt=VOCAB)
        return " ".join(s.text.strip() for s in segs).strip(), f"whisper-{config.WHISPER_LOCAL_MODEL} (local)"
    from groq import Groq
    r = Groq(api_key=config.GROQ_API_KEY).audio.transcriptions.create(
        file=(filename, io.BytesIO(audio)), model=GROQ_STT_MODEL, language="en", prompt=VOCAB, response_format="json")
    return (r.text or "").strip(), f"{GROQ_STT_MODEL} (Groq)"
