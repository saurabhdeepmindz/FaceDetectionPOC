# Release R12 - Security foundation (EPIC-SEC-01), part 12

Version 0.2 - re-cut 6 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Built, gate go** (7 December 2026).

## Scope
| Story | Title | Cards | Sprints |
|---|---|---|---|
| US-SEC01-005 | Input handling: every field is checked by a request schema - v0.1 | 1 | S24 |
| US-SEC01-008 | Input handling: images are checked by content and not stored - v0.1 | 2 | S24 |
| US-SEC01-010 | Input handling: repeat has no second effect; failed multi-step actions are undone - v0.1 | 1 | S24 |
| US-SEC01-012 | Input handling: background jobs accept plain data only - v0.1 | 1 | S23 |
| US-SEC01-013 | Session and credentials: secrets stored as salted hashes and tokens from a secure random source - v0.1 | 2 | S23 |
| US-SEC01-014 | Session and credentials: lock-out, password rules and password list - v0.1 | 3 | S23 |
| US-SEC01-015 | Session and credentials: session life, refresh rotation and cookies - v0.1 | 2 | S23 |
| US-SEC01-016 | Session and credentials: sign-in rate limit with one message, and second factor - v0.1 | 3 | S24 |

## Sprints
| Sprint | Content | Cards | Tasks | Status |
|---|---|---|---|---|
| S23 | EPIC-SEC-01 security baseline: stories 012, 013, 014, 015 | 8 | 10 | Built (7 Dec 2026) |
| S24 | EPIC-SEC-01 security baseline: stories 005, 008, 010, 016 | 7 | 10 | Built (7 Dec 2026) |

Rule: at most 10 tasks a sprint and 2 sprints a release (changed only when the owner says so).

## Client UAT
None: this release is platform security work with no screen. The owner decides when the first client UAT week is held (after the first release that has a screen).

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | 1676 passed, 3 expected xfail (two owner rows and TC-SEC01-005-S02), 2 skipped (both owned by S26), 0 failed (R1 to R11 are inside this run) |
| Regression of this release | 113 new back-end tests in S23 and 80 in S24; Vitest 88 passed; Playwright 13 passed; `test-results/regression/2026-12-07_release/` |
| Security (S) cases | tests/security folder: 314 passed, 2 skipped, 3 expected xfail |
| Open S1 / S2 defects | 0 (DEF-SEC-006, S2, fixed at the gate with a test) |
| Go / no-go | Go for the build. Open: TC-SEC01-005-S02 waits for the list routes (S25); two sign-in checks wait for SignInService (S26); DEF-SEC-001/002 (PostgreSQL chain, now with 0001 and 0002 built), DEF-SEC-005, two owner rows, the choice of ESLint or the lint script. |
