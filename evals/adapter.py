"""Adapter seam: scenarios -> real target call -> evaluation case."""

from __future__ import annotations

from dataclasses import dataclass

from evals.scenarios import Scenario
from poc_demo.app import run_target
from poc_demo.run_context import TargetOutput


@dataclass(frozen=True)
class EvaluationCase:
    input: str
    actual_output: str
    expected_output: str
    tools_called: tuple[str, ...] = ()
    expected_tools: tuple[str, ...] = ()
    context: tuple[str, ...] | None = None
    retrieval_context: tuple[str, ...] | None = None


def make_case_for(
    scenario: Scenario, *, fault: str | None = None
) -> tuple[EvaluationCase, TargetOutput]:
    output = run_target(
        scenario.input,
        expected_tools=scenario.expected_tools,
        expected_output=scenario.expected_output,
        fault=fault,
    )
    case = EvaluationCase(
        input=scenario.input,
        actual_output=output.answer,
        expected_output=scenario.expected_output,
        tools_called=output.tools_called,
        expected_tools=scenario.expected_tools,
        context=output.context,
        retrieval_context=output.retrieval_context,
    )
    return case, output
