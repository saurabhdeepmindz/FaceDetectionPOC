# Release R9 - Security foundation (EPIC-SEC-01), part 9

Version 0.2 - re-cut 6 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Built** (6 December 2026); gate result below.

## Scope
| Story | Title | Cards | Sprints |
|---|---|---|---|
| US-SEC01-005 | Input handling: every field is checked by a request schema - v0.1 | 1 | S17 |
| US-SEC01-006 | Input handling: hostile text, line breaks and operating-system commands - v0.1 | 1 | S17 |
| US-SEC01-007 | Input handling: text from users is shown as text on every screen - v0.1 | 3 | S17 |
| US-SEC01-008 | Input handling: images are checked by content and not stored - v0.1 | 1 | S17 |
| US-SEC01-009 | Input handling: only allowed status changes - v0.1 | 1 | S17 |
| US-SEC01-010 | Input handling: repeat has no second effect; failed multi-step actions are undone - v0.1 | 2 | S18 |
| US-SEC01-011 | Input handling: size, page and rate limits - v0.1 | 3 | S18 |
| US-SEC01-012 | Input handling: background jobs accept plain data only - v0.1 | 1 | S18 |

## Sprints
| Sprint | Content | Cards | Tasks | Status |
|---|---|---|---|---|
| S17 | EPIC-SEC-01 security baseline: stories 005, 006, 007, 008, 009 | 7 | 9 | Built (6 Dec 2026) |
| S18 | EPIC-SEC-01 security baseline: stories 010, 011, 012 | 6 | 9 | Built (6 Dec 2026) |

Rule: at most 10 tasks a sprint and 2 sprints a release (changed only when the owner says so).

## Client UAT
None: this release is platform security work with no screen. The owner decides when the first client UAT week is held (after the first release that has a screen).

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | 1071 passed, 2 expected xfail (owner rows), 0 failed (earlier releases R1 to R8 are inside this run) |
| Regression of this release | 80 new back-end tests in S18 and 34 back-end and 44 front-end tests in S17; Vitest 58 passed; `test-results/regression/2026-12-06_release/` |
| Security (S) cases | tests/security folder: 191 passed, 2 expected xfail; TC-SEC01-012-S01 passes |
| Open S1 / S2 defects | 0 |
| Go / no-go | Go for the build. Open for the owner: DEF-SEC-001/002 (PostgreSQL migration chain), DEF-SEC-005 (static rules gate on tool scripts, S3), two owner rows, and the choice of ESLint or the lint script (S17 Task 6). |
