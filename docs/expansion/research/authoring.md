# Authoring, structuring, evaluating and maintaining agent skills

Research date: 2026-12-11. Scope: expand 51 skills in <repo> without bloating context. No repo files were edited.
Evidence tags: [P] primary vendor doc, [R] peer-reviewed or arXiv research, [C] community/practitioner repo, [L] local measurement, NEEDS_RESEARCH = not verified from a source this session.

Local facts used [L] (computed from skills/*/SKILL.md frontmatter): 51 descriptions total 9,670 chars (median 179, max 353 `video-editing`, min 125). Lots of headroom against the 1,024-char spec cap, but see section 4 on the shared listing budget.

---

## 1. Official guidance (Anthropic / Agent Skills standard)

Sources (all fetched 2026-12-11; docs pages carry no publish date):
- S1 "Skill authoring best practices", https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- S2 "Extend Claude with skills" (Claude Code), https://code.claude.com/docs/en/skills
- S3 "Plugin manifest reference", https://code.claude.com/docs/en/plugins-reference (aliases /plugins/manifest-reference.md)
- S4 "Marketplace reference", https://code.claude.com/docs/en/plugins/marketplace-reference.md
- S5 "Agent Skills specification", https://agentskills.io/specification
- S6 "Test plugins with evals", https://code.claude.com/docs/en/plugin-evals.md
- S7 "Equipping agents for the real world with Agent Skills", Anthropic Engineering, 2025-10-16, https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills

### 1.1 Frontmatter
| Field | Rule | Source |
|---|---|---|
| `name` | Spec: 1-64 chars, lowercase a-z/0-9/hyphen, no leading/trailing/double hyphen, must equal parent dir name. Anthropic platform adds: no XML tags, no reserved words `anthropic`/`claude`. Claude Code: defaults to dir name. | S1, S5, S2 |
| `description` | Required by spec and platform: non-empty, max 1,024 chars, no XML tags, "what it does and when to use it". Claude Code treats it as optional (falls back to first body line) but "recommended". | S1, S5, S2 |
| `when_to_use` | Claude Code-only extra trigger text, appended to description. `description`+`when_to_use` combined are truncated at 1,536 chars in the listing (configurable via `skillListingMaxDescChars`). Put the key use case first. | S2 |
| `allowed-tools` | PRE-APPROVES tools while the skill is active; does NOT restrict. Grant clears after the invoking turn ends. Use `disallowed-tools` to remove tools. Spec marks it experimental. | S2, S5 |
| `disable-model-invocation: true` | Claude cannot auto-invoke; description is removed from context entirely. Use for side-effect workflows. | S2 |
| `user-invocable: false` | Hidden from `/` menu; description stays in context (background knowledge). | S2 |
| `paths`, `context: fork`, `agent`, `model`, `effort`, `hooks`, `arguments`, `argument-hint`, `shell` | Claude Code extensions. Unknown fields are ignored silently in Claude Code. | S2 |
| `license`, `compatibility` (<=500 chars), `metadata` (string->string map) | Spec fields; Claude Code accepts but does not act on them. Put `version`, `owner`, `last-reviewed` in `metadata`. | S5, S2 |
| Portability trap | claude.ai uploads, Skills API and `package_skill.py` accept ONLY `name, description, license, compatibility, metadata, allowed-tools`; any other key is a hard error. | S2 |
| Angle brackets | `<`/`>` in description render as `&lt;`/`&gt;` in Claude Code; the platform forbids XML tags. Use `[branch]`. | S2, S1 |

### 1.2 Size, disclosure, depth
- SKILL.md body: "under 500 lines for optimal performance" (S1, S2, S5). Spec also recommends body <5,000 tokens and metadata ~100 tokens/skill (S5).
- Three levels: (1) name+description always in context, (2) SKILL.md body on invocation, (3) bundled files only when read; scripts are executed and only their output costs tokens (S1, S5, S7).
- References must be ONE level deep from SKILL.md; nested chains cause partial reads (`head -100`). Files >100 lines need a table of contents at top (S1). Spec repeats one-level-deep (S5).
- Descriptive file names (`form_validation_rules.md`, not `doc2.md`), forward slashes only (S1).
- Once invoked the body stays in the conversation and is not re-read; after auto-compaction only the first 5,000 tokens of each invoked skill are re-attached, within a shared 25,000-token budget (S2). Consequence: put the non-negotiable rules at the TOP of SKILL.md and word them to apply to the whole task.
- Scripts: bundle deterministic helpers; state "run X" vs "read X as reference"; handle errors inside the script ("solve, don't defer"); no unexplained magic constants; list dependencies; use `${CLAUDE_SKILL_DIR}` for paths in Claude Code (S1, S2).
- Dynamic context: `` !`cmd` `` injects command output before Claude sees the skill; non-zero exit aborts the invocation; `PreToolUse` hooks do not fire for it (S2).
- Hooks: skill frontmatter `hooks:` or plugin `hooks/hooks.json`; wrapper key `"hooks"` required in the file form. Rules that must hold every time belong in hooks, not prose: "Claude skipped a rule that must hold every time: move the rule into a hook" (S2).

### 1.3 Plugin packaging (what the `.claude-plugin/` addition must satisfy)
- `.claude-plugin/plugin.json`: only `name` is required (kebab-case, no spaces/`@`/`:`). Recommended: `version`, `description`, `author{name}`, `license`, `homepage`, `repository`, `keywords`. All component dirs (`skills/`, `hooks/`, `agents/`, `commands/`) live at the plugin ROOT, never inside `.claude-plugin/` (S3).
- `version` set => users pinned until it changes; unset => version derived from commit/hash. Manifest `version` overrides marketplace entry `version` (S3, S4).
- Reserved plugin names: starts with `claude-`/`anthropic-`/`cc-plugin-`, or equals `claude`, `anthropic`, `claude-code`: error. `skillbuilder` is fine (S3).
- A `CLAUDE.md` at plugin root is NOT loaded; validator warns. Put instructions in skills (S3).
- Skills are namespaced `/plugin-name:skill-name`; `skills` manifest key ADDS to default `skills/` (S2, S3).
- Marketplace: `.claude-plugin/marketplace.json` requires `name`, `owner{name}`, `plugins[]`; each entry requires `name` + `source` (relative `./path`, `github`, `url`, `git-subdir`, `npm`, `archive`, `command`). Pin with `sha`. Reserved marketplace names listed in S4 (e.g. `agent-skills`, `anthropic-*`). Duplicate plugin names are an error.
- Validation: `claude plugin validate <path>` (`--strict` turns warnings to failures; checks paths exist, no `..`, kebab-case, unknown keys). `claude plugin validate ~/.claude/skills` also finds SKILL.md files whose frontmatter does not parse (needs >=2.1.233). Standard-spec validator: `skills-ref validate ./skill` (S5).
- `engines: {"claude-code": ">=x"}` available >=2.1.323; older clients reject manifests that contain it (S3). Omit unless needed.

---

## 2. Descriptions that trigger reliably

Evidence base: S1, S2, agentskills.io "Optimizing skill descriptions" (https://agentskills.io/skill-creation/optimizing-descriptions), Anthropic prompting guide (https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), superpowers writing-skills (https://github.com/obra/superpowers/blob/main/skills/writing-skills/SKILL.md) [C].

Rules, with strength:
1. Third person, what + when. "Always write in third person... inconsistent point-of-view can cause discovery problems" [P, S1].
2. Imperative trigger clause: "Use when ..." framing "as an instruction to the agent", describe user intent not internals, "err on the side of being pushy", list contexts incl. ones where the user does not name the domain [P, agentskills.io].
3. Specific key terms: file types, tool names, error strings, verbs users type [P, S1/S2 troubleshooting: "keywords users would naturally say"].
4. Key use case first; 1,536-char combined cap, spec cap 1,024. agentskills.io: "a few sentences to a short paragraph" [P].
5. Over-trigger control is a boundary clause plus modern-model calibration: add "Do not use for X (use Y)"; avoid "CRITICAL/MUST/If in doubt, use" because Opus 4.5+/Sonnet-class models "might now overtrigger... use `Use this tool when...`" [P, prompting guide]. For side-effect skills set `disable-model-invocation: true` [P, S2].
6. Practitioner claim [C, medium-low]: do not summarize the skill's workflow in the description, because agents then "follow it instead of reading the skill" (obra/superpowers). Not in Anthropic docs; treat as a hypothesis to test with the with/without eval.
7. Agents only consult skills for tasks beyond what they do unaided; a trivially easy request may not trigger even a perfect description [P, agentskills.io]. So trigger evals must use non-trivial prompts.
8. Anthropic measured the effect: description tuning improved triggering on 5 of 6 public document skills [P, https://claude.com/blog/improving-skill-creator-test-measure-and-refine-agent-skills, 2026-03-03]. n is tiny; treat as directional.

Before/after (rewritten from this repo's current descriptions; each is a candidate, not yet eval-verified):

| Skill | Before (current) | After |
|---|---|---|
| arena | "Multi-candidate exploration and trait-grafting protocol (/arena). Generates 2-3 genuinely distinct designs or prototypes, scores them on an explicit rubric, and grafts winning traits cleanly." | "Compare 2-3 genuinely different designs before committing: build or sketch each, score them on a written rubric, graft the best traits into one. Use when the user is choosing between architectures, libraries, API shapes or UI layouts, says 'which approach', 'compare options', 'prototype alternatives', or a design is contested. Skip for single-obvious-solution tasks and for pure bug fixes." |
| interrogate | "Adversarial pre-ship code review and surgical diff unslop protocol (/interrogate, /unslop, /deslop). Audits correctness, security, concurrency, leaks, and strips AI bloat before commit." | "Review your own pending diff like a hostile reviewer before commit or PR: correctness, security, concurrency, resource leaks, then remove AI-generated bloat (restating comments, needless wrappers). Use when the user says 'review before I commit', 'is this ready to ship', 'deslop', or after finishing a feature. Not for reviewing someone else's PR URL (use code-review)." |
| code-archaeology | "Subsystem comprehension and historical intent analysis (/how and /why) before editing code..." | "Explain how an unfamiliar subsystem works and why it is shaped that way before changing it: trace runtime flow, git history, owners and load-bearing quirks. Use when the user asks 'how does X work', 'why is it like this', or you are about to edit code you have not read. Skip for files you just wrote." |
| prove-it-works | "Mandatory runtime verification and evidence protocol (...)" | "Verify a change by running it and showing evidence (command, exit code, output) instead of claiming it compiles. Use before saying a feature or fix is done, when the user asks 'does it actually work', or after a bug fix (reproduce first). Not needed for pure docs edits." |

Pattern: [capability sentence] + "Use when" + 3-6 user phrasings/symptoms + "Skip/Not for" with a named sibling skill. Target 250-450 chars (see budget, section 4).

Common cause of dead skills in this repo [L]: 38/51 lack "use when". Slash-command aliases in parentheses (`/arena`) add chars but zero trigger signal; keep aliases in the body or `argument-hint`.

---

## 3. Evaluating skills

### 3.1 Tooling that exists (use rather than build)
1. `claude plugin eval` (Claude Code >=2.1.269) [P, S6]. Cases in `evals/<case>/prompt.md` + `graders/*.md` (+ optional `case.yaml`). Each case runs 3x by default with the plugin and 3x without (baseline); reports WITH, W/OUT, delta; pass threshold default 1.0 (`--threshold`). Grader types: `regex`, `tool_used`, `tool_order`, `file_exists` (free), `llm`, `baseline` (judge model, 2-of-3 votes). `tool_used: Skill` with `input_match` is the trigger check. Notes: `--ablation none` halves cost; `--model` and `--judge-model` should be pinned in CI; `--max-cost-usd`; exit 0/1/2; `--json results.json`; `--trust-plugin` for CI; `claude plugin eval init --bare <name>` for blank cases. No custom-code graders. Skill grader excluded from score in two-arm runs. Every run bills the account. `claude plugin eval init` generates should/should-not trigger prompts and graders interactively.
2. skill-creator plugin (`/plugin install skill-creator@claude-plugins-official`; also https://github.com/anthropics/skills/tree/main/skills/skill-creator) [P, S2]: `evals/evals.json` inside the skill, subagent per case, `grading.json`, `benchmark.json` (pass rate, time, tokens with vs without), blind A/B between two skill versions, description tuning with should/should-not-trigger sets. Format NOT interchangeable with `claude plugin eval`.
3. agentskills.io eval method [P]: https://agentskills.io/skill-creation/evaluating-skills (output quality) and https://agentskills.io/skill-creation/optimizing-descriptions (triggers). Snapshot old version as baseline for regression (`old_skill/`).
4. Anthropic's own guidance on eval-first: "Create evaluations BEFORE writing extensive documentation"; at least three evaluations per skill; test on Haiku, Sonnet and Opus; note "no built-in way" existed when written (S1, now superseded by tools above).

### 3.2 How many cases
| Eval type | Recommended size | Source |
|---|---|---|
| Output-quality, per skill | Start with 2-3 realistic prompts incl. one edge case; Anthropic checklist minimum is 3; expand after first results | agentskills.io, S1 |
| Trigger set, per skill | ~20 queries: 8-10 should-trigger, 8-10 should-not (mostly near-miss negatives sharing keywords with the skill); 3 runs each, pass at trigger-rate >=0.5; 60/40 train/validation split; ~5 optimization iterations; pick best by validation score | agentskills.io [P] |
| Repeats | 3 runs per case (default in `claude plugin eval`); single run is "noisy" | S6 |
| Wording micro-tests | 5+ reps per variant with a no-guidance control | superpowers [C] |
Scaling to 51 skills: 20 queries x 3 runs x 51 skills = 3,060 agent runs per full trigger sweep; budget accordingly or sweep only changed skills plus a cross-skill confusion check (each skill's should-not set should include a sibling skill's should-trigger prompts). The repo has ~5 skills with no tests [L audit]; these need cases before expansion.

### 3.3 Quality of assertions
- Good: verifiable, countable, observable. Weak: "output is good" or exact-phrase matches (agentskills.io).
- Drop assertions that pass in both arms; fix those that fail in both; study those that pass only with the skill. "If a case scores 1.0 both with and without the plugin, the plugin isn't what made it pass" (S6).
- Prefer code graders (regex/file/tool order) over LLM judges; if using `llm`, concrete PASS/FAIL conditions; long outputs graded by regex over the file (S6).
- Anthropic splits skills into capability-uplift (may become obsolete when baseline passes) vs encoded-preference (stay valuable): run evals after each model release and retire or shrink uplift skills the base model now passes [P, blog 2026-03-03]. Many of this repo's skills (e.g. generic `security`, `testing`) are probably uplift-type and at risk of zero or negative delta.
- Process skills (arena, interrogate, prove-it-works) need behavioral graders: `tool_order` (e.g. test run before "done"), `tool_used` count (Bash executed), `regex` on required evidence block, `file_exists` for the decision log.
- Pressure testing for discipline skills: run subagent WITHOUT the skill, record rationalizations verbatim, write minimal skill addressing them, re-run with combined pressures (time, sunk cost, exhaustion), plug loopholes [C, superpowers writing-skills; medium evidence, widely adopted, no controlled study].

### 3.4 Regression suite design
- One `evals/` per plugin (or per skill for skill-creator); tag `smoke` (free graders, ~1 case/skill, every PR) vs `full` (llm graders, nightly or per release).
- Pin agent model and judge model; record model id with each result; re-baseline on every new model release (S6: "pin it in CI so a model rollout isn't mistaken for a plugin regression").
- Track per-skill: trigger precision/recall on the 20-query set, with/without delta, SKILL.md tokens, mean tokens per run. Fail on: delta < 0, trigger recall drop > 10 points, new false positive against sibling skill.
- Do not chart `partial: true` runs (S6).

---

## 4. Token economics

### 4.1 Cost model (Claude Code)
| Layer | Cost | Notes |
|---|---|---|
| Listing (name + description + when_to_use) | Every session, every skill not `disable-model-invocation` | Budget scales at 1% of model context window; overflow drops descriptions starting with least-used skills; names always kept; per-entry cap 1,536 chars (S2). `/doctor` estimates cost, `/context` Skills row shows post-budget size, `--debug` logs overflow warnings, `skillListingBudgetFraction` / `SLASH_COMMAND_TOOL_CHAR_BUDGET` raise it. Exact char value of 1% = NEEDS_RESEARCH (context windows differ). |
| Body | On invocation; stays in context all turns | Re-attached after compaction, first 5,000 tokens each, 25,000 shared |
| References | Only when Read | Zero until read (S1) |
| Scripts | Output only | S1 |
`/skill-doctor` (>=2.1.252) lists per-skill context cost and usage and flags never-invoked skills (S2). `skillOverrides: "name-only"` trims description cost for low-priority skills; plugin skills are managed via `/plugin` instead (S2).

### 4.2 Implications for this repo [L + P]
- Current listing: 9,670 chars across 51. Expanding every description to ~500 chars would reach ~25k chars and may overflow the 1%-of-window budget together with the user's other skills (the session listing already shows ~50 of this repo's skills plus others). Recommendation: cap descriptions at ~300-450 chars, measure with `/doctor` and `/context` before and after, and mark rarely-needed skills (`brand-assets`, `2d-mascot-motion`, `video-editing`, cloud-specific ones) with `paths:` or `disable-model-invocation` + explicit slash use if appropriate.
- Move expansion into `references/` (one level deep from SKILL.md, TOC on files >100 lines) and keep SKILL.md at 120-250 lines. Spec guideline <5,000 tokens body (about 20k chars) is a ceiling, not a target.
- Measure tokens with Anthropic's token counting endpoint (https://platform.claude.com/docs/en/build-with-claude/token-counting, NEEDS_RESEARCH to confirm current URL) or approximate chars/4; track in CI as a budget file.
- Duplicated rules: the user's global CLAUDE.md [L] restates 19 principles and a 51-skill catalogue (~14 KB) that duplicate each skill's own body and descriptions. Anthropic: CLAUDE.md target "under 200 lines", longer files "consume more context and reduce adherence"; "if two instructions contradict each other, Claude may pick one arbitrarily"; user-level and project-level rules do not override each other (https://code.claude.com/docs/en/memory). Rule: each invariant has ONE canonical home (a skill or a hook); CLAUDE.md holds only routing pointers and what must apply in every session; skills reference the canonical skill by name instead of repeating the rule (e.g. 500-line limit lives in `world-class-engineering`; others say "see `/world-class-engineering` section Size limits").
- `/doctor prompt-audit` (S memory page) finds conflicts and stale instructions across CLAUDE.md files; run it after installing the plugin alongside the global CLAUDE.md.
- Empirical warning on redundancy: LLM-written context files that duplicated existing docs raised cost 20-23% and did not improve success; developer-written files helped only ~2.4% (n.s.) and also raised steps/cost up to 19% [R, Gloaguen et al., "Evaluating AGENTS.md", arXiv 2602.11988, 2026-02-12, https://arxiv.org/abs/2602.11988]. Only-Python, so external validity limited.
- Skill count: SkillsBench found gain +17.8pp with 1 skill, +18.6pp with 2-3, but only +5.9pp with 4+ skills, and "comprehensive" skills -2.9pp vs "detailed" +18.8pp, "compact" +17.1pp [R, Li et al., arXiv 2602.12670, 2026-02, https://arxiv.org/abs/2602.12670; single non-peer-reviewed-at-time benchmark, 84 tasks, no length-matched control]. Direction: focused, moderately detailed, few-at-a-time beats exhaustive. This argues for cross-skill routing (the `skillbuilder` router) loading 1-3 skills per task rather than all.

---

## 5. What makes instructions effective (evidence strength)

| Technique | Evidence | Strength |
|---|---|---|
| Explain WHY ("do X because Y") beats bare directives | Anthropic prompting guide: giving "context or motivation" helps Claude generalize; agentskills.io: "Reasoning-based instructions work better than rigid directives" | [P] medium-high (vendor guidance, no published ablation) |
| 3-5 relevant, diverse examples in `<example>` tags | Prompting guide: "one of the most reliable ways to steer" output; skills guide: input/output pairs convey style "more clearly than descriptions" | [P] high for format/style; long worked examples cost tokens |
| Tell what to do, not what not to do | Prompting guide: positive reframing ("write smoothly flowing prose" vs "do not use markdown") | [P] medium. Keep a short "Do not" list only for hard boundaries; pair each with the positive alternative |
| Negative examples / red-flag lists / rationalization tables | superpowers writing-skills (pressure-tested) | [C] medium-low; useful for discipline skills where agents rationalize. No controlled study found |
| Workflows as copyable checklists + validate loops | Skills guide: "Run validator -> fix -> repeat greatly improves output quality"; checklists prevent skipped steps | [P] medium |
| Decision trees / conditional workflows | Skills guide "conditional workflow pattern"; superpowers: use flowcharts only for non-obvious decisions | [P]/[C] medium |
| Degrees of freedom matched to fragility | Skills guide: low freedom (exact script) for fragile ops, high freedom for judgment tasks | [P] medium-high |
| Fewer, better instructions | Prompting guide "minimal set of information that fully outlines expected behavior" (Anthropic Engineering, "Effective context engineering for AI agents", https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents; date NEEDS_RESEARCH, ~2025-09; fetched only via search excerpts); agentskills.io: "If pass rates plateau despite adding more rules, the skill may be over-constrained" | [P] medium |
| Instruction count hurts reliability | ManyIFEval: instruction-level accuracy stays stable but prompt-level (all instructions satisfied at once) degrades as count rises up to 10; logistic fit predicts within ~10% [R, Harada et al., "When Instructions Multiply", EMNLP Findings 2025, arXiv 2509.21051, https://arxiv.org/abs/2509.21051]. IFScale reports best frontier model ~68% at 500 instructions (secondary summary, NEEDS_RESEARCH for primary) | [R] medium-high that more simultaneous rules lowers all-satisfied rate; generalization to agent skills inferred |
| Placement matters | Long-form data at top, queries last improves results (prompting guide). "Lost in the middle": use of information in the middle of long contexts is worse (Liu et al. 2023, TACL 2024, https://arxiv.org/abs/2307.03172; cited from memory, not re-fetched, NEEDS_RESEARCH to re-verify). Plus Claude Code compaction keeps only first 5,000 tokens of a skill (S2) | [R]/[P] medium-high; put hard rules first |
| Emphasis (CAPS, IMPORTANT) | Claude Code best practices: "piling on emphasis mostly makes Claude over-apply the rule"; if it cannot bend make it a hook (https://code.claude.com/docs/en/best-practices) | [P] medium-high for current models |
| Hooks for invariants | S2 + best-practices: instructions are "context, not enforced configuration" | [P] high |
| Skills help, but unevenly | Curated skills +16.2pp avg (range +4.5pp software engineering to +51.9pp healthcare); 16 of 84 tasks got worse; self-generated skills -1.3pp avg (SkillsBench). Implication: software-engineering skills have the SMALLEST expected uplift (models already know it), so this repo's domain-knowledge skills (specific thresholds, project conventions, non-obvious pitfalls) are worth more than generic best-practice prose | [R] medium (single benchmark) |
| Generic LLM-written guidance | Same pattern in AGENTS.md study: LLM-generated context files did not help | [R] medium |

Synthesis for expansion: add (a) non-obvious facts, thresholds and failure modes the base model lacks, (b) 2-3 worked examples with realistic inputs, (c) the reason behind each rule, (d) verification steps with commands, (e) boundaries. Do NOT add generic explanations Claude already knows (S1: "Does Claude really need this explanation?").

---

## 6. Maintenance

No Anthropic doc prescribes a freshness process beyond: "Avoid time-sensitive information... use an 'old patterns' section" (S1), run evals after model updates and retire obsolete uplift skills (blog 2026-03-03), and `claude plugin validate`. The rest is recommended practice (NEEDS_RESEARCH as formal standard).

Process:
1. Metadata in frontmatter `metadata:` map (spec-compliant, safe for claude.ai upload): `version`, `owner`, `last_reviewed` (ISO date), `review_interval_days`, `tracks` (e.g. `next@16, react@19, rive`), `status: active|deprecated`.
2. Fast-moving skills (frontend, ai, local-llm, vlm-multimodal, gcp/aws/firebase/supabase, mcp-engineering, 3d) get 90-day review; stable process skills 180 days. CI warns at interval, fails at 2x.
3. Cite sources: a `references/sources.md` per skill with URL, title, retrieved date, which rule it justifies. Unsourced version-specific claims marked `NEEDS_RESEARCH` (already a repo convention).
4. Deprecation markers: do not put dates in the main flow ("before August 2025 do X"); use a collapsible "Old patterns" section with deprecation date (S1). Whole-skill deprecation: `status: deprecated` plus first line pointing to replacement, and `disable-model-invocation: true` to drop it from the listing.
5. Model-release re-eval: each new model, run the full eval; if W/OUT >= WITH for a capability-uplift skill, shrink or retire it. Re-check wording that told older models to be aggressive (prompting guide: remove anti-laziness and "if in doubt use X" for 4.6+ models).
6. Ownership: `CODEOWNERS` mapping skills/<name>/ to owners (Trail of Bits, awesome-copilot both ship one) [C].
7. Changelog per skill (CHANGELOG section or repo-level) and semantic version bump in `metadata.version` and plugin.json when behavior changes. Plugin `version` pins users, so bump deliberately.
8. Learning from usage: `/skill-doctor` for never-invoked skills (S2), feedback loop "observe Claude B using the skill, fix with Claude A" (S1, S7).

---

## 7. Survey of other suites

| Suite | Structure | Strengths | Weaknesses | URL |
|---|---|---|---|---|
| Anthropic `anthropics/skills` | `skills/` (docx/pdf/pptx/xlsx, creative, enterprise), `spec/`, `template/`, `.claude-plugin/` marketplace; installs as `document-skills`, `example-skills` | Reference quality; bundles scripts (OOXML) with progressive disclosure; skill-creator with evals and description tuning; Apache-2.0 | Little visible contribution/QA doc; document skills are capability-uplift so may age | https://github.com/anthropics/skills |
| obra/superpowers | `skills/` (TDD, systematic-debugging, brainstorming, writing-plans, verification-before-completion, writing-skills, using-superpowers), `hooks/`, `tests/`, harness wrappers for Claude Code, Codex, Cursor, others; skill evals in separate repo | Process skills; "Use when..." only descriptions; RED-GREEN-REFACTOR for skills; rationalization tables; session-start bootstrap hook; versioned release notes; multi-harness | Mandatory-workflow tone can be heavy; no public controlled evidence of uplift; rarely accepts new skills; effects depend on agent compliance; bootstrap lost after compaction on some harnesses | https://github.com/obra/superpowers |
| Trail of Bits `trailofbits/skills` | ~40 plugins in a marketplace; `CLAUDE.md`->`AGENTS.md` authoring rules, `CODEOWNERS`, `Makefile` `make check`, pre-commit, ruff; AI review on PRs with deep-review label | Real CI gate for skills, ownership, domain depth, "trophy case" of bugs found (evidence of use) | Some plugin descriptions are multi-function; large PR backlog; authoring standard lives in AGENTS.md (not inspected here, NEEDS_RESEARCH) | https://github.com/trailofbits/skills |
| Vercel `vercel-labs/agent-skills` | Skill per product area with `references/` rules ranked by impact, immutable GitHub releases plus discovery index | Rule lists prioritized (Critical first); each skill has "Use when"; versioned releases | No published eval data; rule-compilation process undocumented | https://github.com/vercel-labs/agent-skills |
| GitHub `awesome-copilot` | agents, instructions (glob-applied), skills, plugins, cookbook; `.schemas/`, `CODEOWNERS`, `.codespellrc`, `llms.txt` | Schema-based validation dir, machine-readable index, glob-scoped instructions | Third-party trust warning; quality criteria not documented on page; backlog | https://github.com/github/awesome-copilot |
| Cursor rules (`.cursor/rules/*.mdc`) | Rule types by frontmatter: always apply, glob-attached, agent-requested (description only), manual; guidance to keep rules under ~500 lines and split into composable files | Glob scoping avoids always-loaded cost; same description-driven selection as skills | Official page fetch redirected to an unverified host (docs.grok.com), so the 500-line figure is from search-result summary only (NEEDS_RESEARCH); `.md` files silently ignored | https://cursor.com/docs/rules |

Borrowable ideas ranked by value/cost: (1) `make check` style local gate shared with CI (ToB); (2) "Use when"-only descriptions plus per-skill pressure tests (superpowers); (3) impact-ranked rule lists with a priority label (Vercel); (4) CODEOWNERS and per-skill metadata (ToB, awesome-copilot); (5) glob/`paths:` scoping so domain skills do not list for unrelated work (Cursor, Claude Code `paths`); (6) immutable tagged releases with discovery index (Vercel).

---

## 8. Recommended expanded-skill template

Principles: SKILL.md is a router plus the highest-value rules (target 120-250 lines, hard cap 500); detail lives in `references/` one level deep; every section earns its tokens per section 5.

```
skills/<name>/
  SKILL.md                 # <=250 lines target, <=500 hard
  references/<topic>.md    # each >100 lines has a Contents list; linked directly from SKILL.md
  scripts/                 # deterministic checks (run, not read); --help; explicit errors
  templates/               # output skeletons the skill fills in
  evals/                   # triggers.json (20 queries) + cases/ (>=3) for claude plugin eval
```

SKILL.md sections, in order (hard rules first because compaction keeps only the first 5,000 tokens):
| # | Section | Purpose | Budget |
|---|---|---|---|
| 0 | Frontmatter: `name`, `description` (capability + "Use when" + near-miss "Not for X, use Y"), optional `when_to_use`, `metadata{version, owner, last_reviewed, tracks}` | Triggering and governance; spec-portable fields only | 250-450 chars description |
| 1 | One-line purpose and success definition | Anchors the goal | 2-3 lines |
| 2 | Non-negotiables (5-10 rules, each with a one-clause WHY and, where possible, the hook/script that enforces it) | Highest-value instructions survive compaction; why improves generalization | 10-25 lines |
| 3 | When to use / when NOT to use (with sibling skill names) | Cuts false positives; routes to the right skill | 6-12 lines |
| 4 | Workflow: numbered steps as a copyable checklist with decision branches and a validate-fix loop | Prevents skipped steps | 20-50 lines |
| 5 | Worked examples (2-3, input -> output, one edge case; `<example>` tags) | Strongest steering signal for format and judgment | 30-70 lines |
| 6 | Pitfalls and rationalizations (symptom -> cause -> fix; "if you think X, do Y") | Encodes non-obvious failure modes the base model lacks; discipline skills only | 10-30 lines |
| 7 | Verification: exact commands, expected output, `[measured]` evidence format | Ties to prove-it-works; gradable by evals | 8-20 lines |
| 8 | Reference map: "Need X -> read references/x.md" (one level) | Progressive disclosure; makes loading explicit | 5-15 lines |
| 9 | Old patterns (collapsed) and deprecation notes | Keeps main flow current | 0-10 lines |

References layout: `references/<topic>.md` for deep dives (API tables, checklists, long examples, failure catalogs), plus `references/sources.md` (URL, title, retrieved date, rule justified; unsourced = `NEEDS_RESEARCH`). Cross-skill coupling by name only: "see `/security` section Secrets" rather than copying text.

Thin process skills (arena, code-archaeology, architect, interrogate, prove-it-works at 46-57 lines): expand mainly sections 4, 5, 6, 7 (worked example, a template for the artifact the process produces, and rationalization list), not prose. Per SkillsBench, aim for "detailed" (moderate) rather than "comprehensive".

---

## 9. Recommended CI checklist

Each check is cheap and deterministic unless marked. Justification in brackets.

Gate on every PR (free, fast):
1. `claude plugin validate . --strict` and `claude plugin validate ./skills` [S2, S3: manifest, paths, kebab-case, unparseable frontmatter].
2. `skills-ref validate` per skill, or a local equivalent: name == dir, regex, <=64; description non-empty and <=1,024 chars (CI: warn >450, fail >1,024) [S5].
3. Frontmatter portability: only `name, description, license, compatibility, metadata, allowed-tools` (flag Claude-only keys unless the skill is explicitly Claude-Code-only) [S2 outside-Claude-Code warning].
4. Description lint: starts third-person; contains "Use when" or `when_to_use`; has "Not for/Skip" clause; no `<`/`>`; no ALL-CAPS imperatives (CRITICAL, MUST, ALWAYS) [S1, prompting guide]. Currently 38/51 fail the trigger-wording check [L].
5. Line and token budgets: SKILL.md <=500 lines (warn 350, repo policy), body <=5,000 tokens, each reference file has Contents if >100 lines, total listing chars across skills <= configured cap (suggest 20,000 chars; measure real budget with `/doctor`) [S1, S5, S2].
6. Reference depth: every `references/*.md` link is reachable directly from SKILL.md; no reference links to another reference; all relative links resolve; no backslashes [S1].
7. Orphan and dead-file check: every file under `references/`, `scripts/`, `templates/` is mentioned in SKILL.md; every mention exists [S1 "ignored content"].
8. Duplicate-rule check: hash normalized sentences of non-negotiables across skills and CLAUDE.md template; fail on near-duplicates over a threshold except in an allowlist; flag contradictory numeric limits (e.g. two different line caps) [S memory docs: contradictions resolved arbitrarily].
9. Scripts: `--help` exits 0, no unexplained magic constants (heuristic), `shellcheck`/`ruff` pass, no network calls without declaration, no secrets (gitleaks) [S1 scripts checklist, S7 security].
10. Freshness: `metadata.last_reviewed` present; warn past interval, fail past 2x; `status: deprecated` skills must have `disable-model-invocation: true` and a replacement pointer; fast-moving skills have `references/sources.md`.
11. Every skill has `evals/` with >=3 cases and a 20-query trigger set (build up gradually; start by failing only for skills touched in the PR) [S1, agentskills.io].
12. CODEOWNERS entry for every skills/<name>/ [C ToB].
13. Spell/markdown lint (codespell, markdownlint) [C awesome-copilot].
14. Test-count: the 5 skills with no tests must get tests before their expansion merges [L].

Nightly or pre-release (costs money):
15. `claude plugin eval . --trust-plugin --json results.json --threshold 0.8 --model <pinned> --judge-model <pinned> --no-publish --max-cost-usd <cap>` on tag `smoke` per PR, full suite nightly [S6].
16. Trigger sweep with confusion matrix across sibling skills; fail on recall drop >10pp or any should-not trigger rate >=0.5 [agentskills.io].
17. With/without delta report; fail if delta <= 0 for uplift skills (flag for retirement), do not fail encoded-preference skills on absolute delta alone [S6, blog 2026-03-03].
18. Cross-model run (Haiku, Sonnet, Opus) before release [S1].
19. Token regression: SKILL.md tokens and mean run tokens per case vs main; fail on >20% growth without a pass-rate gain [agentskills.io "cost vs benefit delta"].

Release hygiene: bump `metadata.version` and `plugin.json` version together; tag; pin marketplace entry `sha`; run `claude plugin validate` on the marketplace root; archive eval JSON per release.

---

## 10. Open items / NEEDS_RESEARCH
- Exact character value of the 1%-of-context listing budget per model; measure locally with `/doctor`/`/context` after install.
- Whether `claude plugin eval` is generally available to all accounts (docs mention "early access" troubleshooting entries); verify with `claude plugin eval --help`.
- Cursor official rules page (fetch redirected to untrusted host); date and primary text of Anthropic "Effective context engineering"; primary source for IFScale 68% figure; re-verify "Lost in the middle" citation.
- No controlled study found isolating effect of examples vs rules vs rationale inside SKILL.md; SkillsBench has no length-matched control. Treat section 5 guidance as vendor best practice plus indirect research, and validate with this repo's own with/without evals.
- Trail of Bits authoring standard (AGENTS.md) not retrieved.
