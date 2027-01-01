#!/usr/bin/env python3
"""Validate Markdown links and code fences for README.md and docs/**/*.md."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
INLINE_CODE_RE = re.compile(r"`[^`]*`")
SKIP_PREFIXES = ("http://", "https://", "mailto:", "#", "/")
# docs/pack/ holds verbatim copies of the upstream template pack; their relative
# links are written against the pack root, not this repository.
SKIP_REL_DIRS = ("docs/pack/",)


def _markdown_files() -> list[Path]:
    files = [ROOT / "README.md"] if (ROOT / "README.md").exists() else []
    files.extend(sorted((ROOT / "docs").rglob("*.md")) if (ROOT / "docs").exists() else [])
    return files


def _check_file(path: Path) -> list[str]:
    problems: list[str] = []
    relative = path.relative_to(ROOT).as_posix()
    if any(relative.startswith(prefix) for prefix in SKIP_REL_DIRS):
        return problems
    text = path.read_text(encoding="utf-8")
    in_fence = False
    fence_lines = 0
    for number, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            fence_lines += 1
            continue
        if in_fence:
            continue
        scan_line = INLINE_CODE_RE.sub("", line)
        for target in LINK_RE.findall(scan_line):
            target = target.strip("<>")
            if not target or target.startswith(SKIP_PREFIXES):
                continue
            target = target.split("#", 1)[0]
            if not target:
                continue
            candidate = (path.parent / target).resolve()
            if not candidate.exists():
                problems.append(f"{path.relative_to(ROOT)}:{number}: broken link {target!r}")
    if in_fence:
        problems.append(f"{path.relative_to(ROOT)}: unbalanced code fence")
    return problems


def main() -> int:
    files = _markdown_files()
    problems: list[str] = []
    checked = 0
    skipped = 0
    for path in files:
        relative = path.relative_to(ROOT).as_posix()
        if any(relative.startswith(prefix) for prefix in SKIP_REL_DIRS):
            skipped += 1
            continue
        checked += 1
        problems.extend(_check_file(path))
    print(f"markdown check: {checked} file(s) checked, {skipped} pack copy(ies) skipped, {len(problems)} problem(s)")
    for problem in problems:
        print(f"FAIL {problem}")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
