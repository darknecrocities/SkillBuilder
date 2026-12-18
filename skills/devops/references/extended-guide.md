# devops — Extended Reference Guide

## 3. The 5-Gate CI/CD Pipeline Standard

Every pull request must pass the 5 automated quality gates before merge authorization:

```mermaid
flowchart TD
    A["Pull Request Opened"] --> B["Gate 1: Static Analysis, Linter & Line Limits"]
    B --> C["Gate 2: Security Vulnerability Scan (Trivy / Snyk)"]
    C --> D["Gate 3: Automated Unit & Invariant Tests"]
    D --> E["Gate 4: Integration & E2E Verification"]
    E --> F["Gate 5: Docker Container Build & Size Budget"]
    F --> G["Merge Authorized"]
```

1. **Gate 1 - Static Analysis**: `check_source_line_limits.py`, ESLint, Prettier, TypeScript strict check (`tsc --noEmit`).
2. **Gate 2 - Security Audit**: `npm audit --audit-level=high`, secret scanner (`gitleaks`), container CVE scan.
3. **Gate 3 - Unit Testing**: Fast unit tests with code coverage thresholds (>= 80%).
4. **Gate 4 - Integration Testing**: Spin up database service containers, execute integration suites.
5. **Gate 5 - Container Verification**: Verify Docker build executes non-root, image size under budget (< 200MB).

---

## 4. Automation Tool: Container Security Verifier

Audit Dockerfiles and container configurations for security compliance:
```bash
python3 skills/devops/scripts/verify_container_security.py --path Dockerfile
```
Verifies:
- Explicit multi-stage build structure.
- Non-root user declaration (`USER <non-root-uid>`).
- Health check directive defined.
- Sensitive files excluded via `.dockerignore`.
