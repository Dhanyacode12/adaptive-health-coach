"""Settings for pre-MVP v3. Values come from .env (never committed); defaults are safe for a laptop run."""

import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")

VERSION = "pre-mvp-v3"

# Where the AI model runs at start (architecture segment 4): "api" = cloud (Groq), "local" = Ollama on this laptop.
# The Facilitator bar can switch it while the app runs (src/llm.py).
AI_MODE = os.getenv("AI_MODE", "api").strip().lower()
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "groq").strip().lower()
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
GROQ_ROUTER_MODEL = os.getenv("GROQ_ROUTER_MODEL", "openai/gpt-oss-20b")  # small task; spreads the free-plan budget
GROQ_FALLBACK_MODEL = os.getenv("GROQ_FALLBACK_MODEL", "openai/gpt-oss-20b")  # used when the main model hits its limit
GROQ_VISION_MODEL = os.getenv("GROQ_VISION_MODEL", "qwen/qwen3.8-27b")

# Embeddings run locally through Ollama (torch and onnxruntime have no Intel-Mac builds).
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://127.0.0.1:11434")
EMBED_MODEL = os.getenv("EMBED_MODEL", "nomic-embed-text")

# Local AI model (AI_MODE=local), also through Ollama. The photo model must be able to read images.
LOCAL_MODEL = os.getenv("LOCAL_MODEL", "qwen3.5:2b")
LOCAL_VISION_MODEL = os.getenv("LOCAL_VISION_MODEL", LOCAL_MODEL)

# Models to pick from in the Facilitator bar (docs/architecture/tool-options.md). All support tool calls; the photo
# models also read images. The models set above are always offered, even if they are not in these lists.
MODEL_CHOICES = {
    "api": {"answers": ["openai/gpt-oss-120b", "openai/gpt-oss-20b", "qwen/qwen3.8-27b"], "photos": ["qwen/qwen3.8-27b"],
            "routing": ["openai/gpt-oss-20b"]},
    "local": {"answers": ["qwen3.5:2b", "qwen3.5:4b", "qwen3.5:9b", "ministral-3:8b", "gpt-oss:20b"],
              "routing": ["local", "openai/gpt-oss-20b"],
              "photos": ["qwen3.5:2b", "qwen3.5:4b", "qwen3.5:9b", "ministral-3:8b"]},
}
# Router in local mode: "local" = the local answer model (nothing leaves the computer), or a Groq model name,
# e.g. openai/gpt-oss-20b (faster and better safety labels, but every message goes to Groq in the US). Decided 18 Dec.
LOCAL_ROUTER = os.getenv("LOCAL_ROUTER", "local")
LOCAL_CONTEXT = int(os.getenv("LOCAL_CONTEXT", "8192"))
LOCAL_TIMEOUT = float(os.getenv("LOCAL_TIMEOUT", "180"))  # seconds; laptops without a fast GPU need time

# Storage: SQLite for v3 (architecture decision 5 says Postgres; switch via DATABASE_URL later).
DATA_DIR = ROOT / "data" / "processed"
DATABASE_URL = os.getenv("DATABASE_URL", f"sqlite:///{DATA_DIR / 'coach.db'}")
QDRANT_PATH = Path(os.getenv("QDRANT_PATH", str(DATA_DIR / "qdrant")))

# Voice coach (prototype): open models in data/models/ (scripts/get_voice_models.sh).
MODELS_DIR = ROOT / "data" / "models"
WHISPER_LOCAL_MODEL = os.getenv("WHISPER_LOCAL_MODEL", "base")
VOICE_NAME = os.getenv("VOICE_NAME", "af_heart")       # Kokoro voice, or a blend like "af_heart*0.6+af_nicole*0.4"
VOICE_SPEED = float(os.getenv("VOICE_SPEED", "0.9"))  # a little slower than normal: soft and calm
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
