# Category 3 research: Frontend, Mobile, UI & Motion (11 skills)
Date of research: 2026-12-11. Method: read each SKILL.md plus audit.json; grep'd references for stale APIs; web searches (primary sources preferred). Repo untouched.
Audit facts: none of the 11 has a failure catalog or checklist (audit flags `failure:false, checklist:false` for all). `brand-assets` and `i18n` also lack an anti-pattern section. Only `mobile-ui`, `i18n`, `frontend`, `state-management`, `routing`, `web-ui` have no templates/.

Conventions used below. Sections tagged [S] = SKILL.md (lean), [R] = references/, [X] = scripts/, [T] = templates/. "NEEDS_RESEARCH" = could not source in this pass. Source dates are publication/release dates where the source showed one, else "undated page, retrieved 2026-12-11".

Shared source list (referenced by short key):
- NEXT16 = https://nextjs.org/blog/next-16 (Next.js 16, 2025-10-21) and https://nextjs.org/docs/app/building-your-application/upgrading/version-16 (undated)
- REACT192 = https://react.dev/blog/2025/10/01/react-19-2 (2025-10-01)
- VT = https://web.dev/blog/same-document-view-transitions-are-now-baseline-newly-available (2025-10-16); https://developer.chrome.com/blog/view-transitions-in-2025 (2025)
- WCAG22 = https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/ (WCAG 2.2 Recommendation 2023-10-05)
- LG = https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass (Apple, 2025; WWDC25 session 323 https://developer.apple.com/videos/play/wwdc2025/323/)
- FEA = https://platform.claude.com/cookbook/coding-prompting-for-frontend-aesthetics (Anthropic cookbook, 2025-10-21)

---------------------------------------------------------------------
## 1. anti-slop (151 lines, ~2717 tok; refs 5, scripts 1, templates 2, tests 1)
**Current state.** One file mixes UI slop, logo stress tests, color 60-30-10, motion, and non-UI slop (mock arrays, comments, sycophancy). Heavy on prohibitions ("Zero purple gradients"), light on positive design process. Hardcodes `zinc-950`, Apple spring "160-220ms", `-0.035em` tracking as universal fixes. At 2717 tokens it is the largest of the 11 and duplicates logo content that `brand-assets` also owns (4 stress tests appear in both).

**Gaps vs. current practice.**
- Pure ban-lists get replaced by the next default: Anthropic's own guidance says models converge on a new default font (e.g. Space Grotesk) after Inter is banned, so the skill needs a *positive generation procedure* (commit to an aesthetic direction, pick type/color from the brief) not just a blacklist [FEA; secondary summary at https://claude.com/resources/articles/improving-frontend-design-through-skills]. Exact wording NEEDS_RESEARCH (page text fragmentary).
- Prescribing `zinc-950` neutrals everywhere is itself a slop tell ("dark zinc + one accent" is the 2025-26 default). Needs "choose against the domain" rule.
- No separation of "slop in UI" vs "slop in code/prose/commits"; no severity tiers; no detector precision notes (script false-positives on legitimate emoji in user content, tutorials, test fixtures).
- No before/after worked example; no review rubric an agent can score.

**Concrete additions.**
- [S] Slim to ~90 lines: router table (UI slop -> `ui`/`web-ui`; logo -> `brand-assets`; mascot -> `2d-mascot-motion`; code slop stays). Move logo stress tests and 60-30-10 pie fully to refs (delete duplicate from `brand-assets` or point one way).
- [S] "Direction-first" procedure (5 steps): (1) one-sentence audience+tone, (2) pick ONE reference aesthetic and 2 named exemplars, (3) choose display+body type from the brief and justify in one line, (4) palette as 5-7 OKLCH tokens, (5) one signature layout move that is domain-specific. Output a 6-line "Design Intent" block before code.
- [S] Slop severity table: S1 (ship-blocking: emoji controls, base64 raster in svg, mock persistence, fake metrics/testimonials), S2 (default-font + purple gradient + 3 identical cards), S3 (comment restatement, filler copy).
- [R] `slop-review-rubric.md`: 10-item 0/1/2 scorecard (type specificity, palette provenance, layout derived from data, empty/error states designed, motion purposeful, copy specific, icons consistent stroke, density, imagery real, a11y). Pass >= 15/20.
- [R] `worked-example-before-after.md`: one dashboard prompt, slop output vs corrected output with the Design Intent block.
- [R] Rewrite as "when a ban is legitimate": emoji OK in user-generated content/chat; gradients OK when brand-defined.
- [X] Extend `sanitize_ai_slop.py` with `--severity`, an allowlist file (`.slopallow`) and JSON output; add fixtures for false positives.

**Anti-patterns / failure signatures.**
1. Fix removes Inter, output switches to Space Grotesk/Poppins everywhere -> blacklist-only guidance -> require a justified type choice from brief + test: two different briefs must yield different families.
2. Every page = hero + 3 feature cards + CTA band -> layout chosen before content -> start from the data hierarchy; write the information inventory first.
3. "Zinc-950 + indigo accent" dark UI regardless of domain -> skill itself prescribes it -> make palette derive from domain/brand tokens.
4. Detector flags test fixtures/user content as slop -> no allowlist -> `.slopallow` + path excludes.
5. Skill content duplicated across `anti-slop`/`brand-assets`/`ui` drifts -> three owners -> single owner per topic, others link.

**Verification.** `python3 skills/anti-slop/scripts/sanitize_ai_slop.py --path <dir> --strict` exits 0 AND the generated Design Intent block exists in the PR description AND rubric score >= 15/20 recorded. Prompts that SHOULD trigger: "this landing page looks like every AI site, make it feel designed"; "audit this PR for AI slop before I merge". Near-miss: "add a loading spinner to the button" (plain component task, no slop audit asked).

**Sources.** FEA (2025-10-21); https://claude.com/resources/articles/improving-frontend-design-through-skills (2025); WCAG22 for contrast items. Claims about "dark zinc + accent as 2025-26 default" = NEEDS_RESEARCH (practitioner observation, unsourced).

**Priority: H.** It is the front-door quality gate for all UI output; the fix (positive procedure + rubric) is cheap and mostly SKILL.md trimming.

---------------------------------------------------------------------
## 2. ui (173 lines, ~2949 tok; refs 5, scripts 2, templates 12, tests 2)
**Current state.** Design-system skill built around 4 "art movements" (Tactical, Swiss, Wabi-Sabi, CAD) with hex palettes, sub-pixel lighting, OLED noise overlays, Web Audio "acoustic clicks", "Cupertino acrylic blur 24-32px saturate 180%", Reanimated 3 and Impeller references. Mentions React 19 / Tailwind v4 in header.

**Outdated / risky items flagged.**
- "Cupertino Acrylic Blur" is pre-iOS 26. Apple's current system material is Liquid Glass; standard SwiftUI/UIKit components adopt it on recompile with the iOS 26 SDK, and Apple says to use it sparingly on custom controls [LG]. A hand-rolled blur panel on iOS 26 conflicts with system bars.
- "Reanimated 3": Reanimated 4 is stable, New-Architecture-only, worklets moved to `react-native-worklets`, adds CSS-style animations; public API has no breaking changes from 3.x [https://swmansion.com/blog/reanimated-4-stable-release-the-future-of-react-native-animations-ba68210c3713 (2025); https://docs.swmansion.com/react-native-reanimated/docs/guides/migration-from-3.x/]. Also in `mobile-ui` and `ui/references/universal-mobile-motion-architecture.md`.
- Tailwind v4: config is CSS-first (`@import "tailwindcss"`, `@theme`); `tailwind.config.js` is optional/legacy, not removed [https://tailwindcss.com/blog/tailwindcss-v4 (2025-01)]. Skill says v4 but gives no v4 token recipe. (Palette-in-OKLCH claim: NEEDS_RESEARCH against tailwindcss.com/docs/colors.)
- Micro-click audio (Web Audio) has no autoplay/reduced-sensory/opt-out rule; OLED noise overlay has no perf note.

**Gaps.**
- No token architecture (primitive -> semantic -> component tokens), no dark/light/high-contrast strategy, no density modes; tokens exist only as hex lists.
- Accessibility not a gate: WCAG 2.2 AA new criteria (2.4.11 focus not obscured, 2.5.7 dragging alternative, 2.5.8 target >= 24x24 CSS px, 3.3.8 accessible auth) absent [WCAG22]. Note platform targets (44pt / 48dp) are stricter than the 24px minimum; say both.
- Movement picker is domain-keyed but gives no decision rule for conflicts or when none fits (e.g., enterprise forms, healthcare).
- 12 templates but SKILL.md lists none; 2.9k tokens is the second-largest SKILL.md.

**Concrete additions.**
- [S] Cut to ~110 lines: keep movement decision matrix + 6 invariants; move palettes/component lists into the existing refs.
- [S] "Design-system build order" procedure: 1 brief -> 2 token tiers -> 3 type scale -> 4 component inventory -> 5 states (default/hover/focus-visible/active/disabled/loading/error/empty) -> 6 modes -> 7 a11y gate -> 8 verify.
- [R] `tokens-three-tier.md`: JSON/CSS example, Tailwind v4 `@theme` mapping, Style Dictionary or plain CSS variables output, naming rules, 1 worked example (button).
- [R] `a11y-gate-wcag22.md`: checklist of WCAG 2.2 AA items mapped to CSS/HTML techniques; contrast pairs table; focus ring spec (>= 2px, offset, never `outline:none` without replacement).
- [R] `apple-liquid-glass-vs-web-glass.md`: when to use system material vs CSS `backdrop-filter`; fallback for `prefers-reduced-transparency` (NEEDS_RESEARCH on browser support) and contrast-over-blur rule.
- [R] Update mobile motion ref to Reanimated 4 + `react-native-worklets` Babel plugin note.
- [T] Index the 12 templates in a table in a ref (not SKILL.md).
- [X] Extend `verify_ui_tokens.py`: fail on raw hex in components outside token files; compute WCAG contrast for declared fg/bg token pairs; JSON report.

**Anti-patterns / failure signatures.**
1. Hex literals scattered through components; dark mode = invert filter -> no semantic tokens -> two-tier tokens + lint.
2. Blur panel unreadable over busy content -> glass without contrast scrim -> min 4.5:1 text contrast measured over worst-case background or use opaque surface.
3. Focus ring clipped or hidden under sticky header (fails 2.4.11) -> `overflow:hidden` / sticky overlap -> `scroll-padding-top`, ring outside overflow, keyboard test.
4. Two movements blended (Swiss headlines + CAD grid + Wabi-Sabi grain) -> no single-movement rule enforced in review -> add rule to rubric.
5. Click-sound plays on mount/for all users -> no consent/mute -> default off, `prefers-reduced-motion`-aware toggle.

**Verification.** `python3 skills/ui/scripts/verify_ui_tokens.py --path . --strict`; `verify_frontend_quality.py`; axe-core/Playwright run: zero violations at 4 viewports; grep proves no raw hex outside token files: `rg -n '#[0-9a-fA-F]{3,8}\b' src --glob '!**/tokens*'` returns nothing. Prompts that SHOULD trigger: "set up a design system with tokens and dark mode for our Next app"; "make our settings UI feel like Swiss editorial design". Near-miss: "center this div" (one-off CSS fix).

**Sources.** LG; WCAG22; Reanimated links above; Tailwind blog above; Apple HIG overview https://developer.apple.com/design/human-interface-guidelines/ (undated).

**Priority: H.** Largest skill, stale platform claims, and every other UI skill depends on its tokens; trimming + a11y gate has high yield.

---------------------------------------------------------------------
## 3. web-ui (170 lines, ~1458 tok; refs 2, scripts 1, tests 1)
**Current state.** Container queries with size-only `@container`, View Transitions via `document.startViewTransition` (same-document only, JS wrapper), OKLCH tokens + `color-mix`, fluid `clamp()` type. Mentions Tailwind v4. No reduced-motion handling for View Transitions (grep shows no `prefers-reduced-motion`).

**Status check (as of Dec 2026).**
- Same-document View Transitions: Baseline Newly available since Firefox 144 (2025-10-14) [VT]. Cross-document (`@view-transition { navigation: auto }`): Chrome 126+; Firefox/Safari status NEEDS_RESEARCH (sources conflicted: web-features explorer says limited, Mozilla bug says MPA unsupported) [https://web-platform-dx.github.io/web-features-explorer/features/cross-document-view-transitions]. The `if (!document.startViewTransition)` guard in the skill is still correct but is now needed only for older browsers; skill never mentions `view-transition-class`, types, or cross-document.
- Anchor positioning (Chrome 125, in Interop 2025) was expected to reach Baseline in 2025 (https://web.dev/blog/whats-new-in-web-io2025); actual Baseline date NEEDS_RESEARCH. `<dialog>`/`popover` are Baseline layered-UI patterns (https://web.dev/blog/baseline-digest-dec-2025). Invoker commands mentioned in digest (status NEEDS_RESEARCH).
- Container style queries, scroll-driven animations, `@starting-style`, `text-wrap: balance`, `field-sizing`, `light-dark()`: Baseline status NEEDS_RESEARCH; do not assert in the skill without checking https://web.dev/baseline/2025 and MDN compat tables.

**Gaps.**
- Container queries: no `container-type: inline-size` vs `size` trade-off, no `cqi` units, no style-query mention, no naming collision guidance, no rule for when media queries are still right (page-level layout, `prefers-*`, `hover`/`pointer`).
- View Transitions: missing `@media (prefers-reduced-motion: reduce)` override, missing `view-transition-name` uniqueness rule (duplicate name aborts the transition), no `startViewTransition` + framework interplay (React `<ViewTransition>` status NEEDS_RESEARCH), no CLS/INP caveats, no types.
- OKLCH: no gamut/fallback strategy (`@supports (color: oklch(0 0 0))`), no contrast verification (OKLCH L is not WCAG contrast), no `color-mix(in oklch)` hover/state derivation recipe, no APCA/WCAG2 note.
- No logical-properties/responsive-image/`dvh`/`svh` viewport units guidance; no Core Web Vitals link.

**Concrete additions.**
- [S] Decision table "media query vs container query vs container style query vs `clamp()`" (6 rows).
- [S] Progressive-enhancement rule: wrap in `@supports`/feature check; baseline policy: "Baseline Widely available = default; Newly = with fallback; Limited = enhancement only" (cite web-features).
- [R] `view-transitions-playbook.md`: same-doc recipe with reduced-motion guard, unique-name rule, list->detail morph example, cross-doc opt-in snippet marked "Chromium-only unless re-verified", debugging in DevTools Animations panel.
- [R] `oklch-token-recipe.md`: 1 primary hue -> 11-step lightness ramp, chroma clamp, dark-mode mirror, `color-mix` states, contrast-check script step.
- [R] `modern-css-status.md`: table feature | Baseline status | date checked | fallback; refreshed each quarter (NEEDS_RESEARCH rows stay marked).
- [X] Extend `verify_web_ui_hygiene.py`: flag `view-transition-name` without reduced-motion guard, duplicate static names, `@media (min-width)` inside component files, `100vh` (suggest `dvh`).

**Anti-patterns / failure signatures.**
1. Transition silently skipped, console warns "duplicate view-transition-name" -> same name on several list items -> set name per-item at click time or use `view-transition-class`.
2. Card breaks when dropped in sidebar -> viewport media query -> container query on wrapper.
3. Container query never fires -> `container-type` set on the element being styled (an element cannot query itself) -> put on parent.
4. OKLCH colors look right but fail 4.5:1 -> L-equal != contrast-equal -> compute WCAG ratio in CI.
5. Page jank on nav -> transition wraps heavy DOM swap -> keep updateCallback fast, name only 1-3 elements.

**Verification.** `python3 skills/web-ui/scripts/verify_web_ui_hygiene.py --path . --strict`; Playwright with `reducedMotion: 'reduce'` asserts `document.getAnimations().length === 0` after navigation; Lighthouse CLS < 0.1. Prompts: "make this card component responsive inside a resizable sidebar"; "add a smooth list-to-detail transition without a library". Near-miss: "add dark mode to this Flutter app" (not web CSS).

**Sources.** VT (2025-10-16); https://developer.chrome.com/blog/view-transitions-in-2025; https://web.dev/baseline/2025; https://web.dev/blog/baseline-digest-dec-2025 (2025-12); https://web.dev/blog/whats-new-in-web-io2025 (2025-05). Other statuses NEEDS_RESEARCH.

**Priority: H.** Small file, directly user-visible, and its platform claims move quickly; adding a dated status table + reduced-motion rule is cheap.

---------------------------------------------------------------------
## 4. mobile-ui (48 lines, ~843 tok; refs 3, scripts 1, tests 1)
**Current state.** Compact breakpoint matrix (Compact < 600, Medium 600-839, Expanded >= 840), 3 invariants (active window bounds, safe areas + 200% text, 44pt/48dp touch + springs), references a playbook at `skills/skillbuilder/playbooks/mobile-responsive.md`. Lean, good. References file says "iOS 18/19 HIG" (there is no iOS 19; Apple jumped to iOS 26) and mentions Reanimated 3.

**Outdated / flagged.**
- "iOS 18/19 HIG" in `references/apple-hig-and-material3.md` line 11: platform naming is now iOS 26 / Liquid Glass [LG]. Fix.
- Window size classes: Material adaptive library now supports Large (>= 1200dp) and Extra-large (>= 1600dp) width classes (`currentWindowAdaptiveInfo()` gained them in 1.3.0-alpha01; 1.3.0 is in RC/beta per release page) [https://developer.android.com/jetpack/androidx/releases/compose-material3-adaptive]. Exact dp thresholds: NEEDS_RESEARCH (check https://developer.android.com/develop/adaptive-apps/guides/build-adaptive-navigation and window-size-classes page). Skill's 3-class table stops at Expanded.
- `NavigationSuiteScaffold` default picks bar vs rail from window size class (bar for compact width/height or tabletop, rail otherwise) [https://developer.android.com/develop/adaptive-apps/guides/build-adaptive-navigation]; skill hardcodes `NavigationBar`/`NavigationRail`.
- Android 16 / API 36 behavior (large-screen orientation/resizability restrictions ignored): NEEDS_RESEARCH.
- Edge-to-edge is enforced on Android 15+ target SDK 35 (NEEDS_RESEARCH to cite); skill mentions `WindowInsets.systemBars` only.
- Reanimated 4 / New Architecture-only note for RN row.

**Gaps.** No SwiftUI iOS 26 items (floating tab bar, `.tabBarMinimizeBehavior`, glass toolbars, `scrollEdgeEffect` — API names NEEDS_RESEARCH, verify in Apple docs before adding); no foldable/posture details; no keyboard/pointer/iPadOS windowing; no per-platform "do not do this" list; no checklist; no testing recipe (Xcode previews at size classes, Compose `@PreviewScreenSizes`, Paparazzi/Roborazzi, Maestro) ; no accessibility (VoiceOver/TalkBack order, Dynamic Type XXXL, font scale 200%).

**Concrete additions.**
- [S] Add Large/Extra-large rows marked "verify thresholds" until sourced; add decision rule "never branch on device model; branch on window size class + posture".
- [S] 12-item pre-merge checklist (safe areas, IME, 200% font, 44/48 targets, landscape, split-screen/Stage Manager, foldable posture, RTL mirror, dark mode, reduced motion, screen reader order, back gesture/predictive back).
- [R] `swiftui-ios26-adaptive.md` (NavigationSplitView, `ViewThatFits`, `AnyLayout`, Liquid Glass adoption per LG; recompile-first rule).
- [R] `compose-adaptive-recipes.md`: `NavigationSuiteScaffold` + `ListDetailPaneScaffold` + `SupportingPaneScaffold` skeletons; `calculatePaneScaffoldDirective`.
- [R] `testing-matrix.md`: device/size matrix + commands (`xcodebuild test -destination`, `./gradlew verifyRoborazzi*` NEEDS_RESEARCH on exact task names).
- [X] Extend hygiene script: flag `UIScreen.main.bounds`, `Dimensions.get`, fixed `.frame(width:)`, `statusBarsPadding` w/o ime, hardcoded `screenWidthDp`.

**Anti-patterns / failure signatures.**
1. Layout broken in iPad split view / Android freeform -> `UIScreen.main.bounds`/`Resources.displayMetrics` -> use size class / `LocalWindowInfo`.
2. Last text field hidden by keyboard -> no `imePadding()`/`safeAreaInset` -> add inset + `scrollTo` on focus.
3. Clipped text at 200% font -> fixed `height:` -> `minHeight`/`heightIn(min)`.
4. Back swipe feels wrong on Android 14+ -> custom back handling without predictive-back callbacks -> use `BackHandler`/`PredictiveBackHandler` (verify current API).
5. Tab bar content covered on iOS 26 -> assuming opaque bar -> rely on `safeAreaInset`/system scroll-edge behavior.

**Verification.** `python3 skills/mobile-ui/scripts/verify_mobile_ui_hygiene.py --path . --strict`; run UI tests at compact 360x800, medium 700x1000, expanded 1280x800; screenshot diff. Prompts: "make this SwiftUI screen a two-column layout on iPad"; "my Compose app looks stretched on a foldable". Near-miss: "design a logo for my iOS app" (brand-assets).

**Sources.** LG; android adaptive release page and navigation guide above; Reanimated links; https://developer.android.com/develop/ui/compose/layouts/adaptive (undated, NEEDS_RESEARCH to confirm content). Android 15/16 specifics NEEDS_RESEARCH.

**Priority: H.** Shortest, highest-drift skill (new OS design language, new size classes); adding checklist and iOS 26/Material adaptive recipes is cheap.

---------------------------------------------------------------------
## 5. frontend (173 lines, ~1788 tok; refs 2, scripts 1, templates 0, tests 1)
**Current state.** RSC-by-default, leaf `"use client"`, state-scope matrix, React 19 `useActionState` + `useOptimistic` example, Zod in Server Actions. Header says "Governs React 19, Next.js, and Flutter" but the body is React/Next only (no Flutter content; mismatch). No React 19.2 or Next 16 coverage.

**Outdated / gaps.**
- React 19.2 (2025-10-01): `<Activity>` (visible/hidden preserves state), `useEffectEvent`, `cacheSignal` (RSC), partial pre-rendering APIs [REACT192]. React Compiler 1.0 stable (2025-10-07): manual `useMemo`/`useCallback` largely unnecessary when enabled (NEEDS_RESEARCH exact guidance on opt-out/ESLint plugin from https://react.dev/learn/react-compiler).
- Next.js 16 (2025-10-21): Turbopack default, Cache Components (`cacheComponents: true`, `"use cache"`) replacing implicit caching, `proxy.ts` replacing `middleware.ts`, fully async `params`/`searchParams`/`cookies()`/`headers()` [NEXT16]. Skill never states a Next version or which caching model is active; reference mentions `revalidateTag` only.
- Security: RSC/Server Action vulnerabilities were reported in 2025-26 (a third-party mention of RSC CVEs was seen but not verified): NEEDS_RESEARCH; add "pin patched React/Next versions, treat Server Actions as public endpoints (auth + authz + Zod in every action)".
- No error-boundary/`error.tsx` pattern, no `<Suspense>` streaming rules, no form pending/field-error UX pattern, no data-fetch waterfall rule, no bundle-budget rule, no `useEffect` "you might not need" decision list, no Flutter section.

**Concrete additions.**
- [S] Fix scope line (drop Flutter or add a pointer to a Flutter ref); add "Version gate: detect `next`/`react` versions from package.json first, then branch (Next <=15 implicit cache vs 16 Cache Components)".
- [S] Effect decision rule: derived state -> compute in render; event -> handler; sync external system -> `useEffect`; non-reactive callback in effect -> `useEffectEvent`; preserve hidden UI state -> `<Activity>`.
- [S] Server Action checklist (6 items): authn, authz/tenant scope, Zod parse, return typed result (no throws for expected errors), revalidate precisely, rate-limit.
- [R] `react-19-2-and-compiler.md`, `nextjs-16-caching-and-proxy.md` (flow: static shell + `"use cache"` + Suspense dynamic holes; how `cookies()` inside cached scope fails: read outside and pass in [secondary: https://dev.to/pockit_tools/nextjs-16-migration-guide-turbopack-proxy-cache-components-and-every-breaking-change-explained-35ci, unverified; confirm in NEXT16 docs]).
- [R] `forms-and-pending-ux.md` with full example including `useFormStatus`, field errors, a11y (`aria-invalid`, focus on first error).
- [T] `templates/`: server-action-with-zod.ts, error-boundary.tsx, suspense-skeleton.tsx.
- [X] Extend `verify_frontend_architecture.py`: flag `"use client"` on `page`/`layout`, inline `fetch` in components, Server Actions missing a `safeParse`/auth call, `useEffect` that sets state from props.

**Anti-patterns / failure signatures.**
1. Hydration mismatch warning -> `Date.now()`/`Math.random()`/`window` in render -> move to effect or `suppressHydrationWarning` only for time stamps; pass server value.
2. Waterfall: sequential awaits in server component -> `Promise.all` / parallel Suspense branches.
3. Entire page client bundle huge -> `"use client"` at page root -> push to leaves; verify with bundle analyzer.
4. Stale data after mutation -> missing revalidation or wrong tag -> map each action to a tag/path in a table.
5. Infinite effect loop -> object/array in deps -> memoize, derive, or restructure (compiler not a fix).

**Verification.** `python3 skills/frontend/scripts/verify_frontend_architecture.py --path . --strict`; `next build` bundle table shows no route > budget; `rg '"use client"' app | rg 'page|layout'` empty; React DevTools profiler test for rerender counts. Prompts: "build a profile form with server action and optimistic update"; "why is my Next page shipping 400KB of JS". Near-miss: "set up a Postgres schema" (database skill).

**Sources.** REACT192 (2025-10-01); React Compiler 1.0 date per https://react.dev/blog (listing, 2025-10-07; verify on react.dev/blog/2025/10/07/react-compiler-1); NEXT16 (2025-10-21). Security claim NEEDS_RESEARCH.

**Priority: H.** Most-used skill in this category; version drift is the main risk; adding version gate is cheap.

---------------------------------------------------------------------
## 6. routing (117 lines, ~1337 tok; refs 2, scripts 1, templates 0, tests 1)
**Current state.** 5 gates; App Router tree; async `params` (`Promise<{...}>`, correct for Next 15/16); `loading.tsx`/`error.tsx` mandatory per dynamic segment; layout depth ceiling 4. References show `middleware.ts` (line 30-33 of `nextjs-app-router-patterns.md`) and the skill's Gate 1 says "middleware". Names React Router v7, TanStack Router in intro but body has no content for them.

**Outdated / flagged.**
- Next.js 16 renames `middleware.ts` to `proxy.ts` (Node runtime); `middleware.ts` still works but is deprecated [NEXT16 and migration guide]. Edge-runtime wording ("Edge Path Sanitization") is stale for proxy. Do not rely on proxy alone for authorization (NEEDS_RESEARCH: cite the Next data-security guidance https://nextjs.org/docs/app/guides/data-security); the rule "auth check in the data layer" belongs here.
- "Layout nesting ceiling = 4" is an invented limit (no source): mark as a local heuristic, not a rule.
- Missing: `not-found.tsx`, `global-error.tsx`, `template.tsx`, `default.tsx` for parallel routes (required to avoid 404 on hard nav), `unauthorized.tsx`/`forbidden.tsx` (NEEDS_RESEARCH exists/stable in 16), `generateStaticParams`, `Link` prefetch behavior and Next 16 incremental prefetch/layout dedup (NEXT16), typed routes (`typedRoutes`), React Router v7/TanStack Router sections.
- Flutter ref covers GoRouter only; `go_router` current version/maintenance status NEEDS_RESEARCH.

**Concrete additions.**
- [S] Router selector table: Next App Router | React Router v7 (framework/data mode) | TanStack Router (type-safe search params) | GoRouter | native (NavigationStack / Navigation Compose) with one-line "choose when".
- [S] URL-as-state rule: filters/sort/page/tab/modal in URL; parse with Zod/`nuqs`; never mirror into `useState`.
- [S] Step-by-step "add a route" procedure (7 steps incl. params validation, loading/error/not-found, metadata, auth in data layer, link prefetch, test).
- [R] `nextjs-16-proxy-and-auth.md`: migration from `middleware.ts` to `proxy.ts` with a codemod/check (NEEDS_RESEARCH: official codemod name), matcher config, what must stay out of proxy.
- [R] `parallel-and-intercepting-routes.md`: modal-over-list example with `@modal`, `(.)photo/[id]`, `default.tsx`, deep-link fallback, close = `router.back()`.
- [R] `deep-links-and-redirects.md`: canonical URLs, 301/308, trailing slash, locale prefixes (links to i18n), mobile universal/app links (Apple/Google docs NEEDS_RESEARCH).
- [X] Extend verifier: flag dynamic segments missing `error.tsx`/`not-found`, `@slot` without `default.tsx`, `middleware.ts` on Next >= 16, `params` not awaited.

**Anti-patterns / failure signatures.**
1. Hard refresh on modal URL shows 404 -> missing `default.tsx` in parallel slot -> add `default.tsx` returning `null`.
2. Auth bypass via direct Server Action/data call -> auth only in proxy/middleware -> check in data access layer.
3. `Type 'Promise<...>' is not assignable` or "params should be awaited" -> sync access on Next 15/16 -> `await params`.
4. Redirect loop -> proxy redirects `/login` to itself -> exclude via matcher.
5. Back button leaves site after filter change -> `router.push` per keystroke -> `replace` + debounce.

**Verification.** `python3 skills/routing/scripts/verify_routing_architecture.py --path . --strict`; `next build` generates typed routes without error; Playwright: deep-link every route, refresh on modal route returns 200, back button path assertion. Prompts: "add an intercepting photo modal route"; "migrate middleware to proxy in Next 16". Near-miss: "how do I fetch data in a server component" (frontend).

**Sources.** NEXT16 (2025-10-21; middleware->proxy confirmed in release page via search summary); other items NEEDS_RESEARCH as marked.

**Priority: M.** Content mostly still correct; the proxy rename and parallel-route `default.tsx` are the main fixes.

---------------------------------------------------------------------
## 7. state-management (124 lines, ~1329 tok; refs 2, scripts 1, templates 0, tests 1)
**Current state.** Five gates; TanStack Query key factory + optimistic update (`onMutate`/`onError`/`onSettled`) in v5 style (object signatures, correct `cancelQueries`); Zustand store with selectors. Header names Jotai, XState, Signals but body has little on them. Gate 2 recommends hand-rolled `status` enum and lists `isLoading` as an anti-flag, but TanStack v5 already returns a status union (`pending|error|success`) and `isPending`/`isLoading` semantics changed in v5 (`isLoading` = `isFetching && isPending`) [https://tanstack.com/query/v5/docs/framework/react/guides/migrating-to-v5].

**Flagged.**
- v5 renames: `cacheTime` -> `gcTime` (default 5 min -> verify: search showed "10 minutes" for gcTime default in one snippet; v5 docs: confirm), `keepPreviousData` -> `placeholderData: keepPreviousData`, `useQuery` suspense flag -> `useSuspenseQuery`. Check `references/tanstack-query-caching-patterns.md` for stale names (not grepped for `cacheTime`: grep found none in SKILL.md).
- Zustand v5: `create` no longer accepts equality fn; use `useShallow` (from `zustand/shallow`) or `createWithEqualityFn` (`zustand/traditional`); object-returning selectors without `useShallow` can cause "maximum update depth" loops [https://zustand.docs.pmnd.rs/migrations/migrating-to-v5]. Skill's selector rule should include `useShallow`.
- XState v5: `createMachine` + `setup({types, actions, guards, actors})`, `createActor` replaces `interpret` [https://stately.ai/docs/migration; https://stately.ai/docs/setup]. Skill has no XState example.
- `queryOptions()` / `mutationOptions` helpers (v5): query-key factories can return `queryOptions` for type-safe reuse in `useQuery`, `prefetchQuery`, `useSuspenseQuery`; `mutationOptions` existence: NEEDS_RESEARCH on version introduced.
- With React 19 Actions + RSC, "server state in TanStack Query" is not always right: RSC fetch + `use()`/Suspense or Server Action revalidation can replace it. Skill conflicts mildly with `frontend` matrix; add tie-breaker.
- Signals: no concrete content (Preact signals, Angular signals, TC39 Signals proposal status NEEDS_RESEARCH).

**Concrete additions.**
- [S] Decision tree (not 5 gates only): remote data? -> RSC/TanStack Query; cross-component client UI -> Zustand/Jotai; multi-step with illegal states -> XState; form -> React Actions/RHF; URL -> router.
- [S] Rule: model `status` by discriminated union (type-level), not boolean flags; prefer library-provided status over reinventing.
- [R] `tanstack-query-v5-cookbook.md`: `queryOptions` factories, `staleTime` vs `gcTime` table, `placeholderData`, infinite queries, `useSuspenseQuery` + `prefetchQuery` SSR hydration (`HydrationBoundary`), optimistic via `useMutation` `variables` (UI-only) vs cache write, offline `networkMode`, persistence.
- [R] `xstate-v5-recipes.md`: wizard/checkout machine with `setup`, guards, invoked promise actor, `@xstate/react` `useMachine`, test with `createActor` + snapshot assertions; includes state diagram.
- [R] `zustand-v5-recipes.md`: slices, `persist` with versioned `migrate`, `useShallow`, devtools, store-per-request for SSR (avoid global store leaking between requests in Next).
- [X] Extend `verify_state_hygiene.py`: flag `cacheTime`, `keepPreviousData:` option form, `useStore()` without selector, selector returning new object without `useShallow`, server data copied into `useState`/store.

**Anti-patterns / failure signatures.**
1. "Maximum update depth exceeded" after Zustand v5 upgrade -> selector returns new object each call -> `useShallow`.
2. Data flashes empty on param change -> v4 `keepPreviousData` copy-pasted -> `placeholderData: keepPreviousData`.
3. Optimistic UI stuck wrong after error -> no rollback/`onSettled` invalidate -> pattern in skill + test with forced 500.
4. User A sees User B's data in SSR -> module-level Zustand store or shared `QueryClient` on the server -> create per request.
5. Everything refetches on focus unexpectedly -> default `staleTime: 0` -> set per-query `staleTime` by data volatility.

**Verification.** `python3 skills/state-management/scripts/verify_state_hygiene.py --path . --strict`; Vitest: mutation failure test asserts cache restored; React DevTools "highlight updates" shows no whole-tree rerender; XState machine tested via `createActor` for each transition and an illegal event is ignored. Prompts: "add optimistic like button with rollback"; "model this checkout wizard so you can't skip steps". Near-miss: "why does my SQL query use a seq scan" (database).

**Sources.** TanStack v5 migration (undated, retrieved 2026-12-11); Zustand v5 migration (undated); XState migration/setup docs (undated). Default gcTime value: NEEDS_RESEARCH (verify on v5 important-defaults page). Signals content NEEDS_RESEARCH.

**Priority: H.** Concrete, version-specific errors are exactly what agents get wrong; scripts can enforce them cheaply.

---------------------------------------------------------------------
## 8. i18n (109 lines, ~1167 tok; refs 2, scripts 1, templates 0, tests 1; no anti-pattern section)
**Current state.** Five gates (locale negotiation, no hardcoded text, ICU plurals, logical CSS, `Intl` formatting); next-intl example; en/ar JSON (but the file shows only `en.json` content; the Arabic file promised in the heading is not shown in the first 75 lines read: verify). Reference covers ICU plurals and RTL mirroring with pseudo-localization (1.4x).

**Gaps / outdated.**
- MessageFormat 2.0 (MF2) reached Stable in CLDR 47 (2025-03) [https://blog.unicode.org/2025/03/unicode-cldr-47-release-messageformat-2.html]; CLDR 48 shipped 2025-10-29 and ICU 78 [https://cldr.unicode.org/downloads/cldr-48]. Skill is ICU1-only (MF1); say MF1 is still the production default in next-intl/formatjs/i18next (library MF2 support: NEEDS_RESEARCH) and flag MF2 as watch item. `Intl.MessageFormat` proposal stage: NEEDS_RESEARCH.
- Arabic plural categories (zero, one, two, few, many, other): file shows only `=0 / one / other` for English, fine; but ar example must use all six CLDR categories; verify the ar JSON. Rule missing: "never use `=1`/`=0` for grammatical logic; use categories, `=0` only for literal zero" (partly addressed in ref, verify).
- No coverage of: bidi isolation (`<bdi>`, `dir="auto"`, `unicode-bidi: isolate`) for user-generated content and mixed-direction strings [https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Logical_Properties for logical props; bdi per W3C i18n search summary; confirm in https://www.w3.org/International/questions/qa-html-dir]; `lang` attribute per element; `Intl.Locale`/`getTextInfo` (NEEDS_RESEARCH); locale-aware sorting `Intl.Collator`, `Intl.ListFormat`, `Intl.RelativeTimeFormat`, `Intl.DisplayNames`; time zones and `Temporal` (status NEEDS_RESEARCH); currency minor units; number system (Arabic-Indic digits) policy; fonts/line-height for CJK, Arabic, Devanagari; text expansion; vertical text; string extraction and translator context (comments, screenshots); TMS workflow (XLIFF/JSON), missing-key fallback behaviour; SEO (`hreflang`, `<html lang dir>`, localized sitemaps); `Accept-Language` negotiation per BCP 47.
- Native: Android `values-*` and `plurals` XML, iOS String Catalogs (`.xcstrings`) not mentioned despite description saying Flutter l10n (ARB) is covered.

**Concrete additions.**
- [S] Add "Never do" list (8 items): concatenation, plural by `n===1`, `toLocaleString()` without locale, physical CSS, hardcoded date formats, string slicing for text truncation (use `Intl.Segmenter`), flag icons for languages, concatenated sentence fragments in JSX.
- [S] 10-step "internationalize a feature" procedure: extract -> key + context note -> ICU -> `Intl` formatting -> logical CSS -> bidi isolation -> pseudo-locale test -> RTL screenshot -> missing-key CI check -> translator review.
- [R] `bidi-and-mixed-content.md` (LTR numbers/URLs/phone in RTL text, `<bdi>`, `dir=auto` on user input, icons that mirror vs not, carousels, progress bars, charts).
- [R] `locale-data-recipes.md`: Intl.* recipes with expected outputs per locale (en-US, de-DE, ar-EG, ja-JP, hi-IN) and the trap list (e.g. Arabic digits).
- [R] `mf2-watchlist.md`: status table (CLDR 47 stable, CLDR 48 draft APIs in Java/C++ per release note), migration guidance, "do not adopt until library X supports" gate.
- [R] `native-i18n.md`: String Catalogs, Android plurals, Flutter ARB.
- [X] Extend `verify_i18n_hygiene.py`: missing-key diff between locales, plural categories missing for target locale (use CLDR plural data), `left/right/margin-left/text-align:left` flags, `toLocaleString()` without arg, pseudo-locale generator `--pseudo`.

**Anti-patterns / failure signatures.**
1. "1 items" in Polish/Russian/Arabic -> only one/other defined -> supply all CLDR categories per locale.
2. Phone number / "(5)" appears reversed in RTL -> no bidi isolation -> `<bdi>` or `dir="auto"`.
3. Text clipped in German/Finnish -> fixed widths -> flexible layout + 1.4x pseudo-locale in CI.
4. Date shows `12/11/2026` to a UK user as Dec -> hardcoded or default `en-US` -> pass `locale` explicitly.
5. Back arrow points wrong way in RTL -> physical icon -> `rtl:` mirror class / `scaleX(-1)` on directional icons only.

**Verification.** `python3 skills/i18n/scripts/verify_i18n_hygiene.py --path . --strict`; build with pseudo-locale and run Playwright screenshots in `ar` with `dir=rtl`; CI diff that every key exists in all locales with valid ICU parse (formatjs `compile --ast` NEEDS_RESEARCH exact flag). Prompts: "add Arabic support and make the layout RTL"; "pluralize this message correctly in Russian". Near-miss: "translate this paragraph to French" (plain translation, not engineering).

**Sources.** CLDR 47 blog (2025-03); CLDR 48 release note (2025-10-29); MDN logical properties; W3C CSS Logical 1 https://www.w3.org/TR/css-logical-1/ (WD 2025-12-04 snapshot seen: https://www.w3.org/TR/2025/WD-css-logical-1-20251204). Intl/Temporal/Collator items NEEDS_RESEARCH.

**Priority: M.** Correct core; additions are many but mostly reference-level, with moderate user demand.

---------------------------------------------------------------------
## 9. 2d-mascot-motion (74 lines, ~1162 tok; refs 3, scripts 1, templates 2, tests 1)
**Current state.** Anti-slop table, `MascotSM` state machine with inputs (`isHovered`, `isThinking`, `lookX/lookY`, triggers, `prefersReducedMotion`), uses `@rive-app/react-canvas`, `rive?.cleanup()`, IntersectionObserver pause, `<35`-node SVG fallback. Concise and concrete.

**Outdated / flagged.**
- Rive's React docs now recommend `@rive-app/react-webgl2` (Rive Renderer, best quality/perf) and describe data binding (ViewModels) as the preferred approach for new work over legacy state-machine inputs; hooks `useViewModel`, `useViewModelInstance`; use `onRiveReady` for pre-render binding [https://rive.app/docs/runtimes/react/data-binding; https://rive.app/docs/runtimes/react/migration-guides]. One migration page still labels `react-canvas` as recommended: conflicting; treat webgl2 as default, canvas as lighter fallback (NEEDS_RESEARCH final status). Each GPU/WebGL2 instance consumes a WebGL context: browsers cap contexts; relevant if multiple mascots on a page.
- Skill's design is all "inputs" (`lookX`, `isHovered`...). Add the data-binding equivalent (ViewModel properties) and a decision rule: ViewModel for data coming from app state, inputs for legacy files.
- Lottie/dotLottie: skill says `.lottie` but dotLottie 2.0 features (theming, state machines) and `@lottiefiles/dotlottie-web` runtime: NEEDS_RESEARCH (search returned nothing).
- Reduced motion: input exists but no guidance on *what* remains (static pose + color cue) vs CSS `@media (prefers-reduced-motion)` detection, and no mention of WCAG 2.2.2 Pause, Stop, Hide (any auto-playing > 5s must be pausable) [https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html, not fetched: NEEDS_RESEARCH to confirm URL]. 
- No accessibility semantics (mascot is decorative: `aria-hidden` or `role="img"` + label if meaningful).
- Mobile runtimes: Rive Flutter/RN/Swift/Android specifics not covered; no file-size/perf budget (e.g., `.riv` KB cap, artboard count).

**Concrete additions.**
- [S] Decision table: Rive (interactive, state-driven) | dotLottie (non-interactive loops, designer handoff) | SVG rig (<35 nodes, no runtime dependency) | CSS (single micro-interaction) with the criteria: interactivity, file size, platform, designer toolchain.
- [S] 8-step mascot pipeline: brief/personality -> silhouette (3 thumbnails, pick 1) -> shape language -> rig plan (bones/pivots) -> states list (<= 6) -> build -> integrate -> verify (perf, a11y, reduced motion).
- [R] `rive-webgl2-data-binding.md`: setup code with `useRive` + `useViewModelInstance` and `onRiveReady`; fallback to inputs; cleanup; multi-instance context limits.
- [R] `mascot-qa-checklist.md`: silhouette 16px, state coverage table (every state has entry/exit), reduced motion, off-screen pause, CLS 0, battery (frame time < 4ms at 60Hz NEEDS_RESEARCH threshold), asset size budget, SSR-safe (dynamic import, no `window` at module scope).
- [R] Add worked example: "support-chat bot mascot" with its state table and Rive input/ViewModel mapping.
- [T] Add a `.riv`-free fallback test HTML to prove SVG rig works without runtime.
- [X] Extend `verify_mascot_assets.py`: warn on `react-canvas` if page has > 1 canvas, `.riv` size > budget, missing `aria-hidden`/`role`, no `prefers-reduced-motion` reference.

**Anti-patterns / failure signatures.**
1. "Too many active WebGL contexts" console warning, oldest mascot goes blank -> one Rive instance per list row -> single shared canvas or pause/destroy off-screen instances.
2. Next.js "window is not defined"/hydration error -> Rive imported at module scope in SSR -> `dynamic(..., { ssr: false })` or client-only leaf.
3. Layout shift when mascot loads -> no reserved box -> fixed aspect ratio container (already in skill).
4. Mascot keeps animating for reduced-motion users or continuously -> flag read once at mount, no listener -> subscribe to media query changes and pause (WCAG 2.2.2).
5. Memory growth across route changes -> missing `rive.cleanup()`/`dispose` -> cleanup in effect return; leak test.

**Verification.** `python3 skills/2d-mascot-motion/scripts/verify_mascot_assets.py --path . --strict`; Lighthouse CLS < 0.1; Chrome DevTools performance trace confirms zero rAF cost when scrolled off-screen; Playwright `reducedMotion: 'reduce'` asserts static state. Prompts: "give my AI app an animated mascot that follows the cursor"; "convert this mascot to an accessible SVG fallback". Near-miss: "add a spinning loader" (generic loading UI).

**Sources.** Rive docs above (undated, retrieved 2026-12-11). dotLottie, WCAG 2.2.2 URL, frame-budget numbers: NEEDS_RESEARCH.

**Priority: M.** Niche but well-structured; the runtime recommendation change and reduced-motion/WebGL-context cases are the main fixes.

---------------------------------------------------------------------
## 10. brand-assets (61 lines, ~1063 tok; refs 3, scripts 2, templates 3, tests 1; no anti-pattern section)
**Current state.** 4 logo stress tests, platform icon matrix (iOS 1024 + squircle, Android 108dp/66dp, favicon 32 + `apple-touch-icon` 180, PWA 192/512 maskable, OG 1200x630), generator + verifier scripts. Duplicates anti-slop's logo content.

**Outdated / flagged.**
- Apple: iOS 26 icons are authored in Icon Composer (layered, `.icon` bundle, Liquid Glass effects), with legacy fallback rendering handled by Xcode (details anecdotal) [https://developer.apple.com/icon-composer/; https://developer.apple.com/documentation/xcode/creating-your-app-icon-using-icon-composer]. Skill's "continuous squircle SVG master 512" is only part of the story: system applies the mask; supply a full-bleed square layered artwork, not a pre-masked squircle (NEEDS_RESEARCH to confirm HIG wording; do not ship pre-rounded corners for App Store assets is longstanding guidance). Skill's formula `|x/a|^4 + |y/b|^4 = 1` is a superellipse, not Apple's exact continuous-corner curve; say "approximation" (NEEDS_RESEARCH on Apple's published curve).
- Android: adaptive icon needs `<monochrome>` layer for themed icons (Android 13+); Android 16 QPR2 auto-themes icons lacking one [https://developer.android.com/develop/ui/compose/system/icon_design_adaptive]. Skill matrix lists foreground+background only; add monochrome. 108dp/66dp confirmed.
- Web: SVG favicon + `apple-touch-icon` fine; missing `manifest.webmanifest` `monochrome`/`screenshots`, `theme-color` per scheme, `<link rel="mask-icon">` (obsolete; NEEDS_RESEARCH), OG image formats (PNG/JPEG for crawler compat; SVG OG not supported by most platforms: NEEDS_RESEARCH to cite) — the skill ships an SVG OG template with no export step to PNG.
- No avoid-list for illustration slop beyond "Corporate Memphis"; no licensing/provenance rule (fonts, stock, AI-generated image rights): NEEDS_RESEARCH; no color-contrast spec for logo on both backgrounds; no `prefers-color-scheme`/forced-colors behavior note for favicon.

**Concrete additions.**
- [S] Add rows: Android `monochrome` layer; iOS 26 Icon Composer `.icon` (layers: background, foreground groups; avoid baked shadows/specular since system adds them: confirm in Apple doc); watchOS/macOS notes NEEDS_RESEARCH.
- [S] Asset-kit procedure: master SVG -> optimize (SVGO with `removeViewBox:false`) -> generate sizes -> validate -> export OG PNG -> wire `<head>` + manifest -> test in 4 surfaces (browser tab light/dark, iOS home screen, Android themed, social preview).
- [S] Add anti-pattern section (4 items below) and dedupe stress tests into one canonical ref.
- [R] `head-and-manifest-snippets.md`: exact `<link>`/`<meta>` set, `manifest.webmanifest` with `purpose` split (do not combine `any maskable`), cache headers.
- [R] `og-card-export.md`: SVG -> PNG via headless render (resvg/sharp NEEDS_RESEARCH exact flags), size < 5MB (NEEDS_RESEARCH per platform), text safe area, per-platform check tools.
- [R] `illustration-brief-template.md`: palette cap (<= 5), stroke rules, subject, banned tropes, accessibility alt-text.
- [X] Extend verifier: check manifest icon purposes, presence of monochrome layer, OG PNG dims, `apple-touch-icon` 180, duplicated IDs (exists), file-size budgets.

**Anti-patterns / failure signatures.**
1. Android themed icon appears as solid blob -> missing/incorrect `monochrome` layer or non-flat shapes -> provide single-color silhouette layer.
2. Maskable icon cropped on Android -> content outside 80% safe zone -> keep key shapes in center circle.
3. SVG gradient in 2 inline SVGs renders wrong colors -> duplicate IDs -> prefix/namespace IDs (SVGO `prefixIds`).
4. Social preview blank -> SVG used for `og:image` -> export 1200x630 PNG/JPEG.
5. iOS icon has double rounded corners -> pre-masked artwork submitted -> supply square full-bleed layers.

**Verification.** `python3 skills/brand-assets/scripts/verify_brand_assets.py --path . --strict`; render master at 16/32/180/512 px and diff vs golden; `aapt2`/Android Studio Image Asset preview for themed icon; opengraph checker in browser. Prompts: "generate favicon, apple-touch-icon and PWA icons for my app"; "my Android icon looks wrong when themed". Near-miss: "write marketing copy for the launch page".

**Sources.** Android adaptive icons doc (undated); Apple Icon Composer page (undated). Platform-specific OG and Apple curve claims NEEDS_RESEARCH.

**Priority: M.** Small skill with concrete outdated gaps (monochrome, Icon Composer); effort low; user demand moderate.

---------------------------------------------------------------------
## 11. 3d (125 lines, ~1408 tok; refs 2, scripts 1, templates 1, tests 1)
**Current state.** Roadster-centric: `MeshPhysicalMaterial` car paint values, 3-point lighting, DPR clamp 2.0, Draco + KTX2, pre-allocated vectors, dispose function; template is Three.js (not R3F) despite R3F in title. Pins Draco decoder CDN path `gstatic .../1.5.6/`.

**Outdated / flagged.**
- Three.js release/version never stated; no r-number gate. `WebGPURenderer`/TSL import path `three/webgpu` is zero-config since r171, but WebGPU renderer is still described as experimental by the three.js manual and by Remotion; do not recommend as default [https://threejs.org/manual/en/webgpurenderer; maintainers' status NEEDS_RESEARCH]. R3F: v9 pairs with React 19; v10/WebGPU-by-default is still alpha (as seen in v10.0.0-alpha.6 notes) [https://r3f.docs.pmnd.rs/tutorials/v9-migration-guide].
- Draco loader decoder from a third-party CDN: self-host in `/public/draco/` (privacy/CSP/offline); `gstatic` path version could drift. Prefer Meshopt/`gltfpack` or KTX2 + Draco decision rule (when meshopt beats Draco: animation/morph targets, decode time; NEEDS_RESEARCH to cite).
- `envMapIntensity`/`reflectivity` fixed values are recipe-like; `scene.environmentIntensity` and `Environment` in drei are the current approach for global IBL (r163+; NEEDS_RESEARCH on exact version). `renderer.outputColorSpace`/`toneMapping` (ACESFilmic/AgX/Neutral) setup missing: wrong tone mapping is the #1 "washed-out" cause; NEEDS_RESEARCH to cite three.js color management doc https://threejs.org/docs/#manual/en/introduction/Color-management.
- "< 50 draw calls", "< 5 MB", "60 fps" budgets are rules of thumb with no sources: label heuristic; add measurement via `renderer.info`.
- Missing: R3F patterns (`frameloop="demand"`, `useFrame` priorities, `<Suspense>` + `useGLTF.preload`, `<Canvas dpr={[1,2]} performance={{min:0.5}}>` / `PerformanceMonitor`), context loss handling, WebGL fallback/no-GPU static image, reduced-motion (auto-rotate off), accessibility (canvas needs text alternative + keyboard controls for orbit), SSR (`dynamic ssr:false`), mobile thermal budget, `InstancedMesh`/`BatchedMesh`, `gltf-transform`/`gltfpack` CLI pipeline, license of models.

**Concrete additions.**
- [S] Version gate: read `three` + `@react-three/fiber` versions; WebGL default, WebGPU only behind opt-in flag with WebGL fallback and feature test (`navigator.gpu`).
- [S] 3 domain recipes by use (product viewer / data-vis scene / hero ambience), each with a budget row; remove "Roadster" as the only archetype.
- [S] Scene-bring-up procedure: 1 asset optimize -> 2 color management + tone mapping -> 3 lighting (IBL first) -> 4 camera/controls -> 5 on-demand render loop -> 6 dispose -> 7 fallback & a11y -> 8 measure.
- [R] `r3f-patterns.md` (Canvas props, `frameloop`, drei helpers, preload, suspense, disposal ownership: R3F auto-disposes unmounted objects but not shared/cached assets: NEEDS_RESEARCH confirm).
- [R] `asset-pipeline-gltf-transform.md`: `gltf-transform optimize` command (NEEDS_RESEARCH exact flags), KTX2 per texture type (sRGB color via UASTC/ETC1S choices), size budgets.
- [R] `webgpu-status-and-tsl.md`: dated status table + migration cautions.
- [R] `debugging-3d.md`: black screen, washed-out, z-fighting, shadow acne, context lost.
- [X] Extend `verify_3d_performance.py`: flag unclamped `devicePixelRatio`, `new THREE.*` inside `useFrame`/`animate`, missing `dispose`, `frameloop` default for static scenes, CDN draco path, missing `toneMapping`/`outputColorSpace`; add `--runtime` option that loads the page in Playwright and prints `renderer.info.render.calls/triangles/geometries/textures`.

**Anti-patterns / failure signatures.**
1. Model renders black -> no lights/environment or wrong material -> add IBL (`Environment`), check normals.
2. Colors washed out/too dark -> wrong `colorSpace` on textures or tone mapping unset -> set `SRGBColorSpace` on color maps, `outputColorSpace`, tone mapping.
3. GPU memory/`renderer.info.memory.geometries` grows on route changes -> no dispose of non-R3F-managed resources -> dispose scene on unmount; test navigate x10.
4. Laptop fans spin on idle page -> continuous render of static scene -> `frameloop="demand"` + `invalidate()`.
5. "THREE.WebGLRenderer: Context Lost" on mobile -> too many canvases/textures -> single canvas (`<View>` pattern NEEDS_RESEARCH), smaller textures, restore handler.

**Verification.** `python3 skills/3d/scripts/verify_3d_performance.py --path . --strict`; Playwright asserts `renderer.info.render.calls < 50` (heuristic) and `memory.geometries` returns to baseline after unmount; Chrome performance panel frame time under 16.6ms on a throttled 4x CPU; Lighthouse TBT. Prompts: "build a 3D product viewer in React with orbit controls"; "my three.js scene leaks memory when I navigate". Near-miss: "render a 2D chart with canvas" (data-viz) / "play a video" (media).

**Sources.** https://threejs.org/manual/en/webgpurenderer (undated); https://r3f.docs.pmnd.rs/tutorials/v9-migration-guide (undated); r171 release notes (https://newreleases.io/project/github/mrdoob/three.js/release/r171, 2024-12 per r171 numbering: date NEEDS_RESEARCH). Most numeric budgets and gltf-transform flags NEEDS_RESEARCH.

**Priority: M.** Solid, but narrow archetype and version drift; lower usage than frontend/ui.

---------------------------------------------------------------------
## Cross-cutting observations
1. **Zero failure catalogs and zero checklists across all 11.** The highest-yield uniform fix: add a "Failure signatures" table (signature -> cause -> fix) and a 8-12 item "Done when" checklist to every skill (put in SKILL.md, <= 25 lines each) and wire each row to a script check where feasible.
2. **Version gates before advice.** Every skill should begin with "detect versions (package.json / Podfile / build.gradle) then branch". Biggest drift risks: Next 16 (`proxy.ts`, Cache Components, async APIs), Zustand v5 `useShallow`, TanStack v5 names, Reanimated 4, Liquid Glass / iOS 26, Material adaptive L/XL classes, Rive webgl2 + data binding, three WebGPU.
3. **Dated status tables beat prose for fast-moving platform features.** Create one shared `references/platform-status.md` (feature | status | date checked | source | fallback) that `web-ui`, `mobile-ui`, `3d`, `frontend` link to; rows without source say NEEDS_RESEARCH. Re-verify quarterly.
4. **Accessibility is not a gate anywhere.** Only `mobile-ui` touches touch size. WCAG 2.2 (2.4.11, 2.5.7, 2.5.8, 3.3.8, plus 2.2.2 for motion) should be a shared checklist referenced by `ui`, `web-ui`, `mobile-ui`, `2d-mascot-motion`, `3d`. Reduced-motion handling is missing or partial in `web-ui` (View Transitions), `3d`, and `2d-mascot-motion`.
5. **Duplication and token budget.** Logo stress tests live in `anti-slop`, `brand-assets`, and its ref; motion/spring content spread over `anti-slop`, `ui` (3 refs), `mobile-ui`. Assign one owner per topic; trim `anti-slop` (2.7k tok) and `ui` (2.9k tok) to ~1.2-1.5k each, moving detail to refs. Target SKILL.md <= 1.5k tokens; rest in references.
6. **Prohibition-heavy, process-light.** Skills say what not to do (no purple, no emoji) but rarely give a generation procedure or decision rule; models then swap in the next default (see anti-slop). Add numbered procedures and "choose X when Y" tables.
7. **Unsourced hard numbers** appear as rules (layout depth 4, <50 draw calls, 160-220ms springs, 1.8% noise, 24-32px blur). Label heuristics as such or cite (NEEDS_RESEARCH).
8. **Scripts are lint-by-regex; none runs the artifact.** Add one runtime check per skill (Playwright reduced-motion test, `renderer.info` read-out, size-class screenshot matrix, pseudo-locale RTL screenshot) so verification is `[measured]` rather than static.
9. **Header/body mismatches** (frontend claims Flutter; state-management names Jotai/Signals; routing names React Router/TanStack Router; ui names Kotlin/Swift/Flutter; i18n names Flutter) erode trust: either add content or trim the claim.
10. **Priority order for implementation:** frontend (H), state-management (H), web-ui (H), mobile-ui (H), ui (H), anti-slop (H), then routing, i18n, 2d-mascot-motion, brand-assets, 3d (M).

Research limits: search tool returned summaries rather than full primary pages; all claims marked NEEDS_RESEARCH should be verified by fetching the primary page before writing into a skill. No sources were fabricated; URLs listed are those surfaced by search results or canonical doc roots flagged "not fetched".
