# data-pipelines — Extended Reference Guide

## 3. High-Performance Embedded DuckDB Analytics (Python)

```python
import duckdb

def compute_tenant_summary(parquet_path: str) -> list:
    """Executes vectorized SQL over Parquet files without loading data into Python memory."""
    con = duckdb.connect(database=":memory:")
    query = """
        SELECT 
            account_id,
            count(*) AS total_transactions,
            sum(amount) AS gross_volume,
            avg(amount) AS average_ticket
        FROM read_parquet(?)
        WHERE amount > 0
        GROUP BY account_id
        ORDER BY gross_volume DESC
        LIMIT 50;
    """
    return con.execute(query, [parquet_path]).fetchall()
```

---

## 4. Pipeline Integrity Verification CLI

Audit pipeline scripts for unbuffered in-memory loading and missing dead-letter queues:

```bash
python3 skills/data-pipelines/scripts/verify_pipeline_integrity.py --path . --strict
```

Audited Rules:
- `PIPELINE-UNBOUNDED-READ`: Flags `read_csv()` without `chunksize` or unbuffered `f.read()` on large streams.
- `PIPELINE-MISSING-DEAD-LETTER-QUEUE`: Flags batch pipelines discarding failed records silently without DLQ routing.
- `PIPELINE-MISSING-SCHEMA-VALIDATION`: Flags pipelines passing raw string dictionaries directly to analytical sinks.
