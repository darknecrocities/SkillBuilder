# Installing DarkNecroStack for Claude

This guide installs the 51 DarkNecroStack skills so Claude Code (CLI, desktop app, or IDE extension) can load them. Claude discovers skills as folders containing a `SKILL.md` under `~/.claude/skills/` (all projects) or `<project>/.claude/skills/` (one project).

## Requirements

| Need | Notes |
|---|---|
| Claude Code | CLI, desktop app (Code tab), or VS Code / JetBrains extension |
| git | To clone and update |
| bash or zsh | macOS and Linux. On Windows use WSL, or the manual copy in Option B |
| python3 | Optional. Only for `--claude <DIR>` export and the verification scripts |

## Option A: Installer script (recommended)

```bash
git clone https://github.com/darknecrocities/SkillBuilder.git
cd SkillBuilder
bash scripts/install.sh --claude-global
```

What it does:

- Creates `~/.claude/skills/` if missing.
- Symlinks each `skills/<name>` folder to `~/.claude/skills/<name>`.
- If a real folder with the same name already exists, it moves it once into `~/.claude/skills.darknecrostack.bak/` (one backup slot, replaced on the next run that needs it). Folders with other names are never touched.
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

The repo's `CLAUDE.md` holds the DarkNecroStack engineering rules. To apply them in every project, merge its contents into `~/.claude/CLAUDE.md`. Review it first, because it will shape how Claude works everywhere.

## Verify

```bash
ls ~/.claude/skills | wc -l          # 51 or more
ls ~/.claude/skills/darknecrostack   # shows SKILL.md
```

Restart Claude Code, then run `/darknecrostack` or `/anti-slop`. The skills should also appear in the available skills list.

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

This removes only symlinks that point into your clone. To restore anything that was backed up, move folders from `~/.claude/skills.darknecrostack.bak/` back into `~/.claude/skills/`.

## Troubleshooting

| Symptom | Fix |
|---|---|
| Skills are not listed | Restart Claude Code. Confirm `~/.claude/skills/<name>/SKILL.md` exists |
| `No such file` through a symlink | The clone was moved or deleted. Re-run the installer from the new location |
| Name clashes with another skill | The installer backs up the old folder first. Restore it from the `.bak` folder if you prefer it |
| Windows | Use WSL, or copy folders (Option B) into `%USERPROFILE%\.claude\skills` |
| Permission denied | Run `bash scripts/install.sh ...`, not `sh`, and check you own `~/.claude` |
