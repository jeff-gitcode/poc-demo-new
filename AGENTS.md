# Repository agent instructions

- Python 3.12+ with `uv`; source package lives in `src/<package>/`, tests in `tests/` and `evals/`.
- Offline gate: `RESULTS_DIR=results/final bash scripts/run_evals.sh` (must exit 0 and print `== all demo gates passed ==`).
- Offline tests: `uv run pytest -q`. Target probe: `uv run python scripts/probe_target.py`.
- Regression demo: `uv run python scripts/prepare_regression_demo.py`, then `compare_runs.py baseline faulted` (exit 1) and `baseline reverted` (exit 0).
- Default mode is deterministic and offline. Any live/language-model/tracing layer must be opt-in, default off, and fail open so it cannot change the offline answer contract.
- Replace the sample domain in `src/<package>/app.py`, `tools.py`, `data/`, `evals/scenarios.py`, and all docs; do not leave sample domain strings behind.
- Report only observed commands/results in docs; mark unexecuted or hosted-only items **NOT VERIFIED**.
- Do not commit `.env`, `.venv`, generated `results/` outputs (only small `results/sample/` snapshots), or repo-exploration indexes (`.codegraph/`, `.gitnexus/`).
