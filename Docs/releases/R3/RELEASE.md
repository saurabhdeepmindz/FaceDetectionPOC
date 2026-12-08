# Release R3 - Security foundation (EPIC-SEC-01), part 3

Version 0.2 - re-cut 6 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Built (combined run, 6 December 2026)**.

## Scope
| Story | Title | Cards | Sprints |
|---|---|---|---|
| US-SEC01-019 | Audit and logging: alerts, one log store and an incident plan - v0.1 | 1 | S05 |
| US-SEC01-020 | Configuration and delivery: encrypted transport and storage - v0.1 | 2 | S05 |
| US-SEC01-021 | Configuration and delivery: header set, cross-origin allow-list and no-store - v0.1 | 2 | S05 |
| US-SEC01-022 | Configuration and delivery: closed production profile, settings and container - v0.1 | 1 | S05 |
| US-SEC01-023 | Configuration and delivery: secrets scan, dependency audit, lock files and component list - v0.1 | 3 | S05, S06 |
| US-SEC01-024 | Configuration and delivery: trusted build chain and checked model files - v0.1 | 4 | S06 |
| US-SEC01-026 | Error handling: one standard failure body - v0.1 | 1 | S06 |

## Sprints
| Sprint | Content | Cards | Tasks | Status |
|---|---|---|---|---|
| S05 | EPIC-SEC-01 security baseline: stories 019, 020, 021, 022, 023 | 7 | 9 | Built 6 Dec 2026 (combined run) |
| S06 | EPIC-SEC-01 security baseline: stories 023, 024, 026 | 7 | 10 | Built 6 Dec 2026 (combined run) |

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
