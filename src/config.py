"""Settings for pre-MVP v3. Values come from .env (never committed); defaults are safe for a laptop run."""

import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")

VERSION = "pre-mvp-v3"

# Where the AI model runs (architecture segment 4). v3 supports "api" only; "local" (Ollama) comes later.
AI_MODE = os.getenv("AI_MODE", "api").strip().lower()
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "groq").strip().lower()
GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
GROQ_ROUTER_MODEL = os.getenv("GROQ_ROUTER_MODEL", "openai/gpt-oss-20b")  # small task; spreads the free-plan budget
GROQ_FALLBACK_MODEL = os.getenv("GROQ_FALLBACK_MODEL", "openai/gpt-oss-20b")  # used when the main model hits its limit
GROQ_VISION_MODEL = os.getenv("GROQ_VISION_MODEL", "qwen/qwen3.8-27b")

# Embeddings run locally through Ollama (torch and onnxruntime have no Intel-Mac builds).
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://127.0.0.1:11434")
EMBED_MODEL = os.getenv("EMBED_MODEL", "nomic-embed-text")

# Storage: SQLite for v3 (architecture decision 5 says Postgres; switch via DATABASE_URL later).
DATA_DIR = ROOT / "data" / "processed"
DATABASE_URL = os.getenv("DATABASE_URL", f"sqlite:///{DATA_DIR / 'coach.db'}")
QDRANT_PATH = Path(os.getenv("QDRANT_PATH", str(DATA_DIR / "qdrant")))
GUIDELINES_DIR = ROOT / "data" / "raw" / "guidelines"
COLLECTION = "guidelines"

# RAG settings (starting values, tuned in SB-025 / SB-035).
TOP_K = int(os.getenv("TOP_K", "4"))
SCORE_THRESHOLD = float(os.getenv("SCORE_THRESHOLD", "0.60"))

# MCP server with the plan tools (architecture segment 3).
MCP_HOST = os.getenv("MCP_HOST", "127.0.0.1")
MCP_PORT = int(os.getenv("MCP_PORT", "8001"))
MCP_URL = os.getenv("MCP_URL", f"http://{MCP_HOST}:{MCP_PORT}/mcp")
MCP_TOKEN = os.getenv("MCP_TOKEN", "dev-only-token-change-me")
MAX_TOOL_CALLS = 5

# Chat memory (architecture segment 5).
THREAD_MESSAGES = 8
THREAD_DAYS = 30
