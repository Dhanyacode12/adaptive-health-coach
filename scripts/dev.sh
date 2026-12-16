#!/usr/bin/env bash
# Start pre-MVP v3 on this laptop: MCP plan-tools server (127.0.0.1:8001) + API and web app (127.0.0.1:8000).
# First time: uv sync; ollama pull nomic-embed-text; uv run python -m src.data.seed; uv run python -m src.rag.ingest
set -euo pipefail
cd "$(dirname "$0")/.."
unset VIRTUAL_ENV
[ -f .env ] || { echo "Missing .env: copy .env.example to .env and add GROQ_API_KEY"; exit 1; }
[ -f data/processed/coach.db ] || uv run python -m src.data.seed
uv run python -m app.mcp.server &
MCP_PID=$!
trap 'kill $MCP_PID 2>/dev/null' EXIT
sleep 2
echo "Open http://127.0.0.1:8000"
uv run uvicorn app.api.main:app --host 127.0.0.1 --port 8000
