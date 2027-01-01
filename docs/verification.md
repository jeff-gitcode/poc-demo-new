# Verification Matrix — Starter


> Starter sample observation — replace with your own observed results after adapting the target.

| Layer | Applicable? | Implementation | Observed verification |
|---|---|---|---|
| Unit tests | Yes | `tests/` | 17 unit tests pass as part of the 23-test run |
| Deterministic end-to-end scenarios | Yes | `evals/test_e2e.py`, `evals/scenarios.py` | 4 scenarios + 1 negative control pass |
| Smoke | Yes | `evals/test_smoke.py` | 1 smoke test passes |
| Target readiness probe | Yes | `scripts/probe_target.py` | 3/3 checks pass |
| Regression compare | Yes | `scripts/prepare_regression_demo.py`, `scripts/compare_runs.py` | faulted exit `1`, reverted exit `0` |
| Evaluator/judge calibration | No | No model-based checks in starter | Not applicable |
| Trajectory/component/conversational | No | No trace/tool/multi-turn target in starter | Not applicable |
| UI/browser E2E/report | No | Out of scope | Not applicable |
| Video/GIF | No | Out of scope | Not applicable |
| Hosted CI | Skeleton only | `.github/workflows/ci.yml` | **NOT VERIFIED** |

Recorded commands and observed outputs: [`docs/evidence.md`](evidence.md). Gate mapping: [`docs/gate-report.md`](gate-report.md).
