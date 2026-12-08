# Release R17 - Device API (EPIC-API), sprints S33 and S34

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Status: **Released (7 Dec 2026)**.

## Scope
See `releases/planned/ROADMAP-API-R14-onward.md` (row R17). At most 10 tasks a sprint.

## Client UAT
None: no screen in this release.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | 1954 passed, 4 xfailed (3 owner rows / list-route row, and the row-level-security run of the vector search which needs the face tables), 0 failed; Vitest 120; Playwright 13 passed + 3 known failures (front end unchanged, not re-run) |
| Regression of this release | S33 and S34 tests pass |
| Security (S) cases | TC-API03-003-S01 (no number, model or rule in a refusal) passes; static, secrets, structure, bandit, dependency audit pass |
| PostgreSQL 16 run (PA-01) | Pass: tests/postgres 8 passed |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (7 Dec 2026) |
