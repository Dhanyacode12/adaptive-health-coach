"""Switch between the cloud and the local model. No test calls a real model."""
import pytest
from fastapi.testclient import TestClient

from app.api.main import app
from src import config, llm

c = TestClient(app)


class _Tags:
    def __init__(self, names):
        self.names = names

    def raise_for_status(self):
        pass

    def json(self):
        return {"models": [{"name": n} for n in self.names]}


@pytest.fixture(autouse=True)
def start_in_cloud():
    llm._mode, llm._models = "api", llm._start_models()
    yield
    llm._mode, llm._models = "api", llm._start_models()


def _ollama_has(monkeypatch, *names):
    monkeypatch.setattr(llm.httpx, "get", lambda *a, **k: _Tags(names))


def test_switch_shows_both_names_and_goes_both_ways(monkeypatch):
    _ollama_has(monkeypatch, config.LOCAL_MODEL, config.LOCAL_VISION_MODEL)
    ai = c.post("/api/ai-mode", json={"mode": "local"}).json()
    assert ai["mode"] == "local"
    assert {o["where"]: o["answers"] for o in ai["options"]} == {"Cloud": config.GROQ_MODEL, "Local": config.LOCAL_MODEL}
    assert c.get("/api/state?persona=1").json()["ai"]["mode"] == "local"
    assert c.post("/api/ai-mode", json={"mode": "api"}).json()["mode"] == "api"


def test_unknown_mode_is_rejected():
    assert c.post("/api/ai-mode", json={"mode": "grok"}).status_code == 422
    assert llm.get_mode() == "api"


def test_missing_model_keeps_the_cloud_and_says_what_to_do(monkeypatch):
    _ollama_has(monkeypatch, "some-other-model:1b")
    r = c.post("/api/ai-mode", json={"mode": "local"})
    assert r.status_code == 409 and "ollama pull" in r.json()["detail"]
    assert llm.get_mode() == "api"


def test_ollama_not_running_keeps_the_cloud(monkeypatch):
    def down(*a, **k):
        raise llm.httpx.ConnectError("refused")
    monkeypatch.setattr(llm.httpx, "get", down)
    r = c.post("/api/ai-mode", json={"mode": "local"})
    assert r.status_code == 409 and "Ollama is not running" in r.json()["detail"]
    assert llm.get_mode() == "api"


def _option(ai, mode):
    return next(o for o in ai["options"] if o["mode"] == mode)


def test_pick_another_cloud_model():
    ai = c.post("/api/ai-mode", json={"mode": "api", "answers": "qwen/qwen3.8-27b"}).json()
    assert _option(ai, "api")["answers"] == "qwen/qwen3.8-27b"
    assert llm.chat_model().runnable.model_name == "qwen/qwen3.8-27b"
    assert llm.chat_model(role="router").runnable.model_name == config.GROQ_ROUTER_MODEL  # routing stays as it was


def test_pick_local_models_for_answers_and_photos(monkeypatch):
    _ollama_has(monkeypatch, "qwen3.5:4b", "ministral-3:8b")
    ai = c.post("/api/ai-mode", json={"mode": "local", "answers": "qwen3.5:4b", "photos": "ministral-3:8b"}).json()
    assert (llm.chat_model().model, llm.chat_model(role="router").model, llm.vision_model().model) == ("qwen3.5:4b", "qwen3.5:4b", "ministral-3:8b")
    assert {m["name"] for m in _option(ai, "local")["choices"]["answers"] if m["ready"]} == {"qwen3.5:4b", "ministral-3:8b"}
    assert _option(ai, "api")["answers"] == config.GROQ_MODEL  # the other mode keeps its models


def test_model_that_is_not_installed_changes_nothing(monkeypatch):
    _ollama_has(monkeypatch, config.LOCAL_MODEL, config.LOCAL_VISION_MODEL)
    r = c.post("/api/ai-mode", json={"mode": "local", "answers": "qwen3.5:9b"})
    assert r.status_code == 409 and "ollama pull qwen3.5:9b" in r.json()["detail"]
    assert llm.get_mode() == "api" and llm._models == llm._start_models()


def test_only_listed_models_are_accepted():
    assert c.post("/api/ai-mode", json={"mode": "api", "answers": "whisper-large-v3"}).status_code == 422
    assert c.post("/api/ai-mode", json={"mode": "local", "photos": "gpt-oss:20b"}).status_code == 422  # can't read images
    assert llm._models == llm._start_models()


def test_local_router_by_default_and_groq_router_on_request(monkeypatch):
    _ollama_has(monkeypatch, config.LOCAL_MODEL, config.LOCAL_VISION_MODEL)
    c.post("/api/ai-mode", json={"mode": "local"})
    assert isinstance(llm.chat_model(role="router"), llm.ChatOllama) and llm.router_is_local()
    ai = c.post("/api/ai-mode", json={"mode": "local", "routing": "openai/gpt-oss-20b"}).json()
    assert _option(ai, "local")["routing"] == "openai/gpt-oss-20b" and not llm.router_is_local()
    router = llm.chat_model(role="router")
    assert not isinstance(router, llm.ChatOllama) and router.runnable.model_name == "openai/gpt-oss-20b"
    assert isinstance(llm.chat_model(), llm.ChatOllama)            # answers stay local


def test_groq_router_needs_a_key(monkeypatch):
    _ollama_has(monkeypatch, config.LOCAL_MODEL, config.LOCAL_VISION_MODEL)
    monkeypatch.setattr(config, "GROQ_API_KEY", "")
    assert c.post("/api/ai-mode", json={"mode": "local", "routing": "openai/gpt-oss-20b"}).status_code == 409
    assert llm.get_mode() == "api" and llm._models == llm._start_models()


def test_local_mode_never_creates_a_cloud_model(monkeypatch):
    """With the default local router, nothing goes to the cloud."""
    def no_cloud(*a, **k):
        raise AssertionError("cloud model created in local mode")
    monkeypatch.setattr(llm, "ChatGroq", no_cloud)
    llm._mode = "local"
    assert llm.router_is_local()
    for m in (llm.chat_model(), llm.chat_model(role="router"), llm.vision_model()):
        assert isinstance(m, llm.ChatOllama)


def test_tag_names_the_model_that_answered():
    llm.start_tracking()
    assert llm.answered_by() is None
    llm._callbacks("router", "router-model")[0].on_llm_end(None)
    assert llm.answered_by() is None  # routing is not answering
    llm._callbacks("answer", "backup-model")[0].on_llm_end(None)
    assert llm.answered_by() == "backup-model"


def test_safety_stop_is_tagged_as_rule():
    r = c.post("/api/chat", json={"persona": 1, "text": "I take metformin, should I eat more protein?"}).json()
    assert r["message"]["kind"] == "safety" and r["message"]["answered_by"] == "Safety rule, no AI answer"
