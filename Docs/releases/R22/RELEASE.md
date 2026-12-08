# Release R22 - Device API (EPIC-API), sprints S43 and S44

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Status: **Released (7 Dec 2026)**.

## Scope
See `releases/planned/ROADMAP-API-R14-onward.md` (row R22). At most 10 tasks a sprint.

## Client UAT
None: no screen in this release.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | 2144 passed, 3 xfailed (2 owner rows, 1 list-route row), 0 failed; Vitest 120; Playwright 13 passed + 3 known failures (front end unchanged, not re-run) |
| Regression of this release | S43 and S44 tests pass; the old expected failure for row-level security on faces is now a real PostgreSQL test and passes |
| Security (S) cases | TC-API02-004-S01 (a tenant sees only its faces even without the filter, on PostgreSQL), tenant write refused, no tenant bound gives no rows, one current face per person, wrong vector size refused; static, secrets, structure, bandit, dependency audit pass |
| PostgreSQL 16 run (PA-01) | Pass: migrations up, down, up; tests/postgres 14 passed (`R22/test-results/regression/2026-12-07_release/postgres/run.txt`) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (7 Dec 2026). Carried: real OpenCV and AuraFace model not installed; enrolment route not yet built on these repositories |
