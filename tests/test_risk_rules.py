from risk_rules import scan_risk


def test_scan_risk_high_keywords():
    txt = "This promises instant wealth with no risk and 100% guaranteed results."
    hits = scan_risk(txt)
    assert hits["high"]  # at least one high keyword matched
    assert "no risk" in hits["high"] or "instant wealth" in hits["high"]


def test_scan_risk_medium_low_keywords():
    txt = "A revolutionary design that may help users and can improve workflows."
    hits = scan_risk(txt)
    assert hits["medium"]
    assert hits["low"]
