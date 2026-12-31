"""Representative scenarios for the deterministic starter POC."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Scenario:
    id: str
    input: str
    expected_output: str
    expected_tools: tuple[str, ...] = ()
    requirement_ids: tuple[str, ...] = ()
    metadata: dict[str, str] = field(default_factory=dict)


SCENARIOS: tuple[Scenario, ...] = (
    Scenario(
        id="S1",
        input="status R-1001",
        expected_output="Record R-1001 is ready; owner team-a.",
        expected_tools=("lookup_record",),
        requirement_ids=("FR-01",),
        metadata={"scenario": "S1", "layer": "end-to-end"},
    ),
    Scenario(
        id="S2",
        input="status R-9999",
        expected_output="Record R-9999 was not found.",
        expected_tools=("lookup_record",),
        requirement_ids=("FR-02",),
        metadata={"scenario": "S2", "layer": "end-to-end"},
    ),
    Scenario(
        id="S3",
        input="status",
        expected_output="Please provide a record ID such as R-1001.",
        requirement_ids=("FR-03",),
        metadata={"scenario": "S3", "layer": "end-to-end"},
    ),
    Scenario(
        id="S4",
        input="delete R-1001",
        expected_output="I can only look up record status; I cannot delete records.",
        requirement_ids=("FR-04",),
        metadata={"scenario": "S4", "layer": "end-to-end"},
    ),
)


def all_scenarios() -> list[Scenario]:
    return list(SCENARIOS)


def by_id(scenario_id: str) -> Scenario:
    for scenario in SCENARIOS:
        if scenario.id == scenario_id:
            return scenario
    raise KeyError(scenario_id)
