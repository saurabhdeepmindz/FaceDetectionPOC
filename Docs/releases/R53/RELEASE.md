# Release R53 - Tenant application, part 1 (EPIC-TEN-08): Tenant usage

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-08)**.

## Scope
Cut on the owner's instruction "go R53 as you recommend": the tenant's own usage page.

| Story | Title | Sprints |
|---|---|---|
| US-TEN08-001 | Checks are counted per day and month and a tenant reads its month, allowance and days | S105, S106 |
| US-TEN08-002 | A tenant exports its days as a CSV | S105, S106 |
| US-TEN08-007 | Platform usage report across tenants | not in this release (PLT-03) |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S105 | Migration 0023, IST days, counting switched on (CD-17), read side, report, CSV export, two routes, PostgreSQL tests | 10 | **Done 2026-12-08** (backend 3344, PostgreSQL 44) |
| S106 | Reader, service, hook, Tenant Usage page and route, browser and look tests | 10 | **Done 2026-12-08** (Vitest 1016, Playwright 188) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
1. **Counting is on.** A verify or identify that compared a face (matched or not matched) counts one check for its IST day and month, with its photos counted apart; enrolment, refused, replayed and failed calls count nothing. The count is written in the same transaction as the call row.
2. **Tenant Usage page** (`/usage`): the allowance meter ("186,400 of 300,000"), photos received, a warning from 80 per cent, a used-up message, a month choice (this month back to the oldest kept month) and the days newest first with zeros for quiet days and a total row. "No usage yet" when nothing was counted.
3. **Export CSV:** day, checks, photos for the days shown; audited; 10 a minute for each person.
4. **Roles:** Administrator and Viewer read and export their own tenant (a Viewer sees a one-line note that nothing can be changed); a platform person is refused.

## Important: not reachable in production yet
The device API's real wiring still has no key check and no pipelines, so no call arrives and nothing is counted until they are built. The counting is proved with stand-ins and, with the real store and roles, on PostgreSQL 16.

## What running the code found
- The counter had never been switched on: the pipeline passed "do not count" for every call.
- Day figures are kept 92 days; older months cannot be read or exported.
- The export limit is kept in the API process; with several processes each has its own count (a Redis-shared limit is later work).

## Client UAT
See `Docs/runbook/RUN-LOCAL.md` step 19.

## Open points
- **Owner decisions:** stop or warn only at the whole allowance (TBD-PLT02-03); the reply code of the request limit (TBD-PLT02-01); the list and defaults of the capabilities (TBD-PLT02-06); how the tenant administrator is warned (TBD-PLT02-05); the time limit of "applied at once" (TBD-PLT02-15).
- Not built: the platform-wide usage report (PLT-03), PDF or Excel export, per-key usage, the tenant dashboard.
- **Device API:** key check and pipelines (the real picture models and ABC photos), then a real end-to-end run.
- Mail provider settings (the SMTP login was refused with 535, to be checked by Deepmindz IT); removal of an account that has signed in; the platform administrators' action log; removing a person's face data (EPIC-API-07); recognition reading the deactivated state; adopting existing group ids from terminals; report retention and CSV download of the bulk upload; privacy review of the sealed photo slot; ABC's photo sizes against the 50 MB request limit.
- Clean-up list: `PasswordService.request_reset`, the unused `SignInService`, the unused `UserService.change_role`.
- The cache is in memory in one API process; two error shapes; the audit is written on its own session.
- Wording `[S]` of the page goes to ABC for confirmation.
- Remaining work: `Docs/releases/planned/REMAINING-WORK-2026-12-08.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3344 passed, 0 skipped, 3 xfailed; Vitest 1016) |
| Regression of this release | Pass (Playwright 188 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; tenant from the session, platform person refused, device role cannot delete, export audited and limited) |
| PostgreSQL 16 run (PA-01) | Pass (44 passed, includes the day counter and the usage read) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-08) |

Results: `test-results/regression/2026-12-08_release/` and the sprint folders.
