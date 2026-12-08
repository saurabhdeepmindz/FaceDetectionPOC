# Release R45 - Admin application, part 17 (EPIC-TEN-09, EPIC-PLT-04): Invite an account, change a role

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-08)**.

## Scope
Cut on the owner's instruction "go R45 as you recommend". The user lists could unlock, disable and enable; this release adds inviting a new account and changing a role.

| Story | Title | Sprints |
|---|---|---|
| US-TEN09-002 | Tenant Administrator invites a colleague (a Tenant Viewer) | S89, S90 |
| US-PLT04-002 | Super Administrator adds a platform administrator and the invitation is sent | S89, S90 |
| US-PLT04-005 | Super Administrator changes the role of a colleague (also tenant roles, inside the same side) | S89, S90 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S89 | Strict bodies, invite service, role service, audit events, two routes, kit, whole-stack journey | 10 | **Done 2026-12-08** (backend 3113, PostgreSQL 37) |
| S90 | Service, hook, invite form, role select, route, browser and look-and-layout tests, gates | 10 | **Done 2026-12-08** (Vitest 674, Playwright 136) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
1. **Invite.** An invite form sits above the table on both lists. A tenant Administrator invites a Tenant Viewer into their own tenant; a Super Administrator invites Platform Support or a Super Administrator. The account starts as Invited with a password nobody knows; the person gets the one-time link by e-mail, sets a password and registers the app like every invited person.
2. **All or nothing.** If the e-mail does not go, no account and no link are kept and the screen says so. An address that already has an account is refused (the screen does not say whose it is).
3. **Role change.** Each row has a role select with the roles of the person's own side (tenant: Viewer or Administrator; platform: Support or Super Administrator). The change follows the same rule as Unlock and Disable, ends the person's sessions and is audited with the old and the new role. A tenant account never becomes a platform account.
4. Every refusal (a role the caller may not invite or set, an account they may not manage) is 403 and audited.

## What running the code found
- An older `UserService.change_role` from the security baseline is wired to no route and follows a different rule; the new service follows rule L-D3. It is listed for the clean-up.
- The PostgreSQL journey proves the invite, the mail, the duplicate refusal, that a failed mail keeps nothing, the role change and the cross-side refusal.

## Client UAT
See `Docs/runbook/RUN-LOCAL.md` steps 8 to 11: as the tenant's Administrator invite a viewer (with the mail settings set, the viewer receives the link); as Super Administrator invite a Platform Support person and change their role to Super Administrator and back; check the audit entries.

## Open points
- Mail provider settings (`SMTP_*`, `CONSOLE_BASE_URL`): Deepmindz IT will supply them; until set, every invite and every approval answers 503.
- Send an invitation again, cancel an invitation, second-factor re-registration approval, removal of an account (the rest of EPIC-TEN-09 and EPIC-PLT-04): proposed as the next release.
- Inviting a further tenant Administrator (from the platform side) is not in this release.
- The tenant state is read from the database on every request of a tenant person; a short cache is possible if load shows the need.
- The limits are stored; reading them into the limiter and the monthly counter is the platform settings release.
- Clean-up list: `PasswordService.request_reset`, the unused `SignInService` and the unused `UserService.change_role`.
- The cache is in memory in one API process; a Redis-backed store is for the deployment release.
- Two error shapes; audit entries written after the commit.
- Wording `[S]` of the new form and notes still goes to ABC for confirmation.
- The remaining work across the admin application and the device API is listed in `Docs/releases/planned/REMAINING-WORK-2026-12-08.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3113 passed, 0 skipped, 3 xfailed; Vitest 674) |
| Regression of this release | Pass (Playwright 136 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; invite and role change cut by rule L-D3, roles never cross sides, refusals audited, no link in the audit, mail failure keeps nothing, strict bodies) |
| PostgreSQL 16 run (PA-01) | Pass (37 passed, includes invite, mail, duplicate, failed mail, role change) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-08) |

Results: `test-results/regression/2026-12-08_release/` and the sprint folders.
