# PRD R55 / S109 - The platform overview figures (back end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
10 tasks (limit 10). Stories: US-PLT03-005, 013, 014 (EPIC-PLT-03).

## 2. Goals
The platform people read, in one call, how many tenants are active, suspended and offboarded, the checks of this month, the busiest tenants and those close to their allowance.

## 3. Decisions applied
- **One read, same source as the report.** The overview reads each tenant's monthly row of this IST month, the same rows the usage report adds up, so the two always agree (story 013).
- **Busiest:** at most 5 (the LLD suggests 5; the story said 3), only tenants with checks, with their whole-number share of all checks this month. All states are included, because a suspended tenant's checks are still checks.
- **Close to the allowance:** active tenants with an allowance and checks at 80 per cent or more of it (`checks x 100 >= allowance x 80`, the rule of the R52 warning job), highest first; a percent above 100 is shown as is.
- **No roll-up state.** The LLD shows a "data complete up to" time from a roll-up job; the counters are written directly (R53), so there is nothing to roll up and no such field.
- **Roles:** both platform roles read; tenant roles get 403 and no session 401; nothing can be changed here.

## 4. Found while building
- Nothing is counted in production until the device API has its key check and pipelines, so a fresh system shows zero checks.
- A page test hung the test worker when a hook was given a new service object on every render (the known unstable-identity trap); fixed in the test.

## 5. Out of scope
The roll-up and rebuild job (US-PLT03-002), a daily series, links from the page to the tenant dashboard.

## 6. Tests carried forward
All tests of S01 to S108.
