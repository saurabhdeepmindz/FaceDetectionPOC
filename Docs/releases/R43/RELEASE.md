# Release R43 - Admin application, part 15 (EPIC-LGN-01, EPIC-PLT-01): User lists with Unlock, sessions end on suspend

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-08)**.

## Scope
Cut on the owner's instruction "go R43 as you recommend". After R42 a locked person could be unlocked only if they had asked for a reset. This release adds the user lists (Tenant Users and Roles, Platform Administrator Users) with an Unlock action for anyone the signed-in person may manage, and makes a suspend or an offboard end the open console sessions of the tenant's accounts.

| Story | Title | Sprints |
|---|---|---|
| US-LGN01-003 | Named approver sees the accounts they manage and unlocks a locked one | S85, S86 |
| US-PLT01-004 | A suspend or an offboard ends the console sessions of the tenant's accounts | S85 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S85 | Repository list, list service, unlock by account id, two routes, defect fix in the reset list, sessions ended on suspend and offboard, whole-stack journey | 10 | **Done 2026-12-08** (backend 3084, PostgreSQL 37) |
| S86 | Users reading, service, hook, page, route and two page files, browser and look-and-layout tests, gates | 9 | **Done 2026-12-08** (Vitest 634, Playwright 131) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What the pages do
1. **Tenant Users and Roles** (tenant Administrator): the viewers of the tenant, with role, state, a Locked mark and an Unlock button for a locked person.
2. **Platform Administrator Users** (Super Administrator): the tenant Administrators and the platform users they manage (not themselves), same columns and Unlock.
3. Both lists are cut on the server by the same rule that guards the approval and the unlock (rule L-D3). Support and viewers get an empty list. A locked person's own session is refused, so nobody can unlock themselves.
4. **Suspend / offboard** now also ends every open console session of the tenant's accounts in the same step; reactivating ends nothing.

## What running the code found
- **A defect from R41:** the Reset Requests list never showed the Locked mark, because it read the status and the sign-in lock sets the lock time (status stays active). Fixed and tested with the real shape of the data.
- On PostgreSQL the suspended tenant's administrator received 401 on the next call, which proves the sessions ended.

## Client UAT
Ready for a walk-through (see `Docs/runbook/RUN-LOCAL.md` steps 8 and 9): lock a viewer with five wrong passwords; sign in as the tenant's Administrator; open Tenant Users and Roles and press Unlock; as Super Administrator open Platform Administrator Users; suspend a tenant and watch its administrator's next page load end at Session ended.

## Open points
- Mail provider settings (`SMTP_*`, `CONSOLE_BASE_URL`): Deepmindz IT will supply them; until set, an approval answers 503.
- A suspended tenant's administrators can still sign in again (their sessions end, new sign-ins are not refused). Refusing sign-in by tenant state is proposed for the next release.
- Invite, disable and role change of an account (the rest of the user pages).
- The limits are stored; reading them into the key limiter and the monthly counter is the platform settings release.
- `PasswordService.request_reset` (earlier sprint) issues a link with no approver; nothing calls it; remove it in a clean-up.
- The cache is in memory in one API process; a Redis-backed store is for the deployment release.
- Two error shapes (`code` at the top level on login, code, refresh; `error.code` on the credential and tenant routes).
- Audit entries are written after the commit (a failure there is logged, the action stands).
- Wording `[S]` of the new pages still goes to ABC for confirmation.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3084 passed, 0 skipped, 3 xfailed; Vitest 634) |
| Regression of this release | Pass (Playwright 131 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; both lists and both unlocks cut by rule L-D3, refusals audited, support and viewers see nobody, names as text, ids checked before sending, sessions of a suspended tenant ended) |
| PostgreSQL 16 run (PA-01) | Pass (37 passed, includes the user list, the unlock from it and the ended sessions) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-08) |

Results: `test-results/regression/2026-12-08_release/` and the sprint folders.
