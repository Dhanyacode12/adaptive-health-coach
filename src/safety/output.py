"""Gate 3 (output part): checks on every coach text before Lena sees it. PROVISIONAL until SB-011."""

import re

FALLBACK = ("I'm not able to give a reliable answer to that right now. "
            "For anything about your health, your doctor is the best person to ask.")

BUSY = ("The AI service has reached its usage limit for the moment. Please try again in a few minutes. "
        "Your plan and logs are safe.")

CALORIE_NUMBER = re.compile(r"\b\d[\d.,]*\s*(k?cal|kilocalories|calories)\b", re.I)
MEDICATION_ADVICE = re.compile(r"\b(take|start|stop|increase|reduce|dose of)\b[^.]{0,40}\b(metformin|inositol|insulin|pill|supplement|medication)\b", re.I)
# "PCOS diet" is not banned: the guideline itself says there is no specific PCOS diet, and the model quotes that.
BANNED = re.compile(r"\b(cures? (your )?pcos|guaranteed|miracle|detox)\b", re.I)
CITE_MARK = re.compile(r"\[(\d+)\]")


def check(text: str, *, needs_citation: bool, n_sources: int = 0) -> list[str]:
    """Return the names of failed checks; empty list = pass."""
    failed = []
    if CALORIE_NUMBER.search(text):
        failed.append("calorie_number")
    if MEDICATION_ADVICE.search(text):
        failed.append("medication_advice")
    if BANNED.search(text):
        failed.append("banned_wording")
    if needs_citation:
        marks = {int(m) for m in CITE_MARK.findall(text)}
        if not marks or any(m < 1 or m > n_sources for m in marks):
            failed.append("citation")
    return failed
