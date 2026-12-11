# SkillBuilder Expansion Plan

Plan for making each of the 51 skills more detailed and more instructive without making the suite slower, costlier or less accurate. Date of research: 11 December 2026. Suite version: 4.1.0.

How this was produced: a local audit of every `SKILL.md`, then seven parallel research passes (six by skill category, one on skill-authoring practice) using web search and primary documentation. The raw findings, with source URLs, are in [docs/expansion/research/](docs/expansion/research/). Claims the researchers could not source are marked `NEEDS_RESEARCH` there and are repeated in Section 9. Treat every dated fact below (versions, spec revisions, deprecation dates) as "reported by the research pass, with a source in the research file", and re-check it on the day a skill is edited.

## 1. Summary

1. The suite is broad but shallow in the places that matter most. The median `SKILL.md` is 108 lines. Twelve skills are 60 lines or fewer, including the process skills `arena`, `architect`, `interrogate` and `prove-it-works`.
2. Discovery is weak. 38 of 51 skills have no explicit "use when" wording, and none states when *not* to trigger. Descriptions decide whether a skill loads at all, so this is the cheapest and highest-impact fix.
3. Many skills carry stale or wrong content, mostly in standards-bound areas: Node 20 images, a deprecated Lambda runtime, RFC 7807 (replaced by RFC 9457), an out-of-date MCP spec, pre-iOS 26 UI guidance, OWASP Top 10 without naming an edition. Fixing these comes before adding anything.
4. More text is not automatically better. The one benchmark found (SkillsBench, arXiv 2602.12670) reports that curated skills raise the average pass rate by 16.6 points (abstract, checked on arxiv.org), and that focused skills with at most three modules outperform larger or exhaustive bundles. The research pass also reports figures from the paper body that I did not verify: "comprehensive" skills about 2.9 points below no skill, four or more skills only +5.9, software engineering the smallest gain (+4.5). So expansion must be targeted: depth goes in `references/` that load on demand, `SKILL.md` stays lean, and every expansion needs an eval that shows a gain.
5. Three skills (`world-class-engineering`, `full-scale-mode`, `skillbuilder`) cost about 12.7k tokens when active and duplicate the 51-skill catalogue. Trimming them saves roughly 6.5k tokens per use and is the largest token win available.

## 2. Evidence

### 2.1 Audit of the current suite

Generated from `skills/*/SKILL.md` on 11 Dec 2026. Totals: 75,616 tokens of `SKILL.md` text (about 1,480 per skill), 141 reference files.

| Measure | Count of 51 |
|---|---:|
| No explicit trigger wording ("use when") | 38 |
| No failure catalog or troubleshooting section | 34 |
| No checklist | 44 |
| No tests folder | 5 |
| 60 lines or fewer | 12 |
| One reference file or fewer | 10 |

Full per-skill table: [docs/expansion/audit-table.md](docs/expansion/audit-table.md).

### 2.2 Verified defects to fix first (Wave 0)

Each item was found by reading the file; the research file for the category has the source.

| Skill | Defect |
|---|---|
| devops, gcp | `node:20` base images; Node 20 reached end of life in March 2026. Templates use `:latest` and tag-pinned actions. gcp SIGTERM example force-exits at the same moment as SIGKILL. |
| aws | CDK sample uses `NODEJS_20_X` (deprecated). Timeout rule is 30 s in the gate text and 60 s in the verifier. S3 KMS rule contradicts the sample. |
| firebase | Transaction sample mixes client and Admin SDK signatures. The users read rule lets any signed-in user read every profile. |
| supabase | Uses legacy `anon`/`service_role` keys; current keys are `sb_publishable_` and `sb_secret_`. |
| api-design, backend | RFC 7807 cited; RFC 9457 obsoleted it. Backend duplicates api-design's status and error tables. |
| performance, qa | CLS threshold is 0.1 in one file and 0.05 in two others (0.1 is the published "good" value). qa has `file:///Users/...` links that only work on one machine. |
| production-etiquette | Read timeout 10-30 s, against 3 s / 15 s everywhere else. Near-duplicate branching reference with git-workflow. |
| testing | Description promises mutation testing and sequential A/B tests that the skill does not contain. |
| video-editing | HUD bracket draws a flat line instead of an L; FFmpeg pipe leaves stderr undrained (deadlock risk). |
| fullstack | Template swallows errors, against the suite's own rule. Possible Zod API drift (unconfirmed). |
| routing, mobile-ui, ui | `middleware.ts` shown where Next 16 uses `proxy.ts`; iOS 18/19 HIG where iOS 26 is current; Reanimated 3 where 4 is stable. |
| security | OWASP edition never named; Top 10:2025 adds Software Supply Chain Failures and Mishandling of Exceptional Conditions and folds SSRF into A01. Argon2id parameters below the OWASP minimum. SSRF reference is deny-list-first. |
| ai, vlm-multimodal, ai-integration | Old model names (Gemini 2.5, Qwen2.5, Llama 3.2, Gemma 3, YOLOv8). `ai` is Gemini-only. Token math presented as universal but is model-specific. |
| mcp-engineering | Still lists HTTP+SSE; the current spec (2026-07-28 per research) removes the initialize handshake and session header. |
| antigravity-automation | Sidecar path and `args` shape differ from current Antigravity docs (`NEEDS_RESEARCH` whether the old form still works). |
| Repo-wide | Counts drifted: "36 skills" vs 51; "18 playbooks" vs 21 on disk. |

## 3. Principles for expanding a skill

1. **Fix, then add.** Wave 0 corrects verified errors before any new content.
2. **Lean body, deep references.** Target `SKILL.md` at 120-250 lines and under 5,000 tokens; the spec limit is 500 lines. Procedures, tables and long examples live one level down in `references/`, each over 100 lines with a table of contents.
3. **One owner per rule.** Each rule is stated in exactly one skill and linked from others. Your global `CLAUDE.md` currently duplicates skill text; contradictions are resolved arbitrarily by the model.
4. **Hard rules first.** After context compaction only the first 5,000 tokens of a skill survive, so non-negotiables go at the top. Rules that must *always* hold belong in hooks, not prose.
5. **Explain why.** Each non-negotiable carries a one-line reason; vendor guidance recommends this, though no controlled study isolates its effect.
6. **Evidence gate.** A skill is only expanded when an eval set exists first, and the expansion ships only if with-skill beats without-skill on it.
7. **Date everything fast-moving.** Standards-bound skills get a `Verified against docs on <date>` line and a source list.

### 3.1 Standard expanded-skill template

Section order (from the authoring research):

1. Frontmatter: `name`, `description` (what, "Use when ...", 3-6 user phrasings, "Not for X, use Y"; 250-450 characters, third person, no ALL-CAPS urgency).
2. One-paragraph purpose.
3. Non-negotiables, each with a reason.
4. When to use and when not to.
5. Checklist workflow (numbered steps).
6. Two or three short worked examples (one input, one output).
7. Pitfalls as failure signature, cause, fix.
8. Verification: commands or checks that prove the skill was followed.
9. Reference map (what each `references/` file answers).
10. Superseded patterns, collapsed.

Metadata in the spec-safe `metadata` map: `version`, `owner`, `last_reviewed`, `tracks` (what it depends on). Fast-moving skills are reviewed every 90 days.

### 3.2 Description pattern

Before (`interrogate`): "Adversarial pre-ship code review and surgical diff unslop protocol."
After (shape): "Reviews a finished diff for correctness, security, concurrency and bloat before commit. Use when the user says 'review this', 'is this ready to ship', 'check my diff' or before opening a PR. Not for writing new code (use the relevant domain skill) or for reviewing a PR on GitHub comments."

Four full rewrites are in [research/authoring.md](docs/expansion/research/authoring.md). The 51 descriptions total 9,670 characters, so there is room, but the cap of 300-450 each keeps the shared listing small.

## 4. Cross-cutting workstreams

| ID | Workstream | Output | Why |
|---|---|---|---|
| X1 | Rewrite all 51 descriptions with trigger and exclusion wording | One PR | Discovery; cheapest fix; 38 skills lack triggers |
| X2 | De-duplicate the orchestrators: one owner for lifecycle (`full-scale-mode`), one for quality bar (`world-class-engineering`); generate the 51-skill catalogue from frontmatter | Each under 150 lines | Saves about 6.5k tokens; removes ambiguity |
| X3 | Platform status table (`references/platform-status.md`: feature, status, date checked, source, fallback) and a version-detect step in each framework skill | One shared file plus links | Stops silent staleness |
| X4 | Failure catalog and checklist in every skill that lacks them (34 and 44 skills) | Pitfalls section, 5 entries each | Makes skills instructive, not just prescriptive |
| X5 | Spec pins: RFC 9457, OpenAPI, MCP, OWASP 2025, WCAG 2.2, Node LTS, one sweep each | Single-source tables in the owning skill | Consistency (api-design owns errors and status codes; security owns OWASP mapping) |
| X6 | Eval harness: trigger sets and output cases per skill | `evals/<skill>/` | Evidence gate |
| X7 | CI gates (Section 7) | GitHub Actions workflow | Prevents drift |
| X8 | Prompt-injection and untrusted-input rules written once and linked from `ai`, `ai-integration`, `mcp-engineering`, `research` | One reference | Avoid five divergent copies |
| X9 | Executable helpers instead of regex-only linters: calculators and tests (e.g. `vram_budget.py`, `onnx_parity.py`, `vlm_box_convert.py`) | Scripts with tests | Skills become verifiable |
| X10 | Reconcile `worker.md` rule with current Claude Code behaviour: subagents already receive `CLAUDE.md` and can preload skills, so the line-1 rule may be partly redundant | Decision in Section 9 | Less ceremony |

## 5. Roadmap

Each wave ends with the acceptance checks in Section 6. Token budget: total `SKILL.md` text should not rise above about 75k tokens (today 75.6k) even after additions, because trims in the orchestrators and large UI skills pay for new content.

| Wave | Scope | Contents | Rough size |
|---|---|---|---|
| 0 | Hygiene | Section 2.2 fixes, X1 descriptions, X7 CI gates, X6 harness skeleton, count drift | About 1 week |
| 1 | Routing and process | skillbuilder, full-scale-mode, world-class-engineering, prove-it-works, interrogate, architect, arena, code-archaeology, research, continuous-learning | About 2 weeks |
| 2 | Quality gates | testing, security, qa, observability, performance, production-etiquette, refactor, git-workflow | About 2 weeks |
| 3 | Standards-bound domains | mcp-engineering, api-design, backend, database, local-first-data, browser-media-wasm, data-pipelines, ai, local-llm, vlm-multimodal, computer-vision, ai-integration, devops, gcp, aws, firebase, supabase | About 4 weeks |
| 4 | UI, media and remaining | anti-slop, ui, web-ui, mobile-ui, frontend, routing, state-management, i18n, 2d-mascot-motion, brand-assets, 3d, video-editing, fullstack, project-skills, prompt-polish, antigravity-automation | About 3 weeks |

Order rationale: the router and process skills load most often, so fixes there compound across every other skill; quality-gate skills are used daily; domain skills then follow by staleness risk.

## 6. Acceptance criteria

Per skill (proposed targets, to be tuned after the first wave):

- Description 250-450 characters, contains "Use when" and "Not for".
- `SKILL.md` 120-250 lines, under 5,000 tokens; links one level deep.
- Failure catalog and checklist present; at least one worked example.
- Eval set: about 20 trigger queries (8-10 should trigger, 8-10 near-misses), three runs each, with a train/validation split; at least three output cases. Target: near-miss false triggers kept low and no regression versus the previous version.
- With-skill result is not worse than without-skill on the output cases. If it is, do not ship the expansion.
- All referenced commands run; scripts have tests.

Per wave: `scripts/verify_all_skills.sh` passes, `claude plugin validate .` passes (it currently reports one expected warning about the root `CLAUDE.md`, so `--strict` would fail until that file moves), total token count within budget.

Metrics to track: trigger precision and recall, tokens per activation, with/without delta, linter and suite pass rate, review rework on pilot repositories.

## 7. CI gates

Free, on every pull request: `claude plugin validate .` (use `--profile directory` once a license and icon exist); frontmatter and description lint (length, "Use when", "Not for"); line and token budgets; link check and orphan-reference check; duplicate-rule check across skills; freshness check (`last_reviewed` older than 90 days for fast-moving skills); evals present for changed skills; the existing 59 verification suites; hook unit tests.

Paid, nightly: pinned-model eval run; trigger sweep; with/without delta; cross-model run; token regression. `claude plugin eval` (runs each case three times with and without the plugin) is documented as early access, so confirm it works on your account before building on it.

## 8. Per-skill backlog

Priority is impact times effort (H, M). "Adds" lists the main new material; the research file for the category has the full list, anti-patterns, verification commands, trigger prompts and sources.

### 8.1 Core routing and meta-engineering (research/cat1-core-routing.md)

| Skill | Pri | Main gap | Planned additions | Wave |
|---|---|---|---|---|
| skillbuilder | H | Jargon description with no user-language triggers; counts drifted; always-on ceremony | Trigger description; effort scaling (small change skips the lifecycle); trim to under 150 lines; generated catalogue | 1 |
| full-scale-mode | H | 4.4k tokens per activation; duplicated catalogue; over-review risk | "Use when / do not use" gate (multi-module work only); durable-state pattern; cut about 40% | 1 |
| world-class-engineering | H | Near-identical to full-scale-mode (5.9k tokens) | Single owner: quality bar, review, verification; move templates to references | 1 |
| code-archaeology | M | Thin git tooling | Pass 0 scope and question; `git log -L`, `-G`, `--follow`, `blame -w -C`; time-box; subsystem brief template | 1 |
| architect | M | No rule for when to skip; no scaling | Triggers; size gate; worked type-first example; decision record template | 1 |
| arena | M | Cost not weighed (multi-agent runs cost several times a chat) | Budget rule; trigger limited to irreversible or high-blast-radius designs; scoring rubric template | 1 |
| prompt-polish | M | No before/after example | Three worked input/output pairs; trigger on vague or subagent-bound requests | 4 |
| research | H | Unsourced "10x faster" claims; dubious row grouping; no research method | Dated evidence table; claim ledger; source hierarchy; stop rules; contradiction handling | 1 |
| continuous-learning | H | `.agents/learned_conventions.md` is never guaranteed to load; no supersede, expiry or provenance | `@` import from `CLAUDE.md`/`AGENTS.md`; entry schema (date, source, supersedes, expiry); note that hooks enforce, notes advise | 1 |
| project-skills | M | Records discoverable facts that waste tokens | "Only context Claude lacks" rule; triggers for repeated-repo onboarding; synthesis checklist | 4 |
| antigravity-automation | H | Sidecar path and `args` shape differ from current docs | "Verified on <date>" line; environment check step; split Antigravity content out of the Claude plugin path | 4 |

### 8.2 AI, vision and local LLM (research/cat2-ai-vision.md)

| Skill | Pri | Main gap | Planned additions | Wave |
|---|---|---|---|---|
| ai | H | Gemini-only; stale model ids | Provider decision table including Claude structured outputs and strict tool use; tool-loop safety; RAG evaluation with a golden set; model-id registry with `verified_on` and a lint | 3 |
| local-llm | H | VRAM formula omits the KV-cache term; no runtime recipes | `vram_budget.py`; GQA and MoE notes; flag recipes per runtime; benchmark procedure; local server security | 3 |
| computer-vision | M | No export, parity or evaluation procedure; no model-selection rule | `onnx_parity.py`, `letterbox_roundtrip_test.py`; export checklist; model-choice table with licences | 3 |
| vlm-multimodal | H | Token math and box conventions are model-specific but written as universal | Per-model token and coordinate references; `vlm_box_convert.py`; dated provider table | 3 |
| ai-integration | M | "Swap providers with zero edits" ignores capability differences | Capability negotiation (`supports_schema`, `supports_vision`, ...); resilience; per-request consent log; provider contract test | 3 |

### 8.3 Frontend, mobile, UI and motion (research/cat3-frontend-ui.md)

| Skill | Pri | Main gap | Planned additions | Wave |
|---|---|---|---|---|
| anti-slop | H | Ban-lists get replaced by the next default; large (2.7k tokens) | Direction-first procedure and scored rubric; router table to sibling skills; trim to about 90 lines | 4 |
| ui | H | No token architecture; pre-iOS 26 guidance; large (2.9k tokens) | Primitive, semantic, component tokens; dark, light, contrast and density strategy; trim to about 110 lines | 4 |
| web-ui | H | Container-query detail missing | Decision table (media vs container vs style query vs `clamp()`); `cqi` units; support notes | 4 |
| mobile-ui | H | iOS 18/19 wording; breakpoint table stops at Expanded; Reanimated 3 | iOS 26 and Liquid Glass; Large and Extra-large classes (thresholds to verify); Reanimated 4; "never branch on device model" rule | 4 |
| frontend | H | No React 19.2 or Next 16; header claims Flutter, body has none | Version gate step; React 19.2 features; Flutter pointer or removal | 4 |
| routing | M | `middleware.ts` shown; Next 16 uses `proxy.ts` | Router selector table; proxy rename; parallel and intercepting route examples | 4 |
| state-management | H | No decision tree; Zustand v5 and XState v5 APIs missing | Remote vs client vs URL vs form state tree; `useShallow`; `setup()` | 4 |
| i18n | M | MessageFormat 2 stable in CLDR 47 not covered | "Never do" list (concatenation, `n === 1` plurals, locale-less formatting); MF2 section | 4 |
| 2d-mascot-motion | M | Rive docs now favour `react-webgl2` and data binding | Rive vs dotLottie vs SVG decision table; ViewModels; reduced-motion gate | 4 |
| brand-assets | M | No Android `monochrome` layer or iOS 26 Icon Composer | New rows and templates; single owner for logo stress tests (duplicated in three places) | 4 |
| 3d | M | No version gate | Three.js and R3F version detection; WebGL default, WebGPU behind opt-in; context-loss handling | 4 |

### 8.4 Media, MCP, backend and data (research/cat4-backend-data.md)

| Skill | Pri | Main gap | Planned additions | Wave |
|---|---|---|---|---|
| video-editing | M | No renderer decision tree; bracket and stderr bugs; no faststart, colour tagging or loudness guidance | "Pick the renderer" table; delivery checklist; `-movflags +faststart`, bt709, EBU R128 | 4 |
| browser-media-wasm | H | Reference is 30 lines; no WebCodecs, `VideoFrame.close()`, cross-origin isolation | "Pick the engine" table; WebCodecs and worker patterns; stream to OPFS | 3 |
| mcp-engineering | H | Most stale in the suite: SSE, handshake, auth | Transport choice rule; auth and Origin validation; `server/discover`; multi-round-trip requests; spec pin | 3 |
| local-first-data | H | No sync section or durability rules | Payload-to-store decision flow; `persist()` and `estimate()`; Safari eviction; SQLite WAL version gate; VFS choice | 3 |
| backend | M | Duplicates api-design tables | Slim to about 100 lines and link to api-design | 3 |
| fullstack | M | Template swallows errors; no tests or frontend half | Slice definition of done; error-handling fix; test and UI halves | 4 |
| api-design | H | RFC 7807; OpenAPI 3.1 only; idempotency draft not tracked | RFC 9457 rename; 3.1 vs 3.2 choice; design procedure; single source for status codes and errors | 3 |
| database | H | Version baseline stale; no migration risk guidance | Migration risk classifier (operation, lock, safe pattern); safe NOT NULL recipe; lock-queue retries; restore drill; SQLite notes | 3 |
| data-pipelines | M | No engine choice rule; float for money; `str(err)` in DLQ | Engine decision table; idempotent run protocol; DuckDB storage-format caution | 3 |

### 8.5 Cloud and DevOps (research/cat5-cloud-devops.md)

| Skill | Pri | Main gap | Planned additions | Wave |
|---|---|---|---|---|
| devops | H | Node 20, `:latest`, tag-pinned actions; no OIDC or provenance | OIDC federation how-to; SHA-pinned actions; attestations; Terraform state and policy; S3 `use_lockfile` | 3 |
| gcp | H | EOL Node; SIGTERM sample wrong; no probes or billing-mode rules | Probe config; startup CPU boost; CPU billing modes; deploy and rollback procedure; service-account key org policy; Secret Manager version-pinning rule | 3 |
| aws | H | Deprecated Lambda runtime; contradictory rules | Runtime fix; Power Tuning; reserved concurrency; `ReportBatchItemFailures`; Access Analyzer | 3 |
| firebase | H | Wrong transaction sample; permissive rule; no App Check | Rules emulator unit tests; App Check; note that Admin SDKs bypass rules | 3 |
| supabase | H | Legacy keys; no full RLS procedure | RLS checklist (revoke grants, `security_invoker` views, `app_metadata`, policy indexes); pgTAP tests; backup facts | 3 |

### 8.6 Testing, security, QA and release (research/cat6-testing-security.md)

| Skill | Pri | Main gap | Planned additions | Wave |
|---|---|---|---|---|
| testing | H | Mutation and sequential tests promised but absent; no flaky-test protocol | Layer-choice table; `flaky-tests-and-ci-hygiene.md`; `mutation-testing.md`; SRM triage table; `--sequential` and sample-size flags | 2 |
| qa | M | Gates, not a procedure; broken absolute links; heavy | Test-plan-first procedure; relative links; shrink by about 40 lines | 2 |
| interrogate | H | No size gate; thin | Step 0 diff-size gate; use/skip block; severity scale; worked review | 1 |
| prove-it-works | H | No proof matrix by change type | Proof matrix (CLI, API, UI, migration, CI, docs, perf, refactor); skip rule for Q&A | 1 |
| security | H | OWASP 2025 not mapped; weak Argon2id and SSRF guidance | Top 10:2025 to gate mapping table; ASVS 5.0 pointer; Argon2id minimums; allow-list-first SSRF | 2 |
| performance | M | No measurement procedure | Field vs lab; five-step loop (baseline, hypothesis, change, re-measure, guard); one CLS threshold | 2 |
| observability | H | Pre-stable OTel names; `gen_ai.*` presented as standard; no SLOs | Signals table; stable semantic conventions; SLO and burn-rate content | 2 |
| production-etiquette | H | Largest in category; retry rule incomplete; timeout mismatch | Cut about 40 lines into existing references; idempotency and `Retry-After`; retry budget; unify to 3 s / 15 s | 2 |
| refactor | M | No micro-procedure | Seven-step loop; when not to refactor; characterization-test example | 2 |
| git-workflow | M | 1,000-line commit budget vs common small-PR norms; duplicate reference | Squash vs rebase vs merge table; PR-size guidance; dedupe branching reference with production-etiquette | 2 |

## 9. Open decisions and unverified items

Decisions for the owner:

1. **Commit budget.** The suite allows 1,000 changed lines per commit; research cites far smaller review norms. Keep 1,000, or lower it?
2. **`worker.md` line-1 rule.** Claude Code subagents already receive `CLAUDE.md` and can preload skills. Keep the rule everywhere, or only where a subagent type does not inherit it?
3. **antigravity-automation.** Keep inside the Claude plugin, or move it to an Antigravity-only distribution?
4. **Hard 500-line ceiling.** Define exclusions for generated or vendored code.
5. **Global `CLAUDE.md`.** The repo `CLAUDE.md` duplicates much of the skill text. Decide which side owns each rule. The validator also reports that a plugin's root `CLAUDE.md` is never loaded, so its rules reach users only through skills or a manual merge.
6. **License and icon.** The repo has no `LICENSE` file and `plugin.json` has no `license`. `claude plugin validate` (directory checks) says the plugin directory refuses a submission without one, and it also wants a square PNG icon, 512 to 2048 px. Choosing a license is the owner's decision.

Unverified items to resolve before editing (from the research files): Container Registry shutdown date; current `hashicorp/google` provider major; Firestore batch limit and PITR; EKS Pod Identity vs IRSA; S3 default-encryption wording; Supabase env var names and `verify_jwt`; whether Dockerfile `HEALTHCHECK` is ignored on Cloud Run; current Gemini model ids and deprecation dates (page snapshots disagreed); Qwen3-VL token and coordinate conventions; OWASP 2025 identifiers and release date; OTel GenAI conventions; WCAG 2.2 target-size wording; NIST 800-63B-4; IETF RateLimit header; mutation-score thresholds; Playwright and Vitest exact versions (secondary sources only); DuckDB 2.0 details (search summary only); cross-document View Transitions support; Material Large and Extra-large thresholds; dotLottie 2.0; Zod 4 error API; `claude plugin eval` availability.

Limits of this research: some passes saw search snippets rather than full pages, several documentation pages carry no publish date, and no skill text was rewritten or tested in this round.

## 10. Freshness process

- Each fast-moving skill carries `last_reviewed` and `tracks`; CI flags entries older than 90 days.
- Each standards-bound skill keeps `references/sources.md` with URL, title and date checked.
- Re-run evals on every model release; retire any skill that no longer shows a gain.
- A `CODEOWNERS` entry per category so changes get a named reviewer.

## 11. Source highlights

Full lists, with dates, are in the research files.

- Claude Code plugins, hooks, validation: https://code.claude.com/docs/en/plugins/manifest-reference.md, https://code.claude.com/docs/en/hooks.md, https://code.claude.com/docs/en/plugins/cli-reference.md
- Skill effectiveness: SkillsBench, https://arxiv.org/abs/2602.12670; "Evaluating AGENTS.md", https://arxiv.org/abs/2602.11988; ManyIFEval, https://arxiv.org/abs/2509.21051
- OWASP Top 10:2025: https://top10.owasp.org/2025; Core Web Vitals: https://web.dev/articles/vitals
- Unicode CLDR 47 and MessageFormat 2: https://blog.unicode.org/2025/03/unicode-cldr-47-release-messageformat-2.html
- Per-skill primary sources: see `docs/expansion/research/`.
