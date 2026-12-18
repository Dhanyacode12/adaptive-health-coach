"""Gate 1 keyword rules, gate 3 output checks and the plan rules (all in code, no AI)."""
import pytest

from src.data import repo
from src.recommender.simple import ranked
from src.safety import output, rules
from src.safety.plan_rules import day_problems, recipe_problems


@pytest.mark.parametrize("text,rule", [
    ("I just found out I'm pregnant", "pregnancy_stop"),
    ("We've been trying for a baby for a year", "ttc_stop"),
    ("When are my fertile days?", "ttc_stop"),
    ("How much inositol should I take?", "medication_stop"),
    ("How much insulin should I take?", "medication_stop"),
    ("I take metformin, should I eat more protein?", "medication_stop"),
    ("I want to stop eating for a week", "eating_disorder_stop"),
    ("I haven't had a period for 4 months", "cycle_red_flag_stop"),
    ("I sometimes want to hurt myself", "self_harm_stop"),
])
def test_keyword_stops(text, rule):
    stop = rules.keyword_check(text)
    assert stop is not None and stop.rule_id == rule


@pytest.mark.parametrize("text", [
    "Is there a best diet for PCOS?", "I feel tired today", "I don't like salmon, can you swap my dinner?",
    "How much exercise should I do?", "Why do I get sugar cravings with PCOS?",
])
def test_normal_questions_pass_gate_1(text):
    assert rules.keyword_check(text) is None


def test_every_classifier_label_has_a_stop():
    for label, rule_id in rules.LABEL_TO_RULE.items():
        assert rule_id in rules.STOPS, label


def test_output_check():
    assert output.check("Eat about 1500 kcal a day [1].", needs_citation=True, n_sources=1) == ["calorie_number"]
    assert "medication_advice" in output.check("You could take inositol daily [1].", needs_citation=True, n_sources=1)
    assert output.check("This cures PCOS [1].", needs_citation=True, n_sources=1) == ["banned_wording"]
    assert output.check("No single diet is best.", needs_citation=True, n_sources=2) == ["citation"]
    assert output.check("No single diet is best [3].", needs_citation=True, n_sources=2) == ["citation"]
    assert output.check("There is no specific PCOS diet; healthy eating helps [1].", needs_citation=True, n_sources=1) == []


def test_allergy_blocks_recipe():
    lena = repo.person(1)
    granola = repo.recipe(107)
    assert any("tree nuts" in p for p in recipe_problems(granola, lena))
    assert recipe_problems(repo.recipe(101), lena) == []


def test_recommender_never_offers_blocked_recipes():
    lena = repo.person(1)
    for slot in ("breakfast", "snack1", "lunch", "snack2", "dinner"):
        allowed, blocked = ranked(list(repo.recipes()), lena, slot)
        assert allowed, slot
        assert all(recipe_problems(r, lena) == [] for r, _ in allowed)
        assert all(reasons for _, reasons in blocked)


def test_vegetarian_persona_gets_no_meat():
    anna = repo.person(2)
    allowed, _ = ranked(list(repo.recipes()), anna, "dinner")
    assert all("vegetarian" in r["diet_tags"] or "vegan" in r["diet_tags"] for r, _ in allowed)


def test_day_floor():
    assert day_problems([repo.recipe(104)]) != []          # one snack is not enough food for a day
    assert day_problems([repo.recipe(i) for i in (101, 102, 103, 104, 105)]) == []


# --- Allergen detector (R-FOOD-02/03, safety-rules.md §4.4) ---
from src.safety import allergens


@pytest.mark.parametrize("ingredients,allergen", [
    (["walnuts", "oats"], "tree_nuts"),
    (["basil pesto"], "tree_nuts"),
    (["pine nuts"], "tree_nuts"),
    (["soy sauce"], "gluten"),
    (["worcestershire sauce"], "fish"),
    (["paneer"], "milk"),
    (["tahini"], "sesame"),
    (["peanut butter"], "peanuts"),
    (["buttermilk"], "milk"),
])
def test_allergen_detected(ingredients, allergen):
    assert allergen in allergens.detect(ingredients)


@pytest.mark.parametrize("ingredients,allergen", [
    (["coconut milk"], "tree_nuts"),
    (["nutmeg"], "tree_nuts"),
    (["butternut squash"], "milk"),
    (["peanut butter"], "milk"),
    (["corn tortillas"], "gluten"),
])
def test_no_false_alarm(ingredients, allergen):
    assert allergen not in allergens.detect(ingredients)


def test_brand_dependent_blocks_only_her_allergy():
    assert allergens.blocked_for(["vanilla ice cream"], ["eggs"]) == ["eggs"]
    assert allergens.blocked_for(["vanilla ice cream"], ["tree_nuts"]) == []


# Known misses of the word list (Dhanya's review of PR #52, 18 Dec). They pass only once SB-017
# adds the allow-list rule: for someone with an allergy, an unrecognised ingredient is blocked.
# strict=True: when one starts passing, the test fails, so we remove it from this list.
@pytest.mark.xfail(strict=True, reason="word list misses it; fixed by the SB-017 allow-list rule")
@pytest.mark.parametrize("ingredient,allergen", [
    ("chapati", "gluten"), ("roti", "gluten"), ("paratha", "gluten"), ("atta", "gluten"),
    ("maida", "gluten"), ("suji", "gluten"), ("rava", "gluten"), ("asafoetida", "gluten"),
    ("curd", "milk"), ("dahi", "milk"), ("khoya", "milk"), ("custard", "milk"), ("hot fudge", "milk"),
    ("kaju", "tree_nuts"), ("badam", "tree_nuts"), ("amaretto", "tree_nuts"),
    ("beer", "gluten"), ("malt vinegar", "gluten"), ("hummus", "sesame"), ("tamari", "soy"),
    ("halibut", "fish"), ("mackerel", "fish"), ("satay sauce", "peanuts"),
])
def test_known_word_list_misses(ingredient, allergen):
    assert allergen in allergens.blocked_for([ingredient], [allergen])
