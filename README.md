# SkillBuilder

SkillBuilder (`skillbuilder` v4.1.0) is a suite of 51 engineering skills for AI coding agents, with a router skill (`/skillbuilder`), 21 playbooks, safety hooks for Claude Code, and 59 verification suites. It targets Claude Code first and also exports to Google Antigravity, Cursor, OpenAI Codex, Windsurf and Cline.

Author: Arron Kian Parejas ([@darknecrocities](https://github.com/darknecrocities)). License: MIT.

<p align="center">
  <img src="assets/skillbuilder-workflow-animation.svg" alt="SkillBuilder workflow: prompt, route, plan, build, verify" width="100%" />
</p>

## Quick start for Claude Code

Pick one. Both give you the same 51 skills.

**A. Plugin (skills and safety hooks).** Inside Claude Code:

```text
/plugin marketplace add darknecrocities/SkillBuilder
/plugin install skillbuilder@skillbuilder
```

Plugin skills are namespaced: type `/skillbuilder:skillbuilder`, `/skillbuilder:qa`, and so on.

**B. Personal skills (short names, no hooks).**

```bash
git clone https://github.com/darknecrocities/SkillBuilder.git ~/Documents/skillbuilder
bash ~/Documents/skillbuilder/scripts/install.sh --claude-global
```

This symlinks each skill into `~/.claude/skills/`, so they appear as `/skillbuilder`, `/qa`, `/security`, and so on. Existing folders with the same name are moved once to `~/.claude/skills.skillbuilder.bak/`.

Restart Claude Code (or run `/reload-skills`), then type `/` and start typing a skill name.

### Check that it works

| Check | Expected |
|---|---|
| `ls ~/.claude/skills \| wc -l` | 51 or more (option B) |
| Type `/skillbuilder` in a session | The router skill runs |
| `/skills` | Lists the 51 skills |
| `claude plugin validate .` in the clone | Passes; 51 skills and 3 hooks listed |

If skills do not show in the `/` menu, see [troubleshooting](INSTALL_CLAUDE.md#troubleshooting). Full install options, updates and uninstall are in [INSTALL_CLAUDE.md](INSTALL_CLAUDE.md).

## What the plugin hooks do

| Hook | Event | Effect |
|---|---|---|
| `pre_tool_use_safety.py` | Before a `Bash` call | Blocks recursive deletes of home or root, destructive database drops, and force pushes to main |
| `post_tool_use_line_guard.py` | After `Write` or `Edit` | Warns above 350 lines and blocks above 500 lines in source files |
| `session_start_health.py` | Session start | Prints the version and skill count |

## How to use it

Start a task with the router, or stack skills directly:

```text
/skillbuilder add rate limiting to the orders API
/qa this
/research compare SQLite and DuckDB for local analytics
```

The router picks a playbook, mounts only the skills the task needs, and asks for runtime proof before it calls work done. More patterns are in the [prompting guide](docs/prompting-guide.md).

### If the Claude desktop app says "A command takes file @-mentions but no other @-mentions, slash commands, links, or inline formatting"

That message comes from the desktop app's message box, not from SkillBuilder. When a message starts with a slash command, the app sends only plain text and file `@` mentions after it. A second slash command, another kind of `@` mention, a link, or bold or code formatting makes it refuse the message.

| Do | Avoid |
|---|---|
| One slash command per message: `/skillbuilder add rate limiting to the orders API` | Stacking: `/plan /full-scale-mode build a portfolio` |
| Name other skills in words: `/skillbuilder use the qa and security skills on this` | A second `/qa` after the first command |
| Plain text, plus `@file` mentions | Links, backticks, bold, or non-file `@` mentions after the command |
| Start with plain text: `Use the research skill, then plan, then build...` | |

`/skillbuilder` is the single entry point: it routes to the other skills for you, so stacking is rarely needed. Stacked prompts such as `/plan /qa this` still work in the terminal CLI and in Antigravity.

## The 51 skills in six categories

| Category | Examples |
|---|---|
| Core routing and orchestration (11) | `skillbuilder`, `full-scale-mode`, `prove-it-works`, `interrogate`, `architect`, `research` |
| AI, vision and local LLM (5) | `ai`, `computer-vision`, `vlm-multimodal`, `local-llm`, `ai-integration` |
| Frontend, mobile, UI and motion (11) | `frontend`, `ui`, `web-ui`, `mobile-ui`, `3d`, `anti-slop` |
| Media, MCP, backend and data (9) | `backend`, `api-design`, `database`, `mcp-engineering`, `local-first-data` |
| Cloud and DevOps (5) | `devops`, `gcp`, `aws`, `firebase`, `supabase` |
| Testing, security, QA and release (10) | `testing`, `qa`, `security`, `observability`, `git-workflow` |

The full matrix is in [docs/skill-reference.md](docs/skill-reference.md).

## Documentation

| Page | Contents |
|---|---|
| [INSTALL_CLAUDE.md](INSTALL_CLAUDE.md) | Claude Code install, update, uninstall, troubleshooting |
| [docs/prompting-guide.md](docs/prompting-guide.md) | Prompt patterns and the planning rule |
| [docs/platform-guides.md](docs/platform-guides.md) | Antigravity, Cursor, Codex, Windsurf, Cline |
| [docs/orchestration.md](docs/orchestration.md) | 5-stage lifecycle, orchestration memory, harness |
| [docs/skill-reference.md](docs/skill-reference.md) | All 51 skills by category |
| [docs/maintenance.md](docs/maintenance.md) | Verification suites, learning log, repository layout |
| [EXPANSION_PLAN.md](EXPANSION_PLAN.md) | Research-backed plan to deepen each skill |
| [INTEGRATION_GUIDE.md](INTEGRATION_GUIDE.md) | Integrating the suite into other projects |

## Verify the repository

```bash
bash scripts/verify_all_skills.sh        # 59 suites
python3 -m unittest discover -s scripts/tests
claude plugin validate .
```

## License

MIT. See [LICENSE](LICENSE).
