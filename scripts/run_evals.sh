#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

RESULTS_DIR="${RESULTS_DIR:-results/final}"
export RESULTS_DIR
export DEMO_MODE="${DEMO_MODE:-deterministic}"
# Keep pytest temporary directories inside the repo: the shared Windows temp root
# (e.g. %TEMP%/pytest-of-<user>) can be locked by another process.
export PYTEST_ADDOPTS="${PYTEST_ADDOPTS:+$PYTEST_ADDOPTS }--basetemp=.pytest-tmp"
unset DEMO_FAULT || true
mkdir -p "$RESULTS_DIR"

echo "== offline tests =="
uv run pytest -q

echo "== target probe =="
uv run python scripts/probe_target.py

echo "== markdown links =="
uv run python scripts/check_markdown.py

echo "== deterministic scenario suite =="
uv run python scripts/run_suite.py --export "$RESULTS_DIR/run_export.json"

echo "== all demo gates passed =="
