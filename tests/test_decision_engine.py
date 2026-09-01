from decision_engine import compute_risk_score, decide_action, evaluate_output


def test_thresholds():
    assert compute_risk_score({"high": ["x"], "medium": [], "low": []}) == 85
    assert compute_risk_score({"high": [], "medium": ["x"], "low": []}) == 55
    assert compute_risk_score({"high": [], "medium": [], "low": ["x"]}) == 20
    assert compute_risk_score({"high": [], "medium": [], "low": []}) == 5

    assert decide_action(85) == "REJECT"
    assert decide_action(55) == "REVIEW"
    assert decide_action(20) == "REWRITE"
    assert decide_action(5) == "APPROVE"


def test_evaluate_output_integration():
    res = evaluate_output("An instant wealth promise with no risk")
    assert res["decision"] in {"REJECT", "REVIEW"}
    assert isinstance(res["risk_score"], int)
    assert "hits" in res and isinstance(res["hits"], dict)
