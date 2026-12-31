"""Opt-in faults for negative-control and regression demonstrations."""

from __future__ import annotations

from .run_context import TargetOutput

FAULTS = ("wrong_answer",)


def apply_fault(fault: str, query: str) -> TargetOutput:
    if fault == "wrong_answer":
        return TargetOutput(answer="Incorrect response.")
    raise ValueError(f"Unknown fault {fault!r}; expected one of {FAULTS}")
