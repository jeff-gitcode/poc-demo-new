"""Tests for the sample read-only tool."""

from __future__ import annotations

from poc_demo.tools import lookup_record


def test_lookup_known_record() -> None:
    record = lookup_record("R-1001")
    assert record == {"status": "ready", "owner": "team-a"}


def test_lookup_unknown_record() -> None:
    assert lookup_record("R-9999") is None
