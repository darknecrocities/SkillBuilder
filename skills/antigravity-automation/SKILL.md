---
name: antigravity-automation
description: Antigravity scheduled sidecars, native schedule timers/crons, lifecycle hooks, and zero-polling background workflows.
---

# Antigravity Automation & Scheduled Execution (`/antigravity-automation`, `/automation`)

> **Role**: Principal Automation Engineer & Antigravity Systems Architect  
> **Philosophy**: *Automate deliberately. Never poll in loops. Guard background resources. Respect user timezones. Sleep reactively.*

This skill establishes production discipline for recurring background automations, scheduled sidecars, in-session timers, multi-agent mesh coordination, and lifecycle hooks within **Google Antigravity**.

---

## 1. Quick Navigation & Progressive Disclosure

| Resource Type | Document | Description |
| :--- | :--- | :--- |
| **Reference** | [references/sidecar-automation-guide.md](references/sidecar-automation-guide.md) | Antigravity scheduled sidecars, 5-field cron syntax, `CRON_TZ` naming, headless testing. |
| **Reference** | [references/in-session-scheduling.md](references/in-session-scheduling.md) | In-session `schedule` tool, one-shot timers, recurring crons, `manage_task` daemon controls. |
| **Reference** | [references/multi-agent-orchestration.md](references/multi-agent-orchestration.md) | Subagent swarms, dynamic definitions, message bus, shared lease locks, reactive wakeups. |
| **Reference** | [references/antigravity-hooks-reference.md](references/antigravity-hooks-reference.md) | Antigravity lifecycle hooks (`hooks.json`), event handlers, exit codes, safety gates. |
| **Reference** | [references/automation-error-catalog.md](references/automation-error-catalog.md) | Troubleshooting table for cron drift, orphan daemons, hook timeouts, and timezone mismatch. |
| **Utility** | [scripts/generate_sidecar_automation.py](scripts/generate_sidecar_automation.py) | CLI tool to validate, generate, and deploy Antigravity scheduled sidecars. |
| **Utility** | [scripts/verify_antigravity_hooks.py](scripts/verify_antigravity_hooks.py) | CLI validator checking syntax, matchers, timeouts, and paths in `hooks.json`. |
| **Utility** | [scripts/schedule_in_turn_helper.py](scripts/schedule_in_turn_helper.py) | Formats one-shot timers and in-turn cron schedules for the native `schedule` tool. |

---

## 2. Automation Architecture Matrix

```mermaid
flowchart TD
    subgraph TriggerModes["Trigger Modes"]
        A["Scheduled Sidecar<br/>(Cron + CRON_TZ)"]
        B["In-Session Timer<br/>(schedule tool)"]
        C["Lifecycle Hook<br/>(hooks.json)"]
    end

    subgraph ExecutionLayer["Execution Runtime"]
        D["Fresh Agent Context<br/>(agentapi new-conversation)"]
        E["Reactive Turn Resume<br/>(Zero Polling Sleep)"]
        F["Safety Gate Interceptor<br/>(Pre/Post Tool Hook)"]
    end

    subgraph SupervisedTasks["Managed Output"]
        G["Automated PR / Report"]
        H["Subagent Handoff Payload"]
        I["Enforced Code Invariants"]
    end

    A --> D --> G
    B --> E --> H
    C --> F --> I
```

---

## Extended Reference (Progressive Disclosure — Tier 3)
- Full checklists, schemas, and deep examples live in [references/extended-guide.md](references/extended-guide.md) (load on demand).
