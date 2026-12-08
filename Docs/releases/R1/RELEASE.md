# Release R1 - Security foundation (EPIC-SEC-01), part 1

Version 0.2 - re-cut 6 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Built (combined run, 6 December 2026)**.

## Scope
| Story | Title | Cards | Sprints |
|---|---|---|---|
| US-SEC01-001 | Access control: guards on every route, public list and refuse when a check fails - v0.1 | 3 | S01 |
| US-SEC01-002 | Access control: tenant scope and record isolation - v0.1 | 4 | S01 |
| US-SEC01-003 | Access control: hidden buttons are refused on direct calls - v0.1 | 2 | S02 |
| US-SEC01-005 | Input handling: every field is checked by a request schema - v0.1 | 1 | S02 |
| US-SEC01-006 | Input handling: hostile text, line breaks and operating-system commands - v0.1 | 2 | S02 |
| US-SEC01-009 | Input handling: only allowed status changes - v0.1 | 1 | S02 |

## Sprints
| Sprint | Content | Cards | Tasks | Status |
|---|---|---|---|---|
| S01 | EPIC-SEC-01 security baseline: stories 001, 002 | 7 | 9 | Built 6 Dec 2026 (combined run) |
| S02 | EPIC-SEC-01 security baseline: stories 003, 005, 006, 009 | 6 | 9 | Built 6 Dec 2026 (combined run) |

Rule: at most 10 tasks a sprint and 2 sprints a release (changed only when the owner says so).

## Client UAT
None: this release is platform security work with no screen. The owner decides when the first client UAT week is held (after the first release that has a screen).

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | first release: none |
| Regression of this release | see `test-results/2026-12-06_run1/RUN.md` (combined run: 38 pass, 0 fail, 2 skipped, 47 not run) |
| Security (S) cases | 275 pass in the combined build |
| Open S1 / S2 defects | 0 |
| Go / no-go | Go for the build; no-go for release while the owner actions are open (see RUN.md) |
