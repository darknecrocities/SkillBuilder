# Agentic Browser QA via Playwright ARIA Snapshots (2026 Standard)

## Why ARIA Accessibility Trees Beat Raw Screenshots
Traditional vision-based browser loops burn 2,000–5,000 tokens per screenshot and misclick dynamic layouts. **Playwright MCP** and **Playwright CLI** expose structured **ARIA accessibility tree snapshots** (`role`, `name`, `state`, `ref`):
- **~80% fewer tokens** per page state compared to raster screenshots.
- **Deterministic element targeting** via accessible roles (`button`, `textbox`, `dialog`, `alert`)—simultaneously validating WCAG accessibility!
- **Faster feedback loops** inside terminal-driven coding agents (Claude Code & Antigravity).

## Agentic Browser Verification Loop
1. Start the local app server and wait for its health endpoint.
2. Capture an **ARIA snapshot** of the initial route—verify heading hierarchy, landmark roles (`main`, `nav`), and zero console/network 5xx errors.
3. Drive the critical user flow using accessible role locators (`getByRole`, `getByLabel`) across Mobile (375px) and Desktop (1280px).
4. Only capture a visual PNG screenshot on the final pass or when debugging CSS/layout parity.
5. Assert zero uncaught console errors, zero failed API requests, and persisted state after reload.
