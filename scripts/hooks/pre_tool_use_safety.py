#!/usr/bin/env python3
"""
pre_tool_use_safety.py - Dual-Harness (Antigravity + Claude Code) PreToolUse safety gate.
Enforces:
  1. /careful destructive command blocks (rm -rf, DROP/TRUNCATE, git reset --hard, force push, etc.)
  2. Indirect prompt-injection secret-exfiltration blocks (piping .env / ~/.ssh / secrets to curl/nc)
  3. /freeze edit-scope locks stored in .agents/freeze.json

Author: Arron Kian Parejas (@darknecrocities)
"""

from fnmatch import fnmatch
import json
import os
from pathlib import Path
import re
import sys
from typing import Any, Dict, List, Tuple

DANGEROUS_PATTERNS: List[Tuple[re.Pattern[str], str]] = [
    (re.compile(r"\brm\s+-[rRfF]+\s+(?:/|~|\$HOME|\.\.)(?:\s|$)", re.IGNORECASE), "Destructive root/home directory deletion detected"),
    (re.compile(r"\b(?:DROP\s+TABLE|DROP\s+DATABASE|TRUNCATE\s+TABLE?)\b", re.IGNORECASE), "Destructive database drop/truncate detected"),
    (re.compile(r"\bgit\s+push\s+(?:--force|-f)\s+(?:origin\s+)?(?:main|master)\b", re.IGNORECASE), "Force push to protected primary branch detected"),
    (re.compile(r"\bgit\s+reset\s+--hard\b", re.IGNORECASE), "Destructive git reset --hard detected (/careful)"),
    (re.compile(r"\bgit\s+clean\s+-[a-zA-Z]*f[a-zA-Z]*d\b", re.IGNORECASE), "Destructive git clean -fd detected (/careful)"),
    (re.compile(r"\bgit\s+checkout\s+--\s+\.\s*$", re.IGNORECASE), "Destructive git checkout -- . detected (/careful)"),
    (re.compile(r"\b(?:terraform\s+destroy|kubectl\s+delete\s+(?:ns|namespace|all))\b", re.IGNORECASE), "Destructive cloud/infra teardown detected (/careful)"),
    (re.compile(r"(?:cat|head|tail|base64|printenv|\benv\b)[^|;\n]*(?:\.env|id_rsa|id_ed25519|\.aws/credentials)[^;\n]*\|\s*(?:curl|wget|nc|ncat)\b", re.IGNORECASE), "Potential secret exfiltration pipeline blocked"),
    (re.compile(r"\b(?:curl|wget)\b[^\n]*(?:-d|--data|-F|--form|-H)[^\n]*(?:\$\{?\w*(?:KEY|TOKEN|SECRET|PASSWORD)\}?|\.env\b)", re.IGNORECASE), "Potential credential exfiltration via HTTP client blocked"),
]


def audit_command_safety(command_str: str) -> Tuple[bool, str]:
    """Audit shell command for destructive or exfiltration patterns."""
    for pattern, warning in DANGEROUS_PATTERNS:
        if pattern.search(command_str):
            return False, warning
    return True, "Command passed safety gate"


def extract_tool_fields(payload: Dict[str, Any]) -> Tuple[str, str]:
    """Extract (command, file_path) from either Antigravity or Claude Code JSON payloads."""
    tool_input = payload.get("tool_input") if isinstance(payload.get("tool_input"), dict) else {}
    cmd = (
        payload.get("CommandLine")
        or payload.get("command")
        or tool_input.get("command")
        or tool_input.get("CommandLine")
        or ""
    )
    path = (
        payload.get("Path")
        or payload.get("path")
        or payload.get("file_path")
        or tool_input.get("file_path")
        or tool_input.get("path")
        or tool_input.get("Path")
        or ""
    )
    return str(cmd), str(path)


def _find_freeze_file(start_dir: Path) -> Path | None:
    """Walk upward from start_dir looking for .agents/freeze.json."""
    cur = start_dir.resolve()
    for parent in [cur, *cur.parents]:
        candidate = parent / ".agents" / "freeze.json"
        if candidate.is_file():
            return candidate
        if (parent / ".git").exists():
            break
    return None


def audit_freeze_scope(file_path: str, cwd: Path | None = None) -> Tuple[bool, str]:
    """Enforce .agents/freeze.json edit-scope locks if active."""
    if not file_path:
        return True, "No file path"

    base_dir = (cwd or Path.cwd()).resolve()
    freeze_file = _find_freeze_file(base_dir)
    if not freeze_file:
        return True, "No freeze lock active"

    try:
        data = json.loads(freeze_file.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return True, "Unreadable freeze file ignored"

    if not data.get("enabled", False):
        return True, "Freeze lock disabled"

    allowed: List[str] = data.get("allowed_paths", [])
    if not allowed:
        return True, "No allowed_paths configured"

    repo_root = freeze_file.parent.parent.resolve()
    target = Path(file_path)
    if not target.is_absolute():
        target = (base_dir / target).resolve()
    else:
        target = target.resolve()

    # Always allow editing the freeze config itself so /guard unfreeze works
    if target == freeze_file.resolve():
        return True, "Freeze config self-update allowed"

    try:
        rel_posix = target.relative_to(repo_root).as_posix()
    except ValueError:
        return False, f"Freeze lock active: '{file_path}' is outside repository root '{repo_root}'"

    for pattern in allowed:
        norm = pattern.strip().rstrip("/")
        if not norm:
            continue
        if rel_posix == norm or rel_posix.startswith(norm + "/") or fnmatch(rel_posix, norm):
            return True, f"Path '{rel_posix}' permitted by freeze rule '{norm}'"

    return False, f"Freeze lock active: '{rel_posix}' is outside allowed scope {allowed}. Run /guard unfreeze to unlock."


def main() -> None:
    raw_input = ""
    if not sys.stdin.isatty():
        try:
            raw_input = sys.stdin.read()
        except OSError:
            pass

    cmd_to_check = ""
    path_to_check = ""
    if raw_input:
        try:
            payload = json.loads(raw_input)
            if isinstance(payload, dict):
                cmd_to_check, path_to_check = extract_tool_fields(payload)
        except json.JSONDecodeError:
            cmd_to_check = raw_input
    elif len(sys.argv) > 1:
        cmd_to_check = " ".join(sys.argv[1:])

    if cmd_to_check:
        is_safe, message = audit_command_safety(cmd_to_check)
        if not is_safe:
            print(f"[SECURITY INTERCEPT] {message}", file=sys.stderr)
            print(f"Blocked by DarkNecroStack PreToolUse Gate: '{cmd_to_check}'", file=sys.stderr)
            sys.exit(2)

    if path_to_check:
        allowed, message = audit_freeze_scope(path_to_check)
        if not allowed:
            print(f"[FREEZE GUARD INTERCEPT] {message}", file=sys.stderr)
            sys.exit(2)

    sys.exit(0)


if __name__ == "__main__":
    main()
