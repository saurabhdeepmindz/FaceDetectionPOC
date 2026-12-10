# Release R59 - Admin application, part 30 (EPIC-PLT-04, EPIC-TEN-09): Remove an administrator, action log, second-factor reset

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-08)**.

## Scope
Cut on the owner's instruction "go R59 as you recommend": the rest of the people epics that can be built now.

| Story | Title | Sprints |
|---|---|---|
| US-PLT04-006 | Super Administrator removes a platform administrator | S117 |
| US-PLT04-013 | The Remove action with a question | S118 |
| US-PLT04-007 | Every platform administrator action can be read (route, no screen) | S117 |
| US-PLT04-014 | View-only Support reads the list and is told what its role cannot do | S117, S118 |
| US-TEN09-005 | Reset a person's second factor | S117 |
| US-TEN09-013 | The Reset second factor action with a question | S118 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S117 | Removal, last-Super-Administrator rule, second-factor reset, action log, read-only list, PostgreSQL tests | 9 | **Done 2026-12-08** (backend 3505, PostgreSQL 56) |
| S118 | Service, hook, page questions, Support view, browser and look tests | 9 | **Done 2026-12-08** (Vitest 1148, Playwright 238) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
1. **Remove** (Platform Administrator Users): a Super Administrator removes a platform account after a question that names the person. The person can no longer sign in and their sessions end at once; the account is kept so the audit trail still names them. The last active Super Administrator cannot be removed; the page says to make another one first.
2. **Reset second factor** (both user lists): after a question, the person is signed out and sent an e-mail link to register a new second factor. If the mail does not go nothing is changed.
3. **Action log:** every removal and reset (with sign-ins, invitations, role changes, unlocks and the rest) is recorded; `GET /admin/v1/platform-audit` reads them for the Super Administrator, newest first with names shortened. There is no screen yet, as designed.
4. **View-only Support:** the list answers with a read-only mark; the page shows the View-only Support note and no action, role list or invite form; every change by Support is refused by the server.

## What running the code found
- The removed account had to be hidden from the read used by sign-in, session check and every service, or a removed account could be enabled again; all reads now treat `removed` as unknown.
- Two Super Administrators removing each other at the same moment could both pass a plain count; the rows are now locked in id order and the PostgreSQL test proves exactly one removal wins.

## Client UAT
See `Docs/runbook/RUN-LOCAL.md` step 25.

## Open points
- **Owner decisions to confirm (suggested):** a removed person's e-mail address stays taken; only platform accounts can be removed (not a tenant Administrator); the action log is for the Super Administrator only and has no screen (TBD-PLT04-01); View-only Support sees the list but the menu item stays Super Administrator only (Appendix B item 8); second-factor reset also works for platform people and tenant Administrators by a Super Administrator; wording of the questions. Earlier list: the dashboard decisions of R58, policy defaults and ranges, checks kept 92 days, CSV limits, TBD-PLT02-01, 03, 05, 06 and 15.
- Not built: a screen for the action log, the role table and notes (US-TEN09-014), the test packs of both epics.
- **Device API:** key check and pipelines (the real picture models and ABC photos); mail provider settings (the SMTP login is still refused with 535).
- Clean-up list: `PasswordService.request_reset`, the unused `SignInService`, the unused `UserService.change_role`.
- Wording `[S]` goes to ABC for confirmation.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3505 passed, 0 skipped, 3 xfailed; Vitest 1148) |
| Regression of this release | Pass (Playwright 238 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; only the named approver may remove or reset, never oneself, a Viewer and Support refused, no session 401, last Super Administrator kept, removed sessions end, names shortened in the log) |
| PostgreSQL 16 run (PA-01) | Pass (56 passed, includes removal, the last-administrator rule under concurrency and the action log) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-08) |

Results: `test-results/regression/2026-12-08_release/` and the sprint folders.
