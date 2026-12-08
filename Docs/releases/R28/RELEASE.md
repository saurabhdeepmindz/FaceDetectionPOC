# Release R28 - Admin application, part 1 (EPIC-LGN-01), sign-in foundation

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Done 2026-12-07**.

## Scope
First release of the admin application. Goal: the first server cards of the administrator sign-in (password check, sessions, schemas). No screen is complete in this release; the sign-in page arrives with R32 (see `releases/planned/ROADMAP-ADMIN-R28-onward.md`).

| Story | Title | Cards | Sprints |
|---|---|---|---|
| US-LGN01-001 | Administrator's username and password are checked (step 1) (v0.1) | 8 | S55 |
| US-LGN01-002 | Administrator's six-digit code is checked and the session is issued (step 2) (v0.1) | 7 | S56 |

## Sprints
| Sprint | Content | Cards | Tasks | Status |
|---|---|---|---|---|
| S55 | LGN01-001 | 8 | 10 | **Done 2026-12-07** (2469 passed) |
| S56 | LGN01-002 | 7 | 10 | **Done 2026-12-07** (2513 passed) |

Rule: at most 10 tasks a sprint and 2 sprints a release (changed only when the owner says so).

## Client UAT
None: no screen is complete in this release.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass: 2513 passed, 3 skipped, 3 xfailed (S56 closing) |
| Regression of this release | Pass (S55 and S56 cases; 3 route cases skipped, owner S58) |
| Security (S) cases | Pass; static rules, secrets, structure, bandit clean |
| PostgreSQL 16 run (PA-01) | Pass: 23 passed in 79 s (`test-results/regression/2026-12-07_release/pg_gate.txt`) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-07) |
