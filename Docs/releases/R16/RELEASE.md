# Release R16 - Device API (EPIC-API), sprints S31 and S32

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Status: **Planned**.

## Scope
See `releases/planned/ROADMAP-API-R14-onward.md` (row R16). At most 10 tasks a sprint.

## Client UAT
None: no screen in this release.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | 1917 passed, 4 xfailed (3 owner rows / list-route row, and the row-level-security run of the vector search which needs the face tables), 0 failed; Vitest 120; Playwright 13 passed + 3 known failures (front end unchanged, not re-run) |
| Regression of this release | S31 and S32 tests pass |
| Security (S) cases | TC-API02-001/003/006 S-cases, TC-API02-013-S01 (replayed challenge), TC-API02-002-S01 (checks not run) pass; static, secrets, structure, bandit, dependency audit pass |
| PostgreSQL 16 run (PA-01) | Pass: alembic up/down/up, tests/postgres 8 passed |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (7 Dec 2026) |
