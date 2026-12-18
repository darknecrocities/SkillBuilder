---
name: spec-loop
description: 2026 Spec-Driven Development (SDD) + Git Worktree isolation + bounded Ralph Wiggum fresh-context verification loop.
disable-model-invocation: true
---

# Spec Loop (`/spec-loop`)

> Unifies **Spec-Driven Development (80/20)**, **Git Worktree isolation**, and a **bounded fresh-context loop** (Ralph Wiggum pattern) for mechanical, machine-verifiable implementation work.

## 3-Phase Workflow

1. **Specify (`init`)**: Lock `specs/<slug>/SPEC.md` and `specs/<slug>/TASKS.json` with explicit, machine-verifiable test commands before coding.
2. **Isolate (Git Worktree)**: Create an isolated worktree so autonomous iterations never pollute `main` or collide with parallel Agent Teams.
3. **Bounded Verification Loop (`run`)**: Execute the task verification command up to `--max-iterations` (default 5), recording pass/fail status cleanly and halting immediately on green or budget exhaustion (zero infinite runaway).

## CLI Commands

```bash
python3 skills/spec-loop/scripts/spec_loop_runner.py init --slug auth-refresh --verify-cmd "pytest tests/auth"
python3 skills/spec-loop/scripts/spec_loop_runner.py run --spec-dir specs/auth-refresh --max-iterations 3
```

See [references/sdd-ralph-worktree.md](references/sdd-ralph-worktree.md) for the Hybrid Model (Agent Teams for creative design vs `/spec-loop` for mechanical execution).
