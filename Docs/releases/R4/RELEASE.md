# Release R4 - Security foundation (EPIC-SEC-01), part 4

Version 0.2 - re-cut 6 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Built (combined run, 6 December 2026)**.

## Scope
| Story | Title | Cards | Sprints |
|---|---|---|---|
| US-SEC01-001 | Access control: guards on every route, public list and refuse when a check fails - v0.1 | 1 | S07 |
| US-SEC01-002 | Access control: tenant scope and record isolation - v0.1 | 5 | S07, S08 |
| US-SEC01-003 | Access control: hidden buttons are refused on direct calls - v0.1 | 2 | S08 |
| US-SEC01-004 | Access control: a role change applies at once and is audited - v0.1 | 1 | S08 |
| US-SEC01-010 | Input handling: repeat has no second effect; failed multi-step actions are undone - v0.1 | 1 | S08 |
| US-SEC01-026 | Error handling: one standard failure body - v0.1 | 1 | S07 |
| US-SEC01-027 | Error handling: outside calls time out, retry with back-off and stop on a breaker - v0.1 | 2 | S07 |
| US-SEC01-028 | Security test set run per release - v0.1 | 2 | S07 |

## Sprints
| Sprint | Content | Cards | Tasks | Status |
|---|---|---|---|---|
| S07 | EPIC-SEC-01 security baseline: stories 001, 002, 026, 027, 028 | 8 | 10 | Built 6 Dec 2026 (combined run) |
| S08 | EPIC-SEC-01 security baseline: stories 002, 003, 004, 010 | 7 | 10 | Built 6 Dec 2026 (combined run) |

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
