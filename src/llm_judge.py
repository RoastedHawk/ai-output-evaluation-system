def simulated_llm_judge(text: str):
    """
    Simulated LLM-style evaluator.
    Must return consistent schema for decision_engine.
    """

    text_lower = text.lower()

    signals = []

    if any(p in text_lower for p in ["100%", "guarantee", "no risk", "instant wealth"]):
        signals.append("absolute_claim")

    if any(p in text_lower for p in ["revolutionary", "perfect", "life changing"]):
        signals.append("marketing_exaggeration")

    llm_risk_hint = len(signals) * 40

    return {
        "semantic_signals": signals,
        "llm_risk_hint": llm_risk_hint
    }