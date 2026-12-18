---
name: llm-wiki
description: Karpathy LLM Wiki pattern (3-layer Markdown KB: raw/, wiki/index.md + log.md, SCHEMA.md) with Ingest, Query, and Lint CLI.
---

# LLM Wiki (`/llm-wiki`)

> Persistent, compounding Markdown knowledge base compiled and maintained by the agent—replacing expensive repeated file/doc re-reads with index-first traversal.

## 3-Layer Architecture

1. **`raw/` (Immutable Sources)**: Articles, papers, ADRs, specs, transcripts. **Read-only** for the LLM; never mutate originals.
2. **`wiki/` (Compiled Knowledge)**: Interlinked Markdown entity/concept/summary pages + `wiki/index.md` (compact catalog) + `wiki/log.md` (append-only changelog).
3. **`SCHEMA.md` (Conventions)**: Domain taxonomy, frontmatter rules, and `[[wikilink]]` standards (see [references/wiki-schema-template.md](references/wiki-schema-template.md)).

## 3 Core Operations

1. **Ingest**: Read a new source in `raw/` → create/update compiled summary & entity pages in `wiki/` with `[[wikilinks]]` → update `wiki/index.md` → append entry to `wiki/log.md`.
2. **Query (Token-Saving Index-First)**: Read `wiki/index.md` (~200–400 tokens) FIRST → open only the 1–3 relevant `wiki/` pages → answer with citations → file high-value syntheses back into `wiki/`.
3. **Lint**: Run `wiki_manager.py lint` to detect broken `[[wikilinks]]`, orphaned pages, unindexed pages, and stale docs (>30 days).

## CLI Commands

```bash
python3 skills/llm-wiki/scripts/wiki_manager.py init --root ./knowledge
python3 skills/llm-wiki/scripts/wiki_manager.py reindex --root ./knowledge
python3 skills/llm-wiki/scripts/wiki_manager.py lint --root ./knowledge --stale-days 30
```
