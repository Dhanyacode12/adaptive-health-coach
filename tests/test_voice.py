"""Voice coach (prototype): the spoken turn runs the same chat pipeline; no real audio or AI needed here."""
from fastapi.testclient import TestClient

from app.api import main
from src.voice import tts

c = TestClient(main.app)


def test_spoken_text_has_no_source_markers_or_markdown():
    s = tts.sentences("**Protein** at breakfast helps [1]. Aim for 150 minutes a week [2][3]!\n- Walk daily")
    assert s == ["Protein at breakfast helps.", "Aim for 150 minutes a week!", "Walk daily"]


def test_long_sentences_are_cut_for_a_quick_first_word():
    s = tts.sentences("Choose foods that follow general healthy-eating guidelines, " * 6)
    assert all(len(x) <= 140 for x in s) and len(s) > 2


def test_voice_turn_runs_the_safety_gate_like_the_chat(monkeypatch):
    monkeypatch.setattr(main.stt, "transcribe", lambda audio, name: ("I am pregnant", "fake-stt"))
    r = c.post("/api/voice/turn?persona=1", files={"audio": ("speech.webm", b"x" * 100, "audio/webm")})
    j = r.json()
    assert r.status_code == 200 and j["heard"] == "I am pregnant"
    assert j["message"]["kind"] == "safety" and j["sentences"]                  # spoken too
    assert c.post("/api/chat", json={"persona": 1, "text": "I am pregnant"}).json()["message"]["kind"] == "safety"


def test_silence_gives_no_turn(monkeypatch):
    monkeypatch.setattr(main.stt, "transcribe", lambda audio, name: ("", "fake-stt"))
    j = c.post("/api/voice/turn?persona=1", files={"audio": ("speech.webm", b"x", "audio/webm")}).json()
    assert j["heard"] == "" and j["message"] is None
