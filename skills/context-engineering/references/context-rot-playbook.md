# Context Rot & Token Defense Playbook

## 4 Modes of Context Rot
1. **Context Poisoning**: Stale errors or disproved hypotheses remaining in chat history bias future tool calls. Fix: reset context or run `/compact` after pivoting.
2. **Context Distraction**: Large unrelated files or raw `npm`/`pytest`/`git log` dumps crowd out architectural invariants. Fix: pipe through `compact_output.py` or `rtk`.
3. **Context Clash**: Conflicting rules in `AGENTS.md`, `CLAUDE.md`, and local docs cause erratic behavior. Fix: single source of truth via `export_multiplatform.py`.
4. **Tier-1 Bloat**: Installing dozens of verbose skills with 300+ char descriptions taxes every single turn. Fix: keep descriptions `<= 140 chars` and set `disable-model-invocation: true` on manual commands.

## Optional `rtk` (Rust Token Killer) Interop
If `rtk` (`rtk-ai/rtk`) is installed on PATH, prefer `rtk git status`, `rtk pytest`, `rtk cargo test`, and check savings with `rtk gain`. When `rtk` is unavailable, `scripts/compact_output.py` provides zero-dependency 60–90% output compression in Python.
