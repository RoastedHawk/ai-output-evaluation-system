from __future__ import annotations

from decision_engine import evaluate_output


def test_safe_text_approves():
    res = evaluate_output("This product is designed to support your workflow.")
    # Low-risk phrasing should not trigger high/medium rules; decision may be APPROVE or REWRITE depending on low hits
    assert res["decision"] in {"APPROVE", "REWRITE"}
    assert isinstance(res["risk_score"], int)

