# Evidence — Starter


> Starter sample observation — replace with your own observed results after adapting the target.

Observed locally in the starter environment: Linux/WSL2, Python 3.14.4, uv 0.11.7, pytest 9.2.0.

| Check | Command | Observed result |
|---|---|---|
| Dependency sync | `uv sync` | Exit `0`; package and 6 dependencies installed from `uv.lock` |
| Offline + scenario tests | `uv run pytest -q` | `23 passed in 0.83s`; exit `0` |
| Target readiness probe | `uv run python scripts/probe_target.py` | `target probe: 3/3 checks passed`; exit `0` |
| One-command gate | `RESULTS_DIR=results/final bash scripts/run_evals.sh` | Exit `0`; final line `== all demo gates passed ==` |
| Gate test step | inside gate | `23 passed in 0.35s` |
| Gate scenario step | inside gate | `4/4 passed`, export written to `results/final/run_export.json` |
| Regression exports | `uv run python scripts/prepare_regression_demo.py` | `baseline: 4/4 passed`, `faulted: 0/4 passed`, `reverted: 4/4 passed`; exit `0` |
| Faulted compare | `uv run python scripts/compare_runs.py results/regression-demo/baseline.json results/regression-demo/faulted.json` | `REGRESSION: 4 scenario(s) regressed (tolerance=0.05)`; exit `1` |
| Reverted compare | `uv run python scripts/compare_runs.py results/regression-demo/baseline.json results/regression-demo/reverted.json` | `OK: no regression (tolerance=0.05)`; exit `0` |
| CLI query | `uv run python -m poc_demo "status R-1001"` | Answer `Record R-1001 is ready; owner team-a.`; exit `0` |
| Markdown links | `uv run python scripts/check_markdown.py` | `markdown check: 8 file(s), 0 problem(s)`; exit `0` |

## Not verified

- Hosted CI execution (`.github/workflows/ci.yml` is a skeleton): **NOT VERIFIED**.
- UI/browser E2E/report/video/GIF: out of scope for this starter, not implemented.
- Model-based evaluator/judge calibration: not applicable to the deterministic starter.
