# Ship & Compound Engineering Checklist

## Pre-Ship Hard Gates
- [ ] On a feature/fix/release branch (never direct push to `main` unless explicitly requested).
- [ ] Zero untracked scratch files, `.env` secrets, or `console.log` / `pdb` leftovers.
- [ ] All modified source files satisfy the 500-line physical ceiling.
- [ ] Unit, integration, and linter checks pass with real `[measured]` output.
- [ ] Diff reviewed via `/interrogate` (`/unslop`) for AI prose bloat, dead code, or silent error swallowing.

## Commit & PR Template
```text
<type>(<scope>): <imperative summary>

Why:
- <problem or user goal>

What:
- <concrete changes>

Verification:
- <exact command + measured result>
- Documentation impact: <updated files or "none">
```

## Compound Engineering Capture Criteria
Persist a lesson to `wiki/` (via `/llm-wiki`) or `.agents/learned_conventions.md` (via `/continuous-learning`) whenever ANY of these occurred:
1. A bug took 2+ attempts to diagnose (record the hidden premise so no agent hits it again).
2. A library/CLI flag, schema quirk, or environment constraint differed from defaults.
3. A reusable architectural pattern or decision trade-off was settled for the repo.
4. A user corrected an assumption, naming convention, or workflow preference.
