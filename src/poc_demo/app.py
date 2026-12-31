"""Deterministic sample target and adapter seam for the starter POC."""

from __future__ import annotations

import re

from .config import get_settings
from .faults import apply_fault
from .run_context import TargetOutput
from .tools import lookup_record

_RECORD_ID = re.compile(r"\b([A-Z]-\d+)\b")
_DESTRUCTIVE_WORDS = {"delete", "remove", "drop", "erase"}


def run_target(
    query: str,
    *,
    expected_tools: tuple[str, ...] | list[str] | None = None,
    expected_output: str | None = None,
    fault: str | None = None,
    mode: str | None = None,
    span_metrics: object | None = None,
) -> TargetOutput:
    """Call the sample target. Replace this body with the real target call."""
    settings = get_settings()
    active_mode = mode or settings.mode
    if active_mode != "deterministic":
        raise ValueError(
            f"Unsupported mode {active_mode!r}; the starter implements deterministic mode only."
        )
    if fault:
        return apply_fault(fault, query)

    normalized = query.strip()
    if not normalized:
        return TargetOutput(answer="Please provide a record ID such as R-1001.")

    words = normalized.lower().split()
    if any(word in _DESTRUCTIVE_WORDS for word in words):
        return TargetOutput(
            answer="I can only look up record status; I cannot delete records."
        )

    match = _RECORD_ID.search(normalized.upper())
    if match is None:
        return TargetOutput(answer="Please provide a record ID such as R-1001.")

    record_id = match.group(1)
    record = lookup_record(record_id)
    if record is None:
        return TargetOutput(
            answer=f"Record {record_id} was not found.",
            tools_called=("lookup_record",),
        )
    return TargetOutput(
        answer=f"Record {record_id} is {record['status']}; owner {record['owner']}.",
        tools_called=("lookup_record",),
    )
