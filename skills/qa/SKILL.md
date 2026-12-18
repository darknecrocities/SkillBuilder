---
name: qa
description: Two-tier QA: UI viewports/WCAG/Playwright ARIA snapshots + App functional state, resilience, leaks, security, and error catalog.
---

# Two-Tier Quality Assurance Engine (`/qa`)

> **Philosophy**: *A feature is incomplete until it passes both tiers of scrutiny: sensory visual perfection across viewports and resilient runtime correctness under real network drops and OS memory pressure.*

This skill establishes the production standard for software verification across Web and Mobile platforms (React, Next.js, Vue, Svelte, React Native, iOS SwiftUI, Android Jetpack Compose, and Flutter).

---

## 1. Two-Tier QA Architecture & Command Invocation

```mermaid
flowchart TD
    QA["/qa Master Quality Assurance Engine"]
    
    QA --> UI["Tier 1: Full UI / Frontend QA (/qa ui)"]
    QA --> APP["Tier 2: Full App Functional QA (/qa app)"]
    QA --> LAE["List-an-Error (LaE) Catalog (/qa lae)"]
    
    UI --> UI_Check["Viewports (375-1920px+) | 44x44pt Targets | WCAG Contrast | Sub-Pixel Lighting | 120Hz Compositor"]
    APP --> APP_Check["State Machines | Real Persistence | 3s/15s Timeouts | Mobile Lifecycle | Memory Leaks | Security"]
    LAE --> LAE_Check["Defect Signature | Root Cause | Deterministic Patch | Regression Test"]
```

### Slash Command Recipes:
| Command | Mode | Verification Scope |
| :--- | :--- | :--- |
| `/qa` | **Full Dual-Tier Pass** | Executes both Full UI/Frontend QA and Full App Functional QA sequentially. |
| `/qa ui` | **Full UI / Frontend QA** | Audits viewports, safe-area insets, touch targets, contrast ratios, tabular figures, and GPU compositor. |
| `/qa app` | **Full App Functional QA** | Audits state machine determinism, real database persistence, network timeouts, mobile lifecycle, and leaks. |
| `/qa lae` | **List-an-Error Catalog** | Searches known error signatures or logs a new post-mortem remediation entry. |
| `/plan /qa` | **Autonomous QA Orchestration** | Forks parallel sub-agents to execute targeted UI and Functional verification suites. |

---

## Extended Reference (Progressive Disclosure — Tier 3)
- Full checklists, schemas, and deep examples live in [references/extended-guide.md](references/extended-guide.md) (load on demand).
- 2026 standard: [references/agentic-browser-aria.md](references/agentic-browser-aria.md)
