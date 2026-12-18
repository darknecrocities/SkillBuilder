# ai — Extended Reference Guide

## 4. Grounded RAG & Citation Integrity

```mermaid
flowchart LR
    A["User Query"] --> B["Hybrid Search (BM25 + Dense Embeddings)"]
    B --> C["Top K Chunks (Reranked)"]
    C --> D["Context Injection with Chunk IDs"]
    D --> E["Model Generation with Explicit [Chunk ID] Citations"]
    E --> F["Automated Hallucination & Citation Verification"]
```

### Citation Invariants:
- Every factual claim must include a markdown reference: `According to system spec [Spec: Section 4.2], the timeout is 15s.`
- Chunks must be sized between 500 and 1,000 tokens with 10% overlap.
- Never feed unparsed PDFs or raw uncleaned HTML into the prompt; extract clean markdown text first.

---

## 5. Token Budget Calculator CLI

Estimate token consumption, character-to-token ratios, and cost estimates:
```bash
python3 skills/ai/scripts/calculate_token_budget.py --text "User system prompt payload"
```
Verifies:
- Payload fits within target context window.
- Token count does not exceed prompt budget limits.
