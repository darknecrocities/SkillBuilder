# Multi-Persona Plan Review Rubric

## 1. CEO Lens (Product & Scope)
- **Wedge Check**: Is the plan solving one concrete pain cleanly, or building a generalized platform for imaginary future requirements?
- **Subtraction Check**: Identify at least one component, abstraction, or config flag that can be cut from v1 without degrading the core user outcome.
- **Reversibility**: Classify decisions as one-way doors (schema, public API contracts, auth model) vs two-way doors (UI copy, internal helpers). Spend review depth only on one-way doors.

## 2. Staff Engineer Lens (Architecture & Resilience)
- **Data Flow & Illegal States**: Are core types/schemas defined up front so invalid states cannot be represented?
- **Failure Mode Table**: For every network, DB, filesystem, or LLM boundary, specify timeout, retry policy, fallback behavior, and observability signal.
- **Security & Blast Radius**: Check tenant scoping (BOLA/IDOR), input validation, secret hygiene, and whether destructive operations require backup + human confirmation.
- **Verification Strategy**: Confirm exact unit, integration, and runtime smoke commands—reject vague "test manually" plans.

## 3. Design Director Lens (UX & Visual Craft)
- **5 UI States**: Verify happy path, empty state, loading skeleton, inline error recovery, and offline/permission-denied states.
- **Hierarchy & Anti-Slop**: Reject card-soup layouts, decorative neon gradients, redundant badges, and emoji buttons.
- **Responsive & Accessible**: Verify 375px mobile reflow, 44x44px hit targets, WCAG AA contrast, and full keyboard navigation.
