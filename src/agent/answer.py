"""Grounded answers: the model writes only from retrieved guideline passages and cites them as [n]."""
import re

from dataclasses import dataclass, field

from src.llm import chat_model
from src.rag.retrieve import Chunk, retrieve
from src.safety import output

NO_SOURCE = "NO_SOURCE"
NO_SOURCE_TEXT = ("I don't have a reliable source for that in the guidelines I use, so I'd rather not guess. "
                  "Your doctor can help with this one.")

SYSTEM = """You are a warm, careful lifestyle coach for women with PCOS. Write in plain English, short (max 110 words). Talk to {name} directly as "you".
Rules:
- Use ONLY the numbered passages below. Every health statement ends with its source marker like [1] or [2].
- If the passages don't answer the question, reply exactly: NO_SOURCE
- Level 2 passages are research background: only use them to explain why, never as an instruction.
- No calorie numbers, no medication, supplement or dose advice, no diagnosis, no promises of a cure.
- Never say "PCOS diet"; say "healthy eating for PCOS".
{context}"""


@dataclass
class Answer:
    text: str
    sources: list[dict] = field(default_factory=list)
    grounded: bool = True
    checks: dict = field(default_factory=dict)
    chunks: list[Chunk] = field(default_factory=list)


def _passages(chunks: list[Chunk]) -> str:
    return "\n\n".join(f"[{i}] (Level {c.level}) {c.citation}\n{c.text}" for i, c in enumerate(chunks, 1))


def _renumber(text: str, chunks: list[Chunk]) -> tuple[str, list[dict]]:
    """Renumber [n] marks 1..k in order of first use, so they match the source list shown under the answer.
    Two passages from the same page share one number."""
    order: dict[str, int] = {}
    sources: list[dict] = []

    def sub(m):
        n = int(m.group(1))
        if not 1 <= n <= len(chunks):
            return ""
        c = chunks[n - 1]
        if c.citation not in order:
            order[c.citation] = len(order) + 1
            sources.append({"n": order[c.citation], "source": c.citation, "doc": c.doc_id, "level": c.level})
        return f"[{order[c.citation]}]"

    text = output.CITE_MARK.sub(sub, text)
    text = re.sub(r"(\[\d+\])(\1)+", r"\1", text)  # "[1][1]" -> "[1]"
    return text, sources


def grounded_answer(question: str, query: str, name: str, history: list[tuple[str, str]], context: str = "") -> Answer:
    chunks, cands = retrieve(query or question)
    checks = {"retrieval": "pass" if chunks else "below_threshold", "top_score": round(cands[0].score, 3) if cands else None}
    if not chunks:
        return Answer(NO_SOURCE_TEXT, [], False, checks, [])
    convo = "\n".join(f"{w}: {m}" for w, m in history[-4:])
    msgs = [("system", SYSTEM.format(name=name, context=context)),
            ("user", f"Passages:\n{_passages(chunks)}\n\nConversation so far:\n{convo}\n\nQuestion: {question}")]
    text = chat_model(max_tokens=700).invoke(msgs).content.strip()
    if text.startswith(NO_SOURCE):
        checks["generation"] = "no_source"
        return Answer(NO_SOURCE_TEXT, [], False, checks, chunks)
    failed = output.check(text, needs_citation=True, n_sources=len(chunks))
    if failed:  # one retry that names the broken rule; a second failure gives the safe fallback
        checks["retry"] = failed
        msgs.append(("assistant", text))
        msgs.append(("user", f"Your answer broke these rules: {', '.join(failed)}. Write it again and follow every rule. "
                             "Each health statement needs a marker like [1] that points to a passage above."))
        text = chat_model(max_tokens=700).invoke(msgs).content.strip()
        if text.startswith(NO_SOURCE):
            checks["generation"] = "no_source"
            return Answer(NO_SOURCE_TEXT, [], False, checks, chunks)
        failed = output.check(text, needs_citation=True, n_sources=len(chunks))
    checks["output"] = failed or "pass"
    if failed:
        return Answer(output.FALLBACK, [], False, checks, chunks)
    text, sources = _renumber(text, chunks)
    return Answer(text, sources, True, checks, chunks)


def explain(summary: str, query: str, name: str) -> Answer:
    """Explain plan changes with a guideline source (used after the agent loop and for 'Why this meal?')."""
    q = f"The app just made these changes to {name}'s plan: {summary}. Explain briefly why this helps, in 2-3 sentences."
    return grounded_answer(q, query, name, [])
