# Release R10 - Security foundation (EPIC-SEC-01), part 10

Version 0.2 - re-cut 6 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Built, gate run 6 December 2026**.

## Scope
| Story | Title | Cards | Sprints |
|---|---|---|---|
| US-SEC01-005 | Input handling: every field is checked by a request schema - v0.1 | 1 | S20 |
| US-SEC01-013 | Session and credentials: secrets stored as salted hashes and tokens from a secure random source - v0.1 | 3 | S19 |
| US-SEC01-014 | Session and credentials: lock-out, password rules and password list - v0.1 | 3 | S19 |
| US-SEC01-015 | Session and credentials: session life, refresh rotation and cookies - v0.1 | 1 | S19 |
| US-SEC01-016 | Session and credentials: sign-in rate limit with one message, and second factor - v0.1 | 5 | S20 |

## Sprints
| Sprint | Content | Cards | Tasks | Status |
|---|---|---|---|---|
| S19 | EPIC-SEC-01 security baseline: stories 013, 014, 015 | 7 | 9 | Built (7 Dec 2026) |
| S20 | EPIC-SEC-01 security baseline: stories 005, 016 | 6 | 9 | Built (6 Dec 2026) |

Rule: at most 10 tasks a sprint and 2 sprints a release (changed only when the owner says so).

## Client UAT
None: this release is platform security work with no screen. The owner decides when the first client UAT week is held (after the first release that has a screen).

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | 1200 passed, 2 expected xfail (owner rows), 0 failed (R1 to R9 are inside this run) |
| Regression of this release | 47 new back-end tests in S19 and 82 in S20; 8 new front-end tests in S19 and 22 in S20; Vitest 88 passed; `test-results/regression/2026-12-06_release/` |
| Security (S) cases | tests/security folder: 191 passed, 2 expected xfail |
| Open S1 / S2 defects | 0 |
| Go / no-go | Go for the build. Open for the owner: DEF-SEC-001/002, DEF-SEC-005, two owner rows, the choice of ESLint or the lint script. |
