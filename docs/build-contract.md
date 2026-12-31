# Build Contract — Starter

- **Type:** minimal deterministic POC starter (sample domain: record-status lookup).
- **Evidence scope:** gate only; UI/browser E2E/report/video are out of scope.
- **Verified stack:** Python 3.14.4 (requires `>=3.12`), uv 0.11.7, pytest (lockfile records the resolved version).
- **Data policy:** synthetic fixtures under `data/`; no secrets or real PII.

## Decision record

| Decision | Choice | Rationale |
|---|---|---|
| Language/runtime | Python `>=3.12`, `.python-version` = `3.14` | Matches verified environment; uv manages dependencies |
| Dependency manager | uv with `uv.lock` | Reproducible local installs |
| Test framework | pytest (dev dependency group) | Deterministic offline tests |
| Target runtime | Standard library only, deterministic | No model/network dependency in the starter |
| UI/E2E/report | Out of scope | Starter is CLI/API-only; adoption guide selects layers |
| Video/GIF | Out of scope | Not requested for starter |
| CI | `.github/workflows/ci.yml` skeleton | Offline job; hosted execution NOT VERIFIED |
| Data/fixtures | Synthetic JSON fixture | Demonstrates data contract without real PII |
| Evidence retention | Commit small inspectable evidence under `results/sample/` or `assets/`; ignore regenerated `results/final/` and `results/regression-demo/` | Keeps inspectable evidence in Git without committing large regenerated outputs |

## Canonical command manifest

| Entry point | Purpose | Required behavior |
|---|---|---|
| `uv run pytest -q` | Offline tests and deterministic scenarios | Exit `0` only when all default tests pass; `e2e`/`live` markers excluded |
| `uv run python scripts/probe_target.py` | Target readiness probe | Exit `0` when known, not-found, and guard cases match expected outputs |
| `RESULTS_DIR=results/final bash scripts/run_evals.sh` | One-command gate | Exit `0` only on success; final line exactly `== all demo gates passed ==` |
| `uv run python scripts/prepare_regression_demo.py` | Create regression exports | Writes `baseline.json`, `faulted.json`, `reverted.json` under `results/regression-demo/` |
| `uv run python scripts/compare_runs.py <baseline> <candidate>` | Regression compare | Exit `0` when no regression; exit `1` on pass-to-fail, missing scenario, or score drop beyond `--tolerance` (default `0.05`) |
| `uv run python scripts/run_suite.py --export <path>` | Deterministic suite export | Exit `0` when all scenarios pass; writes a JSON run record |

## Out-of-scope layers (recorded omissions)

- Evaluator/judge probe: not applicable — no model-based checks.
- Trajectory/component/conversational suites: not applicable — no trace/tool/multi-turn target in the starter.
- UI/E2E/Allure/video/GIF: not selected in evidence scope.
