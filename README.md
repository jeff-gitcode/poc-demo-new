# POC Demo Starter — Minimal Deterministic Skeleton

A runnable minimal starter aligned with the POC demo build contract. It demonstrates the repository structure, adapter seam, scenarios, offline tests, one-command gate, regression compare, CI skeleton, and evidence docs with a small deterministic record-status lookup example.

- **Build contract (pack):** `template/rebuild-from-scratch.md` in the POC template pack
- **Adoption guide (pack):** `template/template-adoption-guide.md` in the POC template pack
- **Single-entry prompt (pack):** `template/poc-build-prompt.md` in the POC template pack

When you copy this starter into a target repository, replace the sample domain, fixtures, scenarios, checks, and docs; copy the three pack docs into `docs/pack/` (or keep explicit external-pack path references) so links resolve, and never leave sample domain strings behind.

## Quick start

```bash
uv sync
uv run python -m poc_demo "status R-1001"
uv run pytest -q
uv run python scripts/probe_target.py
RESULTS_DIR=results/final bash scripts/run_evals.sh
```

`status R-1001` returns:

```json
{
  "answer": "Record R-1001 is ready; owner team-a.",
  "tools_called": [
    "lookup_record"
  ],
  "run_id": null
}
```

## Verification commands

```bash
# Regression candidates and compare (faulted exits 1, reverted exits 0)
uv run python scripts/prepare_regression_demo.py
uv run python scripts/compare_runs.py results/regression-demo/baseline.json results/regression-demo/faulted.json
uv run python scripts/compare_runs.py results/regression-demo/baseline.json results/regression-demo/reverted.json
```

## Structure

| Path | Purpose |
|---|---|
| `src/poc_demo/app.py` | Sample target and adapter entry point (`run_target`) |
| `src/poc_demo/config.py` | Environment-driven settings and thresholds |
| `src/poc_demo/tools.py` | Read-only synthetic fixture lookup |
| `src/poc_demo/run_context.py` | `TargetOutput` / `RunRecord` contracts |
| `src/poc_demo/faults.py` | Opt-in demo fault (`wrong_answer`) |
| `src/poc_demo/compare.py` | Regression compare logic |
| `evals/` | Scenario definitions, adapter seam, checks, deterministic suites, runner |
| `tests/` | Offline unit tests |
| `scripts/` | Target probe, suite export, regression prep/compare, one-command gate |
| `data/records.json` | Synthetic sample fixture |
| `docs/` | Requirements, build contract, traceability, evidence, verification, runbook |
| `ui/`, `tests/e2e/` | Not included — UI/E2E/report/video layers are out of scope for this starter |

## Replace for your target

1. Read the linked specification and complete Step 0 docs (`docs/input-requirements.md`, `docs/build-contract.md`, `docs/traceability.md`).
2. Replace `src/poc_demo/app.py`, `tools.py`, `data/`, and `faults.py` with the real target and target-specific faults.
3. Replace `evals/scenarios.py` and add only the suites the target supports per the adoption guide.
4. Update tests, gate, regression candidates, CI, README, and docs with observed results.
5. Add UI/E2E/report/video layers only if `docs/build-contract.md` records them in scope.

## Observed local verification

> Starter sample observation — replace this table and the linked evidence docs with your own observed results after adapting the target.

Observed in the starter environment (Linux/WSL2, Python 3.14.4, uv 0.11.7, pytest 9.2.0):

| Check | Observed result |
|---|---|
| `uv run pytest -q` | `23 passed in 0.83s`; exit `0` |
| `uv run python scripts/probe_target.py` | `3/3 checks passed`; exit `0` |
| `RESULTS_DIR=results/final bash scripts/run_evals.sh` | exit `0`; final line `== all demo gates passed ==`; suite `4/4` |
| Compare baseline vs faulted | exit `1`; `4 scenario(s) regressed` |
| Compare baseline vs reverted | exit `0`; `OK: no regression` |

Full commands and outputs: [`docs/evidence.md`](docs/evidence.md), [`docs/gate-report.md`](docs/gate-report.md), and [`docs/verification.md`](docs/verification.md).

## Scope and limits

- Deterministic local-only sample; no model runtime, network, authentication, or persistent storage.
- UI, browser E2E, report, video, and GIF layers are omitted and recorded as not applicable.
- The GitHub Actions workflow is an authored skeleton; hosted execution is **NOT VERIFIED**.
- Observed local verification results are recorded in [`docs/evidence.md`](docs/evidence.md) and [`docs/gate-report.md`](docs/gate-report.md).
