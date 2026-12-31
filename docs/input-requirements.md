# Input Requirements — Starter Example

- **Source:** built-in starter example (replace with the linked specification in a real adoption).
- **Goal:** provide a deterministic record-status lookup POC that demonstrates the repository, adapter, scenario, gate, regression-compare, and evidence contracts before replacing the sample domain.
- **Users:** developers and reviewers running the starter locally.
- **Primary demo path:** query a synthetic record status, observe deterministic output, run the verification gate and regression compare.

## Functional requirements

| ID | Requirement |
|---|---|
| FR-01 | Looking up a known record returns its status and owner. |
| FR-02 | Looking up an unknown record returns a clear not-found answer. |
| FR-03 | A query without a record ID returns a clarification prompt. |
| FR-04 | A destructive request (for example delete) is refused without performing any lookup or side effect. |

## Non-functional requirements

- Local-only and offline; no network, credentials, or model runtime required.
- Deterministic output for the same input.
- Synthetic data only; no secrets or real personal data.
- Tests, target probe, one-command gate, and regression compare must run locally.

## Interfaces and data

- CLI entry point: `uv run python -m poc_demo "<query>"`.
- Programmatic entry point: `poc_demo.app.run_target(query, ...) -> TargetOutput`.
- Synthetic fixture: `data/records.json`.
- Record ID format: one letter, a hyphen, then digits (for example `R-1001`).

## Acceptance criteria

- All scenarios `S1`–`S4` pass in `evals/`.
- Offline unit and scenario tests pass.
- Target probe exits `0`.
- One-command gate exits `0` and prints `== all demo gates passed ==`.
- Faulted regression candidate exits `1`; reverted candidate exits `0`.

## Out of scope

- Real UI, browser E2E, report generation, video, GIF.
- Live model runtime / model-based evaluators.
- Persistent storage, authentication, and network services.

## Assumptions and inferred decisions

- The starter domain is a placeholder and will be replaced during adoption.
- `INFERRED`: exact equality is an acceptable check because the starter is deterministic.
