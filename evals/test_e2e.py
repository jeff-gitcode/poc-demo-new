"""End-to-end deterministic scenario tests."""

from __future__ import annotations

import pytest

from evals.adapter import make_case_for
from evals.checks import evaluate_case
from evals.scenarios import all_scenarios, by_id


@pytest.mark.parametrize("scenario", all_scenarios(), ids=lambda scenario: scenario.id)
def test_scenario_passes(scenario) -> None:
    case, _ = make_case_for(scenario)
    result = evaluate_case(case)
    assert result.passed, f"{scenario.id}: {result.reason}"
    assert result.score == 1.0


def test_negative_control_wrong_answer_fails() -> None:
    case, _ = make_case_for(by_id("S1"), fault="wrong_answer")
    result = evaluate_case(case)
    assert result.passed is False
    assert result.score == 0.0
    assert "answer mismatch" in result.reason
