# Release R67 - Small items together: a limit per device, saved sign-in settings, direct parameter change, expiry job

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-09)**.

## Scope
The small items recommended after R66, built together so that no half-finished edge is left in EPIC-PLT-05, EPIC-LGN-01 and EPIC-API-10.

| Story | Title | Sprints |
|---|---|---|
| US-API10-008 | A request limit per device | S133, S134 |
| US-LGN01-005 | The lock limit and the idle minutes set by the platform owner | S133, S134 |
| US-PLT05-005 | A direct platform change of a tenant parameter (screen) | S133, S134 |
| US-PLT05-008 | Requests waiting more than 14 days expire by themselves | S133 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S133 | Migration 0030, limit per device, saved sign-in settings, read route, expiry job | 7 | **Done 2026-12-09** (backend 3609, PostgreSQL 72) |
| S134 | Request limit on the Devices page, Sign-in Settings page, Change a Parameter Directly page, browser tests | 6 | **Done 2026-12-09** (Vitest 1261, Playwright 273) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
1. **A request limit per device:** the Tenant Administrator gives a device its own limit (1 to 100000 requests a minute) or takes it away on the Devices page. The device API applies the lower of the device limit and the tenant limit, so a device can never get more than the tenant. A change reaches the door within a minute. Every change is audited.
2. **Sign-in Settings (platform):** a Super Administrator sets the number of wrong tries before an account is locked (3 to 20, built-in 5) and the idle minutes before a session ends (5 to 60, built-in 15). Support reads. The values are kept in the database, apply from the next sign-in or wrong try to everybody, and each change is written to the audit log with the old and the new value. Until now the built-in values were fixed.
3. **Change a Parameter Directly (platform):** a Super Administrator picks a tenant, sees its parameters with the value in force and the allowed range, and changes one at once with a reason. A request of the tenant for the same parameter that is still waiting is closed as superseded. The change appears in the tenant's Parameter History and in the audit log. Support reads. The thresholds are typed as decimals (0.42) and kept in hundredths.
4. **Expiry job:** every hour a job expires the parameter requests that have waited more than 14 days, with one audit entry each. It never changes a value. A failed pass is logged and tried again the next hour.

## Client UAT
See `Docs/runbook/RUN-LOCAL.md` step 33.

## Open points
- **Owner decisions to confirm (suggested):** a device limit may only lower the tenant limit; the ranges of the sign-in settings stay as built (3 to 20 and 5 to 60); the direct change needs only a reason, with no second approver; the wording `[S]`.
- **Not built:** the capture agent for the USB camera; client certificates and signed requests; the device in the CSV export of the log; a filter by device; a decision notice with a seen flag; a tenant picker on the platform parameter history; the recovery notice of EPIC-LGN-01.
- **Still pending from earlier:** the pictures and models of the device API are stand-ins until ABC photos and model files arrive; the SMTP login to the mail provider is refused with 535 (needs Deepmindz IT).
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3609 passed, 0 skipped, 3 xfailed; Vitest 1261) |
| Regression of this release | Pass (Playwright 273 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; a device limit cannot raise the tenant limit, the application role cannot write the sign-in settings, only a Super Administrator changes them, a tenant person gets 403 on both platform pages, thresholds and reasons are checked before and after the call, server text is shown as text) |
| PostgreSQL 16 run (PA-01) | Pass (72 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-09) |

Results: `test-results/regression/2026-12-09_release/` and the sprint folders.
