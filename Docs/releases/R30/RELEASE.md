# Release R30 - Admin application, part 3 (EPIC-LGN-01), session refresh, public routes, first administrator, sign-in page foundations

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Done 2026-12-07**.

## Scope
Server: refresh and end of a session (service), the list of routes that need no session and the test that every other route is guarded, the command that creates the first Super Administrator (no default credentials). Front end: the public layout, the address map of the sign-in routes, the design tokens and the first shared parts (Button, Input, Card, Alert, PublicShell) for the sign-in page. The sign-in page itself arrives in R31. No screen is complete in this release.

| Story | Title | Cards | Sprints |
|---|---|---|---|
| US-LGN01-004 | Session is refreshed, ended after idle time and ended at sign-out (v0.1) | 1 | S59 |
| US-LGN01-013 | Server refuses every protected request without a session, and any check that fails (v0.1) | 2 | S59 |
| US-LGN01-014 | First Super Administrator is created by a command, with no default credentials (v0.1) | 3 | S59 |
| US-LGN01-015 | Administrator enters username and password on the sign-in page (v0.1) | 9 | S59, S60 |

## Sprints
| Sprint | Content | Cards | Tasks | Status |
|---|---|---|---|---|
| S59 | LGN01-004, LGN01-013, LGN01-014, LGN01-015 | 8 | 10 | **Done 2026-12-07** (2657 backend, 127 Vitest) |
| S60 | LGN01-015 | 7 | 10 | **Done 2026-12-07** (149 Vitest) |

Rule: at most 10 tasks a sprint and 2 sprints a release (changed only when the owner says so).

## Client UAT
None: no screen is complete in this release.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass: backend 2657 passed, 2 skipped, 3 xfailed; Vitest 149 passed; Playwright 13 passed, 3 need a running console (as since S24) |
| Regression of this release | Pass (S59 and S60 cases) |
| Security (S) cases | Pass; backend gates and front-end lint, structure and type check clean |
| PostgreSQL 16 run (PA-01) | Pass: 23 passed in 78 s (`test-results/regression/2026-12-07_release/pg_gate.txt`) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-07) |
