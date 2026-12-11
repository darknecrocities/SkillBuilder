# Orchestration, Lifecycle and Harness

[Back to the README](../README.md)

## The Antigravity Power Combo Strategy (`/plan` + `/world-class-engineering`)

To produce the highest-quality software architecture, verified test suites, persistent memory, and clean, ready-to-merge GitHub Pull Requests on **Google Antigravity**, combine slash commands into the **Power Combo Workflow**:

```text
/plan /full-scale-mode <your feature or refactoring goal>
```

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

### The 5-Stage Orchestration Lifecycle

Every project executed under Full-Scale Mode advances through five discrete, verifiable stages:

1. **Stage 1: Discover & Memory Recall (`stage:discover`)**:
   - Introspects repository manifests, runs **Autonomous Skill Resonance (ASR)**, detects platform targets (`mobile`, `web`, `universal`), and recalls architectural invariants from `.agents/learned_conventions.md`.
   - Initializes active session memory in `.agents/memory/orchestration_state.json`.
2. **Stage 2: Plan & Architectural Blueprint (`stage:plan`)**:
   - Structures ambiguous requests into token-efficient RFC technical specifications (`/prompt-polish`).
   - Defines non-overlapping file boundaries per subagent track, data models, and API contracts (`/api-design`).
3. **Stage 3: Build & Atomic Execution (`stage:build`)**:
   - Executes domain tracks across the **3-Phase Triad Cadence** (Frontend, Backend, Testing).
   - Strict Anti-Slop mandate: zero fake mocks, real persistence (`/fullstack`), and 500-line physical file limits.
   - Idempotent single-slot SHA-256 deduplicated backups before mutating storage (`manage_deduplicated_backup.py`).
4. **Stage 4: Verify & Multi-Tier Harness Loop (`stage:verify` / `stage:loop`)**:
   - Executes the 5-Tier Evaluation Harness (`orchestration_harness.py`).
   - If checks fail, triggers the **Autonomous Self-Healing Loop**: diagnoses error signature $\rightarrow$ applies targeted atomic patch $\rightarrow$ re-runs full harness (max 3 iterations).
5. **Stage 5: Release & Memory Consolidation (`stage:release`)**:
   - Consolidates session memory into `.agents/memory/orchestration_state.json` and records learned invariants.
   - Mints project skills via the Skill Synthesis Protocol (`/project-skills`).
   - Commits within the 1,000-line budget, pushes tracking branch, and authors ready-to-merge GitHub Pull Request.

---

### Orchestration Memory Subsystem (`.agents/memory/`)

Full-Scale Mode maintains active execution memory in `.agents/memory/orchestration_state.json` to coordinate subagents and resume sessions across multi-turn handoffs:

```mermaid
flowchart LR
    Turn1["Turn 1: Discover & Plan"] -->|Init & Checkpoint| Memory[".agents/memory/orchestration_state.json"]
    Turn2["Turn 2: Build & Execution"] -->|Update Registry & Phase| Memory
    Turn3["Turn 3: Harness & Loop"] -->|Log Iterations & Tiers| Memory
    Turn4["Turn 4: Release & Invariants"] -->|Consolidate & Complete| Memory
```

```bash
# Initialize and view active session memory
python3 skills/full-scale-mode/scripts/manage_orchestration_memory.py init --session-id "task-01" --goal "Build feature"
python3 skills/full-scale-mode/scripts/manage_orchestration_memory.py status

# Update stage checkpoints and advance
python3 skills/full-scale-mode/scripts/manage_orchestration_memory.py checkpoint --stage BUILD --phase PHASE_2_BACKEND
python3 skills/full-scale-mode/scripts/manage_orchestration_memory.py advance
```

---

### Multi-Tier Harness Engineering & Autonomous Self-Healing Loop

The evaluation harness (`skills/full-scale-mode/scripts/orchestration_harness.py`) enforces 5 multi-tiered quality and security gates:

```mermaid
flowchart TD
    Build["Stage 3: Build & Atomic Execution"] --> H1["Tier 1: Static & Architectural Hygiene"]
    H1 -->|Pass| H2["Tier 2: Contracts & Schema Validation"]
    H2 -->|Pass| H3["Tier 3: Functional & TDD Test Suites"]
    H3 -->|Pass| H4["Tier 4: Security, Resilience & Storage Backups"]
    H4 -->|Pass| H5["Tier 5: Commit & Git Delivery Hygiene"]

    H1 -.->|Fail| Loop["Autonomous Self-Healing Loop<br/>(Max 3 Iterations)"]
    H2 -.->|Fail| Loop
    H3 -.->|Fail| Loop
    H4 -.->|Fail| Loop
    H5 -.->|Fail| Loop

    Loop --> Diagnose["1. Diagnose Error Signature"]
    Diagnose --> Patch["2. Apply Targeted Atomic Patch"]
    Patch --> Recheck["3. Re-run Full Harness (Regression Guard)"]
    Recheck -->|Pass| H5
    Recheck -->|"Fail & Iteration < 3"| Loop
    Recheck -->|"Fail & Iteration >= 3"| Escalate["Halt & Escalate to Human with Failure Report"]

    H5 -->|All 5 Tiers Pass| Release["Stage 5: Release & Memory Consolidation"]
```

| Harness Tier | Evaluation Scope | Non-Negotiable Invariants |
| :--- | :--- | :--- |
| **Tier 1: Static Hygiene** | Architecture | 500-line physical ceiling, anti-slop patterns (shields, neon gradients, obvious comments), prompt token budgets. |
| **Tier 2: Contracts** | Interfaces | OpenAPI 3.1 contracts, RFC 7807 problem details, Python/TypeScript syntax integrity. |
| **Tier 3: Functional** | TDD Suites | Automated unit & integration tests, semantic ARIA locators, 100% green test assertions. |
| **Tier 4: Security** | Hardening | Zero hardcoded secrets, SQL parameterization, SSRF protection, non-root Docker (`USER 10001`), backup digests. |
| **Tier 5: Git Delivery** | Releases | Conventional branch prefixes (`feat/`, `fix/`, `refactor/`), commit line budget (<1,000 lines). |

```bash
# Run all 5 harness tiers with bounded self-healing loop
python3 skills/full-scale-mode/scripts/orchestration_harness.py --path . --loop --max-iterations 3 --strict
```

---

### The 3-Phase Triad Cadence (Execution Core)

Within **Stage 3 (Build)**, work executes across the 3 synchronized domain tiers backed by **Phase Skill Clusters (PSC-1 through PSC-3)**:

1. **Phase 1: Frontend & Interface Architecture (PSC-1: Client & Experience Gate)**:
   - **Governing Skills**: `/frontend`, `/ui`, `/mobile-ui`, `/web-ui`, `/3d`, `/routing`, `/state-management`, `/i18n`, `/anti-slop`, `/prompt-polish`.
   - Ingests user intent and refines specifications through Prompt Polishing (PPE).
   - Establishes Apple HIG tokens, Cupertino blur materials, sub-pixel lighting, and semantic Lucide SVG icons.
   - Enforces iOS 18/19 SwiftUI `matchedGeometryEffect`, Material 3 Expressive `LookaheadScope`, predictive back gestures, and system haptics (`/mobile-ui`).
   - Implements Component-Level Container Queries (`@container`), CSS View Transitions API, OKLCH perceptual colors, and fluid `clamp()` curves (`/web-ui`).
   - Builds file-based routing hierarchies, parallel/intercepting layouts, and typed search params.
   - Implements declarative client state machines, TanStack Query key factories, and signals.
   - Enforces React 19 / Next.js / Flutter lifecycle safety, internationalization (ICU MessageFormat), and RTL layout mirroring.
2. **Phase 2: Backend, Cloud, AI, Vision & Data Infrastructure (PSC-2: Engine & Security Gate)**:
   - **Governing Skills**: `/backend`, `/fullstack`, `/api-design`, `/database`, `/gcp`, `/aws`, `/firebase`, `/supabase`, `/data-pipelines`, `/devops`, `/security`, `/ai`, `/local-llm`, `/computer-vision`, `/vlm-multimodal`, `/ai-integration`, `/research`, `/antigravity-automation`.
   - Builds Hexagonal clean architecture with strict domain boundaries and runtime validation.
   - Authors OpenAPI 3.1 contracts and RFC 7807 Problem Details envelopes.
   - Wires up real persistence (PostgreSQL/SQLite) with zero-downtime expand/contract migrations (Anti-Mock mandate).
   - Provisions enterprise cloud infrastructure (GCP Cloud Run, AWS Lambda/S3, Firebase rules v2, Supabase Postgres RLS).
   - Crafts Antigravity scheduled sidecars (`sidecar.json`), in-session timer automations, lifecycle safety gates (`hooks.json`), and reactive subagent mesh pipelines (`/antigravity-automation`).
   - Builds streaming batch ETL pipelines with backpressure flow control and DuckDB in-process OLAP.
   - Architects on-device and private quantized local models (`llama.cpp`, `Ollama`, `MLX`, `vLLM`, `SGLang`, `WebLLM`), GBNF grammars (`/local-llm`), bounded real-time CV pipelines (`/computer-vision`), token-capped VLMs (`/vlm-multimodal`), and cross-project `CV -> VLM -> LLM` gateways (`/ai-integration`).
   - Hardens system against OWASP Top 10 vulnerabilities, enforces refresh token family rotation, SSRF post-DNS validation, and non-root Docker builds (`USER 10001`).
3. **Phase 3: Testing, Quality Assurance, Telemetry & Verifiable Release (PSC-3: Verification & Release Gate)**:
   - **Governing Skills**: `/testing`, `/qa`, `/performance`, `/observability`, `/production-etiquette`, `/git-workflow`, `/refactor`, `/continuous-learning`, `/project-skills`, `/world-class-engineering`, `/full-scale-mode`.
   - Executes TDD test automation with semantic ARIA queries and MSW network mocking.
   - Runs the Two-Tier QA Engine: Full UI viewports (375px–1920px) and Full App Functional QA with Master Error Catalog logging.
   - Audits Core Web Vitals (LCP < 2.5s, CLS < 0.1, INP < 200ms) and eliminates N+1 query cascades.
   - Instruments OpenTelemetry distributed tracing and structured JSON logs with correlation IDs.
   - Enforces the strict 500-line physical ceiling via `check_source_line_limits.py --show-tiers`.
   - Decomposes commits into cohesive diffs under the 1,000-line review budget (`/git-workflow`).
   - Pushes remote tracking branch (`git push origin <branch>`) and authors ready-to-merge GitHub Pull Request.
   - Mints custom project skills under `.agents/skills/<repo>/SKILL.md` via Skill Synthesis Protocol (SSP).

### Autonomous Skill Resonance (ASR)

SkillBuilder does not require manual micro-management of all 51 skills. During **Phase 1 & Phase 2**, the **Autonomous Skill Resonance (ASR)** engine scans the repository environment for technical fingerprints and dynamically activates matching skills:

| Fingerprint / Indicator | Resonant Skills Mounted | Activated Capabilities |
| :--- | :--- | :--- |
| `sidecars/`, `hooks.json`, `jetski` | `/antigravity-automation` | Scheduled sidecars, in-session timers, lifecycle safety gates, daemon monitoring. |
| `app/`, `pages/`, `routes/`, `router` | `/routing` | Deep URL layouts, loading/error states, typed search params. |
| `ios/`, `android/`, `app.json`, `pubspec.yaml` | `/mobile-ui` | SwiftUI matchedGeometry, Jetpack Compose LookaheadScope, predictive back, haptics. |
| `@container`, `view-transition`, `tailwind.config` | `/web-ui` | Component-level container queries, CSS View Transitions, OKLCH, fluid typography. |
| `cloudbuild.yaml`, `app.yaml`, `gcp` | `/gcp` | Cloud Run, Pub/Sub, Secret Manager, Cloud SQL IAM proxy. |
| `serverless.yml`, `cdk.json`, `aws-sdk` | `/aws` | AWS Lambda, S3 public block, KMS encryption, DynamoDB single-table. |
| `firebase.json`, `firestore.rules` | `/firebase` | Firestore security rules, Firebase Auth, zero wildcards. |
| `supabase/`, `@supabase/supabase-js` | `/supabase` | Postgres Row-Level Security (RLS), Edge Functions, pgvector. |
| `Modelfile`, `gguf`, `mlx`, `ollama`, `vllm` | `/local-llm`, `/ai-integration` | Quantized local inference (Q4_K_M), MLX, vLLM/SGLang, KV-cache tuning, GBNF grammars. |
| `yolov8*.onnx`, `weights/`, `cv2`, `mediapipe` | `/computer-vision`, `/ai-integration` | Bounded `maxsize=2` frame queues, EXIF/letterbox hygiene, explicit ONNX providers. |
| `mmproj*.gguf`, `vlm_config.json`, `qwen-vl` | `/vlm-multimodal`, `/ai-integration` | Visual token resolution caps, keyframe sampling, normalized grounding, ColPali RAG. |
| `vitest.config`, `jest.config`, `playwright` | `/testing` | TDD red-green cycle, MSW network mocking, semantic ARIA locators. |
| `@tanstack/react-query`, `zustand`, `xstate` | `/state-management` | Query key factories, sliced stores, deterministic transitions. |
| `locales/`, `messages/`, `i18n.ts` | `/i18n` | ICU MessageFormat, RTL layout mirroring, localized formatters. |
| `duckdb`, `pipelines/`, `etl/` | `/data-pipelines` | Backpressure flow control, dead-letter queues, DuckDB OLAP. |
| `.agents/skills/`, custom architectures | `/project-skills` | Autonomous Project Skill Minting via Skill Synthesis Protocol. |

### Platform Domain Specialization (PDS) & Token Quota Preservation (TQP)

Loading inapplicable platform styling rules into model prompts inflates context and triggers early attention degradation ("Lost-in-the-Middle"). The ASR engine dynamically prunes skills by target platform domain:

| Target Platform Domain | Active Specialized Skill | Pruned Inapplicable Skill | Estimated Token Savings |
| :--- | :--- | :--- | :--- |
| **Mobile-First** (iOS, Android, React Native, Flutter) | `/mobile-ui` + `playbooks/mobile-responsive.md` (`Compact`/`Medium`/`Expanded`, safe areas) | `/web-ui` (Container queries, DOM CSS) | **~1,850 tokens / turn** (~40% of Phase 1 budget) |
| **App-First** (Electron, Tauri, Desktop, Offline-First) | `/frontend` + `/local-first-data` + `/browser-media-wasm` | `/mobile-ui` | **~1,850 tokens / turn** |
| **Web-First** (React 19, Next.js, Vue, Tailwind) | `/web-ui` (Container queries, View Transitions) | `/mobile-ui` (SwiftUI, Jetpack Compose) | **~1,850 tokens / turn** (~40% of Phase 1 budget) |
| **Universal / Monorepos** (Web + Native Apps) | Both skills partitioned into isolated subagent tracks via `playbooks/dynamic-platform-routing.md` | None (strict track isolation) | Zero cross-contamination bleed |

### The Multi-Tiered Code Quality & 500-Line Maintainability Matrix

SkillBuilder rejects naive, flat line-counting in favor of a scientifically grounded, multi-dimensional code quality architecture. Based on seminal empirical studies (Ostrand/Weyuker/Bell at AT&T Labs, Steve McConnell's *Code Complete*, and Robert C. Martin's *Clean Code*), defect density scales non-linearly once files cross 400–500 physical lines.

In autonomous AI pair-programming, file size also drives **The Double Mandate**:
1. **Human Maintainability**: Files must be comprehended within a single 60-second scan.
2. **AI Context Fidelity**: Files over 500 lines induce transformer **Context Rot** ("Lost-in-the-Middle"), inflate token consumption, and cause tool-calling diff failures (`edit_file`) on repeated boilerplate.

```mermaid
flowchart LR
    A["Sweet Spot<br/><b>150–250 lines</b><br/>Optimal AI & Human Comprehension"] --> B["Nominal Range<br/><b>251–350 lines</b><br/>Cohesive Services & Repositories"]
    B --> C["Warning Zone<br/><b>351–499 lines</b><br/>Proactive /refactor Trigger"]
    C --> D["Hard Ceiling<br/><b>500 lines</b><br/>Strict CI/CD Build Failure"]
```

| Dimension | Target Metric | Engineering Purpose |
| :--- | :--- | :--- |
| **Hard Physical Ceiling** | **$\le 500$ lines** | Non-negotiable CI/CD build gate via `check_source_line_limits.py`. Zero exceptions. |
| **Proactive Refactor Trigger** | **$\ge 350$ lines** | Warning threshold in `/refactor` to decompose before breaching the ceiling. |
| **Ideal Sweet Spot** | **$150 - 250$ lines** | Target length for UI components, custom hooks, and domain services. |
| **Function Length** | **$\le 40$ lines** | Single responsibility per function; extract sub-helpers. |
| **Nesting Depth** | **$\le 3$ levels** | Mandatory early return guard clauses (`if (!valid) return;`). |
| **Cyclomatic Complexity** | **$\le 10$ per function** | Eliminates complex cascading conditionals and fragile state machines. |
| **Cohesive Separation** | **Anti-Shredding** | Never chop files arbitrarily; separate UI, Domain, Repository, and Contracts cleanly. |

### Categorized Skill Combos (Multi-Skill Recipes)

Stack multiple skills into ready-to-run project bundles via `/` or `route_task.py --combo <preset>`, automatically pruning inapplicable client/infra skills to save tokens:

```bash
python3 skills/skillbuilder/scripts/route_task.py --combo combo-cv-vlm-edge --path .
```

| Category | Combo Preset | Stacked Skills | Pruned (Token Savings) | Best For |
| :--- | :--- | :--- | :--- | :--- |
| **1. Fullstack & Web Product** | `combo-fullstack-web` | `/architect` `/fullstack` `/backend` `/api-design` `/database` `/frontend` `/web-ui` `/routing` `/state-management` `/testing` `/security` | `/mobile-ui`, `/3d` | Production SaaS, dashboards, and CRUD web apps with real DB persistence. |
| **1. Fullstack & Web Product** | `combo-landing-brand` | `/anti-slop` `/ui` `/web-ui` `/brand-assets` `/2d-mascot-motion` `/3d` `/performance` | `/mobile-ui`, `/database` | Product launches, interactive Rive mascots, WebGL showcases, OG/favicon kits. |
| **2. AI, CV, VLM & Local LLM** | `combo-cv-vlm-edge` | `/computer-vision` `/vlm-multimodal` `/local-llm` `/ai-integration` `/performance` `/testing` | `/web-ui`, `/mobile-ui` | Real-time camera/OCR/YOLO pipelines feeding local VLMs & LLMs (`70–95%` fewer tokens). |
| **2. AI, CV, VLM & Local LLM** | `combo-hybrid-ai-app` | `/ai` `/local-llm` `/ai-integration` `/backend` `/frontend` `/web-ui` `/security` `/testing` | `/mobile-ui` | Fullstack AI web apps swapping Ollama/MLX/vLLM/Gemini via `ModelGateway` + SSE cancel. |
| **3. Mobile & Offline-First** | `combo-mobile-offline` | `/mobile-ui` `/frontend` `/routing` `/state-management` `/local-first-data` `/qa` `/testing` | `/web-ui` | iOS/Android/Flutter/React Native apps with IndexedDB/SQLite WAL offline sync. |
| **4. Cloud, Serverless & Data** | `combo-cloud-data` | `/gcp` `/aws` `/firebase` `/supabase` `/devops` `/database` `/data-pipelines` `/observability` `/security` | `/web-ui`, `/mobile-ui` | Cloud Run/Lambda microservices, RLS rules, DuckDB/Arrow ETL, OpenTelemetry. |
| **5. MCP & Browser Media** | `combo-mcp-media` | `/mcp-engineering` `/browser-media-wasm` `/local-first-data` `/security` `/testing` | `/mobile-ui` | Hardened `stdio`/HTTP MCP tools, Canvas/WebAudio/PDF Workers, local-first storage. |
| **6. Audit, A/B & Release** | `combo-ab-ship` | `/code-archaeology` `/testing` `/qa` `/interrogate` `/prove-it-works` `/git-workflow` | `/3d` | A/B feature rollouts (SHA-256 bucketing + SRM check), two-tier QA, pre-ship PRs. |
| **6. Audit, A/B & Release** | `combo-safe-refactor` | `/code-archaeology` `/refactor` `/testing` `/interrogate` `/prove-it-works` | `/3d` | Strangler Fig decomposition of `>350`-line modules backed by characterization tests. |

