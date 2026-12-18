# Engineering Retrospective Metrics & Interpretation

## Core Signals
- **Commits & Active Days**: Measures cadence rather than raw volume. Small, frequent atomic commits (< 1,000 lines) indicate healthy delivery.
- **Insertions / Deletions Ratio**: Healthy mature codebases show regular deletions (subtraction before addition). High insertions with zero deletions signals accumulating debt.
- **Churn Hotspots**: Files touched in 4+ commits within 7 days are strong candidates for architectural instability, missing abstractions, or `/refactor` decomposition.
- **Test-Touch Ratio**: Target >= 20% of modified files being test/eval files during active feature weeks. A 0% ratio flags untested changes.

## Retro Output Structure
1. **Measured Summary Table** (window, commits, active days, +LOC/-LOC, test ratio).
2. **Top Churn Hotspots** (file + touch count).
3. **3 Actionable Adjustments** for the next sprint (never generic platitudes).
