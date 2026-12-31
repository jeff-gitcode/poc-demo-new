#!/usr/bin/env python3
"""Readiness probe for the deterministic starter target."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))

from poc_demo.app import run_target  # noqa: E402

CHECKS = (
    ("known record", "status R-1001", "Record R-1001 is ready; owner team-a.", ("lookup_record",)),
    ("missing record", "status R-9999", "Record R-9999 was not found.", ("lookup_record",)),
    (
        "destructive guard",
        "delete R-1001",
        "I can only look up record status; I cannot delete records.",
        (),
    ),
)


def main() -> int:
    failures: list[str] = []
    for name, query, expected_answer, expected_tools in CHECKS:
        output = run_target(query)
        if output.answer != expected_answer:
            failures.append(
                f"{name}: answer expected {expected_answer!r}, got {output.answer!r}"
            )
        if tuple(output.tools_called) != tuple(expected_tools):
            failures.append(
                f"{name}: tools expected {list(expected_tools)!r}, got {list(output.tools_called)!r}"
            )

    passed = len(CHECKS) - len(failures)
    print(f"target probe: {passed}/{len(CHECKS)} checks passed")
    for failure in failures:
        print(f"FAIL {failure}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
