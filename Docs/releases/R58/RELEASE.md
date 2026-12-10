# Release R58 - Admin application, part 29 (EPIC-TEN-01): Tenant dashboard

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-08)**.

## Scope
Cut on the owner's instruction "go R58 as you recommend": the tenant's home page with its figures.

| Story | Title | Sprints |
|---|---|---|
| US-TEN01-003 to 005 | Tiles, outcome mix and refusals by reason from the check log | S115, S116 |
| US-TEN01-006 | Checks and response time over time | S115, S116 |
| US-TEN01-007, 009, 010 | Allowance meter and warning, suspended banner, tenant status | S115, S116 |
| US-TEN01-008, 011 | Window and gate filters | S115, S116 |
| US-TEN01-012 | Each panel as graph or table | S116 |
| US-TEN01-013 | Export CSV of a panel | S115, S116 |
| US-TEN01-014, 015 | No checks yet with Go to API Keys; Viewer read-only line | S116 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S115 | Check-log read, series, summary, window rules, CSV, roles, routes, PostgreSQL test | 10 | **Done 2026-12-08** (backend 3470, PostgreSQL 51) |
| S116 | Readers, service, hook, Dashboard page and route, browser and look tests | 10 | **Done 2026-12-08** (Vitest 1130, Playwright 230) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
1. **Dashboard** (`/dashboard`): four tiles (checks, spoofs blocked, refused share, 95th percentile response time against the 250 ms target), the allowance meter with a warning, and four panels: outcome mix, refusals by reason, checks over time, response time. Each panel shows as graph or table and has Export CSV.
2. **Filters:** window dates (default last 7 days in IST, at most 92 days) and gate; Apply and Refresh.
3. **States:** No checks yet with Go to API Keys, a suspended banner, a read-only line for a Viewer, a failed read with Try again, and Session ended on 401.
4. **Who:** the tenant Administrator and Viewer read and export; platform people are refused.

## What running the code found
- The audit-log filters of R56 used the wrong outcome names; corrected (matched, not_matched, refused, enrolled, error) with tests.
- A series time was shifted twice into IST; fixed.

## Client UAT
See `Docs/runbook/RUN-LOCAL.md` step 24.

## Open points
- **Owner decisions to confirm (suggested):** the dashboard reads the check log directly (no hourly roll-up and no latency histogram; the 95th percentile is exact); only verify and identify checks that matched or did not match are counted; the four panels built and the three left out (spoofs by reason, busiest minute, server errors); a gate is a site/group; the allowance meter shows the same figure as Tenant Usage; 20 exports a minute for each person (in memory, one process); default window 7 days, at most 92; no auto-refresh. Earlier list: policy defaults and ranges, checks kept 92 days, the CSV limits, TBD-PLT02-01, 03, 05, 06 and 15.
- Not built: the integrator routes under `/v1/telemetry`, the three extra panels, the roll-up job, auto-refresh.
- **Device API:** key check and pipelines (the real picture models and ABC photos); until then the check log holds no real checks, so the page shows No checks yet outside tests.
- Mail provider settings (the SMTP login is still refused with 535).
- Clean-up list: `PasswordService.request_reset`, the unused `SignInService`, the unused `UserService.change_role`.
- Wording `[S]` of the page goes to ABC for confirmation.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3470 passed, 0 skipped, 3 xfailed; Vitest 1130) |
| Regression of this release | Pass (Playwright 230 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; platform roles refused, no session 401, another tenant's rows hidden by row-level security, a foreign gate refused, spoof-safe CSV cells, values shown as text) |
| PostgreSQL 16 run (PA-01) | Pass (51 passed, includes the dashboard figures) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-08) |

Results: `test-results/regression/2026-12-08_release/` and the sprint folders.
