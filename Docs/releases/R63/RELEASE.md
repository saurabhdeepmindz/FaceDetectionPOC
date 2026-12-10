# Release R63 - Admin application, part 34 (EPIC-PLT-05): Parameters, Approvals and History screens; match strictness through approval

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-09)**.

## Scope
Cut on the owner's instruction "go R63 as you recommend, and keep the three services".

| Story | Title | Sprints |
|---|---|---|
| US-PLT05-020 | Match strictness, smallest face, head angle and live-person pass mark change only through approval | S125, S126 |
| US-PLT05-003 to 005 | Parameters screen: ask with a reason, withdraw, see the value in force | S126 |
| US-PLT05-006, 007 | Parameter Approvals screen for the platform | S126 |
| US-PLT05-008, 009 | Parameter History screen with filter and CSV export | S126 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S125 | Strictness joins the catalogue, approval writes the policy the checks read, direct save removed, console pages | 6 | **Done 2026-12-09** (backend 3575, PostgreSQL 63) |
| S126 | Three screens, menu items, Match Strictness as a request, browser tests | 9 | **Done 2026-12-09** (Vitest 1209, Playwright 257) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
1. **Parameters (tenant Administrator, Viewer reads):** the three settings with the value in force, the standard value, the allowed range and any waiting request. "Ask for a change" opens a form with the new value and a reason (3 to 300 characters); a waiting request can be withdrawn; the last decision and the platform administrator's note are shown on the entry.
2. **Match Strictness and Policy becomes a request:** the four values are typed as before, a reason is added, and "Ask for approval" sends one request for each changed value. The value in force stays until a Super Administrator approves; a waiting change is shown under its value. The old direct save is gone (a PUT on the policy address is 405 for every role).
3. **Parameter Approvals (platform):** the requests of all tenants by state (waiting first), with tenant, parameter, change, reason, who asked and how many days it has waited. A Super Administrator approves (optional note) or rejects (reason of 3 characters); Support reads and sees no buttons.
4. **Parameter History:** the tenant sees its own rows, the platform sees all with a tenant filter; every row shows who asked, who decided, old and new value, the reason and the note; more rows on request; CSV export of the same filter.
5. **Checks read the approved value:** an approved strictness value is written to the table the checks read, in the same unit of work as the approval, so the two cannot differ.
6. **Menu:** Parameters and Parameter History for tenants (Viewer too); Parameter Approvals and Parameter History for the platform (Support reads).

## What running the code found
- The first PostgreSQL run of the new test failed because my test reused a short code that an earlier test already used; the code is now unique. The product code was not at fault.
- Two hook tests ran forever because the test rebuilt its fake service on every render; the service is now built once. The product hooks were correct.
- A shared history page for platform and tenant would have made the two roles share an address, which the role page lists forbid; the platform history has its own address.

## Client UAT
See `Docs/runbook/RUN-LOCAL.md` step 29.

## Open points
- **Owner decisions to confirm (suggested):** all four strictness values go through approval; the two thresholds are kept in hundredths on the server; wording of the three screens `[S]`.
- Not built: a screen for the direct platform change (the route exists), a scheduler that runs the 14-day expiry (the method exists), a decision notice with a "seen" flag, a tenant picker on the platform history (a typed id for now), the test pack of PLT-05.
- **Decided by the owner:** the three unused services stay (`PasswordService.request_reset`, `SignInService`, `UserService.change_role`); the SEC-01 clean-up is closed.
- **Device API:** key check and pipelines (the real picture models and ABC photos); mail provider settings (the SMTP login is still refused with 535).
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3575 passed, 0 skipped, 3 xfailed; Vitest 1209) |
| Regression of this release | Pass (Playwright 257 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; a typed value cannot add a query parameter, reasons and notes are shown as text, Support has no decision button and the server refuses it, a tenant person never sends a tenant) |
| PostgreSQL 16 run (PA-01) | Pass (63 passed incl. the test that a check reads the approved value) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-09) |

Results: `test-results/regression/2026-12-09_release/` and the sprint folders.
