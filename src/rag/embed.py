"""Local embeddings through Ollama (nomic-embed-text). Nothing leaves the laptop here."""

import httpx

from src import config

# nomic-embed-text expects these task prefixes.
DOC_PREFIX = "search_document: "
QUERY_PREFIX = "search_query: "


def _embed(texts: list[str]) -> list[list[float]]:
    r = httpx.post(
        f"{config.OLLAMA_URL}/api/embed",
        json={"model": config.EMBED_MODEL, "input": texts},
        timeout=120,
    )
    r.raise_for_status()
    return r.json()["embeddings"]


def embed_documents(texts: list[str], batch: int = 32) -> list[list[float]]:
    out: list[list[float]] = []
    for i in range(0, len(texts), batch):
        out.extend(_embed([DOC_PREFIX + t for t in texts[i : i + batch]]))
    return out


def embed_query(text: str) -> list[float]:
    return _embed([QUERY_PREFIX + text])[0]
