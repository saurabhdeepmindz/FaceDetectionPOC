# Release R18 - Device API (EPIC-API), sprints S35 and S36

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Status: **Released (7 Dec 2026)**.

## Scope
See `releases/planned/ROADMAP-API-R14-onward.md` (row R18). At most 10 tasks a sprint.

## Client UAT
None: no screen in this release.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | 1989 passed, 4 xfailed (3 owner rows / list-route row, and the row-level-security run of the vector search which needs the face tables), 0 failed; Vitest 120; Playwright 13 passed + 3 known failures (front end unchanged, not re-run) |
| Regression of this release | S35 and S36 tests pass |
| Security (S) cases | TC-API03-006-S01 (other tenant's challenge), S02 (expired, flood 429), S03 (8 callers one winner), TC-API03-007-S01 (unchecked challenge never let through), TC-API03-008-S01 pass; static, secrets, structure, bandit, dependency audit pass |
| PostgreSQL 16 run (PA-01) | Pass: tests/postgres 8 passed |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (7 Dec 2026) |
