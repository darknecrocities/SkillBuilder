# database — Extended Reference Guide

## 3. Index Optimization & N+1 Elimination

### 3.1 Index Types Decision Matrix
- **B-tree (Default)**: Equality (`=`), range (`<`, `>`, `BETWEEN`), sorting (`ORDER BY`).
- **GIN (Generalized Inverted Index)**: `JSONB` document paths, arrays, full-text search (`tsvector`).
- **Partial Index**: High cardinality sub-queries (e.g. `WHERE status = 'unprocessed'`). Saves 90%+ index memory.
- **Composite Index Order**: Equality columns first, range/sort columns second (`(tenant_id, created_at DESC)`).

### 3.2 Eliminating N+1 Query Anti-Patterns
```typescript
// ❌ ANTI-PATTERN: N+1 queries in loop
const users = await db.users.findMany();
for (const user of users) {
  user.posts = await db.posts.findMany({ where: { userId: user.id } }); // N queries!
}

// ✅ PRODUCTION: Single batch join or DataLoader
const usersWithPosts = await db.users.findMany({
  include: { posts: true } // Single JOIN or IN (...) query
});
```

---

## 4. Connection Pool Tuning

Unbounded connections exhaust server RAM and trigger `remaining connection slots are reserved for non-replication superuser connections`.

### Mathematical Pool Sizing Formula:
$$\text{Pool Size} = (\text{CPU Cores} \times 2) + \text{Disk Spindle Count}$$
For a 4-core cloud instance, pool size should be **8 to 12 connections per worker**, never hundreds.

### Safe Session Timeouts:
- `statement_timeout = '5000ms'` (kill runaway queries before consuming all worker threads)
- `idle_in_transaction_session_timeout = '10000ms'` (reclaim idle locked connections)

---

## 5. Deduplicated Single-Slot Backups & Sensitive Deletion Gate

When one or more agents work on PostgreSQL, SQLite, Cloud SQL, or serverless stores simultaneously, they MUST prevent both **unbacked destructive mutations** and **spammy backup duplication** (`*.bak.1`, `*.bak.2`, `backup_copy.sql`):

1. **Idempotent Content-Hashed Single-Slot Backup**:
   - Before running schema migrations or bulk updates, execute `manage_deduplicated_backup.py` to compute the SHA-256 digest of the database or schema state and record it in `.backups/backup_manifest.json`.
   - If the state SHA-256 has not changed since the last snapshot (or a concurrent subagent already backed up the current state), **reuse the canonical slot** (`SKIPPED_DUPLICATE_HASH`) rather than creating redundant backup files.
2. **Sensitive Data & Destructive Operation Gate (Tell the User First)**:
   - Before executing `DROP TABLE`, `DROP COLUMN`, `TRUNCATE`, or unconditioned `DELETE`, the agent MUST **halt and notify the user first** with the target resource, sensitivity tier, row/file impact scope, and verified canonical backup SHA-256 hash.
   - Prefer soft-deletes (`deleted_at TIMESTAMPTZ NULL`) over hard deletions.
   - Once the user explicitly approves a permanent deletion, annotate the SQL script with `-- @user-approved-deletion` and `-- @verified-backup-sha256: <digest>`.

```bash
# 1. Create or reuse a single canonical deduplicated backup (zero duplicate spam)
python3 skills/database/scripts/manage_deduplicated_backup.py --target data/app.sqlite --agent-id track-2a

# 2. Verify pre-deletion safety gate and generate sensitive deletion disclosure
python3 skills/database/scripts/manage_deduplicated_backup.py --target data/app.sqlite --check-deletion

# 3. Audit SQL migration scripts for hazardous locks, unapproved drops, and duplicate backup spam
python3 skills/database/scripts/verify_database_hygiene.py --path migrations/
```
