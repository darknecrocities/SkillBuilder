# Skill Reference Matrix and Craftsmanship

[Back to the README](../README.md)

## The 51-Skill Master Reference Matrix (Categorized)

Every skill is individually invokable via `/` in Antigravity or as `.mdc` rules in Cursor (`skillbuilder` acts as the dynamic front-door router), with deep manuals deferred to `references/` (`61.3%` ecosystem-wide context reduction):

### Category 1: Core Routing, Orchestration & Meta-Engineering (11 Skills)

| Command | Skill Name | Core Capabilities & Focus | Standalone CLI Tool | Primary Guardrail |
| :--- | :--- | :--- | :--- | :--- |
| `/skillbuilder` | **SkillBuilder Router** | Trigger -> Action router, `--combo` stack resolver, `worker.md` subagent propagation, 24 principles, 21 playbooks, TSV trails. | `route_task.py` & `log_decision_trail.py` | Mandatory `worker.md` kickoff; 2-strike Attack-the-Premise; `[measured]` proof. |
| `/full-scale-mode` | **Full-Scale Mode** | 5-Stage Lifecycle (`Discover`->`Plan`->`Build`->`Verify/Loop`->`Release`), Orchestration Memory, 5-Tier Harness, Triad Cadence. | `verify_full_scale_orchestration.py`, `manage_orchestration_memory.py`, `orchestration_harness.py` | Strict 5-stage lifecycle, 5-tier harness convergence, bounded 3x loop. |
| `/world-class-engineering` | **World-Class Engineering** | 6-Phase EOS lifecycle, multi-tiered maintainability matrix, and cognitive complexity ceilings (aliased with `/full-scale-mode`). | `check_source_line_limits.py` | Strict 500-line physical ceiling; `<=40` lines/func; `<=3` nesting levels. |
| `/code-archaeology` | **Code Archaeology (`/how`, `/why`)** | Traces runtime execution, ownership, blast radius, and `git log`/ADR load-bearing invariants before editing. | `—` | Subsystem Brief required before unfamiliar edits. |
| `/architect` | **Interface-First Architect** | Locks discriminated unions, branded IDs, schemas, UI skeleton, and `<500`-line file boundaries before bodies. | `—` | Make illegal states unrepresentable; shape before implementation. |
| `/arena` | **Parallel Candidate Arena** | Generates 2–3 orthogonal candidate prototypes, scores on weighted rubric, grafts winning traits cleanly. | `—` | Single clean base; zero Frankenstein bloat. |
| `/prompt-polish` | **Prompt Refinement (PPE)** | 5-phase Prompt Polishing Engine transforming raw requests into token-efficient specifications. | `polish_prompt.py` | Token compression and explicit acceptance criteria. |
| `/research` | **Autonomous Research & Fallbacks** | Autonomous fallback engine evaluating production alternatives when libraries fail or deprecate. | `research_alternatives.py` | P.A.T.H.S. trade-off evaluation & minimal POC validation. |
| `/continuous-learning` | **Conversational Learning (CLP)** | Persists project invariants and user corrections to `.agents/learned_conventions.md`. | `record_learning.py` | Immediate recording of corrections; zero repeated mistakes. |
| `/project-skills` | **Autonomous Project Skill Minting** | Skill Synthesis Protocol (SSP) minting repo-specific skills in `.agents/skills/`. | `synthesize_project_skill.py` | Validates YAML frontmatter, verification scripts, 500-line ceiling. |
| `/antigravity-automation` | **Antigravity Automation** | Scheduled background sidecars (`sidecar.json`), in-session timers, lifecycle hooks (`hooks.json`). | `generate_sidecar_automation.py` & `verify_antigravity_hooks.py` | Mandatory `CRON_TZ` naming, zero busy-wait loops, pre-tool safety gates. |

### Category 2: AI, Computer Vision, VLM & Local LLM (5 Skills)

| Command | Skill Name | Core Capabilities & Focus | Standalone CLI Tool | Primary Guardrail |
| :--- | :--- | :--- | :--- | :--- |
| `/ai` | **AI & LLM Engineering** | Production `google-genai` SDK, structured JSON outputs (`response_schema`), defensive tool calling, RAG citations. | `calculate_token_budget.py` | Schema-enforced outputs; token context window limits. |
| `/local-llm` | **Local LLM & Edge Inference** | `llama.cpp`, `Ollama`, `MLX`, `vLLM`, `SGLang`, `WebLLM`, `Transformers.js`, `q8_0` KV-cache, GBNF grammars, `sqlite-vec`/`DuckDB`. | `verify_local_llm_hygiene.py` | Validated quantization (`Q4_K_M`+), `-ngl 999`, `num_ctx` KV guards, timeouts. |
| `/computer-vision` | **Computer Vision Engineering** | OpenCV, YOLO, ONNX Runtime, TensorRT, CoreML, MediaPipe, SAM2, ByteTrack, PaddleOCR/DocTR, WebGPU CV. | `verify_cv_hygiene.py` | `maxsize=2` bounded queues, `cap.release()`, EXIF transpose, explicit ORT providers. |
| `/vlm-multimodal` | **VLM & Multimodal AI** | `Qwen2.5-VL`, `Gemma 3`, `Llama-3.2-Vision`, `Florence-2`, `mlx-vlm`, `mmproj`, Gemini multimodal, ColPali RAG. | `verify_vlm_hygiene.py` | Visual token resize caps (`<=1280–1568px`), keyframe sampling, normalized `[0..1000]` schemas. |
| `/ai-integration` | **Cross-Project AI Gateway** | Provider-agnostic `ModelGateway` (Local <-> Cloud), `CV -> VLM -> LLM` cost cascade, SSE cancellation, privacy consent. | `verify_ai_integration.py` | Env-injected URLs, `AI_PRIVACY_MODE` cloud gate, mandatory `AbortController`. |

### Category 3: Frontend, Mobile, UI & Motion Craftsmanship (11 Skills)

| Command | Skill Name | Core Capabilities & Focus | Standalone CLI Tool | Primary Guardrail |
| :--- | :--- | :--- | :--- | :--- |
| `/anti-slop` | **Anti-AI-Slop Sanitizer** | Purges decorative badges, fake mock databases, neon gradients, obvious comments, and marketing copy. | `sanitize_ai_slop.py` | Zero `shields.io`, zero fake mock arrays, zero emojis in UI controls. |
| `/ui` | **UI Design Systems & Tokens** | Apple HIG, Cupertino blur materials, squircle smoothing, high-contrast neutral scales (zinc/slate), Lucide SVGs. | `verify_ui_tokens.py` | Zero raw emojis in buttons/headers; explicit button types. |
| `/web-ui` | **Modern Web Design Systems** | Component-Level Container Queries (`@container`), CSS View Transitions, OKLCH perceptual colors, fluid `clamp()`. | `verify_web_ui_hygiene.py` | Accessible `:focus-visible` rings, fluid typography bounds, non-linear timing. |
| `/mobile-ui` | **Native Mobile UI/UX** | iOS `AnyLayout`/`ViewThatFits`/`NavigationSplitView`, Android `WindowSizeClass`/`ListDetailPane`/foldables, RN/Flutter adaptive grids, springs, haptics. | `verify_mobile_ui_hygiene.py` | Active window bounds (`MOB-004`), `44pt`/`48dp` targets, `200%` text scaling, zero portrait locks. |
| `/frontend` | **Frontend Architecture** | Pure component isolation, React 19, Next.js App Router, Flutter, memory leak prevention. | `verify_frontend_architecture.py` | `AbortController` on async `useEffect`; error boundaries. |
| `/routing` | **File-Based Routing** | Next.js App Router, TanStack Router, Flutter declarative nested layouts, parallel/intercepting routes. | `verify_routing_architecture.py` | Strict layout boundaries, loading/error boundary pairs, typed search params. |
| `/state-management` | **Declarative State Machines** | TanStack Query v5 key factories, Zustand sliced stores, XState state machines, signals. | `verify_state_hygiene.py` | Centralized query key factories, immutable mutations, explicit transitions. |
| `/i18n` | **Internationalization (i18n)** | ICU MessageFormat, RTL bidirectional layout mirroring, locale-aware date/currency/number formatting. | `verify_i18n_hygiene.py` | Zero hardcoded strings in JSX/templates; symmetrical key sets across locales. |
| `/2d-mascot-motion` | **2D Mascots & Rive (`.riv`)** | Silhouette-first 2D character rigs, Rive `MascotSM` state machines, pointer gaze, Lottie, `<35`-node SVGs. | `verify_mascot_assets.py` | Zero emojis/raster cheats; `cleanup()` + `prefers-reduced-motion`. |
| `/brand-assets` | **Brand, Logos & Illustrations** | 4 Logo Stress Tests, Apple continuous squircles, Android `108dp/66dp` adaptive icons, editorial art, OG cards. | `generate_svg_squircle_kit.py` & `verify_brand_assets.py` | `<30` logo nodes; zero Corporate Memphis or base64 SVG bloat. |
| `/3d` | **3D WebGL & Product Showcase** | Three.js, React Three Fiber, PBR clearcoat shaders, Draco GLTF compression, 60fps budgets, context loss handling. | `verify_3d_performance.py` | DPR clamped to `<= 2.0`; Draco GLTF loader; WebGL disposal. |

### Category 4: Media, MCP, Backend, APIs & Local-First Data (9 Skills)

| Command | Skill Name | Core Capabilities & Focus | Standalone CLI Tool | Primary Guardrail |
| :--- | :--- | :--- | :--- | :--- |
| `/video-editing` | **Video & Kinetic Motion** | 17 Swiss/kinetic styles, BPM tempo grid locking, FreeType dynamic vector scaling, FFmpeg audio mastering. | `verify_video_spec.py` & `audio_silence_validator.py` | Zero scaling blur; `>= 0.85s` vocal silence cushion. |
| `/browser-media-wasm` | **Browser Media & WASM** | Canvas/`OffscreenCanvas`, WebAudio, PDF, QR, Web Worker offloading, deterministic `URL.revokeObjectURL`. | `verify_media_wasm_hygiene.py` | Zero ObjectURL/Worker/AudioContext leaks; magic-byte validation. |
| `/mcp-engineering` | **MCP Server & Tooling** | `stdio`/`SSE`/`Streamable HTTP` lifecycle, strict Zod tool schemas, `realpath` workspace path sandboxing. | `verify_mcp_hygiene.py` | Zero `path.join` traversal; `stderr`-only logs on `stdio`. |
| `/local-first-data` | **Local-First & Data Boundaries** | IndexedDB/OPFS/SQLite matrix, vendored public-data boundary, `PARTIAL`/`NEEDS_RESEARCH` anti-fabrication markers. | `verify_local_first_hygiene.py` | Zero direct raw generated-data imports in UI/routes. |
| `/backend` | **Backend Systems Engineering** | Clean architecture (Hexagonal), domain services, REST/gRPC contracts, idempotency. | `verify_api_contracts.py` | Strict runtime schema validation (Zod, Pydantic v2). |
| `/fullstack` | **Fullstack Anti-Mock Delivery** | Complete vertical slices from UI to database (PostgreSQL/SQLite) with zero mock arrays. | `verify_end_to_end_integration.py` | Anti-mock mandate: real persistence on every feature. |
| `/api-design` | **API Contract Design** | OpenAPI 3.1 specifications, RFC 7807 Problem Details error format, idempotency headers. | `validate_openapi_spec.py` | RFC 7807 error format; required 2xx/4xx/5xx responses. |
| `/database` | **Database & Datastores** | Zero-downtime migrations (expand/contract), SHA-256 single-slot backups, index optimization, ACID integrity. | `verify_database_hygiene.py` & `manage_deduplicated_backup.py` | Non-blocking index creation; pre-deletion confirmation gate. |
| `/data-pipelines` | **Resilient Data Pipelines & ETL** | Streaming batch ingestion with backpressure, DuckDB local OLAP analytics, dead-letter queue (DLQ) retries. | `verify_pipeline_integrity.py` | Backpressure flow control, DLQ error isolation, idempotent ETL. |

### Category 5: Cloud, Serverless & DevOps Infrastructure (5 Skills)

| Command | Skill Name | Core Capabilities & Focus | Standalone CLI Tool | Primary Guardrail |
| :--- | :--- | :--- | :--- | :--- |
| `/devops` | **Cloud & Container DevOps** | Hardened multi-stage Dockerfiles (`USER 10001`), docker-compose, CI/CD pipelines. | `verify_container_security.py` | Non-root containers only; health checks on services. |
| `/gcp` | **Google Cloud Platform** | Cloud Run, Pub/Sub, Secret Manager, Cloud SQL IAM proxy, Workload Identity federation. | `verify_gcp_hygiene.py` | Zero committed SA keys, explicit timeouts, non-root Cloud Run. |
| `/aws` | **Amazon Web Services** | AWS Lambda, S3 security policies, DynamoDB single-table design, EventBridge, IAM least privilege. | `verify_aws_hygiene.py` | S3 Block Public Access, KMS keys, zero wildcard IAM (`"Action": "*"`). |
| `/firebase` | **Firebase Serverless & Realtime** | Cloud Firestore, Firebase Auth, Security Rules v2, Firebase Storage, Cloud Functions. | `verify_firebase_rules.py` | Granular Firestore security rules v2; zero unrestricted reads/writes. |
| `/supabase` | **Supabase Fullstack** | Postgres Row-Level Security (RLS), Supabase Auth, Edge Functions, pgvector semantic search. | `verify_supabase_rls.py` | Mandatory RLS enabled on all public tables; tenant scoping. |

### Category 6: Testing, A/B Experimentation, Security, QA & Release (10 Skills)

| Command | Skill Name | Core Capabilities & Focus | Standalone CLI Tool | Primary Guardrail |
| :--- | :--- | :--- | :--- | :--- |
| `/testing` | **TDD, E2E & A/B Testing** | TDD red-green-refactor, Vitest/Playwright accessible locators, MSW contracts, **A/B hash bucketing, SRM & z-test gates**. | `verify_testing_hygiene.py` & `verify_ab_experiment.py` | ARIA locators only, zero `sleep()`, deterministic SHA-256 bucketing, `SRM p >= 0.001`. |
| `/qa` | **Two-Tier Quality Assurance** | Full UI/Frontend QA (375–1920px, WCAG) & Full App QA (state, timeouts, A/B SSR parity, Master Error Catalog). | `verify_responsiveness_and_qa.py` & `verify_app_functionality.py` | Min `44x44pt` touch targets, `3s/15s` timeouts, zero mocks. |
| `/interrogate` | **Adversarial Review (`/unslop`)** | 5-lens pre-ship hostile review (Correctness, Security, Concurrency, Perf, Diff Unslop) & comment scrubbing. | `sanitize_ai_slop.py` | Zero silent catches, leaks, or speculative wrappers. |
| `/prove-it-works` | **Runtime Proof Gate (`/prove`)** | Bans `"it compiles"` completions; repro-first bug rule; `Explain the Number` benchmarks; Docs Impact gate. | `log_decision_trail.py` | Real artifact execution + honest unverified disclosure. |
| `/security` | **Security Hardening** | OWASP Top 10, zero silent catches, RFC 7807, token family rotation, DDoS rate limits, post-DNS SSRF defense. | `audit_security_hygiene.py` | Parameterized queries only; zero committed secrets; zero silent catches. |
| `/performance` | **Performance & Web Vitals** | Core Web Vitals (`LCP < 2.5s`, `CLS < 0.1`, `INP < 200ms`), N+1 query elimination, bundle budgets. | `audit_performance_budgets.py` | Zero N+1 query cascades; explicit image dimensions. |
| `/observability` | **Distributed Telemetry** | OpenTelemetry distributed tracing, structured JSON logs with correlation IDs, health/ready probes. | `verify_telemetry_standards.py` | Mandatory correlation IDs (`trace_id`); `/healthz` endpoints. |
| `/production-etiquette` | **Production Etiquette** | Secret hygiene (`.env.example`), resilient network client (`3s/15s` timeouts, jittered retry). | `scaffold_project_hygiene.py` | Mandatory `.env.example` and timeout configs. |
| `/refactor` | **Safe Refactoring** | Strangler Fig pattern, characterization testing, decomposing god files approaching 500 lines. | `detect_refactor_opportunities.py` | Proactive decomposition when files reach 350–400 lines. |
| `/git-workflow` | **Git Delivery & PR Engine** | Conventional Commits (Title + Description), `1,000`-line budget, remote branch push, GitHub PR authoring. | `analyze_git_commit_chunks.py` & `verify_git_delivery_etiquette.py` | Mandatory Title + Description body; always push & open PR. |

---

## Anti-AI-Slop Craftsmanship, Authentic Art Movements & Universal Mobile Motion

SkillBuilder rejects generic AI "vibe coding" (purple hero gradients, nested card-soup, floaty 3s fades, and blurry raster logo blobs) in favor of mathematical vectors, physical materials, authentic design movements, kinetic variable typography, and universal multi-platform spring physics:

```mermaid
flowchart TD
    subgraph AntiSlop["1. Anti-AI-Slop & Brand Craftsmanship (/anti-slop)"]
        A["The 4 Logo Stress Tests: Silhouette (Pure B&W), 16px Favicon, 5s Memory Sketch, Vector Cleanliness"]
        B["60-30-10 Spatial Color Architecture & OKLCH Perceptual Lightness"]
        C["Dynamic Optical Tracking Curves (-0.035em Headings, +0.06em Captions)"]
        D["Tabular Numbers ('tnum' 1, 'zero' 1) for Telemetry Precision"]
    end
    subgraph Movements["2. Authentic Art Movements (/ui)"]
        M1["Industrial Tactical Functionalism: Dieter Rams / Teenage Engineering hardware rotary encoders"]
        M2["Swiss International Editorial: Josef Müller-Brockmann grid systems & clip-path typography"]
        M3["Japanese Wabi-Sabi: Asymmetric breathing room, sumi/washi organic tones, serene pacing"]
        M4["Technical CAD Architecture: Telemetry coordinate grids, hairline rulers, vector wireframes"]
    end
    subgraph Motion["3. Universal Motion Architecture (Web & Multi-Platform Mobile)"]
        E["Web: Framer Motion Zero-Re-Render Pipeline (useMotionValue + useTransform composite layers)"]
        F1["React Native: Reanimated 3 UI-Thread Worklets + Gesture Handler + Expo Haptics"]
        F2["iOS (SwiftUI): withAnimation(.spring) + UIImpactFeedbackGenerator + Canvas GPU"]
        F3["Android (Compose): Animatable spring + LocalHapticFeedback + Hardware Canvas"]
        F4["Flutter (Dart): AnimationController.unbounded + SpringSimulation + Impeller 120Hz"]
        G["Tactile Detent Haptics: Precise physical feedback on discrete rotary detent tick boundaries"]
    end
    subgraph WebGL3D["4. 3D WebGL Roadster Showcase (/3d)"]
        I["Three.js PBR MeshPhysicalMaterial (Clearcoat 1.0) & Studio 3-Point HDR Rig"]
        J["OrbitControls with Inertial Damping & Strict GPU Memory Disposal"]
    end
    AntiSlop --- Movements --- Motion --- WebGL3D
```

### Production Component Templates Catalog

| Component Template | Platform / Ecosystem | Design Movement / Physics | Key Capabilities |
| :--- | :--- | :--- | :--- |
| **`MachinedTitaniumStrip.tsx`** | Web (React) | Studio Anodized Hardware | Anodized titanium chassis, knurled fader, 16-seg LED meter, zero-dep Web Audio clicks. |
| **`SpatialCommandPalette.tsx`** | Web (React) | Apple / Linear Spatial UX | Cupertino acrylic refraction, physical 3D keycaps, spring `layoutId` active pill. |
| **`IndustrialTactileEncoder.native.tsx`** | Mobile (React Native) | Industrial Tactical (Reanimated 3) | 120Hz UI-thread worklets, Expo Haptics detents, SVG oscilloscope, tabular numerals. |
| **`IndustrialTactileEncoder.swift`** | Mobile (iOS SwiftUI) | Industrial Tactical (CoreHaptics) | Native SwiftUI drag gesture, `withAnimation(.spring)`, rigid haptics, Canvas waveform. |
| **`IndustrialTactileEncoder.kt`** | Mobile (Android Compose) | Industrial Tactical (Jetpack Compose) | Compose pointerInput, `Animatable` spring, LocalHapticFeedback, Canvas oscilloscope. |
| **`IndustrialTactileEncoder.dart`** | Mobile (Flutter) | Industrial Tactical (Impeller 120Hz) | Unbounded spring dial, `selectionClick()` detent haptics, CustomPainter waveform. |
| **`IndustrialTactileEncoder.tsx`** | Web (React) | Industrial Tactical (Teenage Eng) | Draggable rotary knob, spring detents, live SVG oscilloscope, tabular Hz readout. |
| **`KineticTextReveal.tsx`** | Web (React) | Swiss International Editorial | Staggered clip-path headline reveal, variable-weight hover interpolation (`wght`/`wdth`). |
| **`MagneticSpatialCard.tsx`** | Web (React) | Spatial 3D / Perspective | Spring-driven tilt, dynamic specular glare tracking, elevated 3D depth layer. |
| **`AppleGlassCard.tsx`** | Web (React) | Cupertino Acrylic Glass | Multi-layer backdrop blur (24px), specular top-edge highlight, continuous squircle. |
| **`SpatialControlCenter.tsx`** | Web (React) | Apple Spatial Control | Translucent control widget, tactile toggles, continuous range sliders. |
| **`TactileSpringButton.tsx`** | Web (React) | Apple Mass-Spring-Damper | Snappy micro-interaction button with 44x44px accessible touch target. |
| **`CraftedAppLogo.svg` / `.tsx`** | Web / Vector | Mathematical Brand System | Passes all 4 Logo Stress Tests with material and monochrome silhouette variants. |
| **`ThreeRoadsterShowcase.tsx`** | Web (Three.js) | Interactive 3D WebGL | PBR dual-coat automotive paint, 60fps budget, Draco GLTF loader, HDR lighting. |

- **Automated Validation Gates**: Checked via `sanitize_ai_slop.py`, `verify_ui_tokens.py`, `verify_frontend_quality.py`, `check_source_line_limits.py`, and `verify_3d_performance.py`.

