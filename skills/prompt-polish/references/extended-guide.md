# prompt-polish — Extended Reference Guide

## 2. The 5-Phase Prompt Polishing Engine (PPE)

Whenever a user provides a complex or underspecified task, execute the PPE before generating code:

```mermaid
flowchart TD
    A["Raw User Request"] --> B["Phase 1: Intent Extraction & Scope Boundary"]
    B --> C["Phase 2: Ambiguity & Edge-Case Scan"]
    C --> D["Phase 3: High-Density Structured Specification"]
    D --> E["Phase 4: Token Compression & Table Formatting"]
    E --> F["Phase 5: Automated Verification Gate Definition"]
```

### Phase 1: Intent Extraction & Scope Boundary
- State the objective in exactly one active-voice engineering sentence.
- Identify the target tier: Frontend, Backend, Database, Cloud/DevOps, or Fullstack slice.
- **Platform Domain Detection**: Explicitly detect whether client deliverables target **Mobile** or **Web**. Inject the single matching skill directive (`/mobile-ui` or `/web-ui`) into the polished RFC and suppress the other, eliminating ~1,850 tokens of cross-platform context overhead.
- Isolate existing tech stack constraints and learned conventions from `.agents/learned_conventions.md`.

### Phase 2: Ambiguity & Edge-Case Scan
- Uncover unstated architectural assumptions (e.g. data persistence format, error schemas, concurrency constraints).
- Scan for edge conditions: network failures, duplicate records, timeout limits, boundary inputs.
- If an ambiguous requirement would alter fundamental database or auth architecture, ask a focused multiple-choice question. Otherwise, select the production standard default and explicitly state the assumption.

### Phase 3: High-Density Specification
Format the polished specification with:
1. **Target Deliverable**: Concrete files to create or modify.
2. **Functional Requirements Matrix**: Inputs, transformations, outputs.
3. **Non-Functional Guardrails**: Latency budgets, security sanitization, accessibility compliance, source line limits (< 500 lines).

### Phase 4: Token Compression
- Eliminate introductory conversational filler ("Sure, I can help you build that! Here is the code...").
- Format repeated parameters into dense markdown tables.
- Use targeted diffs or focused code snippets instead of regurgitating unmodified hundreds of lines.

### Phase 5: Verification Gate Definition
Every polished specification must end with executable verification commands:
- Type check: `tsc --noEmit` or `mypy`
- Unit tests: `python3 -m unittest ...` or `npm test`
- Source line limit check: `python3 skills/world-class-engineering/scripts/check_source_line_limits.py --path .`

---

## 3. Automation Tool: Prompt Polisher CLI

Clean and structure raw user input from the terminal:
```bash
# Polish a prompt string
python3 skills/prompt-polish/scripts/polish_prompt.py --text "make me a quick login api in node with jwt and error handling"

# Polish a raw prompt file
python3 skills/prompt-polish/scripts/polish_prompt.py --file raw_prompt.txt --output polished_spec.md
```
Audits:
- Identifies missing non-functional requirements (timeouts, error envelopes).
- Formats inputs into clean engineering specifications.
- Strips conversational token bloat.
