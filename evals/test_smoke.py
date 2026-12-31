"""Fast smoke check for the starter POC."""

from __future__ import annotations

from evals.adapter import make_case_for
from evals.checks import evaluate_case
from evals.scenarios import by_id


def test_smoke_happy_path() -> None:
    case, _ = make_case_for(by_id("S1"))
    assert evaluate_case(case).passed
