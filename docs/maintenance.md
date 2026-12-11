# Workspace, Learning, Verification and Repository Layout

[Back to the README](../README.md)

## Developer Workspace (`workspace/`)

A dedicated configuration and tooling hub:
- **[`profile.json`](../workspace/profile.json)**: Developer metadata, preferred stacks (React 19, Next.js, Tailwind v4, Flutter, Node.js, FastAPI, Go, PostgreSQL, Cloud SQL, GCP, Gemini 2.5), and token budget preferences.
- **[`pairing_manifesto.md`](../workspace/pairing_manifesto.md)**: The 8 non-negotiable tenets of pair-programming.
- **[`prompt_templates/`](../workspace/prompt_templates/)**: High-density prompt templates for specifications and bug reproductions.

---

## Continuous Conversational Learning (CLP)

Agents absorb developer corrections and persist them to disk:
```bash
# Record an architectural invariant
python3 skills/continuous-learning/scripts/record_learning.py \
  --category ARCH --text "Use native fetch over axios in all new backend services"

# List all recorded invariants
python3 skills/continuous-learning/scripts/record_learning.py --list
```

---

## Automated Verification Suites (59 Suites)

SkillBuilder includes a master test runner executing 59 independent verification suites:

```bash
./scripts/verify_all_skills.sh
```

All 59 suites run and pass in under 3 seconds, including suites `49–59` covering `/skillbuilder` dynamic routing & combo presets, `2d-mascot-motion`, `brand-assets`, `mcp-engineering`, `browser-media-wasm`, `local-first-data`, `computer-vision`, `vlm-multimodal`, `ai-integration`, `testing` (A/B bucketing & SRM statistical gate), and `skill_linter.py --all --strict-depth --benchmark`:
1. **500-Line Source File Policy**: Verifies all source files adhere to the 500-line ceiling.
2. **World-Class Engineering Unit Tests**: Validates line-checking and EOS extraction logic.
3. **Anti-AI-Slop Tests**: Validates badge, mock array, and obvious comment sanitization.
4. **Autonomous Research Tests**: Validates package alternative recommendation engine.
5. **Responsiveness QA Tests**: Validates viewport matrix, fixed-width traps, and touch targets.
6. **List-an-Error QA Tests**: Validates Master Error Catalog lookup and classification.
7. **UI Design Tokens Tests**: Validates vector icons, raw emoji bans, and token scales.
8. **UI Frontend Quality Tests**: Validates accessibility and anti-vibe-coding rules.
9. **Frontend Architecture Tests**: Validates lifecycle memory safety and AbortController signals.
10. **Security Defense Tests**: Validates SQL injection defense and secret leak detection.
11. **Fullstack Anti-Mock Tests**: Validates real persistence and boundary schema validation.
12. **Performance & Web Vitals Tests**: Validates N+1 query cascades and CLS image dimensions.
13. **API Design OpenAPI Tests**: Validates OpenAPI 3.1 contracts and status code definitions.
14. **Observability Telemetry Tests**: Validates structured logging and healthcheck endpoints.
15. **Safe Refactoring Tests**: Validates detection of oversized files and deep nesting.
16. **Git Workflow Commit Chunking Tests**: Validates the 1,000-line commit chunk budget.
17. **Continuous Learning Tests**: Validates convention persistence and deduplication.
18. **Backend API Contract Tests**: Validates route contracts and schema validation.
19. **Database Hygiene Tests**: Validates migration safety and non-blocking indexing.
20. **Container DevOps Security Tests**: Validates non-root user and multi-stage container rules.
21. **AI Token Budget Tests**: Validates token calculation and context window budgeting.
22. **Prompt Polish Tests**: Validates intent extraction and filler stripping.
23. **Prompt Polish Learning Tests**: Validates convention indexing.
24. **Production Etiquette Hygiene Tests**: Validates `.env.example`, `.gitignore`, and scaffolding.
25. **Production Etiquette Git Chunk Tests**: Validates git diff partitioning.
26. **Multi-Platform Exporter Tests**: Validates Cursor, Claude, Codex, Windsurf, and Cline rule exports.
27. **Security RFC 7807 Problem Details Tests**: Validates error sanitization and correlation IDs.
28. **Security Auth Rotation & DDoS Tests**: Validates token rotation and rate limiters.
29. **Security SSRF Post-DNS Defense Tests**: Validates IP parsing and cloud metadata blocks.
30. **Git Delivery Etiquette & PR Tests**: Validates commit description bodies and push mandates.
31. **Full-Scale Orchestration & ASR Resonance Tests**: Validates 51-skill catalogue and dynamic resonance.
32. **Google Cloud Platform (GCP) Tests**: Validates Cloud Run timeouts, non-root, and IAM proxies.
33. **Amazon Web Services (AWS) Tests**: Validates S3 public blocks, KMS encryption, and IAM wildcards.
34. **Firebase Serverless & Rules Tests**: Validates version 2 rules and unrestricted read/write bans.
35. **Supabase Postgres RLS Tests**: Validates table RLS enforcement and tenant isolation.
36. **Routing & Deep URL Layout Tests**: Validates route boundaries, layouts, and typed params.
37. **Declarative State Hygiene Tests**: Validates TanStack Query key factories and store immutability.
38. **Autonomous Project Skill Minting Tests**: Validates Skill Synthesis Protocol frontmatter and tools.
39. **Testing & TDD Automation Tests**: Validates semantic ARIA queries and MSW network mocking.
40. **i18n & Resilient Pipeline Integrity Tests**: Validates ICU MessageFormat and backpressure flow control.
41. **Mobile UI Native Craftsmanship Tests**: Validates touch target ergonomics, spring kinematics, and safe area insets.
42. **Web UI Container Queries & Fluid Styling Tests**: Validates @container queries, OKLCH colors, fluid clamp() typography, and accessible focus rings.
43. **Local LLM Quantized Inference & Hybrid Routing Tests**: Validates GGUF quantization profiles (Q4_K_M+), MLX acceleration, and GBNF grammars.
44. **Deduplicated Single-Slot Backups & Sensitive Deletion Guardrail Tests**: Validates SHA-256 content-hashed single-slot backups (`manage_deduplicated_backup.py`), multi-agent manifest deduplication, and mandatory pre-deletion user confirmation gates.
45. **Antigravity Automation & Scheduled Execution Tests**: Validates scheduled sidecar generation, cron expression parsing, timezone validation, and hooks schema auditing.
46. **SkillBuilder Quality & Token Efficiency Linter Tests**: Validates YAML frontmatter, link integrity, file line ceilings, anti-slop rules, and progressive disclosure token savings.
47. **Orchestration Memory Subsystem Tests**: Validates session initialization, lifecycle state transitions, milestone progress tracking, and checkpoint persistence (`manage_orchestration_memory.py`).
48. **Orchestration Evaluation Harness & Self-Healing Loop Tests**: Validates 5-tier evaluation suites, failure diagnostics, regression checks, and bounded loop convergence (`orchestration_harness.py`).
49–54. **SkillBuilder Router & Specialized Domain Suites**: Validates `route_task.py` + TSV decision trails, `2d-mascot-motion` (`.riv`/SVG), `brand-assets` squircles, `mcp-engineering` `realpath` sandboxing, `browser-media-wasm` ObjectURL/Worker cleanup, and `local-first-data` public/private boundaries.
55. **Computer Vision Hygiene Tests**: Validates `maxsize=2` frame queues, `VideoCapture` release, EXIF normalization, headless checks, and ONNX providers (`verify_cv_hygiene.py`).
56. **VLM & Multimodal Token Budgeting Tests**: Validates image downscaling before base64, video keyframe sampling, schema grounding, and timeouts (`verify_vlm_hygiene.py`).
57. **Universal AI Integration Gateway Tests**: Validates env-driven provider config, `AI_PRIVACY_MODE` consent gates, and `AbortController` stream cleanup (`verify_ai_integration.py`).
58. **A/B Testing, SRM & Statistical Verification Tests**: Validates deterministic SHA-256 bucketing, guardrail enforcement, Sample Ratio Mismatch (`SRM`), and two-proportion z-tests (`verify_ab_experiment.py`).
59. **Full Ecosystem Strict Depth & Token Efficiency Lint**: Audits all **51 skills** (`skill_linter.py --all --strict-depth --benchmark`) verifying `61.3%` progressive-disclosure context reduction.

---

## Repository Architecture

```text
SkillBuilder/
├── plugin.json                                 # Antigravity plugin manifest (v4.1.0)
├── hooks.json                                  # Antigravity native lifecycle safety hooks
├── README.md                                   # Comprehensive documentation & slash command index
├── INTEGRATION_GUIDE.md                        # Step-by-step setup guide for Antigravity
├── AGENTS.md                                   # Root rules enforced on all projects
├── rules/
│   └── AGENTS.md                               # Plugin-level rules
├── workspace/                                  # Developer Workspace & Presets
├── skills/
│   ├── full-scale-mode/                        # Master 5-Stage Lifecycle, Orchestration Memory & Harness Loop
│   ├── antigravity-automation/                 # Scheduled sidecars, in-session timers & lifecycle hooks
│   ├── world-class-engineering/                # Master EOS & 500-line ceiling (aliased)
│   ├── anti-slop/                              # Anti-AI-slop & clean craftsmanship
│   ├── research/                               # Autonomous research & alternative fallbacks
│   ├── qa/                                     # Two-Tier QA (Full UI & Full App Functionality)
│   ├── ui/                                     # Design tokens, neutral scales & Lucide icons
│   ├── mobile-ui/                              # iOS/Android responsive layouts (SizeClass, WindowSizeClass, foldables), springs & haptics
│   ├── web-ui/                                 # Container queries (@container), CSS View Transitions & OKLCH
│   ├── 3d/                                     # Three.js, React Three Fiber, PBR shaders & Draco compression
│   ├── frontend/                               # React 19, Next.js, Flutter & effect cleanup
│   ├── backend/                                # Clean architecture & Zod/Pydantic validation
│   ├── security/                               # OWASP Top 10, RFC 7807, auth rotation, DDoS & SSRF
│   ├── fullstack/                              # Anti-mock vertical slices & real persistence
│   ├── database/                               # Zero-downtime migrations, SHA-256 single-slot backups & deletion gate
│   ├── devops/                                 # Multi-stage non-root containers & CI/CD
│   ├── ai/                                     # Gemini SDK, structured JSON & token budgets
│   ├── local-llm/                              # Quantized inference (GGUF), MLX, vLLM/SGLang, WebLLM, GBNF & KV-cache
│   ├── computer-vision/                        # OpenCV, YOLO, ONNX, TensorRT, CoreML, SAM2, ByteTrack & OCR
│   ├── vlm-multimodal/                         # Qwen2.5-VL, Gemma 3, Florence-2, Gemini multimodal & visual token caps
│   ├── ai-integration/                         # Cross-project ModelGateway, CV->VLM->LLM cascade & privacy gates
│   ├── prompt-polish/                          # Prompt Polishing Engine (PPE)
│   ├── production-etiquette/                   # Resilient network clients & secret hygiene
│   ├── performance/                            # Core Web Vitals & N+1 query elimination
│   ├── api-design/                             # OpenAPI 3.1 & RFC 7807 Problem Details
│   ├── observability/                          # OpenTelemetry tracing & structured JSON logs
│   ├── continuous-learning/                    # Persistent conventions (CLP)
│   ├── refactor/                               # Safe debt remediation & file decomposition
│   ├── git-workflow/                           # Atomic commit chunking (<1k lines) & releases
│   ├── routing/                                # File-based routing, nested layouts & search params
│   ├── gcp/                                    # Google Cloud Platform, Cloud Run & deletion protection
│   ├── aws/                                    # Amazon Web Services, Lambda, S3 & RemovalPolicy.RETAIN
│   ├── firebase/                               # Firebase Firestore security rules, single-slot exports & soft-deletes
│   ├── supabase/                               # Supabase Postgres RLS, pre-migration snapshots & pgvector
│   ├── project-skills/                         # Autonomous Project Skill Minting (SSP)
│   ├── state-management/                       # TanStack Query factories, Zustand & XState
│   ├── testing/                                # TDD red-green cycles, Vitest, Playwright, MSW & A/B testing (SRM)
│   ├── i18n/                                   # Internationalization, ICU formats & RTL layouts
│   └── data-pipelines/                         # Resilient ETL, backpressure & DuckDB analytics
└── scripts/
    ├── hooks/                                  # Pre/Post-tool safety & line guard hook scripts
    ├── skill_linter.py                         # Quality, link integrity & token budget linter
    ├── install.sh                              # Universal multi-platform installer
    ├── export_multiplatform.py                 # Multi-platform exporter (Cursor, Claude, Codex)
    └── verify_all_skills.sh                    # Master 59-suite verification test runner (51 skills)
```
