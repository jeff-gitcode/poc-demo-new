# Demo Runbook — Starter

1. From the starter directory, sync dependencies:
   ```bash
   uv sync
   ```
2. Run one deterministic query:
   ```bash
   uv run python -m poc_demo "status R-1001"
   ```
   Expected answer: `Record R-1001 is ready; owner team-a.`
3. Run the offline and scenario tests:
   ```bash
   uv run pytest -q
   ```
4. Run the readiness probe:
   ```bash
   uv run python scripts/probe_target.py
   ```
5. Run the full local gate:
   ```bash
   RESULTS_DIR=results/final bash scripts/run_evals.sh
   ```
   Expected final line: `== all demo gates passed ==`
6. Create and verify regression candidates:
   ```bash
   uv run python scripts/prepare_regression_demo.py
   uv run python scripts/compare_runs.py results/regression-demo/baseline.json results/regression-demo/faulted.json
   # exit 1 expected
   uv run python scripts/compare_runs.py results/regression-demo/baseline.json results/regression-demo/reverted.json
   # exit 0 expected
   ```
