"""Fetch a few openly available guideline pages for local development.

The full corpus (docs/data/guideline-corpus.md) is in the team's Google Drive: copy it into data/raw/guidelines/.
Files that already exist are not downloaded again. Run: uv run python scripts/fetch_dev_corpus.py
"""

import sys
from pathlib import Path

import httpx

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src import config  # noqa: E402
from src.rag.corpus import BY_ID, DEV_URLS  # noqa: E402

HEADERS = {"User-Agent": "Mozilla/5.0 (student prototype; guideline corpus fetch)"}


def main() -> None:
    config.GUIDELINES_DIR.mkdir(parents=True, exist_ok=True)
    for doc_id, url in DEV_URLS.items():
        target = config.GUIDELINES_DIR / BY_ID[doc_id].file
        if target.exists():
            print(f"{doc_id}: already there")
            continue
        try:
            r = httpx.get(url, headers=HEADERS, follow_redirects=True, timeout=60)
            r.raise_for_status()
            if target.suffix == ".pdf" and not r.content.startswith(b"%PDF"):
                raise ValueError("server sent a web page, not the PDF (download it by hand)")
            target.write_bytes(r.content)
            print(f"{doc_id}: saved {len(r.content) // 1024} KB")
        except Exception as e:  # keep going; a missing file is skipped at ingestion
            print(f"{doc_id}: failed ({e.__class__.__name__}: {str(e)[:80]})")


if __name__ == "__main__":
    main()
