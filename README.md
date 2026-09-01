# AI Output Evaluation System (Trust & Safety Prototype)

## Overview

This project simulates a Trust & Safety evaluation system used in platforms like e-commerce, marketplaces, and AI content moderation systems.

It evaluates AI-generated text and assigns:
- Risk Score (0–100)
- Decision (APPROVE / REVIEW / REWRITE / REJECT)
- Explainable risk signals

---

## Problem Statement

AI-generated content can contain:
- misleading claims
- exaggerated marketing language
- unsafe or deceptive statements

Platforms need a way to:
- detect risky content
- explain decisions
- apply consistent policy rules

---

## System Design

The system follows a simple pipeline:

Input Text → Rule-Based Risk Detection → Risk Scoring → Policy Decision Engine → Action Output

---

## Components

### 1. Risk Rules (`risk_rules.py`)
Detects keyword-based risk signals:

- **High risk**
  - guarantees, no risk, instant wealth, 100% guaranteed

- **Medium risk**
  - revolutionary, perfect solution, life changing, best ever

- **Low risk**
  - may help, supports, designed to, can improve

---

### 2. Decision Engine (`decision_engine.py`)
Converts rule signals into:

- Risk score (0–100)
- Decision:
  - REJECT
  - REVIEW
  - REWRITE
  - APPROVE
- Platform action mapping:
  - REJECT → block
  - REVIEW → send_to_human
  - REWRITE → regenerate
  - APPROVE → publish

---

## Example Output

**Input:**
> "This product guarantees 100% instant wealth with no risk."

**Output:**
```json
{
  "text": "This product guarantees 100% instant wealth with no risk.",
  "risk_score": 85,
  "decision": "REJECT",
  "hits": {
    "high": ["no risk", "instant wealth"],
    "medium": [],
    "low": []
  },
  "next_action": "block"
}
```

## CLI

Run an evaluation from the command line:

```bash
PYTHONPATH=src python -m cli "This product offers instant wealth with no risk."
```

Outputs a JSON decision with risk score and next action.
