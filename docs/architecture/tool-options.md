# Tool options: what we could build with

**Status: first setup selected after the expert review on 17 Dec 2026; the final model choice follows the tests in SB-035.** Options marked X were selected. Every product here is free to use (open source or a free plan) and fits a health coach for fictional test users. Part of the [architecture overview](README.md) · checked 17 Dec 2026

## Options per component

| Component | Runs in our prototype (v3) | Option A | Option B | Option C | Selected option |
|---|---|---|---|---|---|
| **LLM, local** (via Ollama) | `qwen3.5:2b`, first test version | X`qwen3.5:4b` | `qwen3.5:9b` or `ministral-3:8b` | `gpt-oss:20b` | `qwen3.5:4b` |
| **LLM, API** (demo only) | Groq free plan: `gpt-oss-120b`, X router `gpt-oss-20b` |  Groq free plan |  | – | Router: `gpt-oss-20b` (Groq) |
| **Vision model** (dish scan) | Groq free plan: `qwen3.8-27b` | X`qwen3.5:4b` or `9b`, local | `ministral-3:8b`, local | Groq free plan (demo only) | `qwen3.5:4b`, local |
| **Embedding model** | `nomic-embed-text`, local | X`nomic-embed-text` | `bge-m3` (multilingual, for German later) | – | `nomic-embed-text` |
| **Vector database** | Qdrant, local mode | X Qdrant, self-hosted | pgvector in our Postgres | Qdrant Cloud, free 1 GB cluster | Qdrant, self-hosted |
| **MCP server** | Our own, with 3 plan tools | X Our own, official MCP Python SDK | No MCP: plain function tools | – | Our own, official MCP Python SDK |
| **Database** | X SQLite | Postgres | SQLite (laptop only) | – | SQLite |

## Model values

| Model | Job | Download | Context | Tool calls | Images |
|---|---|---|---|---|---|
| X `qwen3.5:4b` | LLM + vision | 3.3–4.0 GB | 256K tokens | Yes | Yes |
| `qwen3.5:9b` | LLM + vision | 6.6–7.6 GB | 256K tokens | Yes | Yes |
| `ministral-3:8b` | LLM + vision | 6.0 GB | 256K tokens | Yes | Yes |
| `X gpt-oss:20b` | LLM | 14 GB | 128K tokens | Yes | No |

(X alternative for qwen 3.5 for Vision: pre-trained (food) local LLM from hugging face    )
The number in each name is the approximate parameter count in billions (`4b` = 4 billion).

| Embedding model | Parameters | Vector size | Max input | Languages |
|---|---|---|---|---|
| `X nomic-embed-text` | 137M | 768 | 8K tokens | English |
| `bge-m3` | 567M | 1,024 | 8K tokens | Multilingual |

## What limits the choice
- **Demo laptop:** Intel i7, 32 GB memory, so local models run on the processor. First test with `qwen3.5:2b`: **45–71 seconds** per AI answer; our target is 10 seconds or less. The selected `qwen3.5:4b` is not tested yet.
- **No free EU API found yet.** Groq's free plan allows about 100 requests a day per model, and one chat turn needs 2–4. Groq keeps customer data in the US, so we use it with fictional data only.
- **No EU hosting needed for the capstone:** the demo runs on our computer ([decision](01-app-and-hosting.md)).

## Left out
- **Mistral API:** fits (EU endpoint), but we could only confirm paid prices.
- **Pinecone, Weaviate Cloud:** an extra cloud vendor with no benefit for a few thousand text passages.
- **`all-mpnet-base-v2`:** its usual runtime (PyTorch) has no current build for Intel Macs.

## Sources
Ollama: [qwen3.5](https://ollama.com/library/qwen3.5) · [ministral-3](https://ollama.com/library/ministral-3) · [gpt-oss](https://ollama.com/library/gpt-oss) · [bge-m3](https://ollama.com/library/bge-m3). Embeddings: [nomic-embed-text-v1.5](https://huggingface.co/nomic-ai/nomic-embed-text-v1.5). Groq: [models](https://console.groq.com/docs/models) · [data policy](https://console.groq.com/docs/your-data); the request limit is what we saw in our own tests. Mistral: [pricing](https://docs.mistral.ai/inference/pricing). Qdrant: [free tier](https://try.qdrant.tech/no-pricing-minimums). Prototype setup: [app/README.md](../../app/README.md).
