# Release R19 - Device API (EPIC-API), sprints S37 and S38

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Status: **Released (7 Dec 2026)**.

## Scope
See `releases/planned/ROADMAP-API-R14-onward.md` (row R19). At most 10 tasks a sprint.

## Client UAT
None: no screen in this release.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | 2029 passed, 4 xfailed (3 owner rows / list-route row, and the row-level-security run of the vector search which needs the face tables), 0 failed; Vitest 120; Playwright 13 passed + 3 known failures (front end unchanged, not re-run) |
| Regression of this release | S37 and S38 tests pass |
| Security (S) cases | TC-API03-008-S02 (spoof alert), TC-API03-010-S01/S02/S03 (web address, frame counts, unknown fields), TC-API03-006-S01/S02 (challenge store), TC-API03-001-S01 (no numbers in a spoof refusal) pass; static, secrets, structure, bandit, dependency audit pass |
| PostgreSQL 16 run (PA-01) | Pass: tests/postgres 8 passed |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (7 Dec 2026) |
