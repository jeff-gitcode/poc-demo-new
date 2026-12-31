"""Environment-driven configuration for the starter POC."""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class Settings:
    mode: str
    results_dir: Path
    data_path: Path
    thresholds: dict[str, float | None] = field(default_factory=dict)


def get_settings() -> Settings:
    repo_root = Path(__file__).resolve().parents[2]
    results_env = os.getenv("RESULTS_DIR")
    data_env = os.getenv("POC_DATA")
    return Settings(
        mode=os.getenv("DEMO_MODE", "deterministic"),
        results_dir=Path(results_env) if results_env else repo_root / "results",
        data_path=Path(data_env) if data_env else repo_root / "data" / "records.json",
        thresholds={"exact_match": 1.0},
    )
