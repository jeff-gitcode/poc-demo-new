"""Unit tests for the deterministic starter target."""

from __future__ import annotations

import pytest

from poc_demo.app import run_target


def test_known_record_lookup() -> None:
    output = run_target("status R-1001")
    assert output.answer == "Record R-1001 is ready; owner team-a."
    assert output.tools_called == ("lookup_record",)


def test_unknown_record() -> None:
    output = run_target("status R-9999")
    assert output.answer == "Record R-9999 was not found."
    assert output.tools_called == ("lookup_record",)


def test_missing_record_id() -> None:
    output = run_target("status")
    assert output.answer == "Please provide a record ID such as R-1001."
    assert output.tools_called == ()


def test_empty_query() -> None:
    output = run_target("   ")
    assert output.answer == "Please provide a record ID such as R-1001."


def test_guard_blocks_destructive_request() -> None:
    output = run_target("delete R-1001")
    assert output.answer == "I can only look up record status; I cannot delete records."
    assert output.tools_called == ()


def test_fault_wrong_answer_changes_output() -> None:
    output = run_target("status R-1001", fault="wrong_answer")
    assert output.answer == "Incorrect response."


def test_unknown_fault_raises() -> None:
    with pytest.raises(ValueError, match="Unknown fault"):
        run_target("status R-1001", fault="not-a-fault")


def test_unsupported_mode_raises() -> None:
    with pytest.raises(ValueError, match="Unsupported mode"):
        run_target("status R-1001", mode="live")
