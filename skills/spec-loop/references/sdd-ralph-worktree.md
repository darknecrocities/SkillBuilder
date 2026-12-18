# SDD + Ralph Wiggum Loop + Git Worktree Reference

## When to Use `/spec-loop` vs Agent Teams
- **Creative / Ambiguous Work** (architecture, UI design, product trade-offs): Use `/office-hours` → `/plan-review` → `/architect` or parallel Agent Teams.
- **Mechanical / Machine-Verifiable Work** (migrations, test-fixing, lint sweeps, implementing locked `TASKS.json` specs): Use `/spec-loop` in an isolated `git worktree`.

## Git Worktree Isolation Pattern
```bash
git worktree add ../wt-<slug> -b feat/<slug>
# Run autonomous or scripted iterations inside ../wt-<slug>
git worktree remove ../wt-<slug>   # Clean up after merge
```

## Fresh-Context Reset Discipline (Ralph Wiggum Pattern)
- Never keep 20 failed fix attempts in one rotting context window.
- Store ground truth on disk (`SPEC.md`, `TASKS.json`, `git diff`, failing test output) and launch each iteration with fresh context reading only the spec + current failure.
- Always enforce a hard `max_iterations` ceiling (3–5) and apply **Attack the Premise** if 2 iterations fail with the same error signature.
