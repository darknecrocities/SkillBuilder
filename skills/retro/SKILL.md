---
name: retro
description: Quantitative git engineering retrospective. Measures commits, LOC churn, hotspot files, test ratio, and shipping streak.
disable-model-invocation: true
---

# Engineering Retrospective (`/retro`)

> Run weekly or at sprint end to measure shipping velocity, churn hotspots, and test discipline from real git history.

## Usage

```bash
python3 skills/retro/scripts/git_retro.py --days 7
python3 skills/retro/scripts/git_retro.py --days 30 --json
```

## Review Protocol

1. Run `git_retro.py` on the active repository (default: last 7 days).
2. Inspect the measured metrics (see [references/retro-metrics.md](references/retro-metrics.md)):
   - **Shipping Velocity**: commits, active days, shipping streak.
   - **Churn & Stability**: insertions/deletions ratio and top churn hotspot files (files modified 3+ times may need `/refactor`).
   - **Test Health**: ratio of test-file touches vs production-file touches.
3. Close with **3 Concrete Next-Week Actions** (one refactor target, one test/eval gap, one workflow improvement) and optionally log them into `wiki/` via `/llm-wiki`.
