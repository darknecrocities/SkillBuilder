---
name: git-workflow
description: Git branching, 1,000-line atomic commits, Conventional titles + Why/What/Verification bodies, push, and PR authoring.
---

# Git Branching, Meaningful Commits & Pull Requests (`/git-workflow`)

> **Philosophy**: *Small commits are reviewable commits. Meaningful messages preserve architectural intent. Never dump lazy single-line commits. Always push to the remote branch. Always open or update a ready-to-merge Pull Request.*

This skill establishes version control discipline, branching strategies, commit size limits (< 1,000 lines), mandatory commit Title + Description formatting, remote branch synchronization, semantic version tagging, and automated Pull Request authoring.

---

## 1. The Git Discipline Workflow

```mermaid
flowchart TD
    A["Feature / Increment Requirement"] --> B["Create Dedicated Branch (feat/, fix/)"]
    B --> C["Develop Feature & Execute Tests"]
    C --> D["Audit Staged Diff Budget (< 1,000 Lines)"]
    D -->|Exceeds 1k| E["Decompose into Atomic Clusters (Schema -> Logic -> Route -> Tests)"]
    D -->|Under 1k| F["Author Conventional Commit (Title + Structured Description Body)"]
    E --> F
    F --> G["Push to Remote Branch (git push origin <branch>)"]
    G --> H["Always Open / Update GitHub PR (gh pr create / edit)"]
    H --> I["Tag Semantic Version (vX.Y.Z)"]
```

---

## 2. The Three Non-Negotiable Delivery Invariants

### 2.1 Meaningful Commits with Title + Description
Single-line commits (`git commit -m "update"`) are strictly prohibited. Every commit must provide:
1. **Title**: Conventional commit subject line `<type>(<scope>): <imperative summary>` under 72 characters.
2. **Blank Separator Line**.
3. **Structured Description Body**:
   - `- Context / Why:` Motivation and requirements driving the change.
   - `- Key Changes / What:` Detailed bullet points of modified components and files.
   - `- Verification / Impact:` Automated test execution commands, line limit checks, and receipts (`[measured]`).
   - `- Documentation Impact:` Exact docs updated, OR `Documentation impact: none — <technical reason>` (`bettersanfernando` standard).

#### Example Production Commit:
```text
feat(qa): implement two-tier QA architecture and verification engine

- Context / Why: Resolves user requirement to split QA into Full UI and Full App Functional domains.
- Key Changes / What:
  * Created full-ui-frontend-qa-manual.md (213 lines).
  * Created full-app-functionality-qa-manual.md (203 lines).
  * Implemented verify_app_functionality.py CLI tool.
  * Added 10 automated unit tests in test_verify_app_functionality.py.
- Verification / Impact: 28/28 verification suites passing; all 76 source files under 500 lines.
```

### 2.2 Always Push to the Remote Branch
- Commits must never linger as unpushed local changes.
- Every commit or phase deliverable must be pushed immediately to the tracking branch:
  ```bash
  git push origin <branch-name>
  ```
- Before concluding any task, verify synchronization: `git status` must confirm the working tree is clean and up-to-date with remote.

### 2.3 Always Open or Update a GitHub Pull Request
Every deliverable must result in creating or updating an active Pull Request via GitHub CLI (`gh`):
```bash
# Author new PR:
gh pr create --title "<title>" --body "<description>" --base main --head <branch-name>

# Update existing active PR:
gh pr edit <pr-number> --title "<title>" --body "<description>"
```

---

## Extended Reference (Progressive Disclosure — Tier 3)
- Full checklists, schemas, and deep examples live in [references/extended-guide.md](references/extended-guide.md) (load on demand).
