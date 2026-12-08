# Release R52 - Admin application, part 24 (EPIC-PLT-02): Limits and capabilities take effect

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-08)**.

## Scope
Cut on the owner's instruction "go R52 as you recommend": the rest of EPIC-PLT-02 after the limits page of R42.

| Story | Title | Sprints |
|---|---|---|
| US-PLT02-001, 003 | Read and save the capability switches of a tenant | S103 |
| US-PLT02-004 | A saved change is in force from the next request and is audited | S103 |
| US-PLT02-005 | Calls over the tenant's limit are refused with 429 and the quota headers | S103 |
| US-PLT02-006 | A tenant that used its whole monthly allowance is refused (behind a setting) | S103 |
| US-PLT02-007 | A capability switched off is refused on every route | S103 |
| US-PLT02-008 | Warning at 80 per cent of the monthly allowance (flag and audit) | S103 |
| US-PLT02-009, 010 | The allowance and the capabilities on the tenant page | S104 |
| US-PLT02-011, 012 | Test packs | gates run; the PostgreSQL tests are the pack |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S103 | Migration 0022, limit reader, tenant request limit, allowance rule, capability check, switch and allowance routes, 80 per cent warning, PostgreSQL tests | 10 | **Done 2026-12-08** (backend 3300, PostgreSQL 41) |
| S104 | Readers, service, hook, allowance and capabilities cards, wiring, browser and look tests | 10 | **Done 2026-12-08** (Vitest 991, Playwright 180) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
1. **Request limit.** A key is counted against **its tenant's saved limit**, which shows in `X-RateLimit-Limit`; over it is 429 `RATE_LIMITED` with Retry-After. Another tenant is never slowed. A saved change applies on the next call (the saved row is read on every call; a failing read is 503, never "no limit").
2. **Capabilities.** Two switches per tenant, both off to start: the standalone live-person check and the infrared picture. A call that needs one that is off is refused 403 `FEATURE_NOT_ENABLED`; a flag in the body changes nothing. The Super Administrator sets them with `PUT /admin/v1/tenants/{id}/features`; every real change is audited with the old and new values.
3. **Monthly allowance.** Verify and identify are refused 429 `ALLOWANCE_EXCEEDED` when the checks used reach the allowance - **only if the setting `ENFORCE_MONTHLY_ALLOWANCE` is on; it is off** until the owner decides stop or warn only.
4. **Warning at 80 per cent.** An hourly job beside the admin API raises one flag a month per active tenant at 80 per cent or more and writes an audit entry with that tenant's own figures. No e-mail is sent (no provider, channel undecided).
5. **The tenant page** shows the checks used this month, a bar, the warning from 80 per cent, and the two capability ticks with a Save button for the Super Administrator (support reads only).

## Important: not reachable in production yet
The device API's real wiring still has no key check and no pipelines (the known gaps), so no call arrives and no check is counted until they are built. The limits, the allowance and the capability checks are proved with route tests that use stand-ins, and the reader, the switch store and the warning are proved on PostgreSQL 16 with the real store and the real roles.

## What running the code found
- The checks-used count only grows once the pipelines run and count; until then the warning never fires in real life.
- The challenge route and the frame inspection of the live-person flow are not gated by the standalone switch; ABC should say what the capability covers.
- Two names for the same 429 (RATE_LIMITED in Annex D.5, RATE_LIMIT_EXCEEDED in the story).
- One extra database read per call is the price of "applied at once"; to be measured under load before a cache is considered.

## Client UAT
See `Docs/runbook/RUN-LOCAL.md` step 18.

## Open points
- **Owner decisions:** stop or warn only at the whole allowance (TBD-PLT02-03); the reply code of the request limit (TBD-PLT02-01); the list and defaults of the capabilities and what each covers (TBD-PLT02-06); how the tenant administrator is warned (TBD-PLT02-05); the time limit of "applied at once" (TBD-PLT02-15).
- Not built: the stale-save check of the limits, the Platform Overview "Close to their allowance" list (PLT-03), the tenant dashboard warning (TEN-01), an e-mail to the tenant administrators, a key's own lower limit, a cache.
- **Device API:** key check and pipelines (the real picture models and ABC photos), then a real end-to-end run.
- Mail provider settings from Deepmindz IT; removal of an account that has signed in; the platform administrators' action log; removing a person's face data (EPIC-API-07); recognition reading the deactivated state; adopting existing group ids from terminals; report retention and CSV download of the bulk upload; privacy review of the sealed photo slot; ABC's photo sizes against the 50 MB request limit.
- Clean-up list: `PasswordService.request_reset`, the unused `SignInService`, the unused `UserService.change_role`.
- The cache is in memory in one API process; two error shapes; the audit is written on its own session.
- Wording `[S]` of the new cards and the limits go to ABC for confirmation.
- Remaining work: `Docs/releases/planned/REMAINING-WORK-2026-12-08.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3300 passed, 0 skipped, 3 xfailed; Vitest 991) |
| Regression of this release | Pass (Playwright 180 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; super administrator changes, support reads, device role cannot write, tenant from the key, body flags ignored, fails closed, audit with old and new, warning holds only that tenant's figures) |
| PostgreSQL 16 run (PA-01) | Pass (41 passed, includes the limit reader, the switches and the warning) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-08) |

Results: `test-results/regression/2026-12-08_release/` and the sprint folders.
