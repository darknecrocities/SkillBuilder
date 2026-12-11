# Prompting Guide

[Back to the README](../README.md)

## Prompting in the Claude desktop app

The desktop app accepts only plain text and file `@` mentions after a leading slash command. Stacked prompts such as `/plan /full-scale-mode ...` in the strategies below are written for Antigravity and the terminal CLI. In the desktop app, send one command and name the rest in words:

```text
/skillbuilder plan first, then build a one-page black and white portfolio, and run the qa skill at the end
```

If you see "A command takes file @-mentions but no other @-mentions, slash commands, links, or inline formatting", remove the second slash command, any link, and any bold or code formatting from the message.

---

## Live Demonstration: SkillBuilder in Action

Experience the unedited engineering workflow of SkillBuilder operating inside **Google Antigravity** with **Gemini 3.8 Flash (High)**. This demonstration captures an autonomous agent diagnosing and remediating critical visual clipping, contrast defects, and layout regressions across a production portfolio application—complete with dynamic camera shifts, smooth punch-in zooms, 4-tier viewport audits, automated test suites, and 500-line limit checks.

<p align="center">
  <img src="../assets/skillbuilder-demo-kinetic-banner.svg" alt="SkillBuilder Live Demonstration Kinetic Banner" width="100%" />
</p>

<div align="center">
  <a href="../assets/skillbuilderdemo_web.mp4">
    <img src="../assets/skillbuilderdemo_preview.gif" alt="SkillBuilder Live Demonstration — Click to Play Full Video (1080p 60fps)" width="100%" style="border-radius: 12px; box-shadow: 0 16px 36px rgba(0,0,0,0.6); max-width: 960px;" />
  </a>
  <p>
    <em>🎬 <strong>Live Demonstration (Pure Wide-Angle Edition)</strong> &bull; Click image above to play full 1080p 60fps video with audio (107.35s)</em>
  </p>
  <p>
    <a href="../assets/skillbuilderdemo_web.mp4"><strong>▶️ Play Demonstration Video (1080p 60fps &bull; 14MB)</strong></a> &bull;
    <a href="../assets/skillbuilderdemo_cinematic_web.mp4"><strong>🎬 Watch Cinematic HUD Edition (34MB)</strong></a> &bull;
    <a href="../assets/skillbuilderdemo_edited.mp4"><strong>💾 Download 4K Retina Master (2938x1912 &bull; 22MB)</strong></a>
  </p>
</div>

---

## The Golden Rule: Always Start with `/plan`

The single greatest source of AI-generated bugs, unmaintainable "vibe coding", and discarded prototypes is **skipping the planning phase**. When an agent jumps directly into code generation, it is forced to guess database schemas, invent non-existent packages, leak hardcoded credentials, and violate file limits.

### Why `/plan` is Mandatory on Every Project:
1. **Architectural Alignment Before Execution**: Validates requirements, component boundaries, and dependency compatibility before touching a single line of code.
2. **Deterministic Risk Reduction**: Maps out potential failure modes, breaking changes, and migrations in an interactive RFC document.
3. **Explicit User Approval**: Execution is paused until the user reviews and clicks **`Proceed`**, ensuring complete human-in-the-loop oversight.
4. **Zero Throwaway Code**: Eliminates endless rework loops caused by ambiguous initial specifications.

---

## How to Strategize Your Prompts with SkillBuilder

SkillBuilder transforms natural language instructions into deterministic, production-grade software by **stacking modular skill pills directly in the chat input**. By combining the native `/plan` command with specialized domain skills (`/full-scale-mode`, `/qa`, `/research`, `/anti-slop`, `/fullstack`, `/security`), you enforce strict architectural guardrails, eliminate AI slop, and optimize token efficiency from the very first turn.

Here is how you can strategically formulate and stack your prompts for maximum engineering precision:

---

### Strategy 1: Orchestrating Full-Scale Builds from Scratch (`/plan` + `/full-scale-mode`)

When starting a project or a major feature from zero, stack `/plan` with `/full-scale-mode` and anchor your visual, technical, and structural boundaries in a single concise sentence.

<p align="center">
  <img src="../assets/promptdemo/antigravity_plan_full_scale_mode.png" alt="Prompt Strategy: /plan /full-scale-mode portfolio" width="100%" style="border-radius: 10px; border: 1px solid rgba(255,255,255,0.15); box-shadow: 0 12px 28px rgba(0,0,0,0.5); max-width: 940px;" />
</p>

#### Prompt Pattern & Breakdown
```text
/plan /full-scale-mode i want you to create me a portfolio with minimalistic design two tone color of white and black and use google fonts, i want also a 1 page
```

| Prompt Component | Role in Strategy | Strategic Value & Agent Impact |
| :--- | :--- | :--- |
| `• plan` | Planning Gate | Halts unguided generation; compels the agent to author an interactive RFC plan with file trees and milestones before code is touched. |
| `• full-scale-mode` | Master Orchestrator | Activates the 5-Stage Orchestration Lifecycle (Discover, Plan, Build, Harness Loop, Release) & Triad Cadence: manages active session memory (`.agents/memory/`), enforces 500-line file limits, and runs closed-loop verification. |
| `two tone color of white and black` | Palette Boundary | Eliminates generic AI gradients and vibrant slop; anchors styling to disciplined monochrome tokens (`#0A0A0B` / `#FFFFFF`). |
| `use google fonts` | Typographic Guardrail | Enforces clean web font imports (Inter, Roboto Mono) instead of uncontrolled generic CSS fallbacks. |
| `1 page` | Scope Ceiling | Imposes a hard boundary preventing premature routing bloat, incomplete sub-pages, or runaway token consumption. |

#### How to Strategize This Prompt:
1. **Lead with Intent & Architecture**: Combine `/plan` and `/full-scale-mode` so the agent takes full responsibility for architecture, test suites, and git etiquette without needing micro-management.
2. **Anchor Negative Constraints Early**: Explicitly state visual and scope limits (`two tone`, `1 page`) upfront to eliminate assumptions.

---

### Strategy 2: Auditing & Fixing Active Code Contextually (`/plan` + `/qa this`)

When reviewing an existing codebase, PR, or failing screen, stack `/plan` with `/qa this` instead of copying and pasting lengthy error logs or code walls.

<p align="center">
  <img src="../assets/promptdemo/antigravity_plan_qa.png" alt="Prompt Strategy: /plan /qa this" width="100%" style="border-radius: 10px; border: 1px solid rgba(255,255,255,0.15); box-shadow: 0 12px 28px rgba(0,0,0,0.5); max-width: 940px;" />
</p>

#### Prompt Pattern & Breakdown
```text
/plan /qa this
```

| Prompt Component | Role in Strategy | Strategic Value & Agent Impact |
| :--- | :--- | :--- |
| `• plan` | Solution RFC | Requires the agent to present an actionable defect matrix and remediation diff before applying edits. |
| `‹› qa` | Two-Tier QA Engine | Executes dual audits: Full UI QA (375px–1920px viewports, 44x44pt touch targets, WCAG 2.2 AA) and Full App QA (state machines, 3s/15s timeouts). |
| `this` | Deictic Context Pointer | Points directly to the active file, screen, or repository in focus, maximizing token savings and eliminating duplicate context. |

#### How to Strategize This Prompt:
1. **Leverage Semantic Pointers**: Use concise deictic terms (`this`, `here`, `current screen`)—the agent's MCP tools inspect the active environment directly.
2. **Require Pre-Flight Audit Plans**: Prepending `/plan` ensures bugs are cataloged with root cause, remediation steps, and regression tests before code changes occur.

---

### Strategy 3: Deep Technical Discovery Before Implementation (`/plan` + `/research`)

When working with novel runtimes, emerging AI frameworks, or external APIs, stack `/plan` with `/research` to evaluate trade-offs before committing to an architecture.

<p align="center">
  <img src="../assets/promptdemo/antigravity_plan_research.png" alt="Prompt Strategy: /plan /research local LLM website" width="100%" style="border-radius: 10px; border: 1px solid rgba(255,255,255,0.15); box-shadow: 0 12px 28px rgba(0,0,0,0.5); max-width: 940px;" />
</p>

#### Prompt Pattern & Breakdown
```text
/plan /research research me a Local LLM and build me a website that has minimalistic frontend and rigorous backend for the budget tracker app
```
*(Runtime: Powered by **Gemini 3.8 Flash High** with **Turbo** extended thinking)*

| Prompt Component | Role in Strategy | Strategic Value & Agent Impact |
| :--- | :--- | :--- |
| `• plan` | Architecture Blueprint | Delivers an end-to-end plan covering schema migrations, API contracts (RFC 7807), and component hierarchy. |
| `• research` | Pre-Flight Investigation | Triggers autonomous web and repository research into runtimes (e.g., Ollama, ONNX, WebLLM), licenses, and memory budgets. |
| `minimalistic frontend` | UI Constraint | Restrains layout complexity to Apple HIG principles, clean cards, and semantic Lucide SVG icons. |
| `rigorous backend` | Engineering Standard | Demands Clean Architecture, parameterization, and strict runtime validation (Zod / Pydantic v2). |
| `budget tracker app` | Functional Domain | Defines concrete business models: financial ledger, categorization schema, and persistent database storage. |

#### How to Strategize This Prompt:
1. **Force Discovery Before Delivery**: Avoid hallucinated or obsolete libraries by pairing `/research` with `/plan`—the agent benchmarks options and validates compatibility first.
2. **Define Boundaries Across Layers**: Explicitly qualify both ends of the stack (`minimalistic frontend` vs. `rigorous backend`) to enforce clean separation of concerns.

---

### The SkillBuilder Prompting Playbook (5 High-Yield Strategies)

| Strategy | Rule / Formula | Example Prompt | Expected Outcome |
| :--- | :--- | :--- | :--- |
| **1. The Golden Foundation** | `/plan` + `[Domain Skill]` + `[Task]` | `/plan /fullstack Add Stripe webhook handler with idempotent processing` | RFC implementation plan with problem details and idempotency keys before writing code. |
| **2. Contextual Audit** | `/plan /qa this` | `/plan /qa this` | Comprehensive 4-tier responsive and functional audit of current work with zero fluff. |
| **3. Proactive Research** | `/plan /research [Tech Question]` | `/plan /research Benchmark SQLite vs DuckDB for local analytics and implement` | Evaluates tradeoffs, selects production-grade package, and produces working integration. |
| **4. Anti-Slop UI Elevation** | `/anti-slop /ui [Feature]` | `/anti-slop /ui Build a spatial control center with Cupertino materials` | Sub-pixel directional lighting, micro-click acoustics, and semantic SVG icons. |
| **5. Clean Refactoring** | `/plan /refactor [Target]` | `/plan /refactor Split monolithic server.ts into hexagonal domain services` | Strangler Fig refactor decomposing files to comply with the 500-line ceiling. |

#### Golden Rules for Crafting High-Yield Prompts:
1. **Never Skip `/plan`**: Jumping directly into raw generation forces the model to guess dependencies and schemas, causing rework.
2. **Anchor with Negative Constraints**: Proactively state what *not* to do (*"zero mock data", "two-tone monochrome", "no fixed-pixel containers"*).
3. **Specify Real Persistence**: Always demand SQLite, PostgreSQL, or real file stores to prevent mock arrays.
4. **Use Semantic Context (`this`)**: Refer to active files or errors rather than pasting redundant code walls.
5. **Close with Verification**: Demand test runs (`./scripts/verify_all_skills.sh`) and line-limit audits as mandatory deliverables.

