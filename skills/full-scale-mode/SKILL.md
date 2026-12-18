---
name: full-scale-mode
description: 5-stage delivery orchestration (/full-scale-mode) with orchestration memory, 5-tier harness, and bounded self-healing.
disable-model-invocation: true
---

# Full-Scale Mode: Master Project Orchestration Engine (`/full-scale-mode`)

> **Role**: Master AI Systems Architect & Multi-Agent Conductor  
> **Philosophy**: *Understand deeply. Plan deliberately. Dispatch concurrently. Budget tokens relentlessly. Harness continuously. Deliver atomically.*

**Full-Scale Mode (`/full-scale-mode`)** is the multi-stage project orchestration engine inside the **DarkNecroStack** ecosystem (front-door router: [`/darknecrostack`](../darknecrostack/SKILL.md)). It unifies all **59 modular engineering skills** into a structured, closed-loop delivery engine featuring:
1. **The 5-Stage Delivery Lifecycle**: `Discover` $\rightarrow$ `Plan` $\rightarrow$ `Build` $\rightarrow$ `Verify & Harness Loop` $\rightarrow$ `Release`.
2. **Orchestration Memory Subsystem**: Active session tracking, milestone progression, and multi-agent coordination via `.agents/memory/orchestration_state.json`.
3. **Multi-Tier Harness Engineering & Bounded Self-Healing Loop**: 5 verification tiers with automated error diagnostics and regression-free remediation (up to 3 loop iterations).
4. **The 3-Phase Triad Cadence**: Structured domain execution (Frontend, Backend, Testing) with **Autonomous Skill Resonance (ASR)** and **Platform Domain Specialization (PDS)**.
5. **Deduplicated Storage Backups & Sensitive Deletion Gate**: SHA-256 single-slot backups and human-in-the-loop protection against destructive mutations.

> ℹ️ **Backward Compatibility**: `/full-scale-mode` and `/world-class-engineering` are co-equal, fully interchangeable aliases. Both trigger the complete structured lifecycle.

---

## 1. The 5-Stage Delivery Lifecycle

Every project delivered under Full-Scale Mode advances through five discrete, verifiable stages:

```mermaid
flowchart LR
    S1["Stage 1: Discover & Recall<br/><b>Manifests • Invariants • ASR</b>"]
    S2["Stage 2: Plan & Blueprint<br/><b>RFC • Boundaries • Contracts</b>"]
    S3["Stage 3: Build & Execution<br/><b>Triad Cadence (P1 • P2 • P3)</b>"]
    S4["Stage 4: Harness & Loop<br/><b>5 Tiers • Self-Healing Loop</b>"]
    S5["Stage 5: Release & Consolidate<br/><b>Memory • PR • Walkthrough</b>"]

    S1 --> S2 --> S3 --> S4 --> S5
    S4 -.->|"Loop on Failure (Max 3x)"| S3
```

1. **Stage 1: Discover & Memory Recall (`stage:discover`)**:
   - Introspect repository manifests, run Autonomous Skill Resonance (ASR), and detect platform target (`mobile`, `web`, `universal`).
   - Initialize active session memory in `.agents/memory/orchestration_state.json`.
   - Recall project conventions and architectural invariants from `.agents/learned_conventions.md`.
2. **Stage 2: Plan & Architectural Blueprint (`stage:plan`)**:
   - Structure prompt into token-efficient RFC technical specifications (`/prompt-polish`).
   - Define non-overlapping file ownership boundaries per subagent track.
   - Establish data models, API contracts (`/api-design`), and milestone checklists.
3. **Stage 3: Build & Atomic Execution (`stage:build`)**:
   - Execute domain tracks across the 3-Phase Triad Cadence (Frontend, Backend, Testing).
   - Strict Anti-Slop mandate: zero fake mocks, real persistence (`/fullstack`), Apple HIG/tokens (`/ui`), and cognitive line hygiene ($\le 500$ lines/file, $\le 40$ lines/func).
   - Single-slot SHA-256 deduplicated backups before mutating storage (`manage_deduplicated_backup.py`).
4. **Stage 4: Verify & Harness Loop (`stage:verify` / `stage:loop`)**:
   - Run the 5-Tier Evaluation Harness (`orchestration_harness.py`).
   - If violations emerge, trigger the **Autonomous Self-Healing Loop**: diagnose error signature $\rightarrow$ apply targeted atomic patch $\rightarrow$ re-run full harness (max 3 iterations).
5. **Stage 5: Release & Memory Consolidation (`stage:release`)**:
   - Consolidate session memory and log learned conventions to `.agents/learned_conventions.md`.
   - Mint or update repository-specific project skills (`.agents/skills/<repo>/SKILL.md`) via SSP.
   - Author multi-line conventional commits within 1,000-line budget, push tracking branch, and open ready-to-merge GitHub Pull Request.

---

## Extended Reference (Progressive Disclosure — Tier 3)
- Full checklists, schemas, and deep examples live in [references/extended-guide.md](references/extended-guide.md) (load on demand).
