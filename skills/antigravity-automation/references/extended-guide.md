# antigravity-automation — Extended Reference Guide

## 3. Production Automation Protocols

### 3.1 Scheduled Sidecar Protocol (`sidecar.json`)
Deploy scheduled background automations directly to `~/.gemini/jetski/sidecars/<slug>/sidecar.json`:
1. **Always Prepend Timezone**: Formatted as `CRON_TZ=<IANA_TZ> <5-field-cron>` (e.g. `CRON_TZ=America/New_York 0 9 * * 1-5`). Never use raw offsets (`+02:00`) or non-standard abbreviations (`PST`).
2. **Self-Contained Prompts**: Prompts must contain complete context, target paths, explicit commands to run, and the required output format.
3. **Use Generator Utility**:
   ```bash
   python3 skills/antigravity-automation/scripts/generate_sidecar_automation.py \
       --slug "daily-security-audit" \
       --cron "0 8 * * 1-5" \
       --timezone "America/New_York" \
       --prompt "Run security audit, inspect dependencies, and output findings."
   ```

### 3.2 In-Session Scheduling & Background Tasks
1. **Zero Busy-Waiting**: Never invoke `sleep` in shell commands. Use the `schedule` tool with `DurationSeconds` or `CronExpression`.
2. **Reactive Wakeups**: Call no more tools after scheduling; Antigravity automatically resumes execution when the timer fires or a subagent responds.
3. **Daemon Supervision**: Launch long-running support servers with `IsDaemon: true` and monitor with `manage_task(Action="status")`.

### 3.3 Active Lifecycle Hooks (`hooks.json`)
1. Place `hooks.json` at the root of the customization plugin or project `.agents/hooks.json`.
2. Keep hook scripts lightweight (<2s execution time).
3. Validate hooks configuration with:
   ```bash
   python3 skills/antigravity-automation/scripts/verify_antigravity_hooks.py hooks.json
   ```

---

## 4. Verification & Testing Guardrails

Always verify automation configurations using the automated test suite:
```bash
python3 skills/antigravity-automation/tests/test_antigravity_automation.py
```
