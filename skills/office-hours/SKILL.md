---
name: office-hours
description: YC-style pre-code product discovery. Pressure-test ideas with 6 forcing questions and output a locked design brief before coding.
disable-model-invocation: true
allowed-tools: Read Glob Grep
---

# Office Hours (`/office-hours`)

> Run **before** `/architect` or writing code when building a new product, feature, or risky pivot.

## Protocol

1. **No Premature Coding**: Do not write implementation files during `/office-hours`. Challenge assumptions first.
2. **Ask One Sharp Question at a Time** (or a tight batch of at most 3) covering the 6 forcing questions in [references/yc-forcing-questions.md](references/yc-forcing-questions.md):
   - **Real User & Pain**: Who specifically has this problem today, and what broke recently?
   - **Status-Quo Cost**: What workaround do they use now, and why is it painful enough to switch?
   - **Narrowest Wedge**: What is the smallest vertical slice that proves value in 1–3 days?
   - **Premise Challenge**: What assumption, if false, kills the whole idea? How can we test it cheaply first?
   - **Explicit Non-Goals**: What are we deliberately NOT building in v1?
   - **Success Metric**: What measurable signal proves v1 worked?
3. **Output a Compact Design Brief** (`<= 40 lines`):
   - Goal (1 sentence), Target User, Narrowest Wedge (3–5 bullets), Non-Goals, Top Risk & Cheap Test, Next Step (`/plan-review` or `/architect`).
4. **Candor Rule**: If the scope is bloated or solves a hypothetical problem, say so directly and propose a narrower wedge.
