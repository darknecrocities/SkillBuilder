# Eval-Driven Development (EDD) for AI & Agentic Features (2026 Standard)

## Core Principle
Replace subjective "vibe checks" with **deterministic, version-controlled evaluation suites** run in CI on every prompt, model, tool, or retrieval change.

## 3-Tier Eval Architecture
1. **Code-Based Graders (Fast & Deterministic)**:
   - JSON schema validation, regex/AST checks, exit codes, latency/token ceiling assertions, and tool-call argument verification.
2. **Golden Dataset Regression Suite**:
   - Store 20–100 real production edge cases (including adversarial inputs and past bug repros) in `evals/golden.jsonl`.
   - Every fixed production bug adds a permanent regression case (Compound Engineering).
3. **Reliability Metrics (`pass@k` vs `pass^k`)**:
   - `pass@k`: probability at least 1 of `k` runs succeeds (useful for creative exploration).
   - `pass^k`: probability **all** `k` runs succeed (mandatory for production agents, tool calls, and safety gates).

## CI Gate Criteria
- Block merge if golden pass rate drops below baseline, p95 latency regresses > 15%, or token cost per task spikes > 20%.
