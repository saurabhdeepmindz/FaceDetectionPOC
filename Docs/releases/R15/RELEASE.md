# Release R15 - Device API, part 2 (EPIC-API), enrol route and recognition start

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Status: **Planned**.

## Scope
Finishes `POST /v1/faces/enroll` (storage, pipeline service, route, call record) and starts EPIC-API-02 (recognition). Sprints S29, S30; at most 10 tasks a sprint.

## Client UAT
None: no screen in this release.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | 1876 passed, 7 xfailed (2 owner rows, 1 list-route row, 4 VerifyService placeholders owned by R16), 0 failed; Vitest 120; Playwright 13 passed + 3 known failures (front end unchanged, not re-run) |
| Regression of this release | S29 and S30 tests (134 in the recognition, API, pipeline and log-row folders) pass; 4 expected xfail |
| Security (S) cases | TC-API01-005-S01, TC-API01-010-S01/S02, TC-API01-001-S01, TC-API01-003-S01, TC-API02-001-S01, TC-API02-003-S01/S02 pass; static, secrets, structure, bandit, dependency audit pass |
| PostgreSQL 16 run (PA-01) | Pass: alembic up/down/up, tests/postgres 8 passed |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (7 Dec 2026). Open: none new; the earlier owner items stand |
