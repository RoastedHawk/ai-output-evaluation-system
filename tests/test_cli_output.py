from __future__ import annotations

import json
from cli import main as cli_main


def test_cli_prints_json(capsys):
    # Simple safe input should be APPROVE path
    exit_code = cli_main(["This may help users and can improve workflows."])
    assert exit_code == 0
    out = capsys.readouterr().out.strip()
    data = json.loads(out)
    assert set(["text", "risk_score", "decision", "hits", "next_action"]) <= set(data)
    assert data["decision"] in {"APPROVE", "REWRITE", "REVIEW", "REJECT"}

