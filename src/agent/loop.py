"""The agent loop over the MCP server (architecture segment 3).

The model proposes a tool call → the backend checks it (allowed tool, valid arguments, max 5 calls) → the MCP server
runs it (plan rules inside) → the result goes back to the model. persona_id and trigger are added by the backend.
"""

import json
from dataclasses import dataclass, field

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage, ToolMessage
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

from src import config
from src.llm import chat_model
from src.safety.plan_rules import ADJUSTMENTS

PROMPT_VERSION = "agent-v1"
HIDDEN_ARGS = {"persona_id", "trigger"}

SYSTEM = """You change {name}'s meal and movement plan for today using the tools. {name}: {profile}.
Today's plan: {plan}
Rules:
- Use tools only for what the message asks or clearly implies. Change at most what is needed (usually 1-2 changes).
- Tired or low energy → adapt_workout(level='gentler') and, if it fits, adapt_meal(slot='snack2', adjustment='bigger_snack').
- Sugar cravings → adapt_meal(slot='breakfast', adjustment='more_protein').
- Doesn't like a planned food → swap_meal for that slot, with dislike set to that food.
- Asks for a specific dish → swap_meal with wish set to the dish exactly as named, even if you think it breaks an
  allergy or diet: the tool checks the rules and explains a block. Never turn a wish into a dislike.
- If a tool result is 'blocked' or 'no_option', you may try one alternative (e.g. swap_meal without wish), then stop.
- Allowed adjustments: {adjustments}.
- When done, reply with one short sentence summarising what changed. Don't give health advice."""


@dataclass
class LoopResult:
    results: list[dict] = field(default_factory=list)
    calls: list[dict] = field(default_factory=list)
    summary: str = ""
    stopped: str = ""


def _tool_spec(t) -> dict:
    schema = json.loads(json.dumps(t.inputSchema))
    schema["properties"] = {k: v for k, v in schema.get("properties", {}).items() if k not in HIDDEN_ARGS}
    schema["required"] = [r for r in schema.get("required", []) if r not in HIDDEN_ARGS]
    return {"type": "function", "function": {"name": t.name, "description": t.description or "", "parameters": schema}}


def _check_call(name: str, args: dict, allowed_tools: set[str], adjustments: tuple[str, ...]) -> str | None:
    if name not in allowed_tools:
        return f"'{name}' is not an allowed tool"
    if set(args) & HIDDEN_ARGS:
        return "persona_id and trigger are set by the app, not by you"
    if name == "adapt_meal" and args.get("adjustment") not in adjustments:
        return f"adjustment must be one of {list(adjustments)}"
    return None


def _parse(result) -> dict:
    if getattr(result, "structuredContent", None):
        sc = result.structuredContent
        return sc.get("result", sc) if isinstance(sc, dict) else {"result": sc}
    try:
        return json.loads(result.content[0].text)
    except Exception:
        return {"status": "error", "reason": "unreadable tool result"}


async def run(persona_id: int, name: str, profile: str, plan: str, message: str, trigger: str,
              adjustments: tuple[str, ...] = ADJUSTMENTS) -> LoopResult:
    out = LoopResult()
    headers = {"Authorization": f"Bearer {config.MCP_TOKEN}"}
    async with streamablehttp_client(config.MCP_URL, headers=headers) as (read, write, _):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = (await session.list_tools()).tools
            allowed = {t.name for t in tools}
            specs = [_tool_spec(t) for t in tools]
            llm = chat_model(max_tokens=600, prepare=lambda m: m.bind_tools(specs))
            msgs = [SystemMessage(SYSTEM.format(name=name, profile=profile, plan=plan, adjustments=", ".join(adjustments))),
                    HumanMessage(message)]
            while True:
                ai: AIMessage = await llm.ainvoke(msgs)
                msgs.append(ai)
                if not ai.tool_calls:
                    out.summary = (ai.content or "").strip()
                    break
                for tc in ai.tool_calls:
                    if len(out.calls) >= config.MAX_TOOL_CALLS:
                        out.stopped = "step_limit"
                        msgs.append(ToolMessage(json.dumps({"status": "error", "reason": "step limit reached"}), tool_call_id=tc["id"]))
                        continue
                    args = dict(tc["args"] or {})
                    problem = _check_call(tc["name"], args, allowed, adjustments)
                    out.calls.append({"tool": tc["name"], "args": args, "checked": problem or "ok"})
                    if problem:
                        msgs.append(ToolMessage(json.dumps({"status": "rejected", "reason": problem}), tool_call_id=tc["id"]))
                        continue
                    res = _parse(await session.call_tool(tc["name"], {**args, "persona_id": persona_id, "trigger": trigger}))
                    out.results.append({"tool": tc["name"], **res})
                    msgs.append(ToolMessage(json.dumps(res), tool_call_id=tc["id"]))
                if out.stopped:
                    break
    return out
