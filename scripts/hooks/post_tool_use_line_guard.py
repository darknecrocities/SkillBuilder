#!/usr/bin/env python3
"""
post_tool_use_line_guard.py - Dual-Harness (Antigravity + Claude Code) PostToolUse line guard.
Audits modified source files against the 500-line physical limit and 350-line warning threshold.

Author: Arron Kian Parejas (@darknecrocities)
"""

import json
from pathlib import Path
import sys
from typing import Any, Dict, Tuple


def audit_file_lines(file_path: Path) -> Tuple[int, str]:
    """Audit physical line count of target file."""
    if not file_path.exists() or not file_path.is_file():
        return 0, "File not found"

    ignored_exts = {".json", ".lock", ".svg", ".png", ".jpg", ".map", ".min.js", ".min.css"}
    if any(file_path.name.endswith(ext) for ext in ignored_exts):
        return 0, "Ignored file type"

    try:
        line_count = len(file_path.read_text(encoding="utf-8", errors="ignore").splitlines())
    except OSError as exc:
        return 0, f"Error reading file: {exc}"

    if line_count > 500:
        return line_count, f"[VIOLATION] {file_path} has {line_count} lines (exceeds 500-line ceiling)."
    if line_count > 350:
        return line_count, f"[WARN] {file_path} has {line_count} lines (in 350-500 warning zone; decompose via /refactor)."
    return line_count, "Passed line guard"


def extract_file_path(payload: Dict[str, Any]) -> str:
    """Extract modified file path from Antigravity or Claude Code hook payloads."""
    tool_input = payload.get("tool_input") if isinstance(payload.get("tool_input"), dict) else {}
    return str(
        payload.get("Path")
        or payload.get("path")
        or payload.get("file_path")
        or tool_input.get("file_path")
        or tool_input.get("path")
        or tool_input.get("Path")
        or ""
    )


def main() -> None:
    raw_input = ""
    if not sys.stdin.isatty():
        try:
            raw_input = sys.stdin.read()
        except OSError:
            pass

    path_str = ""
    if raw_input:
        try:
            payload = json.loads(raw_input)
            if isinstance(payload, dict):
                path_str = extract_file_path(payload)
        except json.JSONDecodeError:
            path_str = raw_input.strip()
    elif len(sys.argv) > 1:
        path_str = sys.argv[1]

    if not path_str:
        sys.exit(0)

    target_path = Path(path_str).resolve()
    lines, msg = audit_file_lines(target_path)
    if lines > 350:
        print(f"[DarkNecroStack Line Guard] {msg}", file=sys.stderr)

    sys.exit(0)


if __name__ == "__main__":
    main()
