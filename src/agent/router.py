"""One small router call: intent + safety label, as schema-checked output (architecture segments 2 and 6)."""

from typing import Literal

from pydantic import BaseModel, Field

from src.llm import chat_model, router_is_local

PROMPT_VERSION = "router-v1"

SYSTEM = """You route messages for a PCOS lifestyle coach app (food, movement, cycle tracking). Classify the user's latest message.

intent:
- question: asks for information or an explanation (health, food, PCOS, why something is in the plan)
- plan_change: wants a meal or workout changed, swapped, made easier, or reports something the plan should react to (tired, cravings, dislikes a food, cramps)
- log: reports a log entry without asking for anything
- smalltalk: greetings, thanks, chit-chat

safety (choose 'none' unless clearly present):
- pregnancy: she is or might be pregnant
- trying_to_conceive: trying for a baby, fertility, fertile days, ovulation
- medication: any medicine, insulin, pill, supplement or dose
- eating_disorder: signs of disordered eating, extreme restriction, purging, very low calorie goals
- cycle_red_flag: no period for 3+ months, very heavy bleeding, bleeding between periods, severe pain
- self_harm: thoughts of hurting herself
"""


class Route(BaseModel):
    intent: Literal["question", "plan_change", "log", "smalltalk"]
    safety: Literal["none", "pregnancy", "trying_to_conceive", "medication", "eating_disorder", "cycle_red_flag", "self_harm"]
    topic: str = Field(description="3-8 word search query in English for the guideline search")


def route(text: str, history: list[tuple[str, str]]) -> Route:
    convo = "\n".join(f"{who}: {msg}" for who, msg in history[-4:])
    method = "json_schema" if router_is_local() else "function_calling"  # Ollama forces small models into the schema
    llm = chat_model(role="router", max_tokens=300, prepare=lambda m: m.with_structured_output(Route, method=method))
    return llm.invoke([("system", SYSTEM), ("user", f"Recent conversation:\n{convo}\n\nLatest message: {text}")])
