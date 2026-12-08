# Release R23 - Device API (EPIC-API), sprints S45 and S46

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Status: **Released (7 Dec 2026)**.

## Scope
See `releases/planned/ROADMAP-API-R14-onward.md` (row R23). At most 10 tasks a sprint.

## Client UAT
None: no screen in this release.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | 2174 passed, 3 xfailed (2 owner rows, 1 list-route row), 0 failed; Vitest 120; Playwright 13 passed + 3 known failures (front end unchanged, not re-run) |
| Regression of this release | S45 and S46 tests pass |
| Security (S) cases | TC-API01-007-S01..S04 (one identical 401, 403 without scope, wrong-key limit and alert, refusals recorded without the key), TC-API01-008-J01/S01 (413 before any work, 429 flood), TC-API01-009-J01/S01, TC-API01-011-S01 (tampered model stops the start); static, secrets, structure, bandit, dependency audit pass |
| PostgreSQL 16 run (PA-01) | Pass: migrations up, down, up; tests/postgres 14 passed |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (7 Dec 2026). Carried: monthly allowance (usage epic), real key table behind the key lookup, production wiring of the guard chain in `create_app` |
