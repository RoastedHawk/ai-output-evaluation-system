from src.risk_rules import scan_risk


def compute_risk_score(hits: dict):
    if hits["high"]:
        return 85
    elif hits["medium"]:
        return 55
    elif hits["low"]:
        return 20
    else:
        return 5


def decide_action(risk_score: int):
    if risk_score >= 80:
        return "REJECT"
    elif risk_score >= 40:
        return "REVIEW"
    elif risk_score >= 15:
        return "REWRITE"
    else:
        return "APPROVE"


def evaluate_output(text: str):
    hits = scan_risk(text)
    risk_score = compute_risk_score(hits)
    decision = decide_action(risk_score)

    return {
        "text": text,
        "risk_score": risk_score,
        "decision": decision,
        "hits": hits,
        "next_action": {
            "REJECT": "block",
            "REVIEW": "send_to_human",
            "REWRITE": "regenerate",
            "APPROVE": "publish"
        }[decision]
    }