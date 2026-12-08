# Release R29 - Admin application, part 2 (EPIC-LGN-01), sign-in flow

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Done 2026-12-07**.

## Scope
The server side of the sign-in: the login and code routes, the sign-in services, session refresh and sign-out, the public route list, the failed-attempt counter and the audit of sign-in events, the first Super Administrator command, and the first front-end cards (public layout, address map, design tokens, button). The sign-in page itself arrives in a later release.

| Story | Title | Cards | Sprints |
|---|---|---|---|
| US-LGN01-002 | Administrator's six-digit code is checked and the session is issued (step 2) (v0.1) | 4 | S57, S58 |
| US-LGN01-003 | Account is locked after five wrong attempts and unlocked only by an administrator (v0.1) | 2 | S57, S58 |
| US-LGN01-004 | Session is refreshed, ended after idle time and ended at sign-out (v0.1) | 1 | S57 |
| US-LGN01-005 | Platform owner changes the lock limit and the idle limit without a code change (v0.1) | 1 | S57 |
| US-LGN01-006 | Sign-in, lock, reset and registration events are recorded and failed sign-ins raise an alert (v0.1) | 4 | S57, S58 |
| US-LGN01-001 | Administrator's username and password are checked (step 1) (v0.1) | 2 | S58 |

## Sprints
| Sprint | Content | Cards | Tasks | Status |
|---|---|---|---|---|
| S57 | LGN01-002, LGN01-003, LGN01-004, LGN01-005, LGN01-006 | 7 | 9 | **Done 2026-12-07** (2554 passed) |
| S58 | LGN01-001, LGN01-002, LGN01-003, LGN01-006 | 7 | 10 | **Done 2026-12-07** (2614 passed) |

Rule: at most 10 tasks a sprint and 2 sprints a release (changed only when the owner says so).

## Client UAT
None: no screen is complete in this release.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass: 2614 passed, 2 skipped, 3 xfailed (S58 closing) |
| Regression of this release | Pass (S57 and S58 cases; the 2 skipped are refresh and logout route cases, not in R29) |
| Security (S) cases | Pass; static rules, secrets, structure, lock files, dependency audit, bandit clean |
| PostgreSQL 16 run (PA-01) | Pass: 23 passed in 74 s (`test-results/regression/2026-12-07_release/pg_gate.txt`) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-07) |
