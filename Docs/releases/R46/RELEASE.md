# Release R46 - Admin application, part 18 (EPIC-TEN-09, EPIC-PLT-04): Send an invitation again, cancel it

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-08)**.

## Scope
Cut on the owner's instruction "go R46 as you recommend". After R45 an administrator could invite a person but not take the invitation back or send it again.

| Story | Title | Sprints |
|---|---|---|
| US-TEN09-003 | Send an invitation again (also US-PLT04-003 for platform people) | S91, S92 |
| US-TEN09-004 | Cancel an invitation | S91, S92 |
| US-TEN09-005 | Approve a second-factor re-registration | covered by R40 and R41 (Reset Requests); no new code |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S91 | Repository removal of an unused account, invitation service (send again, cancel), audit events, two routes, journey | 10 | **Done 2026-12-08** (backend 3121, PostgreSQL 37) |
| S92 | Service, hook, row buttons and notes, route, browser tests, gates | 8 | **Done 2026-12-08** (Vitest 688, Playwright 138) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
1. A person in state **Invited** shows **Send again** and **Cancel invitation** on both user lists (instead of Disable).
2. **Send again** makes a new one-time link and e-mails it; the earlier link stops working at once. If the mail does not go, nothing changes and the earlier link still works; the screen says so.
3. **Cancel invitation** removes the account that was never used, so the address can be invited again later. It is not offered for a tenant Administrator (the tenant would be left with nobody); that invitation can only be sent again, by a Super Administrator.
4. A person who has already signed in is never touched (409). The same rule as Unlock, Disable and role change decides who may act; a refusal is 403 and audited.

## What running the code found
- Re-registering the second factor is already done by the reset flow: the person asks for an app reset on the forgot-password page and the named approver approves it on Reset Requests. The Users page does not repeat it.
- The invitation links point at the account, so a cancel removes them first.

## Client UAT
See `Docs/runbook/RUN-LOCAL.md` steps 8 to 12: invite a viewer, press Send again and check that only the new link works, then press Cancel invitation and check the row reads Cancelled and the address can be invited again.

## Open points
- Mail provider settings (`SMTP_*`, `CONSOLE_BASE_URL`): Deepmindz IT will supply them; until set, every invite, send again and approval answers 503.
- Removal of an account that has signed in, and the action log of platform administrators: left for a later release (they need the last-Super-Administrator rule).
- Inviting a further tenant Administrator from the platform side.
- The tenant state is read from the database on every request of a tenant person; a short cache is possible if load shows the need.
- Clean-up list: `PasswordService.request_reset`, the unused `SignInService`, the unused `UserService.change_role`.
- The limits are stored; reading them into the limiter and the monthly counter is the platform settings release.
- The cache is in memory in one API process; two error shapes; audit written after the commit.
- Wording `[S]` of the new buttons and notes still goes to ABC for confirmation.
- With R46 the user pages (EPIC-TEN-09 and EPIC-PLT-04) are largely done; the next big block is the API keys console (EPIC-TEN-05). The remaining work is in `Docs/releases/planned/REMAINING-WORK-2026-12-08.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3121 passed, 0 skipped, 3 xfailed; Vitest 688) |
| Regression of this release | Pass (Playwright 138 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; rule L-D3, 403 audited, only an unused account is removed, a failed mail keeps the old link, no link in the audit) |
| PostgreSQL 16 run (PA-01) | Pass (37 passed, includes send again, failed mail, cancel) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-08) |

Results: `test-results/regression/2026-12-08_release/` and the sprint folders.
