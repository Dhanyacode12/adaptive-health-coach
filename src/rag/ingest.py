"""Build the vector index once, offline: read files → clean → chunk → add source/page/level → embed → store.

Run: uv run python -m src.rag.ingest
"""

import re
import uuid

from bs4 import BeautifulSoup
from pypdf import PdfReader
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, PointStruct, VectorParams

from src import config
from src.rag.corpus import CORPUS, Doc
from src.rag.embed import embed_documents

CHUNK_CHARS = 1000
OVERLAP = 150


def _clean(text: str) -> str:
    text = text.replace("­", "")
    text = re.sub(r"-\n(\w)", r"\1", text)
    return re.sub(r"\s+", " ", text).strip()


def _pages(doc: Doc) -> list[tuple[str, str]]:
    """Return (page label, text) pairs. HTML pages count as one page each section."""
    path = config.GUIDELINES_DIR / doc.file
    if path.suffix == ".pdf":
        reader = PdfReader(str(path))
        return [(str(i + 1), _clean(p.extract_text() or "")) for i, p in enumerate(reader.pages)]
    soup = BeautifulSoup(path.read_text(encoding="utf-8", errors="ignore"), "html.parser")
    for tag in soup(["script", "style", "nav", "header", "footer", "aside", "form", "noscript"]):
        tag.decompose()
    main = soup.find("main") or soup.find("article") or soup.body or soup
    sections: list[tuple[str, str]] = []
    current, buf = "Overview", []
    for el in main.find_all(["h1", "h2", "h3", "p", "li"]):
        if el.name in ("h1", "h2", "h3"):
            if buf:
                sections.append((current, _clean(" ".join(buf))))
            current, buf = el.get_text(" ", strip=True)[:80] or current, []
        else:
            buf.append(el.get_text(" ", strip=True))
    if buf:
        sections.append((current, _clean(" ".join(buf))))
    return sections


def _chunks(text: str) -> list[str]:
    if len(text) <= CHUNK_CHARS:
        return [text] if len(text) > 80 else []
    out, start = [], 0
    while start < len(text):
        end = min(len(text), start + CHUNK_CHARS)
        cut = text.rfind(". ", start + CHUNK_CHARS // 2, end)
        end = cut + 1 if cut > 0 and end < len(text) else end
        piece = text[start:end].strip()
        if len(piece) > 80:
            out.append(piece)
        if end >= len(text):
            break
        start = max(end - OVERLAP, start + 1)
    return out


def build() -> dict:
    found, missing, points = [], [], []
    rows: list[tuple[Doc, str, str]] = []
    for doc in CORPUS:
        if not (config.GUIDELINES_DIR / doc.file).exists():
            missing.append(doc.id)
            continue
        try:
            pages = _pages(doc)
        except Exception as e:  # unreadable file: skip it, report it
            missing.append(f"{doc.id} (unreadable: {e.__class__.__name__})")
            continue
        found.append(doc.id)
        for page, text in pages:
            for chunk in _chunks(text):
                rows.append((doc, page, chunk))
    if not rows:
        raise SystemExit(f"No corpus files in {config.GUIDELINES_DIR}. Run scripts/fetch_dev_corpus.py or copy the files from the team Drive.")
    vectors = embed_documents([r[2] for r in rows])
    for (doc, page, chunk), vec in zip(rows, vectors):
        cid = f"{doc.id}-p{page}-{uuid.uuid5(uuid.NAMESPACE_URL, chunk).hex[:8]}"
        points.append(PointStruct(id=str(uuid.uuid5(uuid.NAMESPACE_URL, cid)), vector=vec,
                                  payload={"chunk_id": cid, "doc_id": doc.id, "title": doc.title, "page": page, "level": doc.level, "text": chunk}))
    config.QDRANT_PATH.parent.mkdir(parents=True, exist_ok=True)
    client = QdrantClient(path=str(config.QDRANT_PATH))
    if client.collection_exists(config.COLLECTION):
        client.delete_collection(config.COLLECTION)
    client.create_collection(config.COLLECTION, vectors_config=VectorParams(size=len(vectors[0]), distance=Distance.COSINE))
    client.upsert(config.COLLECTION, points=points, wait=True)
    client.close()
    return {"documents": found, "missing": missing, "chunks": len(points)}


if __name__ == "__main__":
    print(build())
