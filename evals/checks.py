"""Deterministic checks for the starter evaluation cases."""

from __future__ import annotations

from dataclasses import dataclass

from evals.adapter import EvaluationCase


@dataclass(frozen=True)
class CheckResult:
    passed: bool
    score: float
    reason: str


def evaluate_case(case: EvaluationCase) -> CheckResult:
    reasons: list[str] = []
    if case.actual_output != case.expected_output:
        reasons.append(
            f"answer mismatch: expected {case.expected_output!r}, got {case.actual_output!r}"
        )
    if tuple(case.tools_called) != tuple(case.expected_tools):
        reasons.append(
            f"tools mismatch: expected {list(case.expected_tools)!r}, got {list(case.tools_called)!r}"
        )
    passed = not reasons
    return CheckResult(
        passed=passed,
        score=1.0 if passed else 0.0,
        reason="ok" if passed else "; ".join(reasons),
    )
