# Release R54 - Admin application, part 25 (EPIC-PLT-03): Platform usage report

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-08)**.

## Scope
Cut on the owner's instruction "go R54 as you recommend": the platform side of usage (EPIC-PLT-03, usage report).

| Story | Title | Sprints |
|---|---|---|
| US-PLT03-001, 012 | Calls are counted with the right outcome | S107 |
| US-PLT03-003 | Usage for each tenant for a period, by outcome | S107 |
| US-PLT03-004 | The figures as a CSV file | S107 |
| US-PLT03-009, 010, 011 | The Platform Usage Report page, its empty state and the export | S108 |
| US-PLT03-002 | Roll-up and rebuild | not needed: the counters are written directly |
| US-PLT03-005 to 008, 013 | The platform overview | not in this release |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S107 | Migration 0024, outcome counting, platform read, report, CSV-safe export, route, PostgreSQL tests | 10 | **Done 2026-12-08** (backend 3387, PostgreSQL 46) |
| S108 | Reader, service, hook, Platform Usage Report page and route, browser and look tests | 10 | **Done 2026-12-08** (Vitest 1032, Playwright 196) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
1. **Outcomes are counted.** Each verify or identify adds to its month: matched, not matched, refused or spoof (a refusal whose reason names a spoof). Only matched and not matched add a billable check.
2. **Platform Usage Report** (`/platform/usage`): choose a from month, a to month (up to 24 months) and a tenant; one row for each tenant with Checks, Matched, Not matched, Refused, Spoof and Photos received, and a total row. A box says how checks are counted and that nothing is priced or invoiced. "No checks in this period" when nothing was counted. The period and tenant are kept in the address.
3. **Export CSV:** the same rows as a file, safe against spreadsheet formulas, audited, 10 a minute for each person.
4. **Roles:** the Super Administrator and View-only Support read and export; tenant roles only see their own Tenant Usage page on the same route.

## Important: not reachable in production yet
The device API's real wiring still has no key check and no pipelines, so no call arrives and nothing is counted until they are built. The counting and the report are proved with stand-ins and, with the real store and roles, on PostgreSQL 16.

## What running the code found
- The story asks for dates; the 24-month source is the monthly counter, so the period is whole months (a decision to confirm).
- Counters written before this release have no outcome split; such a row is flagged on the page.
- The export limit is kept in the API process.

## Client UAT
See `Docs/runbook/RUN-LOCAL.md` step 20.

## Open points
- **Owner decisions:** whole months or dates for the report; stop or warn only at the whole allowance (TBD-PLT02-03); the reply code of the request limit (TBD-PLT02-01); the capability list and defaults (TBD-PLT02-06); how the tenant administrator is warned (TBD-PLT02-05); the time limit of "applied at once" (TBD-PLT02-15).
- Not built: the platform overview (PLT-03 stories 005 to 008, 013), a daily split in the CSV, per-key usage, the tenant dashboard.
- **Device API:** key check and pipelines (the real picture models and ABC photos), then a real end-to-end run.
- Mail provider settings (the SMTP login is still refused with 535 after the password change); removal of an account that has signed in; the platform administrators' action log; removing a person's face data (EPIC-API-07); recognition reading the deactivated state; adopting existing group ids from terminals; report retention and CSV download of the bulk upload; privacy review of the sealed photo slot; ABC's photo sizes against the 50 MB request limit.
- Clean-up list: `PasswordService.request_reset`, the unused `SignInService`, the unused `UserService.change_role`.
- The cache and the export limits are in memory in one API process; two error shapes; the audit is written on its own session.
- Wording `[S]` of the page goes to ABC for confirmation.
- Remaining work: `Docs/releases/planned/REMAINING-WORK-2026-12-08.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3387 passed, 0 skipped, 3 xfailed; Vitest 1032) |
| Regression of this release | Pass (Playwright 196 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; tenant roles refused on the platform report, device role cannot delete, export audited, limited and formula-safe) |
| PostgreSQL 16 run (PA-01) | Pass (46 passed, includes the outcome counters and the platform read) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-08) |

Results: `test-results/regression/2026-12-08_release/` and the sprint folders.
