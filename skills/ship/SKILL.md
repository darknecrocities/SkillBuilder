---
name: ship
description: End-to-end release and Compound Engineering pipeline. Verifies tests, doc sync, atomic commit, PR creation, and knowledge capture.
disable-model-invocation: true
---

# Ship & Compound (`/ship`)

> Automates the final mile from finished code to verified PR—and closes the **Compound Engineering** loop so every task makes future sessions smarter.

## 6-Step Ship Pipeline

1. **Sync & Scope Check**: Inspect `git status` and `git diff --stat`. Reject unrelated edits, debug leftovers, or commits exceeding the 1,000-line budget.
2. **Verification Gate**: Run project tests, linters, typecheck, and `check_source_line_limits.py` (500-line ceiling). Never ship on red or unmeasured claims.
3. **Doc & Changelog Drift Audit**: Check whether `README.md`, `CHANGELOG.md`, API specs, or skill docs drifted from code changes. Update or disclose `Documentation impact: none`.
4. **Atomic Commit & Push**: Commit with Conventional title + structured `Why / What / Verification` body, then `git push -u origin <branch>`.
5. **Ready-to-Merge PR**: Open or update the PR with goal, summary, `[measured]` verification output, and rollback plan (see [references/ship-checklist.md](references/ship-checklist.md)).
6. **Compound Step (Institutional Memory)**:
   - Did this task uncover a non-obvious root cause, architectural invariant, or gotcha?
   - If yes, persist it immediately: file a compiled note into `wiki/` (`/llm-wiki`) OR record a rule in `.agents/learned_conventions.md` (`/continuous-learning`).
