# Release R5 - Security foundation (EPIC-SEC-01), part 5

Version 0.2 - re-cut 6 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Built (combined run, 6 December 2026)**.

## Scope
| Story | Title | Cards | Sprints |
|---|---|---|---|
| US-SEC01-013 | Session and credentials: secrets stored as salted hashes and tokens from a secure random source - v0.1 | 1 | S09 |
| US-SEC01-015 | Session and credentials: session life, refresh rotation and cookies - v0.1 | 1 | S09 |
| US-SEC01-017 | Audit and logging: sensitive fields masked in replies and logs - v0.1 | 4 | S09 |
| US-SEC01-018 | Audit and logging: audit writer, events and tamper detection - v0.1 | 5 | S09, S10 |
| US-SEC01-019 | Audit and logging: alerts, one log store and an incident plan - v0.1 | 1 | S10 |
| US-SEC01-020 | Configuration and delivery: encrypted transport and storage - v0.1 | 2 | S10 |
| US-SEC01-021 | Configuration and delivery: header set, cross-origin allow-list and no-store - v0.1 | 1 | S10 |

## Sprints
| Sprint | Content | Cards | Tasks | Status |
|---|---|---|---|---|
| S09 | EPIC-SEC-01 security baseline: stories 013, 015, 017, 018 | 8 | 10 | Built 6 Dec 2026 (combined run) |
| S10 | EPIC-SEC-01 security baseline: stories 018, 019, 020, 021 | 7 | 10 | Built 6 Dec 2026 (combined run) |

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
