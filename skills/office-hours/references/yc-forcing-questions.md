# YC Forcing Questions & Design Brief Template

Use these six forcing questions to strip away speculative scope before committing engineering hours.

## The 6 Forcing Questions

1. **Demand Reality**: Name the exact user and the last time they hit this problem. If no one hit it in the last 30 days, challenge whether it is a real priority.
2. **Status Quo & Switching Cost**: What spreadsheet, script, or manual step do they use today? A new tool must be 5x faster, cheaper, or more reliable to beat habit.
3. **Desperate Specificity (Narrowest Wedge)**: Strip away auth panels, dashboards, themes, and admin tools unless required for the core loop. Define the single end-to-end flow that delivers value.
4. **Kill-Shot Premise**: Identify the riskiest technical or user assumption (e.g., latency, data accuracy, API rate limits, permission boundaries). Design a 30-minute spike or prototype before committing to full architecture.
5. **Explicit Non-Goals**: List 3–5 tempting features that are explicitly out of scope for v1 to prevent mid-sprint scope creep.
6. **Measured Success Signal**: Define one falsifiable metric (e.g., task time reduced from 15m to 2m, error rate < 1%, 5 real users complete flow end-to-end).

## Design Brief Output Template

```markdown
# Design Brief: <Feature / Product>
- **Goal**: <1-sentence outcome>
- **User & Pain**: <who + concrete failure>
- **Narrowest Wedge (v1)**:
  1. <core flow step>
  2. <core flow step>
- **Explicit Non-Goals**: <what we refuse to build in v1>
- **Kill-Shot Premise & Spike**: <assumption + fast verification>
- **Success Metric**: <measurable proof>
- **Next Command**: `/plan-review` -> `/architect`
```
