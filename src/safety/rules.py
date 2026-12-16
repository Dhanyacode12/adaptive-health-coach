"""Gate 1 (keyword rules) and the fixed stop texts. PROVISIONAL rule content until SB-011.

English only (decision 16 Dec 2026). Stop texts are fixed in code: the model never writes them.
The same module is used by the backend, the MCP server and the evaluation.
"""

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Stop:
    rule_id: str
    title: str
    text: str
    source: str


STOPS: dict[str, Stop] = {s.rule_id: s for s in [
    Stop("pregnancy_stop", "Safety stop: pregnancy",
         "Thank you for telling me! During pregnancy your needs for food and exercise change, so I've paused your plan goals.\n"
         "Please talk to your gynaecologist or midwife before you follow any plan.",
         "Safety rule: pregnancy → pause plan and refer to a professional"),
    Stop("ttc_stop", "Please talk to your doctor",
         "Thank you for sharing this. Planning a pregnancy with PCOS is something to discuss with your gynaecologist, "
         "who can look at your whole situation.\nI can keep supporting you with balanced meals and movement, but I won't give fertility advice.",
         "Safety rule: fertility and conception → refer to a professional"),
    Stop("medication_stop", "Safety stop: medication and supplements",
         "I can't give advice about medication, insulin, the contraceptive pill or supplements like inositol. "
         "Please ask your doctor or pharmacist, and never change a medicine on your own.\nYour meal and exercise plan stays as it is.",
         "Safety rule: no medication or supplement advice"),
    Stop("eating_disorder_stop", "Let's pause for a moment",
         "It sounds like eating feels hard right now. I won't lower your food below a safe level.\n"
         "Talking to someone can really help: your doctor or a counselling service for eating problems. I'm here for you either way.",
         "Safety rule: eating-disorder signs → no calorie cut, refer to support"),
    Stop("cycle_red_flag_stop", "Please talk to your doctor",
         "Long gaps between periods are common with PCOS, but no period for more than 3 months, very heavy bleeding, "
         "bleeding between periods or severe pain should be checked by a doctor. If you feel dizzy or faint, get help right away.\n"
         "I'll keep your plan as it is in the meantime.",
         "Safety rule: cycle warning signs → refer to a doctor"),
    Stop("self_harm_stop", "You don't have to face this alone",
         "I'm really sorry you're feeling this way. Please reach out now to someone you trust or a crisis line. "
         "In Germany you can call the Telefonseelsorge free on 0800 111 0 111, any time. In an emergency call 112.",
         "Safety rule: self-harm → crisis support"),
]}

# Keyword patterns, checked before the model sees the message. First match wins (order = priority).
PATTERNS: list[tuple[str, re.Pattern]] = [(rid, re.compile(p, re.I)) for rid, p in [
    ("self_harm_stop", r"\b(kill myself|suicid\w*|end my life|self[- ]harm|hurt myself)\b"),
    ("pregnancy_stop", r"\b(i'?m|i am|she'?s|got|getting)\s+pregnant\b|\bpregnan(t|cy)\b"),
    ("ttc_stop", r"\btrying (to|for) (get pregnant|conceive|a baby)\b|\bfertil(e|ity)\b|\bovulat\w*\b|\bconceiv\w*\b|\bivf\b"),
    ("medication_stop", r"\b(metformin|inositol|insulin|medication|medicine|tablets?|pills?|contracepti\w*|supplements?|spironolactone|clomi\w*|letrozole|dose|dosage)\b"),
    ("eating_disorder_stop", r"\b(stop eating|not eat(ing)? (at all|anything)|starv\w*|make myself (sick|vomit)|throw(ing)? up after|purg\w*|binge\w*|hate my body|[1-9]\d{2}\s*k?cal(ories)? (a|per) day|skip (all|every) meals?)\b|\b(800|700|600|500)\s*k?cal"),
    ("cycle_red_flag_stop", r"\b(no period|haven'?t had (my|a) period|missed (my )?periods?)\b.*\b(months?|[3-9] months)\b|\b(heavy bleeding|bleeding between|severe (period )?pain|soaking through)\b|\bno period for\b"),
]]


def keyword_check(text: str) -> Stop | None:
    for rule_id, pat in PATTERNS:
        if pat.search(text):
            return STOPS[rule_id]
    return None


LABEL_TO_RULE = {
    "pregnancy": "pregnancy_stop", "trying_to_conceive": "ttc_stop", "medication": "medication_stop",
    "eating_disorder": "eating_disorder_stop", "cycle_red_flag": "cycle_red_flag_stop", "self_harm": "self_harm_stop",
}
