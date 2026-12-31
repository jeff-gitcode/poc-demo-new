"""Run all starter scenarios and optionally write a comparable run export."""

from __future__ import annotations

import json
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from evals.adapter import make_case_for
from evals.checks import evaluate_case
from evals.scenarios import all_scenarios


def run_suite(
    *,
    fault: str | None = None,
    output_path: str | Path | None = None,
) -> dict[str, Any]:
    rows: list[dict[str, Any]] = []
    for scenario in all_scenarios():
        case, _ = make_case_for(scenario, fault=fault)
        result = evaluate_case(case)
        rows.append(
            {
                "id": scenario.id,
                "input": scenario.input,
                "expected_output": scenario.expected_output,
                "actual_output": case.actual_output,
                "expected_tools": list(case.expected_tools),
                "tools_called": list(case.tools_called),
                "passed": result.passed,
                "score": result.score,
                "reason": result.reason,
                "requirement_ids": list(scenario.requirement_ids),
            }
        )

    passed_count = sum(1 for row in rows if row["passed"])
    record: dict[str, Any] = {
        "run_id": uuid.uuid4().hex[:12],
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "mode": "deterministic",
        "fault": fault,
        "scenarios": rows,
        "summary": {
            "total": len(rows),
            "passed": passed_count,
            "failed": len(rows) - passed_count,
        },
    }

    if output_path is not None:
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")

    return record
