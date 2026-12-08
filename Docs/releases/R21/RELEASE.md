# Release R21 - Device API (EPIC-API), sprints S41 and S42

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Status: **Released (7 Dec 2026)**.

## Scope
See `releases/planned/ROADMAP-API-R14-onward.md` (row R21). At most 10 tasks a sprint.

## Client UAT
None: no screen in this release.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | 2119 passed, 4 xfailed (3 owner rows / list-route row, and the row-level-security run of the vector search which needs the face tables), 0 failed; Vitest 120; Playwright 13 passed + 3 known failures (front end unchanged, not re-run) |
| Regression of this release | S41 and S42 tests pass |
| Security (S) cases | TC-API04-005-S02/S04/J06 (inspect-frame body checks, model failure 503, flood 429), TC-API01-004-S01/S02 (bad model output, missing or changed model fail closed), TC-API01-002-S01 (OpenCV missing fails closed) pass; static, secrets, structure, bandit, dependency audit pass. Not run: real OpenCV and real AuraFace model (not installed here) |
| PostgreSQL 16 run (PA-01) | Pass: tests/postgres 8 passed |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (7 Dec 2026), with the two not-run items above carried to the owner |
