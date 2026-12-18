---
name: database
description: Relational & NoSQL databases: expand/contract zero-downtime migrations, index tuning, pooling, and SHA-256 single-slot backups.
---

# Database & Datastore Engineering (`/database`)

> **Role**: Principal Database Architect & Data Engineer  
> **Philosophy**: *Data is the foundation. Index intentionally. Migrate without downtime. Guard ACID integrity. Keep transactions micro-short.*

This skill establishes database architecture and operational discipline across PostgreSQL, SQLite, Google Cloud SQL, Spanner, Redis, and vector stores. It enforces relational integrity, non-blocking migrations, composite indexing, and connection pool hygiene.

---

## 1. Quick Navigation & Progressive Disclosure

| Resource Type | Document | Description |
| :--- | :--- | :--- |
| **Reference** | [references/schema-design-and-normalization.md](references/schema-design-and-normalization.md) | Relational constraints, foreign keys, enums, soft deletes vs hard deletes. |
| **Reference** | [references/zero-downtime-migrations.md](references/zero-downtime-migrations.md) | Expand-and-contract migration strategy, non-blocking indexes (`CONCURRENTLY`). |
| **Reference** | [references/indexing-and-query-optimization.md](references/indexing-and-query-optimization.md) | B-tree, GIN indexes, EXPLAIN ANALYZE interpretation, eliminating N+1 queries. |
| **Reference** | [references/connection-pooling-and-transactions.md](references/connection-pooling-and-transactions.md) | PgBouncer configuration, isolation levels, lock minimization. |
| **Reference** | [references/deduplicated-backup-and-deletion-guardrails.md](references/deduplicated-backup-and-deletion-guardrails.md) | Single-slot SHA-256 content-hashed backups (zero spam) and sensitive pre-deletion user disclosures. |
| **Reference** | [references/database-error-catalog.md](references/database-error-catalog.md) | Catalog of database errors: deadlocks, pool exhaustion, lock timeouts. |
| **Template** | [templates/migration_expand_contract.sql](templates/migration_expand_contract.sql) | Production 3-step zero-downtime SQL migration template. |
| **Template** | [templates/drizzle_schema_template.ts](templates/drizzle_schema_template.ts) | Production Drizzle ORM schema with relations, indexes, and timestamps. |
| **Utility** | [scripts/verify_database_hygiene.py](scripts/verify_database_hygiene.py) | CLI auditor checking migrations for missing FK indexes, hazardous locks, and unapproved deletions. |
| **Utility** | [scripts/manage_deduplicated_backup.py](scripts/manage_deduplicated_backup.py) | Multi-agent content-addressable single-slot backup manager and pre-deletion safety gate. |

---

## 2. Zero-Downtime Expand-and-Contract Migrations

```mermaid
flowchart TD
    subgraph Step1["Step 1: Expand (Deploy 1)"]
        A["Add new column/table nullable or with default"]
        B["Deploy code dual-writing to Old and New columns"]
    end
    subgraph Step2["Step 2: Backfill (Async Job)"]
        C["Batch backfill historical records in chunks (e.g. 5,000 rows)"]
        D["Verify checksums and record parity between columns"]
    end
    subgraph Step3["Step 3: Contract (Deploy 2)"]
        E["Switch application to read exclusively from New column"]
        F["Remove Old column writing code"]
        G["Drop Old column via non-blocking migration"]
    end
    Step1 --> Step2 --> Step3
```

### PostgreSQL Migration Guardrails:
1. **Never use `ALTER TABLE ... ADD COLUMN ... DEFAULT <expensive>`** without PG 11+ instant metadata defaults.
2. **Never create indexes synchronously** on production tables:
   ```sql
   -- ❌ HAZARDOUS: Locks table for writes
   CREATE INDEX idx_users_email ON users(email);

   -- ✅ PRODUCTION: Non-blocking background build
   CREATE INDEX CONCURRENTLY idx_users_email ON users(email);
   ```
3. **Always set lock timeouts** before running DDL migrations:
   ```sql
   SET lock_timeout = '3s';
   SET statement_timeout = '15s';
   ```

---

## Extended Reference (Progressive Disclosure — Tier 3)
- Full checklists, schemas, and deep examples live in [references/extended-guide.md](references/extended-guide.md) (load on demand).
