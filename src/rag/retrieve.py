"""Query time: embed the question, get the nearest chunks, apply the "no source found" threshold in code."""

from dataclasses import dataclass

from qdrant_client import QdrantClient

from src import config
from src.rag.embed import embed_query

_client: QdrantClient | None = None


@dataclass
class Chunk:
    chunk_id: str
    doc_id: str
    title: str
    page: str
    level: int
    text: str
    score: float

    @property
    def citation(self) -> str:
        where = f"p. {self.page}" if self.page.isdigit() else self.page
        return f"{self.title}, {where}"


def client() -> QdrantClient:
    global _client
    if _client is None:
        _client = QdrantClient(path=str(config.QDRANT_PATH))
    return _client


def index_ready() -> bool:
    try:
        return client().collection_exists(config.COLLECTION)
    except Exception:
        return False


def retrieve(question: str, k: int | None = None) -> tuple[list[Chunk], list[Chunk]]:
    """Return (chunks above the threshold, all candidates). Level 1 ranks before Level 2."""
    k = k or config.TOP_K
    hits = client().query_points(config.COLLECTION, query=embed_query(question), limit=k * 2, with_payload=True).points
    cands = [Chunk(h.payload["chunk_id"], h.payload["doc_id"], h.payload["title"], str(h.payload["page"]),
                   int(h.payload["level"]), h.payload["text"], float(h.score)) for h in hits]
    good = [c for c in cands if c.score >= config.SCORE_THRESHOLD]
    good.sort(key=lambda c: (c.level, -c.score))
    return good[:k], cands
