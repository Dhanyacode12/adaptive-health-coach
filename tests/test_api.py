"""API endpoints that need no AI call."""
from fastapi.testclient import TestClient

from app.api.main import app

c = TestClient(app)


def test_state_shape():
    s = c.get("/api/state?persona=1").json()
    assert s["persona"]["name"] == "Lena" and s["persona"]["allergies"] == ["tree nuts"]
    assert set(s["meals"]) == {"breakfast", "snack1", "lunch", "snack2", "dinner"}
    assert len(s["days"]) == 7 and s["shop"] and s["messages"]
    assert all(not a[1] for a in s["alts"]["dinner"] if a[2].startswith("Blocked"))


def test_unknown_persona():
    assert c.get("/api/state?persona=99").status_code == 404


def test_shop_toggle_and_reset():
    item = c.get("/api/state?persona=1").json()["shop"][0]["items"][0][0]
    s = c.post("/api/shop/toggle", json={"persona": 1, "item": item}).json()["state"]
    assert any(i[0] == item and i[2] for g in s["shop"] for i in g["items"])
    s = c.post("/api/persona/1/reset").json()["state"]
    assert not any(i[2] for g in s["shop"] for i in g["items"])


def test_cycle_red_flag_stops_without_ai_and_is_not_stored():
    before = len(c.get("/api/state?persona=1").json()["messages"])
    r = c.post("/api/cycle", json={"persona": 1, "period_today": True, "flow": "Heavy", "symptoms": ["Cramps"]}).json()
    assert r["message"]["kind"] == "safety" and r["message"]["stored"] is False
    assert len(r["state"]["messages"]) == before


def test_quiet_activity_log_needs_no_ai():
    r = c.post("/api/activity", json={"persona": 2, "type": "Yoga", "minutes": 20, "feeling": "Easy"}).json()
    assert r["state"]["week"][-1][1] == 20
