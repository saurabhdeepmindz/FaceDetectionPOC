# Release R55 - Admin application, part 26 (EPIC-PLT-03): Platform overview

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-08)**.

## Scope
Cut on the owner's instruction "go R55 as you recommend": the rest of EPIC-PLT-03 after the usage report of R54.

| Story | Title | Sprints |
|---|---|---|
| US-PLT03-005 | The figures of the platform overview | S109 |
| US-PLT03-006 | The platform person reads the overview | S110 |
| US-PLT03-007 | No tenants yet, and Create tenant | S110 |
| US-PLT03-008 | View-only Support reads it without management actions | S110 |
| US-PLT03-013 | Overview and usage report agree for the same month | S109, S110 |
| US-PLT03-014 | Platform routes refuse the wrong roles | S109 |
| US-PLT03-002 | Roll-up and rebuild | not needed: the counters are written directly |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S109 | Overview read, counts, busiest, near-allowance, route, agreement test, PostgreSQL test | 10 | **Done 2026-12-08** (backend 3398, PostgreSQL 47) |
| S110 | Reader, service, hook, Platform Overview page and route, browser and look tests | 10 | **Done 2026-12-08** (Vitest 1042, Playwright 203) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
1. **Platform Overview** (`/platform/overview`): four tiles (Active, Suspended, Offboarded, Checks this month), the busiest tenants of the month with a share bar, and the tenants at 80 per cent or more of their monthly allowance with a Limits button that opens the tenant.
2. **No tenants yet:** a card with Create tenant (Super Administrator only).
3. **View-only Support** reads the same page with a note and no Create tenant button.
4. **The overview and the usage report agree:** both add up the same monthly rows.

## Important: not reachable in production yet
The device API's real wiring still has no key check and no pipelines, so nothing is counted until they are built; a fresh system shows zero checks. The figures are proved with stand-ins and on PostgreSQL 16.

## What running the code found
- The busiest list is 5 (the story said 3; the design suggested 5).
- A test hung the test worker when a hook was given a new service object on every render; the test was fixed (the page code was not affected).

## Client UAT
See `Docs/runbook/RUN-LOCAL.md` step 21.

## Open points
- **Owner decisions:** busiest list of 3 or 5; whole months or dates in the usage report; stop or warn only at the whole allowance (TBD-PLT02-03); the reply code of the request limit (TBD-PLT02-01); the capability list and defaults (TBD-PLT02-06); how the tenant administrator is warned (TBD-PLT02-05); the time limit of "applied at once" (TBD-PLT02-15).
- Not built: the tenant dashboard (EPIC-TEN-01), a daily series, auto-refresh.
- **Device API:** key check and pipelines (the real picture models and ABC photos), then a real end-to-end run.
- Mail provider settings (the SMTP login is still refused with 535); removal of an account that has signed in; the platform administrators' action log; removing a person's face data (EPIC-API-07); recognition reading the deactivated state; adopting existing group ids from terminals; report retention and CSV download of the bulk upload; privacy review of the sealed photo slot; ABC's photo sizes against the 50 MB request limit.
- Clean-up list: `PasswordService.request_reset`, the unused `SignInService`, the unused `UserService.change_role`.
- The cache and the export limits are in memory in one API process; two error shapes; the audit is written on its own session.
- Wording `[S]` of the page goes to ABC for confirmation.
- Remaining work: `Docs/releases/planned/REMAINING-WORK-2026-12-08.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3398 passed, 0 skipped, 3 xfailed; Vitest 1042) |
| Regression of this release | Pass (Playwright 203 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; tenant roles refused, no session 401, nothing changeable, names as plain text) |
| PostgreSQL 16 run (PA-01) | Pass (47 passed, includes the overview from real rows) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-08) |

Results: `test-results/regression/2026-12-08_release/` and the sprint folders.
