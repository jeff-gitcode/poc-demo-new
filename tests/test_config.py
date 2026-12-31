"""Tests for environment-driven settings."""

from __future__ import annotations

from pathlib import Path

from poc_demo.config import get_settings


def test_default_settings(monkeypatch) -> None:
    for name in ("DEMO_MODE", "RESULTS_DIR", "POC_DATA"):
        monkeypatch.delenv(name, raising=False)
    settings = get_settings()
    assert settings.mode == "deterministic"
    assert settings.thresholds == {"exact_match": 1.0}
    assert settings.data_path.name == "records.json"


def test_environment_overrides(monkeypatch, tmp_path) -> None:
    monkeypatch.setenv("DEMO_MODE", "deterministic")
    monkeypatch.setenv("RESULTS_DIR", str(tmp_path / "out"))
    monkeypatch.setenv("POC_DATA", str(tmp_path / "data.json"))
    settings = get_settings()
    assert settings.results_dir == Path(tmp_path / "out")
    assert settings.data_path == Path(tmp_path / "data.json")
