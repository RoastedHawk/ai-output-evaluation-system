#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json

from decision_engine import evaluate_output


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Evaluate text via decision engine and print JSON")
    ap.add_argument("text", type=str, help="Input text to evaluate")
    args = ap.parse_args(argv)

    res = evaluate_output(args.text)
    print(json.dumps(res, ensure_ascii=False))
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())

