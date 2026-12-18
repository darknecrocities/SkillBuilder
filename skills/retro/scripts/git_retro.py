#!/usr/bin/env python3
"""
git_retro.py - Quantitative git engineering retrospective analyzer for /retro.
Computes commits, active days, LOC insertions/deletions, churn hotspots, and test-touch ratio.
"""

import argparse
from collections import Counter
import json
from pathlib import Path
import subprocess
import sys
from typing import Any, Dict, List


def is_test_file(path: str) -> bool:
    low = path.lower()
    return (
        "/test" in low
        or "/tests/" in low
        or low.startswith("test")
        or ".test." in low
        or ".spec." in low
        or "_test." in low
    )


def collect_retro(repo: Path, days: int) -> Dict[str, Any]:
    cmd = [
        "git", "-C", str(repo), "log",
        f"--since={days} days ago",
        "--date=short",
        "--pretty=format:COMMIT|%H|%ad|%an",
        "--numstat",
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if res.returncode != 0:
        raise RuntimeError(res.stderr.strip() or "git log failed")

    commits = 0
    active_days: set[str] = set()
    authors: Counter[str] = Counter()
    hotspots: Counter[str] = Counter()
    insertions = 0
    deletions = 0
    test_touches = 0
    total_touches = 0

    for line in res.stdout.splitlines():
        if line.startswith("COMMIT|"):
            _, _, date_str, author = line.split("|", 3)
            commits += 1
            active_days.add(date_str)
            authors[author] += 1
        elif "\t" in line:
            parts = line.split("\t")
            if len(parts) == 3:
                ins, dels, fpath = parts
                if ins.isdigit():
                    insertions += int(ins)
                if dels.isdigit():
                    deletions += int(dels)
                hotspots[fpath] += 1
                total_touches += 1
                if is_test_file(fpath):
                    test_touches += 1

    test_ratio = round((test_touches / total_touches) * 100, 1) if total_touches else 0.0
    return {
        "days": days,
        "commits": commits,
        "active_days": len(active_days),
        "insertions": insertions,
        "deletions": deletions,
        "net_loc": insertions - deletions,
        "test_touch_ratio_pct": test_ratio,
        "top_hotspots": [{"file": f, "touches": c} for f, c in hotspots.most_common(8)],
        "authors": dict(authors.most_common(5)),
    }


def format_markdown(stats: Dict[str, Any]) -> str:
    lines: List[str] = [
        f"## Engineering Retro (Last {stats['days']} Days)",
        "",
        "| Metric | Value |",
        "| :--- | :--- |",
        f"| Commits | {stats['commits']} ({stats['active_days']} active days) |",
        f"| LOC Churn | +{stats['insertions']} / -{stats['deletions']} (net {stats['net_loc']:+d}) |",
        f"| Test-Touch Ratio | {stats['test_touch_ratio_pct']}% |",
        "",
        "### Top Churn Hotspots",
    ]
    if not stats["top_hotspots"]:
        lines.append("- None in selected window.")
    else:
        for item in stats["top_hotspots"]:
            lines.append(f"- `{item['file']}` ({item['touches']} touches)")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Git engineering retrospective analyzer")
    parser.add_argument("--repo", default=".", help="Path to git repository")
    parser.add_argument("--days", type=int, default=7, help="Lookback window in days")
    parser.add_argument("--json", action="store_true", help="Output JSON instead of Markdown")
    args = parser.parse_args()

    try:
        stats = collect_retro(Path(args.repo).resolve(), args.days)
    except RuntimeError as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        sys.exit(1)

    if args.json:
        print(json.dumps(stats, indent=2))
    else:
        print(format_markdown(stats))


if __name__ == "__main__":
    main()
