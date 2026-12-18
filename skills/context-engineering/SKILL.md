---
name: context-engineering
description: 2026 Context Engineering & RTK-style token defense. Compress shell logs 60-90%, fight context rot, and enforce index-first reads.
---

# Context Engineering (`/context-engineering`)

> Treat context like production memory: every unnecessary token degrades reasoning quality (*context rot*) and burns quota.

## 3-Layer Token Defense

1. **Layer 1 — Shell Output Compression (`compact_output.py` / `rtk`)**:
   - Pipe noisy test/build/git output through `compact_output.py` (or `rtk` if installed) to strip ANSI codes, progress bars, and duplicate lines while preserving errors and summaries:
   ```bash
   pytest -q 2>&1 | python3 skills/context-engineering/scripts/compact_output.py --max-lines 60
   ```
2. **Layer 2 — Index-First Navigation**:
   - Read `wiki/index.md` (`/llm-wiki`), directory trees, or symbol searches before opening full files.
   - Read targeted line ranges (`StartLine`/`EndLine`) instead of dumping 500-line files when only 30 lines matter.
3. **Layer 3 — Anti-Context-Rot Discipline**:
   - Apply the pruning law: *"If removing a line from `AGENTS.md`/`CLAUDE.md` does not cause a mistake, cut it."*
   - Compact or reset context between unrelated tasks (see [references/context-rot-playbook.md](references/context-rot-playbook.md)).
