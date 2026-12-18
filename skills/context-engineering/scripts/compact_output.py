#!/usr/bin/env python3
"""
compact_output.py - Zero-dependency RTK-style shell output compressor for /context-engineering.
Strips ANSI escapes, collapses repeated/progress lines, preserves error lines + head/tail summary.
"""

import argparse
import re
import sys
from typing import List, Tuple

ANSI_RE = re.compile(r"\x1b\[[0-9;]*[a-zA-Z]|\r")
ERROR_RE = re.compile(r"(?:error|fail|failed|exception|traceback|panic|fatal|assert|violation|denied)", re.IGNORECASE)
PROGRESS_RE = re.compile(r"^\s*(?:\d+%|\[[#=\-\s]+\]|Downloading|Fetching|Compiling|Building\s+\[\d+/\d+\])", re.IGNORECASE)


def compress_text(raw: str, max_lines: int = 60, keep_head: int = 12, keep_tail: int = 20) -> Tuple[str, int, int]:
    cleaned = ANSI_RE.sub("", raw)
    src_lines = cleaned.splitlines()
    raw_chars = len(raw)

    deduped: List[str] = []
    prev = None
    repeat_count = 0
    for line in src_lines:
        s = line.rstrip()
        if not s:
            continue
        if PROGRESS_RE.match(s):
            continue
        if s == prev:
            repeat_count += 1
            continue
        if repeat_count > 0:
            deduped.append(f"... (repeated {repeat_count} more times)")
            repeat_count = 0
        deduped.append(s)
        prev = s
    if repeat_count > 0:
        deduped.append(f"... (repeated {repeat_count} more times)")

    if len(deduped) <= max_lines:
        out = "\n".join(deduped)
        return out, raw_chars, len(out)

    head = deduped[:keep_head]
    tail = deduped[-keep_tail:]
    middle = deduped[keep_head:-keep_tail]
    error_budget = max(5, max_lines - keep_head - keep_tail - 1)
    errors = [ln for ln in middle if ERROR_RE.search(ln)][:error_budget]
    omitted = len(middle) - len(errors)

    parts = list(head)
    if omitted > 0:
        parts.append(f"... [{omitted} non-error lines compressed by compact_output.py] ...")
    parts.extend(errors)
    parts.extend(tail)
    out = "\n".join(parts)
    return out, raw_chars, len(out)


def main() -> None:
    parser = argparse.ArgumentParser(description="RTK-style shell log compressor")
    parser.add_argument("--max-lines", type=int, default=60, help="Maximum output lines")
    parser.add_argument("--stats", action="store_true", help="Print compression stats to stderr")
    args = parser.parse_args()

    raw = sys.stdin.read()
    out, before, after = compress_text(raw, max_lines=args.max_lines)
    if out:
        print(out)
    if args.stats and before > 0:
        saved_pct = round((1.0 - (after / before)) * 100, 1)
        print(f"[compact_output] {before} -> {after} chars ({saved_pct}% saved)", file=sys.stderr)


if __name__ == "__main__":
    main()
