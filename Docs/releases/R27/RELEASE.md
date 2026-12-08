# Release R27 - Device API (EPIC-API), sprints S53 and S54

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Status: **Released (7 Dec 2026)**.

## Scope
See `releases/planned/ROADMAP-API-R14-onward.md` (row R27). At most 10 tasks a sprint.

## Client UAT
None: no screen in this release.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | 2407 passed, 3 xfailed (2 owner rows, 1 list-route row), 0 failed; Vitest 120 and Playwright 13 + 3 known failures (front end unchanged, not re-run) |
| Regression of this release | S53 and S54 tests pass: tenant boundary of verify and identify, terminal journey, accuracy curves (stand-in scores), live-person back-ends (fake sessions), burst and single-photo checks |
| Security (S) cases | TC-API02-016-S01..S06 (key, scope, tenant, reply content, identical reply for foreign ID, row-level lock on PostgreSQL); static, secrets, structure, bandit, dependency audit pass |
| PostgreSQL 16 run (PA-01) | Pass: migrations 0000 to 0012 up, down, up; tests/postgres 17 passed, including 100,000 faces: recall 0.9933, search median 3.02 ms (target 99 percent and under 5 ms). Found and fixed in this release (see FINDING-search-time-100k.md) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (7 Dec 2026). Conditions carried: recall and time on **stand-in faces** must be re-measured on real ABC photos; OpenCV and the real model files are not installed, so the OpenCV signals, the MiniFASNet scorer and the infrared face finder are tested with fakes only; the locust plan is written but locust is not installed, so the load run is not done |
