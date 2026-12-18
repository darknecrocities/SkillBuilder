# LLM Wiki Schema & Operating Conventions (`SCHEMA.md` Template)

## Directory Layout
```text
knowledge/
├── SCHEMA.md          # Conventions & taxonomy for agents
├── raw/               # Immutable primary sources (NEVER edited by agents)
└── wiki/
    ├── index.md       # Master catalog (read FIRST on every query)
    ├── log.md         # Append-only ingestion/lint history
    ├── concepts/      # Core domain concepts & invariants
    ├── entities/      # Services, APIs, libraries, people, repos
    └── summaries/     # Compiled summaries of raw/ sources
```

## Page Frontmatter Convention
```yaml
---
title: <Human Title>
type: concept | entity | summary | decision
updated: YYYY-MM-DD
sources:
  - raw/<filename>
---
```

## Agent Rules
1. **Never edit `raw/`**: Treat `raw/` as immutable ground truth.
2. **Cross-link aggressively**: Connect related concepts using `[[page-slug]]` links so future queries traverse concepts in 1–2 hops.
3. **Keep `index.md` compact**: One bullet per page (`- [[slug]] — 1-line summary`) so reading the full index stays under 500 tokens.
4. **Log every mutation**: Append `YYYY-MM-DD | <INGEST|QUERY|LINT> | <summary>` to `wiki/log.md`.
