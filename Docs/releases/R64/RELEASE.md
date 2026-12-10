# Release R64 - Admin application, part 35 (EPIC-PLT-04): Action Log screen, Support reads, test packs

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-09)**.

## Scope
The release recommended after R63 (action log screen, Support menu, test packs). It is closed before R65, which follows it.

| Story | Title | Sprints |
|---|---|---|
| US-PLT04-007 | Read the action log of the platform administrators in the console | S127, S128 |
| US-PLT04-009 | Support reaches the Platform Administrator Users page from the menu | S128 |
| Test packs | EPIC-PLT-04, EPIC-TEN-09, EPIC-PLT-01, EPIC-PLT-05 | S127 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S127 | Support may read the log; console page; four test packs | 5 | **Done 2026-12-09** (backend 3575, PostgreSQL 63) |
| S128 | Action Log screen, menu, browser tests | 6 | **Done 2026-12-09** (Vitest 1218, Playwright 260) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
1. **Action Log (Super Administrator and Support):** a date filter and the rows of what platform administrators did (sign-ins, additions, role changes, unlocks, removals, resets): when (IST), who (name shortened), what, on whom, result. Newest first, more rows on request. Nothing in the console changes or deletes an entry. Support sees a note that the log is read only.
2. **Menu:** Action Log for both platform roles; Platform Administrator Users now also for Support (the page was already reachable by address and is read only for Support).
3. **Test packs:** for each of the four epics, a table of every story with the number and kinds of test cases that name it, the security cases and the files, and a list of the stories that no case names:
- `Docs/modules/PLT/testcases/TEST-PACK-EPIC-PLT-04-v0.1.md`
- `Docs/modules/TEN/testcases/TEST-PACK-EPIC-TEN-09-v0.1.md`
- `Docs/modules/PLT/testcases/TEST-PACK-EPIC-PLT-01-v0.1.md`
- `Docs/modules/PLT/testcases/TEST-PACK-EPIC-PLT-05-v0.1.md`

## What the packs found
Stories with no test case that names them (not necessarily untested; the case may sit under a neighbouring story): EPIC-PLT-04 stories 1, 3, 4, 8, 9, 10, 11, 12, 15, 16; EPIC-TEN-09 stories 1, 6 to 12; EPIC-PLT-01 stories 5, 6, 12, 13, 14; EPIC-PLT-05 stories 10 to 15. For each, the decision is to build the case or accept the gap; none is a failing test.

## Client UAT
See `Docs/runbook/RUN-LOCAL.md` step 30.

## Open points
- **Owner decisions to confirm (suggested):** Support may read the action log; the wording of the screen `[S]`.
- Not built: CSV export and a filter by person or action on the action log; cases for the listed gaps.
- **Device API:** key check and pipelines (the real picture models and ABC photos); mail provider settings (the SMTP login is still refused with 535).
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3575 passed, 0 skipped, 3 xfailed; Vitest 1218) |
| Regression of this release | Pass (Playwright 260 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; a tenant person is refused the log, Support has no way to change an entry, log text is shown as text, a typed date cannot add a query parameter) |
| PostgreSQL 16 run (PA-01) | Pass (63 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-09) |

Results: `test-results/regression/2026-12-09_release/` and the sprint folders.
