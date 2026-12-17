"""One place that creates AI models, so callers never need to know whether the model runs in the cloud or locally.

Two modes (architecture segment 4), switchable while the app runs (Facilitator bar, POST /api/ai-mode):
- "api":   cloud, Groq
- "local": Ollama on this laptop. There is no silent fallback to the cloud: if the local model fails, the coach gives
           its safe fallback text, so "nothing leaves the laptop" stays true.
The mode is one setting for the whole process (demo on one laptop) and starts with AI_MODE from .env.
"""

from contextvars import ContextVar

import httpx
from langchain_core.callbacks import BaseCallbackHandler
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

from src import config

MODES = ("api", "local")
_mode = config.AI_MODE if config.AI_MODE in MODES else "api"


class ModelUnavailable(RuntimeError):
    """Raised when the configured model can't be used; callers fall back to a safe reply."""


# ---------- mode ----------
def get_mode() -> str:
    return _mode


def set_mode(mode: str) -> None:
    """Switch between cloud and local. Raises ModelUnavailable (and keeps the old mode) if the target can't be used."""
    global _mode
    if mode not in MODES:
        raise ValueError(f"unknown mode {mode!r}")
    if mode == "local":
        _check_local()
    elif not config.GROQ_API_KEY:
        raise ModelUnavailable("The cloud model needs a GROQ_API_KEY in .env.")
    _mode = mode


def _check_local() -> None:
    try:
        r = httpx.get(f"{config.OLLAMA_URL}/api/tags", timeout=3)
        r.raise_for_status()
        installed = {m["name"] for m in r.json()["models"]}
    except Exception as e:
        raise ModelUnavailable("Ollama is not running. Start the Ollama app and try again.") from e
    for name in (config.LOCAL_MODEL, config.LOCAL_VISION_MODEL):
        if name not in installed and f"{name}:latest" not in installed:
            raise ModelUnavailable(f"The local model is missing. Run: ollama pull {name}")


# ---------- which model really answered ----------
_used: ContextVar[list | None] = ContextVar("used_models", default=None)


class _Recorder(BaseCallbackHandler):
    """Notes a model when it finishes a call, so a fallback model is reported as itself."""

    def __init__(self, used: list, role: str, name: str):
        self.used, self.role, self.name = used, role, name

    def on_llm_end(self, response, **kwargs) -> None:
        self.used.append((self.role, self.name))


def start_tracking() -> None:
    """Call at the start of a request; answered_by() then tells which model wrote the answer."""
    _used.set([])


def answered_by() -> str | None:
    """Name of the last model that worked on the answer, or None if no AI wrote it (the router doesn't count)."""
    names = [name for role, name in _used.get() or [] if role == "answer"]
    return names[-1] if names else None


def _callbacks(role: str, name: str) -> list:
    used = _used.get()
    return [_Recorder(used, role, name)] if used is not None else []


# ---------- models ----------
def _groq(model: str, role: str, temperature: float, max_tokens: int) -> ChatGroq:
    if config.LLM_PROVIDER != "groq":
        raise ModelUnavailable(f"LLM_PROVIDER={config.LLM_PROVIDER} is not supported in {config.VERSION}")
    return ChatGroq(model=model, temperature=temperature, max_tokens=max_tokens, reasoning_effort="low",
                    timeout=45, max_retries=1, callbacks=_callbacks(role, model))


def _ollama(model: str, role: str, temperature: float, max_tokens: int) -> ChatOllama:
    return ChatOllama(model=model, base_url=config.OLLAMA_URL, temperature=temperature, num_predict=max_tokens,
                      num_ctx=config.LOCAL_CONTEXT, reasoning=False, keep_alive="30m",
                      client_kwargs={"timeout": config.LOCAL_TIMEOUT}, callbacks=_callbacks(role, model))


def chat_model(*, temperature: float = 0, max_tokens: int = 900, role: str = "answer", prepare=None):
    """Text model. role "answer" covers answers and the agent loop, "router" the small intent + safety call.

    `prepare` adds tools or structured output. Cloud only: Groq's free plan allows ~100 requests per day per model, so
    if the main model hits its limit (or fails), the same request goes to the fallback model with its own budget.
    """
    prepare = prepare or (lambda m: m)
    if get_mode() == "local":
        return prepare(_ollama(config.LOCAL_MODEL, role, temperature, max_tokens))
    main = config.GROQ_ROUTER_MODEL if role == "router" else config.GROQ_MODEL
    backup = config.GROQ_FALLBACK_MODEL if main != config.GROQ_FALLBACK_MODEL else config.GROQ_MODEL
    first = prepare(_groq(main, role, temperature, max_tokens))
    return first.with_fallbacks([prepare(_groq(backup, role, temperature, max_tokens))]) if backup and backup != main else first


def vision_model(*, max_tokens: int = 600):
    """Image-capable model for the dish scan."""
    if get_mode() == "local":
        return _ollama(config.LOCAL_VISION_MODEL, "vision", 0, max_tokens)
    return ChatGroq(model=config.GROQ_VISION_MODEL, temperature=0, max_tokens=max_tokens, timeout=60, max_retries=1)


# ---------- names for the screen and the traces ----------
def model_name() -> str:
    return f"ollama:{config.LOCAL_MODEL}" if get_mode() == "local" else f"{config.LLM_PROVIDER}:{config.GROQ_MODEL}"


def describe() -> dict:
    """Both options with their model names, for the switch in the Facilitator bar."""
    return {"mode": get_mode(), "options": [
        {"mode": "api", "where": "Cloud", "provider": "Groq", "answers": config.GROQ_MODEL,
         "routing": config.GROQ_ROUTER_MODEL, "photos": config.GROQ_VISION_MODEL},
        {"mode": "local", "where": "Local", "provider": "Ollama", "answers": config.LOCAL_MODEL,
         "routing": config.LOCAL_MODEL, "photos": config.LOCAL_VISION_MODEL}]}
