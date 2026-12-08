# Release R31 - Admin application, part 4 (EPIC-LGN-01), the sign-in page and the code step

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-07)**.

## Scope
Front end: the sign-in page (step 1: username and password) with attempts left, the route that moves between step 1 and the code step, the browser guard that sends a person with step 1 only back to sign-in, and the code step (six digits, Back, I cannot use my app). First time an administrator can sign in through a screen. Needs the server routes of R29 and R30.

| Story | Title | Cards | Sprints |
|---|---|---|---|
| US-LGN01-015 | Administrator enters username and password on the sign-in page (v0.1) | 12 | S61, S62 |
| US-LGN01-016 | Administrator enters the six-digit code and signs in (v0.1) | 3 | S62 |

## Sprints
| Sprint | Content | Cards | Tasks | Status |
|---|---|---|---|---|
| S61 | LGN01-015 | 8 | 10 | **Done 2026-12-07** (184 Vitest) |
| S62 | LGN01-015, LGN01-016 | 7 | 10 | **Done 2026-12-07** (214 Vitest) |

Rule: at most 10 tasks a sprint and 2 sprints a release (changed only when the owner says so).

## Client UAT
Possible at the end of this release: sign in with username, password and code on a running console (needs the console and the API running together; see the demo scripts).

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 2657 passed, 2 skipped, 3 xfailed) |
| Regression of this release | Pass (Vitest 214; Playwright 24 passed, 2 known failures of standard-error.spec.ts) |
| Security (S) cases | Pass (gates clean, npm audit 0) |
| PostgreSQL 16 run (PA-01) | Pass (23 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-07). Open for owner: login address `/login`. |
