"""Run/output records shared by the app, adapter, and scenario runner."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class TargetOutput:
    answer: str
    tools_called: tuple[str, ...] = ()
    retrieval_context: tuple[str, ...] | None = None
    context: tuple[str, ...] | None = None
    plan: tuple[str, ...] | None = None
    run_id: str | None = None


@dataclass
class RunRecord:
    scenario_id: str
    input: str
    output: TargetOutput
    passed: bool | None = None
    score: float | None = None
    reason: str = ""
    metadata: dict[str, str] = field(default_factory=dict)
