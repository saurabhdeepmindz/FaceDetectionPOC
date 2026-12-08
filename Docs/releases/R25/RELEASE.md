# Release R25 - Device API (EPIC-API), sprints S49 and S50

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Status: **Released (7 Dec 2026)**.

## Scope
See `releases/planned/ROADMAP-API-R14-onward.md` (row R25). At most 10 tasks a sprint.

## Client UAT
None: no screen in this release.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | 2366 passed, 3 xfailed (2 owner rows, 1 list-route row), 0 failed; Vitest 120 and Playwright 13 + 3 known failures (front end unchanged, not re-run) |
| Regression of this release | S49 and S50 tests pass (active-only search, recognition settings, processing-time header, standard refusal texts, one row and one count per check, row and count in one unit of work) |
| Security (S) cases | TC-API02-008-S01 (no image, name or vector in a log row), TC-API02-012-S03 (row and count commit together); static, secrets, structure, bandit, dependency audit pass |
| PostgreSQL 16 run (PA-01) | Pass: migrations up, down, up; tests/postgres 15 passed |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (7 Dec 2026). Carried: production wiring of the unit of work into the log and usage adapters (they take no session yet) |
