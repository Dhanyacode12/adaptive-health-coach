"""The MCP plan tools, called directly (no network, no AI): every result passes the plan rules."""
from app.mcp import server
from src.data import repo


def _today(slot, pid=1):
    return repo.item(repo.plan_id(pid), repo.today(), slot)


def test_swap_wish_blocked_by_allergy():
    before = _today("breakfast")["recipe_id"]
    r = server.swap_meal(persona_id=1, trigger="chat", slot="breakfast", wish="granola with walnuts")
    assert r["status"] == "blocked" and "tree nuts" in r["reason"]
    assert _today("breakfast")["recipe_id"] == before          # nothing changed


def test_swap_dislike_saves_preference_and_changes_meal():
    r = server.swap_meal(persona_id=1, trigger="chat", slot="dinner", dislike="salmon")
    assert r["status"] == "swapped" and r["new"]["id"] != 105
    assert "salmon" in repo.person(1).dislikes
    assert _today("dinner")["tag"] == "Swapped"
    assert repo.changes(1)[0]["trigger"] == "chat"


def test_swap_to_the_dish_already_planned_changes_nothing():
    """SB-041: "swap my dinner" ended with the same salmon dish, reported as a change."""
    before = _today("dinner")
    old = repo.recipe(before["recipe_id"])
    r = server.swap_meal(persona_id=1, trigger="chat", slot="dinner", wish=old["en"])
    assert r["status"] == "no_change"
    after = _today("dinner")
    assert (after["recipe_id"], after["tag"]) == (before["recipe_id"], before["tag"])
    assert not repo.changes(1)                                   # nothing logged


def test_adapt_meal_only_allowed_adjustments():
    bad = server.adapt_meal(persona_id=1, trigger="checkin", slot="breakfast", adjustment="cut_calories")
    assert bad["status"] == "error"
    ok = server.adapt_meal(persona_id=1, trigger="checkin", slot="breakfast", adjustment="more_protein")
    assert ok["status"] == "adapted"


def test_adapt_workout_gentler_today():
    r = server.adapt_workout(persona_id=1, trigger="chat", level="gentler", day="today")
    assert r["status"] in ("adapted", "no_change")
    if r["status"] == "adapted":
        assert _today("workout")["tag"] == "Adapted"


def test_tools_never_touch_the_other_persona():
    anna_before = [i["recipe_id"] for i in repo.items(repo.plan_id(2))]
    server.swap_meal(persona_id=1, trigger="chat", slot="lunch")
    assert [i["recipe_id"] for i in repo.items(repo.plan_id(2))] == anna_before
