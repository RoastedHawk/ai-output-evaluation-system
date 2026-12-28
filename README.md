[![CI](https://github.com/RoastedHawk/ai-output-evaluation-system/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/RoastedHawk/ai-output-evaluation-system/actions/workflows/ci.yml)
[![Coverage](https://raw.githubusercontent.com/RoastedHawk/ai-output-evaluation-system/main/docs/coverage.svg)](./docs/coverage.svg)
[![CodeQL](https://github.com/RoastedHawk/ai-output-evaluation-system/actions/workflows/codeql.yml/badge.svg?branch=main)](https://github.com/RoastedHawk/ai-output-evaluation-system/actions/workflows/codeql.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)

# AI Output Evaluation System (Trust & Safety Prototype)
[![CI](https://github.com/RoastedHawk/ai-output-evaluation-system/actions/workflows/ci.yml/badge.svg)](https://github.com/RoastedHawk/ai-output-evaluation-system/actions/workflows/ci.yml) [![CodeQL](https://github.com/RoastedHawk/ai-output-evaluation-system/actions/workflows/codeql.yml/badge.svg)](https://github.com/RoastedHawk/ai-output-evaluation-system/actions/workflows/codeql.yml)
![coverage](docs/coverage.svg)

## At a Glance

- Purpose: explainable, portfolio‑ready Trust & Safety evaluator for AI text.
- Signals: rule hits → risk score → decision → next action.
- Status: CI green, CodeQL enabled, coverage tracked.
- Demo: run the CLI once and read the JSON decision.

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

## Quickstart

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt  # none required for demo; pytest for tests
PYTHONPATH=src python -m cli "This may help and can improve workflows."
```

## What’s New

- 2026-12-21 — Added badges and pipeline diagram.

## Architecture

```mermaid
flowchart LR
  A[Input Text] --> B[Rule-based Risk Detection]
  B --> C[Risk Scoring]
  C --> D[Policy Decision Engine]
  D --> E{Action}
  E -->|Approve| F[Publish]
  E -->|Review| G[Human Review]
  E -->|Rewrite| H[Rewrite Prompt]
  E -->|Reject| I[Block]
```

## How CI & Badges Work
- CI runs tests with coverage and uploads `coverage.xml`.
- A dedicated job generates `docs/coverage.svg` and commits it (so the README badge shows real coverage).
- CodeQL runs on pushes and PRs; code scanning is enabled to publish alerts.

## Security & Scanning
- CodeQL (SAST) is configured; Dependabot monitors Actions and pip.
- No secrets are stored in the repo; sample data only.
