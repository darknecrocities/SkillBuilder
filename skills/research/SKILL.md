---
name: research
description: Autonomous deep research & fallback pivots: evaluate trade-offs and adopt drop-in replacements when dependencies fail.
---

# Autonomous Deep Research & Alternatives (`/research`)

> **Philosophy**: *Never get blocked. When an approach, library, or API fails, pivot systematically to tested, production-grade alternatives.*

This skill guides agents and engineers through autonomous deep research, competitive benchmarking, compatibility validation, and zero-downtime dependency alternatives.

---

## 1. Quick Navigation & Progressive Disclosure

| Resource Type | Document | Description |
| :--- | :--- | :--- |
| **Reference** | [references/autonomous-research-methodology.md](references/autonomous-research-methodology.md) | Local introspection, 4-dimension trade-off matrix evaluation, drop-in POC validation. |
| **Reference** | [references/package-deprecation-pivots.md](references/package-deprecation-pivots.md) | Approved production alternatives for moment.js, request, crypto-js, google-generativeai. |
| **Utility** | [scripts/research_alternatives.py](scripts/research_alternatives.py) | CLI utility to evaluate alternative packages by star velocity, license safety, and maintenance. |

---

## 2. The Fallback & Alternative Decision Framework

When a package fails to install, exhibits breaking bugs, lacks critical features, or fails verification, execute the **4-Step Autonomous Pivot**:

```mermaid
flowchart TD
    A["Failure or Deprecation Detected"] --> B["Phase 1: Root Cause & Failure Isolation"]
    B --> C["Phase 2: Ecosystem Alternatives Discovery"]
    C --> D["Phase 3: Multi-Criteria Trade-off Evaluation (PATHS)"]
    D --> E["Phase 4: Minimal Proof-of-Concept (POC) Validation"]
    E --> F["Adopt & Persist Convention via continuous-learning"]
```

### Phase 1: Failure Isolation & Environment Diagnosis
- Isolate whether the failure is environmental (missing native build toolchains, Python/Node version mismatch, cross-compilation errors) or architectural (abandoned library, unmaintained repository, breaking upstream API changes).
- Document the exact compiler output or stack trace.

### Phase 2: Ecosystem Discovery & Open-Source Auditing
- Query modern registries: npm, PyPI, Crates.io, Go modules.
- Check OpenSSF Scorecards, recent release cadences, and active issue triage.
- Evaluate bundle impact via tools like Bundlephobia (aim for < 30kB gzipped for frontend libraries).

### Phase 3: The P.A.T.H.S. Evaluation Matrix
Score every candidate replacement (1-5 scale) across five strict engineering criteria:

| Criterion | Key Metric | Red Flags |
| :--- | :--- | :--- |
| **P - Performance** | Benchmark throughput, memory usage, cold start latency | High GC pressure, CPU-blocking sync calls in async event loops |
| **A - Activity** | Commits within last 90 days, active maintainers, semver tags | Last commit > 1 year ago, unaddressed security issues |
| **T - Type Safety** | Native TypeScript definitions, strict type inference | Third-party `@types/*` that lag behind releases, excessive `any` |
| **H - Hygiene** | Permissive license (MIT, Apache-2.0, BSD-3), zero critical CVEs | Viral copyleft licenses (GPL-3.0 in proprietary code), unpatched CVEs |
| **S - Size & Dependencies** | Minimal transitive dependency graph; zero C++ build steps | Massive `node_modules` explosion, heavy native compilation flags |

### Phase 4: Minimal Proof-of-Concept (POC)
Before introducing any new dependency into production, author a 20-30 line standalone verification script in `scratch/`:
1. Verify essential API methods and error handling.
2. Verify TypeScript type checking and bundling.
3. Verify that native bindings execute cleanly on the host environment (macOS ARM64, Linux x86_64).

---

## Extended Reference (Progressive Disclosure — Tier 3)
- Full checklists, schemas, and deep examples live in [references/extended-guide.md](references/extended-guide.md) (load on demand).
