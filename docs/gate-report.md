# Gate Report — Starter


> Starter sample observation — replace with your own observed results after adapting the target.

| Gate | Criteria | Observed outcome | Status |
|---|---|---|---|
| Offline tests | `uv run pytest -q` exits `0` | `23 passed` | PASS |
| Target probe | known, not-found, and guard checks pass | `3/3 checks passed`; exit `0` | PASS |
| Deterministic suite | all 4 scenarios pass | `4/4 passed`; exit `0` | PASS |
| Markdown links | `uv run python scripts/check_markdown.py` exits `0` | `8 file(s), 0 problem(s)`; exit `0` | PASS |
| One-command gate | exit `0`; final line exactly `== all demo gates passed ==` | exit `0`; exact final line observed | PASS |
| Regression faulted compare | exit `1` on regression | 4 `pass_to_fail` regressions; exit `1` | PASS |
| Regression reverted compare | exit `0` with no regression | `OK: no regression`; exit `0` | PASS |
| Optional UI/E2E/report/video | only if in evidence scope | out of scope per `docs/build-contract.md` | NOT APPLICABLE |
| Hosted CI | only if executed | workflow skeleton authored; no hosted run observed | NOT VERIFIED |

Commands and recorded output details are in [`docs/evidence.md`](evidence.md).
