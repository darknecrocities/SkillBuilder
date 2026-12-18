---
name: firebase
description: Firebase serverless: Firestore schema design, Security Rules, Firebase Auth, Admin SDK, and deduplicated backups.
---

# Firebase Serverless, Firestore & Security Rules (`/firebase`)

> **Philosophy**: *Zero open security rules. Client SDKs are untrusted. Enforce request.auth scoping on every document. Batch writes capped at 500 ops. Atomic transactions for financial balances. Composite indexes for multi-field queries.*

This skill establishes defensive engineering standards for building and deploying applications backed by **Google Firebase** and **Cloud Firestore**.

---

## 1. Quick Navigation & Progressive Disclosure

| Resource Type | Document | Description |
| :--- | :--- | :--- |
| **Reference** | [references/firestore-schema-and-rules.md](references/firestore-schema-and-rules.md) | Subcollection design, denormalization patterns, hardened firestore.rules. |
| **Reference** | [references/firebase-auth-and-admin-sdk.md](references/firebase-auth-and-admin-sdk.md) | Session cookie validation, Admin SDK privilege isolation, ADC authentication. |
| **Utility** | [scripts/verify_firebase_rules.py](scripts/verify_firebase_rules.py) | Audits security rules for open access vulnerabilities, unbounded collections, and missing auth. |

---

## 2. The Core Firebase Architecture Gates

```mermaid
flowchart TD
    A["Client App Request"] --> B["Gate 1: Firebase Auth & Custom Claims (JWT validation)"]
    B --> C["Gate 2: Firestore Security Rules (Strict Owner Scoping)"]
    C --> D["Gate 3: Composite Indexing (Pre-defined index declarations)"]
    D --> E["Gate 4: Atomic Transactions & Batched Writes (<= 500 ops)"]
    E --> F["Gate 5: Admin SDK Privilege Isolation (Zero client credentials)"]
    F --> G["Gate 6: Single-Slot Firestore Backup & Soft-Delete Protection"]
```

1. **Gate 1: Authentication & Custom Claims**: Verify identity on every client call. Use custom claims (`role`, `tenantId`) in JWT tokens for RBAC.
2. **Gate 2: Zero Open Security Rules**: Prohibit `allow read, write: if true;` under any circumstance. All document access must require `request.auth != null` and match `resource.data.userId == request.auth.uid`.
3. **Gate 3: Composite Indexing**: Declare multi-field queries in `firestore.indexes.json` before deployment to prevent runtime query rejections.
4. **Gate 4: Atomic Transactions & Batch Caps**: Mutating related balances or counters must use `db.runTransaction()`. Batched writes must never exceed the 500 document ceiling.
5. **Gate 5: Admin SDK Privilege Isolation**: Never bundle Firebase Admin SDK service account credentials in client or edge bundles.
6. **Gate 6: Deduplicated Single-Slot Exports & Sensitive Deletion Gate**:
   - Before deploying breaking `firestore.rules`, `storage.rules`, or bulk collection migrations, verify or update the single canonical backup slot via `manage_deduplicated_backup.py` or `gcloud firestore export gs://<bucket>/canonical-snapshot` keyed by the SHA-256 state hash in `.backups/backup_manifest.json` (zero spammy duplicate exports across concurrent agents).
   - Enforce `allow delete: if false;` (soft-deletes via `deletedAt` timestamp) on sensitive collections. Always halt and notify the user first before purging any Firestore collection or Firebase Storage bucket.

---

## Extended Reference (Progressive Disclosure — Tier 3)
- Full checklists, schemas, and deep examples live in [references/extended-guide.md](references/extended-guide.md) (load on demand).
