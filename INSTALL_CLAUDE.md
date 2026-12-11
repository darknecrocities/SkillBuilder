# Installing SkillBuilder for Claude

This guide installs the 51 SkillBuilder skills so Claude Code (CLI, desktop app, or IDE extension) can load them. Claude discovers skills as folders containing a `SKILL.md` under `~/.claude/skills/` (all projects) or `<project>/.claude/skills/` (one project).

## Requirements

| Need | Notes |
|---|---|
| Claude Code | CLI, desktop app (Code tab), or VS Code / JetBrains extension |
| git | To clone and update |
| bash or zsh | macOS and Linux. On Windows use WSL, or the manual copy in Option B |
| python3 | Optional. Only for `--claude <DIR>` export and the verification scripts |

## Option 0: Claude Code plugin (skills and hooks)

Inside Claude Code:

```text
/plugin marketplace add darknecrocities/SkillBuilder
/plugin install skillbuilder@skillbuilder
```

This installs all 51 skills and the Claude Code hooks from `hooks/hooks.json`:

| Hook | Event | What it does |
|---|---|---|
| `pre_tool_use_safety.py` | PreToolUse on `Bash` | Blocks recursive deletes of home or root, destructive database drops and truncates, and force pushes to main or master. |
| `post_tool_use_line_guard.py` | PostToolUse on `Write` and `Edit` | Reports source files above 350 lines and flags files above 500 lines. Markdown, JSON and lock files are ignored. |
| `session_start_health.py` | SessionStart | Prints the suite version and skill count. Writes nothing. |

To check the manifests, run `claude plugin validate .` in a clone. It passes and lists 51 skills and 3 hooks. One warning is expected: Claude Code does not load the plugin's root `CLAUDE.md`, so the engineering rules in it apply only if you merge them yourself (see "Optional: global rules" below). Options A to C below install skills only, without hooks.

## Option A: Installer script

```bash
git clone https://github.com/darknecrocities/SkillBuilder.git
cd SkillBuilder
bash scripts/install.sh --claude-global
```

What it does:

- Creates `~/.claude/skills/` if missing.
- Symlinks each `skills/<name>` folder to `~/.claude/skills/<name>`.
- If a real folder with the same name already exists, it moves it once into `~/.claude/skills.skillbuilder.bak/` (one backup slot, replaced on the next run that needs it). Folders with other names are never touched.
- Does not edit `~/.claude/CLAUDE.md`.

Keep the cloned folder where it is. The symlinks point into it, so moving or deleting it breaks the skills.

## Option B: Manual

Symlink (stays in sync with `git pull`):

```bash
mkdir -p ~/.claude/skills
for d in skills/*/; do ln -sfn "$PWD/${d%/}" ~/.claude/skills/"$(basename "$d")"; done
```

Or copy (no live link, also works on Windows with `xcopy` or File Explorer):

```bash
mkdir -p ~/.claude/skills
cp -R skills/* ~/.claude/skills/
```

## Option C: One project only

Copy the skills into the project so teammates get them through git:

```bash
mkdir -p /path/to/project/.claude/skills
cp -R skills/* /path/to/project/.claude/skills/
```

Add the engineering rules as project memory (writes `CLAUDE.md` in that folder):

```bash
bash scripts/install.sh --claude /path/to/project
```

## Optional: global rules

The repo's `CLAUDE.md` holds the SkillBuilder engineering rules. To apply them in every project, merge its contents into `~/.claude/CLAUDE.md`. Review it first, because it will shape how Claude works everywhere.

## Verify

```bash
ls ~/.claude/skills | wc -l          # 51 or more
ls ~/.claude/skills/skillbuilder   # shows SKILL.md
```

Restart Claude Code, then run `/skillbuilder` or `/anti-slop`. The skills should also appear in the available skills list.

To run the repo's own checks from the clone:

```bash
bash scripts/verify_all_skills.sh
```

## Update

```bash
cd SkillBuilder && git pull
```

Symlinked installs pick up changes immediately. Copied installs need Option B's copy command again.

## Uninstall

```bash
bash scripts/install.sh --claude-uninstall
```

This removes only symlinks that point into your clone. To restore anything that was backed up, move folders from `~/.claude/skills.skillbuilder.bak/` back into `~/.claude/skills/`.

## Troubleshooting

| Symptom | Fix |
|---|---|
| Skills are not in the `/` menu | Work down this list. 1) Run `/reload-skills`, or restart Claude Code (a session reads skills at start). 2) Plugin install: skills are namespaced, so type `/skillbuilder:qa`, not `/qa`. For short names use Option A. 3) Confirm each `~/.claude/skills/<name>/SKILL.md` resolves: `ls ~/.claude/skills/*/SKILL.md \| wc -l`. 4) Run `claude --debug` and search the log for `[names]` to see refused names. 5) Run `/doctor` to see the skill listing size. 6) Make sure the CLI is signed in (`claude auth status`) |
| The desktop app says "A command takes file @-mentions but no other @-mentions, slash commands, links, or inline formatting, so nothing was sent" | This is a message-box rule of the Claude desktop app, not a skill error. After a leading slash command it accepts only plain text and file `@` mentions. Send one slash command per message, name other skills in words (`/skillbuilder use the qa skill`), and remove links, backticks and bold. Stacked commands like `/plan /qa this` work in the terminal CLI |
| A start-up banner says "0 skills available" | An older hook counted real folders only and ignored symlinks. It is a counting bug, not a missing skill. Use the plugin hook or fix the old script to count `SKILL.md` files |
| Skills are not listed | Restart Claude Code. Confirm `~/.claude/skills/<name>/SKILL.md` exists |
| `No such file` through a symlink | The clone was moved or deleted. Re-run the installer from the new location |
| Name clashes with another skill | The installer backs up the old folder first. Restore it from the `.bak` folder if you prefer it |
| Windows | Use WSL, or copy folders (Option B) into `%USERPROFILE%\.claude\skills` |
| Permission denied | Run `bash scripts/install.sh ...`, not `sh`, and check you own `~/.claude` |
