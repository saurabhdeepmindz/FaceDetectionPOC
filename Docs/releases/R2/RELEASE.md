# Release R2 - Security foundation (EPIC-SEC-01), part 2

Version 0.2 - re-cut 6 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Built (combined run, 6 December 2026)**.

## Scope
| Story | Title | Cards | Sprints |
|---|---|---|---|
| US-SEC01-009 | Input handling: only allowed status changes - v0.1 | 1 | S03 |
| US-SEC01-011 | Input handling: size, page and rate limits - v0.1 | 1 | S03 |
| US-SEC01-013 | Session and credentials: secrets stored as salted hashes and tokens from a secure random source - v0.1 | 1 | S03 |
| US-SEC01-014 | Session and credentials: lock-out, password rules and password list - v0.1 | 2 | S03 |
| US-SEC01-015 | Session and credentials: session life, refresh rotation and cookies - v0.1 | 2 | S03 |
| US-SEC01-017 | Audit and logging: sensitive fields masked in replies and logs - v0.1 | 1 | S04 |
| US-SEC01-018 | Audit and logging: audit writer, events and tamper detection - v0.1 | 2 | S04 |
| US-SEC01-019 | Audit and logging: alerts, one log store and an incident plan - v0.1 | 3 | S04 |

## Sprints
| Sprint | Content | Cards | Tasks | Status |
|---|---|---|---|---|
| S03 | EPIC-SEC-01 security baseline: stories 009, 011, 013, 014, 015 | 7 | 9 | Built 6 Dec 2026 (combined run) |
| S04 | EPIC-SEC-01 security baseline: stories 017, 018, 019 | 6 | 9 | Built 6 Dec 2026 (combined run) |

Rule: at most 10 tasks a sprint and 2 sprints a release (changed only when the owner says so).

## Client UAT
None: this release is platform security work with no screen. The owner decides when the first client UAT week is held (after the first release that has a screen).

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | not run per release: built together; see `releases/R1/test-results/2026-12-06_run1/RUN.md` |
| Regression of this release | covered by the combined closing run (929 passed, 2 expected xfail) |
| Security (S) cases | 275 pass in the combined build |
| Open S1 / S2 defects | 0 |
| Go / no-go | follows R1: go for the build, release decision with the owner |
