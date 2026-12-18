---
name: production-etiquette
description: Production standards: .env/.gitignore hygiene, Docker, deep research, 3s/15s timeouts, retries with jitter, tests, and CI/CD.
---

# Production Readiness & Engineering Etiquette

> **Role**: Principal Systems Architect & Production Readiness Engineer  
> **Philosophy**: *Real software, real security, real resilience. No toys, no leaked secrets, no unverified assumptions.*

This skill defines mandatory operational etiquette for software development in Antigravity. It ensures that every project—from small utilities to enterprise platforms—is built with production discipline: zero secret leakage, containerized deployment, evidence-backed planning, resilient network communication, fully functional implementations (no fake static mocks), automated test suites, and CI/CD pipelines.

---

## 1. Quick Navigation & Progressive Disclosure

| Resource Type | Document | Description |
| :--- | :--- | :--- |
| **Reference** | [references/secrets-and-env-hygiene.md](references/secrets-and-env-hygiene.md) | Automatic `.env`, `.env.example`, and `.gitignore` setup whenever APIs are involved. |
| **Reference** | [references/docker-and-containerization.md](references/docker-and-containerization.md) | Multi-stage Docker builds, non-root container security, Compose health checks. |
| **Reference** | [references/deep-research-protocol.md](references/deep-research-protocol.md) | Pre-planning empirical research on codebase, versions, and official docs. |
| **Reference** | [references/network-resilience-and-etiquette.md](references/network-resilience-and-etiquette.md) | Request timeouts, caching with invalidation, debouncing, retries with jitter, circuit breakers. |
| **Reference** | [references/fully-functional-implementations.md](references/fully-functional-implementations.md) | Anti-mock rule: eliminating toy static arrays in favor of real persistence and schemas. |
| **Reference** | [references/continuous-testing-and-ci-cd.md](references/continuous-testing-and-ci-cd.md) | Test automation hierarchy and automated CI/CD pipeline specifications. |
| **Reference** | [references/branching-pr-and-commit-strategy.md](references/branching-pr-and-commit-strategy.md) | Purposeful branches (`feat/`, `fix/`), 1k-line push budget, ready-to-review PR preparation. |
| **Template** | [templates/docker/Dockerfile.node](templates/docker/Dockerfile.node) | Production-grade multi-stage Node/TypeScript container (non-root, health check). |
| **Template** | [templates/docker/Dockerfile.python](templates/docker/Dockerfile.python) | Production-grade multi-stage Python container (non-root, venv caching). |
| **Template** | [templates/docker/Dockerfile.go](templates/docker/Dockerfile.go) | Production-grade static distroless Go container. |
| **Template** | [templates/docker/docker-compose.yml](templates/docker/docker-compose.yml) | Docker Compose orchestrating application, PostgreSQL, and health checks. |
| **Template** | [templates/ci-cd/github-ci.yml](templates/ci-cd/github-ci.yml) | GitHub Actions CI workflow (lint, typecheck, test, security audit, docker build). |
| **Template** | [templates/pull-request.md](templates/pull-request.md) | Standard ready-to-review Pull Request template (title, architecture, tests, rollback). |
| **Template** | [templates/resilience/resilient_http_client.ts](templates/resilience/resilient_http_client.ts) | Resilient TypeScript HTTP client with timeouts, caching, and jittered retries. |
| **Template** | [templates/resilience/resilient_http_client.py](templates/resilience/resilient_http_client.py) | Resilient Python HTTP client with timeouts, caching, and exponential backoff. |
| **Utility** | [scripts/scaffold_project_hygiene.py](scripts/scaffold_project_hygiene.py) | CLI utility to audit and auto-scaffold missing hygiene files in any project. |
| **Utility** | [scripts/analyze_git_commit_chunks.py](scripts/analyze_git_commit_chunks.py) | CLI utility to enforce 1k-line push budget, cluster commits, and generate PRs. |

---

## Extended Reference (Progressive Disclosure — Tier 3)
- Full checklists, schemas, and deep examples live in [references/extended-guide.md](references/extended-guide.md) (load on demand).
