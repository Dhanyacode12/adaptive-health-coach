"""One place that creates AI models, so callers never need to know whether the model runs in the cloud or locally.

Two modes (architecture segment 4), switchable while the app runs (Facilitator bar, POST /api/ai-mode):
- "api":   cloud, Groq
- "local": Ollama on this laptop. There is no silent fallback to the cloud: if the local model fails, the coach gives
           its safe fallback text, so "nothing leaves the laptop" stays true.
Per mode, one model writes the answers, one reads photos and one routes (intent + safety label); all three can be
picked from a fixed list. In local mode the router is "local" (the answer model) or a Groq model (sends text to the US).
Mode and models are one setting for the whole process (demo on one laptop) and start with the values from .env.
"""

from contextvars import ContextVar

import httpx
from langchain_core.callbacks import BaseCallbackHandler
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

from src import config

MODES = ("api", "local")
_mode = config.AI_MODE if config.AI_MODE in MODES else "api"


def _start_models() -> dict:
    return {"api": {"answers": config.GROQ_MODEL, "photos": config.GROQ_VISION_MODEL, "routing": config.GROQ_ROUTER_MODEL},
            "local": {"answers": config.LOCAL_MODEL, "photos": config.LOCAL_VISION_MODEL, "routing": config.LOCAL_ROUTER}}


_models = _start_models()


class ModelUnavailable(RuntimeError):
    """Raised when the configured model can't be used; callers fall back to a safe reply."""


# ---------- mode ----------
def get_mode() -> str:
    return _mode


def current(job: str) -> str:
    """Model now used for a job: "answers" or "photos"."""
    return _models[_mode][job]


def choices(mode: str, job: str) -> list[str]:
    """Models to pick from; the one from .env always belongs to the list."""
    listed = config.MODEL_CHOICES[mode][job]
    start = _start_models()[mode][job]
    return listed if start in listed else [start, *listed]


def router_is_local() -> bool:
    return _mode == "local" and _models["local"]["routing"] == "local"


def set_mode(mode: str, answers: str | None = None, photos: str | None = None, routing: str | None = None) -> None:
    """Switch between cloud and local and, if given, to other models. All or nothing: if something can't be used, it
    raises and the old setting stays. ValueError = not in the list, ModelUnavailable = in the list but can't run now."""
    global _mode
    if mode not in MODES:
        raise ValueError(f"unknown mode {mode!r}")
    new = dict(_models[mode])
    for job, name in (("answers", answers), ("photos", photos), ("routing", routing)):
        if name is not None:
            if name not in choices(mode, job):
                raise ValueError(f"{name!r} is not in the list of {mode} models for {job}")
            new[job] = name
    if mode == "local":
        _check_local([new["answers"], new["photos"]])
    if (mode == "api" or new["routing"] != "local") and not config.GROQ_API_KEY:
        raise ModelUnavailable("The cloud model needs a GROQ_API_KEY in .env.")
    _mode, _models[mode] = mode, new


def _installed(timeout: float = 3) -> set[str] | None:
    """Names of the models in Ollama, or None if Ollama is not running."""
    try:
        r = httpx.get(f"{config.OLLAMA_URL}/api/tags", timeout=timeout)
        r.raise_for_status()
        return {m["name"].removesuffix(":latest") for m in r.json()["models"]}
    except Exception:
        return None


def _check_local(names) -> None:
    installed = _installed()
    if installed is None:
        raise ModelUnavailable("Ollama is not running. Start the Ollama app and try again.")
    for name in names:
        if name.removesuffix(":latest") not in installed:
            raise ModelUnavailable(f"This local model is not installed. Run: ollama pull {name}")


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
    if get_mode() == "local" and (role != "router" or router_is_local()):
        return prepare(_ollama(current("answers"), role, temperature, max_tokens))
    main = current("routing") if role == "router" else current("answers")
    backup = config.GROQ_FALLBACK_MODEL if main != config.GROQ_FALLBACK_MODEL else config.GROQ_MODEL
    first = prepare(_groq(main, role, temperature, max_tokens))
    return first.with_fallbacks([prepare(_groq(backup, role, temperature, max_tokens))]) if backup and backup != main else first


def vision_model(*, max_tokens: int = 600):
    """Image-capable model for the dish scan."""
    if get_mode() == "local":
        return _ollama(current("photos"), "vision", 0, max_tokens)
    return ChatGroq(model=current("photos"), temperature=0, max_tokens=max_tokens, timeout=60, max_retries=1)


# ---------- names for the screen and the traces ----------
def model_name() -> str:
    return f"{'ollama' if get_mode() == 'local' else config.LLM_PROVIDER}:{current('answers')}"


def describe() -> dict:
    """Both options with the models in use and the models to pick from, for the Facilitator bar."""
    installed = _installed(timeout=1) or set()

    def option(mode: str, where: str, provider: str) -> dict:
        pick = {job: [{"name": n, "ready": mode == "api" or "/" in n or n == "local" or n.removesuffix(":latest") in installed}
                      for n in choices(mode, job)] for job in ("answers", "photos", "routing")}
        return {"mode": mode, "where": where, "provider": provider, **_models[mode], "choices": pick}

    return {"mode": get_mode(), "options": [option("api", "Cloud", "Groq"), option("local", "Local", "Ollama")]}
