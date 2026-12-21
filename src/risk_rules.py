# Risk keyword-based signals (PM-level simplified heuristic system)

HIGH_RISK_KEYWORDS = [
    "100% guaranteed",
    "no risk",
    "side effects free",
    "cure all",
    "instant wealth",
]

MEDIUM_RISK_KEYWORDS = [
    "best ever",
    "revolutionary",
    "life changing",
    "perfect solution",
]

LOW_RISK_KEYWORDS = ["may help", "designed to", "can improve", "supports"]


from typing import Dict, List


def scan_risk(text: str) -> Dict[str, List[str]]:
    text_lower = text.lower()

    hits: Dict[str, List[str]] = {"high": [], "medium": [], "low": []}

    for kw in HIGH_RISK_KEYWORDS:
        if kw in text_lower:
            hits["high"].append(kw)

    for kw in MEDIUM_RISK_KEYWORDS:
        if kw in text_lower:
            hits["medium"].append(kw)

    for kw in LOW_RISK_KEYWORDS:
        if kw in text_lower:
            hits["low"].append(kw)

    return hits
