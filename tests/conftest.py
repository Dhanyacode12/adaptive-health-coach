"""Tests run on their own database and an empty vector folder, so they never touch the demo data or need the AI."""
import os
import tempfile

_tmp = tempfile.mkdtemp(prefix="coach-test-")
os.environ["DATABASE_URL"] = f"sqlite:///{_tmp}/test.db"
os.environ["QDRANT_PATH"] = f"{_tmp}/qdrant"
os.environ["AI_MODE"] = "api"
os.environ["GROQ_API_KEY"] = "test-key-not-real"

import pytest  # noqa: E402

from src.data import seed  # noqa: E402


@pytest.fixture(autouse=True)
def fresh_demo():
    seed.seed(reset=True)
    yield
