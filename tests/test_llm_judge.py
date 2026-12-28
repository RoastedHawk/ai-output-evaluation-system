from __future__ import annotations

from llm_judge import simulated_llm_judge


def test_llm_judge_semantic_signals():
    text = "A revolutionary, life changing idea!"
    res = simulated_llm_judge(text)
    assert "semantic_signals" in res and isinstance(res["semantic_signals"], list)
    assert any(sig in res["semantic_signals"] for sig in ["marketing_exaggeration"]) or res["llm_risk_hint"] >= 40

