"""One place that creates AI models, so AI_MODE can switch provider later without touching callers."""

from langchain_groq import ChatGroq

from src import config


class ModelUnavailable(RuntimeError):
    """Raised when the configured model can't be used; callers fall back to a safe reply."""


def _check() -> None:
    if config.AI_MODE != "api":
        raise ModelUnavailable("AI_MODE=local is planned for a later version; set AI_MODE=api")
    if config.LLM_PROVIDER != "groq":
        raise ModelUnavailable(f"LLM_PROVIDER={config.LLM_PROVIDER} is not supported in {config.VERSION}")


def _groq(model: str, temperature: float, max_tokens: int) -> ChatGroq:
    return ChatGroq(model=model, temperature=temperature, max_tokens=max_tokens, reasoning_effort="low",
                    timeout=45, max_retries=1)


def chat_model(*, temperature: float = 0, max_tokens: int = 900, model: str | None = None, prepare=None):
    """Text model for answers, the router and the agent loop.

    Groq's free plan allows ~100 requests per day per model. If the main model hits its limit (or fails), the same
    request goes to the fallback model, which has its own budget. `prepare` adds tools or structured output to both.
    """
    _check()
    main = model or config.GROQ_MODEL
    backup = config.GROQ_FALLBACK_MODEL if main != config.GROQ_FALLBACK_MODEL else config.GROQ_MODEL
    first, second = _groq(main, temperature, max_tokens), _groq(backup, temperature, max_tokens)
    if prepare:
        first, second = prepare(first), prepare(second)
    return first.with_fallbacks([second]) if backup and backup != main else first


def vision_model(*, max_tokens: int = 600) -> ChatGroq:
    """Image-capable model for the dish scan."""
    _check()
    return ChatGroq(model=config.GROQ_VISION_MODEL, temperature=0, max_tokens=max_tokens, timeout=60, max_retries=1)


def model_name() -> str:
    return f"{config.LLM_PROVIDER}:{config.GROQ_MODEL}"
