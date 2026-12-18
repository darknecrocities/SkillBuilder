---
name: gcp
description: GCP architecture: Cloud Run serverless, Pub/Sub, Secret Manager, Cloud SQL, IAM least privilege, and deletion protection.
---

# Google Cloud Platform Architecture & Serverless Delivery (`/gcp`)

> **Philosophy**: *Zero static credentials. Containerized serverless by default. Workload Identity over service account keys. Non-root containers. Graceful SIGTERM drains. Exponential backoff on all cloud APIs.*

This skill establishes production engineering standards for deploying scalable, cost-efficient, and secure services onto **Google Cloud Platform (GCP)**.

---

## 1. Quick Navigation & Progressive Disclosure

| Resource Type | Document | Description |
| :--- | :--- | :--- |
| **Reference** | [references/cloud-run-production-standards.md](references/cloud-run-production-standards.md) | Non-root containers, concurrency tuning, liveness/startup probes. |
| **Reference** | [references/gcp-iam-and-secret-manager.md](references/gcp-iam-and-secret-manager.md) | Secret Manager mounting, least-privilege service accounts, Workload Identity. |
| **Utility** | [scripts/verify_gcp_hygiene.py](scripts/verify_gcp_hygiene.py) | Audits Dockerfiles, Terraform configs, and scripts for GCP credential leaks and root users. |

---

## 2. The Core GCP Architecture Gates

```mermaid
flowchart TD
    A["Source Code & Container"] --> B["Gate 1: Container Security (Non-Root USER 10001)"]
    B --> C["Gate 2: Ingress & Health Probes (/healthz, SIGTERM drain)"]
    C --> D["Gate 3: Identity & Secrets (Workload Identity, Secret Manager)"]
    D --> E["Gate 4: Serverless Deployment (Cloud Run, Cloud Functions v2)"]
    E --> F["Gate 5: Managed Telemetry (Cloud Logging, Cloud Trace)"]
    F --> G["Gate 6: Single-Slot Cloud SQL/GCS Backup & Deletion Protection"]
```

1. **Gate 1: Container Hardening**: Cloud Run workloads must execute in multi-stage, scratch/distroless or alpine base containers running as non-root (`USER 10001`).
2. **Gate 2: Ingress & Health Check Probes**: Cloud Run services must expose `/healthz` or `/status` startup and liveness probes.
3. **Gate 3: Secret & Identity Hygiene**: Prohibit static service account JSON keys. Enforce **Workload Identity Federation** and retrieve sensitive runtime secrets from **GCP Secret Manager**.
4. **Gate 4: Graceful Drainage**: Handle `SIGTERM` signals cleanly with a 10-second drain window before Cloud Run instance scale-down.
5. **Gate 5: Managed Telemetry**: Emit structured JSON logs with `logging.googleapis.com/trace` correlation fields for Cloud Logging.
6. **Gate 6: Deduplicated Cloud SQL / GCS Backups & Deletion Protection**:
   - Enforce `deletion_protection = true` on Cloud SQL / Spanner instances and soft-delete retention on GCS buckets.
   - Maintain a single SHA-256 content-hashed backup entry in `.backups/backup_manifest.json` (`manage_deduplicated_backup.py`) before schema migrations so concurrent agents never trigger duplicate export spam.
   - Always halt and warn the user first before setting `deletion_protection = false`, `force_destroy = true`, or deleting GCS buckets/Cloud SQL databases.

---

## Extended Reference (Progressive Disclosure — Tier 3)
- Full checklists, schemas, and deep examples live in [references/extended-guide.md](references/extended-guide.md) (load on demand).
