---
name: plan-review
description: Multi-persona plan review (CEO, Staff Eng, Design Director). Pressure-test scope, failure modes, and UX before coding.
disable-model-invocation: true
allowed-tools: Read Glob Grep
---

# Plan Review (`/plan-review`)

> Run after `/office-hours` or before executing any multi-file implementation plan. Accepts lens argument: `ceo`, `eng`, `design`, or `all` (default: `all`).

## Lenses

Read [references/review-lenses.md](references/review-lenses.md) for the full rubric per lens:

1. **CEO Lens (`ceo`) — Scope & Wedge**:
   - Does this solve the core user pain or polish edges?
   - Can we cut 30% of scope and ship 2x faster with 90% of the value?
   - Are non-goals explicit and defended?
2. **Staff Eng Lens (`eng`) — Architecture & Failure Modes**:
   - Data shapes, state transitions, and ownership boundaries locked?
   - Every external call has timeouts (3s/15s), retries/backoff, and error handling?
   - Migrations reversible? Concurrency, auth/tenant isolation, and test plan concrete?
3. **Design Director Lens (`design`) — UX, States & Accessibility**:
   - Empty, loading, error, and partial states designed (not just happy path)?
   - Mobile (375px) through widescreen (1920px), keyboard focus, 44px touch targets, anti-slop discipline?

## Output Format

Emit a compact verdict table:
- **Verdict**: `APPROVE` | `APPROVE WITH EDITS` | `RETHINK`
- **Blockers (Must Fix Before Code)**: numbered list with file/section pointers.
- **Cuts / Simplifications**: what to delete from the plan before writing code.
