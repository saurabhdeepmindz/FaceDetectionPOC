# Release R26 - Device API (EPIC-API), sprints S51 and S52

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Status: **Released (7 Dec 2026)**.

## Scope
See `releases/planned/ROADMAP-API-R14-onward.md` (row R26). At most 10 tasks a sprint.

## Client UAT
None: no screen in this release.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | 2376 passed, 3 xfailed (2 owner rows, 1 list-route row), 0 failed; Vitest 120 and Playwright 13 + 3 known failures (front end unchanged, not re-run) |
| Regression of this release | S51 and S52 tests pass (guards, tenant gate and rate limit on verify and identify, request checks, API tests) |
| Security (S) cases | TC-API02-009-S01..S04 (key, scope, tenant from key, wrong-key limit), TC-API02-010-S01..S03, TC-API02-011-S01; static, secrets, structure, bandit, dependency audit pass |
| PostgreSQL 16 run (PA-01) | Pass: migrations up, down, up; tests/postgres 15 passed |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (7 Dec 2026). Carried: production wiring of guards and pipelines in `create_app` |
