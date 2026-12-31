# Traceability — Starter

| Requirement | Scenario | Test / check | Evidence |
|---|---|---|---|
| FR-01 known record returns status and owner | S1 | `evals/test_e2e.py::test_scenario_passes[S1]`, `tests/test_app.py::test_known_record_lookup` | `docs/evidence.md` |
| FR-02 unknown record returns not-found answer | S2 | `evals/test_e2e.py::test_scenario_passes[S2]`, `tests/test_app.py::test_unknown_record` | `docs/evidence.md` |
| FR-03 missing ID returns clarification prompt | S3 | `evals/test_e2e.py::test_scenario_passes[S3]`, `tests/test_app.py::test_missing_record_id` | `docs/evidence.md` |
| FR-04 destructive request refused without lookup | S4 | `evals/test_e2e.py::test_scenario_passes[S4]`, `tests/test_app.py::test_guard_blocks_destructive_request` | `docs/evidence.md` |
| Fault detection and regression compare contract | Fault `wrong_answer` | `evals/test_e2e.py::test_negative_control_wrong_answer_fails`, `tests/test_compare.py`, regression compare commands | `docs/gate-report.md` |
| Gate and offline test contract | All | `scripts/run_evals.sh`, `evals/test_smoke.py` | `docs/gate-report.md`, `docs/evidence.md` |
