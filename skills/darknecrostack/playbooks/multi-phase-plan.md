# Playbook: Multi-Phase Plan (2026 Hybrid Execution Model)

Use when delivering multi-commit or multi-sprint work that spans schema, backend, frontend, assets, and CI.

## Steps
1. **Think & Spec First**: Run `/office-hours` + `/plan-review` on ambiguous scope, then lock `SPEC.md` + `TASKS.json` via `/spec-loop`.
2. **Choose Hybrid Execution Mode**:
   - **Creative / Architectural Phases**: Use parallel **Agent Teams / Subagents** (Line 1: read `worker.md`, partitioned file ownership).
   - **Mechanical / Verifiable Phases**: Isolate in a `git worktree` and run `/spec-loop` with fresh-context resets and bounded `max_iterations`.
3. **Order Dependencies Bottom-Up**: Contracts/Schemas -> Domain/Persistence -> API/Transport -> UI/Assets -> Docs/Exporters.
4. **Guard & Compress**: Enable `/guard freeze` on targeted fixes; pipe noisy logs through `/context-engineering` (`compact_output.py` / `rtk`).
5. **Gate & Compound**: Keep commits under `1,000` lines, run full verification between phases, and close with `/ship` + `/llm-wiki` compounding.
