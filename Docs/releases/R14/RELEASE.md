# Release R14 - Device API, part 1 (EPIC-API), enrolment foundation

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Planned**.

## Scope
First release of the API epics. Goal: the first working slice of `POST /v1/faces/enroll` (schemas, response, presenter, pipeline dependency, decoder port and stand-ins). The route itself is complete when its whole dependency chain is built; the roadmap shows that sprint (`releases/planned/ROADMAP-API-R14-onward.md`).

| Story | Title | Cards | Sprints |
|---|---|---|---|
| US-API01-001 | Integrator developer enrols an employee with one photo or a burst | 7 | S27 |
| US-API01-002 | Integrator developer gets a clear reason when a photo is not good enough | 4 | S27, S28 |
| US-API01-003 | Integrator developer is stopped from enrolling a photo of a photo or a phone screen | 3 | S28 |
| US-API01-004 | Integrator developer can trust that only a face template is kept, never the photo | 1 | S28 |

## Sprints
| Sprint | Content | Cards | Tasks | Status |
|---|---|---|---|---|
| S27 | API01-001, API01-002 | 8 | 10 | Planned |
| S28 | API01-002, API01-003, API01-004 | 7 | 10 | Planned |

Rule: at most 10 tasks a sprint and 2 sprints a release (changed only when the owner says so).

## Client UAT
None: no screen in this release.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | 1833 passed, 3 xfailed (2 owner rows, 1 list-route row), 0 failed; Vitest 120; Playwright 13 passed + 3 known failures (need a running console; not re-run in R14, front end unchanged) |
| Regression of this release | S27 and S28 tests (125 in the API, pipeline and enrolment folders) all pass |
| Security (S) cases | TC-API01-001-S01, S02, S03 and TC-API01-003-S01 pass; static, secrets, structure, bandit and dependency audit pass |
| PostgreSQL 16 run (PA-01) | Pass: alembic up/down/up, tests/postgres 8 passed (`test-results/regression/2026-12-07_release/postgres/run.txt`) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (7 Dec 2026). Open items: none (DEF-SEC-005 closed in the register 7 Dec 2026) |
