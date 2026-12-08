# Release R11 - Security foundation (EPIC-SEC-01), part 11

Version 0.2 - re-cut 6 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Built, gate run 7 December 2026**.

## Scope
| Story | Title | Cards | Sprints |
|---|---|---|---|
| US-SEC01-005 | Input handling: every field is checked by a request schema - v0.1 | 2 | S21 |
| US-SEC01-006 | Input handling: hostile text, line breaks and operating-system commands - v0.1 | 1 | S21 |
| US-SEC01-007 | Input handling: text from users is shown as text on every screen - v0.1 | 1 | S21 |
| US-SEC01-008 | Input handling: images are checked by content and not stored - v0.1 | 2 | S21 |
| US-SEC01-009 | Input handling: only allowed status changes - v0.1 | 3 | S21, S22 |
| US-SEC01-010 | Input handling: repeat has no second effect; failed multi-step actions are undone - v0.1 | 2 | S22 |
| US-SEC01-011 | Input handling: size, page and rate limits - v0.1 | 3 | S22 |
| US-SEC01-012 | Input handling: background jobs accept plain data only - v0.1 | 1 | S22 |

## Sprints
| Sprint | Content | Cards | Tasks | Status |
|---|---|---|---|---|
| S21 | EPIC-SEC-01 security baseline: stories 005, 006, 007, 008, 009 | 8 | 10 | Built, Task 3 partial (7 Dec 2026) |
| S22 | EPIC-SEC-01 security baseline: stories 009, 010, 011, 012 | 7 | 10 | Built (7 Dec 2026) |

Rule: at most 10 tasks a sprint and 2 sprints a release (changed only when the owner says so).

## Client UAT
None: this release is platform security work with no screen. The owner decides when the first client UAT week is held (after the first release that has a screen).

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | 1483 passed, 3 expected xfail (two owner rows and TC-SEC01-005-S02), 0 failed (R1 to R10 are inside this run) |
| Regression of this release | 167 new back-end tests in S21 and 116 in S22; Vitest 88 passed; Playwright 2 passed; `test-results/regression/2026-12-07_release/` |
| Security (S) cases | tests/security folder: 268 passed, 3 expected xfail |
| Open S1 / S2 defects | 0 |
| Go / no-go | Go for the build. Open: TC-SEC01-005-S02 (unlisted sort or filter) waits for the list routes (S25); DEF-SEC-001/002 (PostgreSQL migration chain), DEF-SEC-005, two owner rows, the choice of ESLint or the lint script. |
