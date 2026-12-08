# Release R42 - Admin application, part 14 (EPIC-LGN-01, EPIC-PLT-01): Unlock, tenant state and limits

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-08)**.

## Scope
Cut on the owner's instruction "go R42 as you recommend", after the owner agreed the open points of R41 (unlock action, the host and mail provider, the R42 scope, the page wording). Back end: unlock of the person behind a reset request by the named approver, the host command that unlocks a locked Platform Super Administrator, one tenant read with its limits, suspend / reactivate / offboard a tenant, set its two limits. Front end: an Unlock button on Reset Requests and a tenant page (state and limits) opened from the tenant list.

| Story | Title | Sprints |
|---|---|---|
| US-LGN01-003 | Named approver unlocks a locked account; host way back for the only Super Administrator | S83, S84 |
| US-PLT01-004 | Super Administrator suspends, reactivates or offboards a tenant and sets its limits; both platform roles read it | S83, S84 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S83 | Limits repository, lifecycle service, three tenant routes, unlock service and route, host unlock, composition, whole-stack journey | 10 | **Done 2026-12-08** (backend 3074, PostgreSQL 37) |
| S84 | Unlock in service, hook and page; tenant detail reading, service, hook, page, route and page file; browser and look-and-layout tests; gates | 10 | **Done 2026-12-08** (Vitest 594, Playwright 126) |

Rule: at most 10 tasks a sprint and 2 sprints a release (decision CD-16: no bundling; a demo after every sprint).

## What the pages do
1. **Reset Requests** now shows **Unlock** beside Approve for a person whose account is locked. The unlock is checked on the server by the same rule as the approval (rule L-D3), is audited once, does not approve the reset and sends nothing. A reset does not unlock by itself, so the approver unlocks first and then approves.
2. **Tenant page** (`/platform/tenants/<id>`, opened by the tenant name in the list). Facts (code, delivery, region, contact), the state with Suspend / Reactivate / Offboard (an offboard needs the short code typed again; offboarded is final) and the two limits (requests a minute per key, checks a month; ranges checked on the page and on the server). Support reads; only a Super Administrator changes.
3. **Host way back.** If the only Super Administrator is locked, nobody in the console may unlock them. `python scripts/unlock_super_admin.py <username>` on the host (needs the platform database secret, held by Deepmindz IT) unlocks a super administrator only and writes one audit entry.

## What running the whole stack found
- A locked person's own session is refused by the server (401), so a locked person cannot unlock themselves, which is the intended behaviour.
- The standing schema test caught the new request bodies that were first written on the plain base class.

## Client UAT
Ready for a walk-through (see `Docs/runbook/RUN-LOCAL.md` steps 8 and 9): lock a viewer by five wrong passwords, ask for a reset, sign in as the tenant's Administrator, open Reset Requests, press Unlock, then Approve. As Super Administrator open the tenant list, open a tenant, suspend and reactivate it, change the limits.

## Open points
- Mail provider settings (`SMTP_*`, `CONSOLE_BASE_URL`): Deepmindz IT will supply them (the solution is hosted by Deepmindz); until set, an approval answers 503.
- A person who is locked but did not ask for a reset cannot be unlocked from the page; a list of users with an Unlock action belongs to the user pages (next releases).
- Suspending a tenant refuses its calls at the gate; ending its open console sessions is not built.
- The limits are stored; reading them into the key limiter and the monthly counter is the platform settings release.
- Usage numbers, API keys and users of a tenant on the tenant page: later releases.
- `PasswordService.request_reset` (earlier sprint) issues a link with no approver; nothing calls it; remove it in a clean-up.
- The cache is in memory in one API process; a Redis-backed store is for the deployment release.
- Two error shapes (`code` at the top level on login, code, refresh; `error.code` on the credential and tenant routes).
- Audit entries are written after the commit (a failure there is logged, the action stands).
- Wording `[S]` agreed by the owner for R41; the new texts of this release still go to ABC for confirmation.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3074 passed, 0 skipped, 3 xfailed; Vitest 594) |
| Regression of this release | Pass (Playwright 126 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; unlock only by the named approver and audited, refusals audited, only a Super Administrator changes a tenant, offboard needs the short code, bad limits 400, host unlock refuses other roles, strict request bodies) |
| PostgreSQL 16 run (PA-01) | Pass (37 passed, includes the tenant state, limits and both unlocks) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-08) |

Results: `test-results/regression/2026-12-08_release/` and the sprint folders.
