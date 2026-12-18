"""SB-043: the dish scan agent loop, with a scripted model instead of a real one and the MCP tools called in-process."""
import asyncio
from types import SimpleNamespace

from langchain_core.messages import AIMessage

from app.mcp import server
from src.agent import loop
from src.data import repo


class FakeSession:
    """Lists the real MCP tools and calls the tool functions directly (no network)."""
    async def list_tools(self):
        return SimpleNamespace(tools=await server.mcp.list_tools())

    async def call_tool(self, name, args):
        return SimpleNamespace(structuredContent={"result": getattr(server, name)(**args)})


class ScriptedModel:
    """Returns the scripted tool calls one turn at a time; records which tools it was offered."""
    def __init__(self, turns):
        self.turns, self.offered = list(turns), None

    def bind_tools(self, specs):
        self.offered = {s["function"]["name"] for s in specs}
        return self

    async def ainvoke(self, msgs):
        calls = self.turns.pop(0) if self.turns else []
        return AIMessage(content="" if calls else "done",
                         tool_calls=[{"name": n, "args": a, "id": f"c{i}"} for i, (n, a) in enumerate(calls)])


def _run(monkeypatch, turns, dish="red lentil dal"):
    model = ScriptedModel(turns)
    monkeypatch.setattr(loop, "chat_model", lambda **k: k["prepare"](model))
    res = asyncio.run(loop.drive(FakeSession(), loop.SCAN_SYSTEM, f"Dish: {dish}", loop.SCAN_TOOLS, {}))
    return res, model


def test_scan_tools_find_a_dish_and_compute_levels_in_code():
    found = server.get_nutrients("Käsespätzle")
    assert found["status"] == "found"
    out = server.compute_levels(found["recipe_id"])
    assert out["status"] == "computed" and {x["level"] for x in out["levels"]} <= {"plenty", "some", "a little"}
    assert server.get_nutrients("xyzzy plate")["status"] == "not_found"


def test_loop_tries_another_name_then_levels_come_from_the_tool(monkeypatch):
    rid = server.get_nutrients("Käsespätzle")["recipe_id"]
    res, model = _run(monkeypatch, [[("get_nutrients", {"food": "xyzzy plate"})],
                                    [("get_nutrients", {"food": "Käsespätzle"})],
                                    [("compute_levels", {"recipe_id": rid})]])
    assert model.offered == loop.SCAN_TOOLS                      # plan tools are never offered to the scan
    assert [r["status"] for r in res.results] == ["not_found", "found", "computed"]
    assert loop.scan_levels(res)["levels"] == server.compute_levels(rid)["levels"]


def test_scan_loop_cannot_change_the_plan(monkeypatch):
    before = repo.item(repo.plan_id(1), repo.today(), "dinner")["recipe_id"]
    res, _ = _run(monkeypatch, [[("swap_meal", {"slot": "dinner"})]])
    assert res.calls[0]["checked"].startswith("'swap_meal' is not an allowed tool")
    assert loop.scan_levels(res) is None                          # no result → no levels shown
    assert repo.item(repo.plan_id(1), repo.today(), "dinner")["recipe_id"] == before


def test_scan_loop_stops_after_five_calls(monkeypatch):
    res, _ = _run(monkeypatch, [[("get_nutrients", {"food": "xyzzy"})]] * 8)
    assert len(res.calls) == 5 and res.stopped == "step_limit"
