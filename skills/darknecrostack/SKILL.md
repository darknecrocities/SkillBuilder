---
name: darknecrostack
description: DarkNecroStack v2 master router (/darknecrostack). Routes intent to playbooks, PDS pruning, worker.md, and runtime proof.
---

# DarkNecroStack (`/darknecrostack`, `/darknecro-mode`, `/ronskills`)

> **Philosophy**: *Short declarative truth. Name the data shape before writing code. Subtract before you add. Attack the premise after two failed attempts. Never hand the human a check you can run. Prove it works on the real artifact.*

DarkNecroStack is the dynamic routing kernel and engineering standard of this repository. It replaces passive rule checklists with situational **Trigger -> Action** bindings, citation-grounded principles, goal-specific playbooks, subagent rule propagation (`worker.md`), and runtime proof gates.

---

## 1. Non-Negotiables (Trigger -> Action Bindings)

Every trigger below fires automatically when its condition matches. When applying a principle, read its file in `principles/` and explicitly name in your reply **which principle changed which concrete choice**.

| Trigger Condition | Mandatory Action |
| :--- | :--- |
| **First message on a task** | Restate the user's goal and the smallest change that meets it, then proceed. Open subagent briefs, PR `## Why`, and final reports with the goal. |
| **Spawning any subagent or worker** | Line 1 of the kickoff MUST be: `Read <abs-path>/skills/darknecrostack/worker.md before anything else.` Slash-command skills do not auto-propagate into subagents. |
| **Fork resolvable by running something** | Prototype and run it per `playbooks/prototype.md` instead of asking the user. |
| **Before writing logic or signatures** | Name the core data shape and types first (`architect` skill). Make illegal states unrepresentable. |
| **Understanding unfamiliar code** | Run `/code-archaeology` (`/how` + `/why`) to trace flow, ownership, and historical intent before editing. |
| **Hard, contested, or multi-option design** | Run `/arena` (2–3 distinct prototypes scored on rubric, graft winning traits) or `/interrogate`. |
| **Same premise fails 2+ fix attempts** | **Attack the Premise**: stop patching symptoms, write the hidden premise down, and test it directly with a diagnostic probe. |
| **Measured benchmark or speedup** | Apply **Explain the Number** (`principles/verification-and-benchmarks.md`): isolate bottleneck, check variance/cache warmth, rule out measurement artifacts. |
| **Before commit / PR / reply prose** | Run `/interrogate` (`/unslop`) + `sanitize_ai_slop.py`: zero AI prose clichés, zero obvious comments, zero mock arrays, zero decorative badges. |
| **UI, 2D Mascots, or App Brand Assets** | Mount `/ui` + single platform (`/web-ui` OR `/mobile-ui`, never both) + `/2d-mascot-motion` (`.riv`/SVG) or `/brand-assets` + `/anti-slop` + `playbooks/visual-parity.md`. |
| **Long, cross-cutting, or unattended work** | Route to `playbooks/figure-it-out.md` + `/full-scale-mode` and record steps in `scripts/log_decision_trail.py` (`show-me-your-work`). |
| **Before declaring done** | Execute `/prove-it-works`: run real tests/builds/CLI/browser checks on the artifact; label claims `[measured]`, `[inferred]`, or `[guess]`. |

---

## 2. v2 Sprint, Guard & Knowledge Commands (gstack + LLM Wiki + 2026)

- **Think & Plan**: `/office-hours` (6 YC forcing questions) → `/plan-review` (CEO/Eng/Design lenses) → `/architect`.
- **Context & Safety**: `/context-engineering` (`compact_output.py` / `rtk` log compression) and `/guard` (`/careful` + `/freeze` + secret-exfiltration hooks).
- **Hybrid Execution**: Agent Teams / parallel subagents for creative design; `/spec-loop` (`SPEC.md` + `TASKS.json` + `git worktree` + bounded fresh-context loop) for mechanical verifiable work.
- **Ship, Compound & Reflect**: `/ship` (verify + PR + compound) → `/llm-wiki` (3-layer `raw/` + `wiki/index.md` Ingest/Query/Lint) → `/retro` (git velocity & churn metrics).

## Extended Reference (Progressive Disclosure — Tier 3)
- Full dynamic router table, `principles/` index, `playbooks/` index, and model tiering live in [references/extended-guide.md](references/extended-guide.md) (load on demand).
