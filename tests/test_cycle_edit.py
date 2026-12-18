"""Cycle editing (prototype): past periods, changed dates, deletes. No AI call except the 7-day rule, which is faked."""
from datetime import timedelta

from fastapi.testclient import TestClient

from app.api import main
from src.data import repo

c = TestClient(main.app)


def _cyc(pid=1):
    return c.get(f"/api/state?persona={pid}").json()["cycle"]


def _d(days_ago):
    return (repo.today() - timedelta(days=days_ago)).isoformat()


def test_seeded_periods_have_an_end_and_show_on_the_calendar():
    cy = _cyc()
    assert len(cy["periods"]) == 3 and all(p["end"] and p["days"] == 5 for p in cy["periods"])
    assert "2026-11-12" in cy["period_dates"]           # 10 Nov + 2 days


def test_add_a_past_period_updates_stats_without_ai():
    before = len(c.get("/api/state?persona=1").json()["messages"])
    r = c.post("/api/cycle/period", json={"persona": 1, "start": "2026-07-15", "end": "2026-07-19", "flow": "light"})
    assert r.status_code == 200 and r.json()["message"] is None          # older than 7 days: no plan change
    cy = r.json()["state"]["cycle"]
    assert len(cy["periods"]) == 4 and cy["history"][0]["len"] == 37    # 15 Jul → 21 Aug
    assert len(r.json()["state"]["messages"]) == before


def test_edit_and_delete_a_period():
    p = _cyc()["periods"][-1]                                            # oldest: 21 Aug
    r = c.post("/api/cycle/period", json={"persona": 1, "id": p["id"], "start": "2026-08-20", "end": "2026-08-23", "flow": "heavy"})
    assert r.status_code == 200
    q = next(x for x in r.json()["state"]["cycle"]["periods"] if x["id"] == p["id"])
    assert (q["start"], q["end"], q["flow"], q["days"]) == ("2026-08-20", "2026-08-23", "heavy", 4)
    r = c.delete(f"/api/cycle/period/{p['id']}?persona=1")
    assert r.status_code == 200 and len(r.json()["state"]["cycle"]["periods"]) == 2


def test_checks_reject_bad_dates():
    bad = [
        ({"start": _d(-2)}, "future"),
        ({"start": "2026-07-10", "end": "2026-07-08"}, "on or after"),
        ({"start": "2026-07-01", "end": "2026-07-20"}, "more than 15 days"),
        ({"start": "2026-11-12", "end": "2026-11-16"}, "overlaps"),
    ]
    for body, msg in bad:
        r = c.post("/api/cycle/period", json={"persona": 1, **body})
        assert r.status_code == 422 and msg in r.json()["detail"], body


def test_other_persona_cannot_edit_lenas_period():
    p = _cyc(1)["periods"][0]
    r = c.post("/api/cycle/period", json={"persona": 2, "id": p["id"], "start": "2026-07-01", "end": "2026-07-03"})
    assert r.status_code == 404
    assert c.delete(f"/api/cycle/period/{p['id']}?persona=2").status_code == 404


def test_recent_period_adapts_the_plan(monkeypatch):
    """Started in the last 7 days → the agent loop runs (faked here); older → it doesn't."""
    calls = []

    async def fake_turn(pid, user_text, message, trigger, query, adjustments=None):
        calls.append(trigger)
        return {"message": {"kind": "text", "text": "ok"}, "state": main._state(pid)}

    monkeypatch.setattr(main, "_system_turn", fake_turn)
    r = c.post("/api/cycle/period", json={"persona": 1, "start": _d(3), "flow": "medium"})
    assert r.status_code == 200 and calls == ["cycle_log"]
    cy = _cyc()
    assert cy["ongoing_id"] == cy["periods"][0]["id"] and cy["day"] == 4
    # ending it today changes no plan
    r = c.post("/api/cycle/period", json={"persona": 1, "id": cy["ongoing_id"], "start": _d(3), "end": _d(0), "flow": "medium"})
    assert r.status_code == 200 and calls == ["cycle_log"] and _cyc()["ongoing_id"] is None


def test_symptoms_for_a_past_day_need_no_ai():
    r = c.post("/api/cycle", json={"persona": 1, "day": _d(2), "symptoms": ["Bloating"]})
    assert r.status_code == 200 and r.json()["message"] is None
    assert _d(2) in r.json()["state"]["cycle"]["symptom_dates"]
    assert c.post("/api/cycle", json={"persona": 1, "day": _d(-1), "symptoms": ["Acne"]}).status_code == 422
