---
name: guard
description: Deterministic safety guardrails (/careful + /freeze + exfiltration block). Lock edit scope and block destructive commands in hooks.
disable-model-invocation: true
---

# Guard (`/guard`, `/careful`, `/freeze`, `/unfreeze`)

> Deterministic runtime safety enforced by `scripts/hooks/pre_tool_use_safety.py` in **both Claude Code and Antigravity**.

## Commands

### 1. Freeze Edit Scope (`/freeze`)
Lock file writes/edits to specific files or directories during debugging or surgical refactors:
```bash
python3 skills/guard/scripts/freeze_guard.py freeze src/auth/ tests/auth/
python3 skills/guard/scripts/freeze_guard.py status
python3 skills/guard/scripts/freeze_guard.py unfreeze
```
When active, `.agents/freeze.json` causes `pre_tool_use_safety.py` to block (`exit 2`) any `Write`/`Edit`/`write_file`/`edit_file` outside the allowed paths.

### 2. Careful Mode & Exfiltration Defense (`/careful`)
Always active via `pre_tool_use_safety.py` across `Bash` and `run_command`:
- Blocks destructive shell/git/DB/infra commands (`rm -rf /|~`, `DROP`/`TRUNCATE`, `git push --force main`, `git reset --hard`, `git clean -fd`, `git checkout -- .`, `terraform destroy`, `kubectl delete ns`).
- Blocks indirect prompt-injection secret exfiltration (piping `.env`, `~/.ssh/*`, or `$*_KEY`/`$*_TOKEN` into `curl`/`wget`/`nc`).

See [references/safety-matrix.md](references/safety-matrix.md) for the full threat and escalation matrix.
