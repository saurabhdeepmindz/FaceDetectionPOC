# Release R40 - Admin application, part 12 (EPIC-LGN-01), recovery: ask for a reset and approve it

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-08)**.

## Scope
Cut on the owner's instruction "go R40 as you recommend". Until now a person who forgot the password or lost the phone had no way back in: the Forgot password link opened a missing page and no route took a request. This release builds the administrator-approved reset of the sign-in epic. Back end: the reset request route (public, limited, the same answer for every username), the approval route (rule L-D3 checked on the server, safe to repeat), the table `reset_requests` (migration 0018), the mail of the approved reset. Front end: the forgot-password page and the I cannot use my app link.

| Story | Title | Sprints |
|---|---|---|
| US-LGN01-010 | Person asks for an administrator-approved reset of the password or the app | S79 |
| US-LGN01-011 | Named approver approves a reset and the one-time link is sent | S79 |
| US-LGN01-012 | Invitation and reset e-mails go only to the address on the account | S79 |
| US-LGN01-020 | Person asks for a password or app reset on the forgot-password page | S80 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S79 | Kinds and rule L-D3, table and repository, request and approval services, the two routes, mail, whole-stack recovery journey | 10 | **Done 2026-12-08** (backend 3034, PostgreSQL 37) |
| S80 | Form check, hook, page, route and page file, browser and look-and-layout tests, gates, release gate | 10 | **Done 2026-12-08** (Vitest 464, Playwright 104) |

Rule: at most 10 tasks a sprint and 2 sprints a release.

## How the recovery works
1. The person opens Forgot password (or I cannot use my app on the code step), enters the username and chooses what to reset: password, app or both. The page says the approver was asked, in the same words for every username. Nothing is sent to the person.
2. The server records a pending request (a newer one for the same person replaces the older; a locked person may ask, a reset does not unlock; five asks a minute from one source, then 429).
3. The named approver approves (rule L-D3: a same-tenant Administrator for a viewer; a Platform Super Administrator for a tenant Administrator or another platform user; nobody for themselves). Anyone else gets 403 and the refusal is audited. The approval, the one-time link and the mail are one unit of work: if the mail does not go the request stays open (503).
4. The link goes to the address on the account, sets the new password and registers the new app; the old password and the old app stop working; the link cannot be used twice.

## What running the whole stack found
One defect no test of a single piece could see (details in `sprints/S79/test-results/summary.md`): an app-reset or combined-reset link was never used up, so it could be opened again after the reset was done. Fixed (`MfaEnrolmentService.register` uses it up; the PostgreSQL recovery journey checks the second use is refused).

## Client UAT
Ready for a walk-through on a laptop with mail set (see `Docs/runbook/RUN-LOCAL.md` step 8): ask for a reset on the sign-in page; approve it by calling `POST /admin/v1/auth/reset-requests/{request_id}/approve` (the approver's list and Approve button are a later release); open the mailed link, set the password and register the app; sign in. Without mail the approval answers 503 and the request stays open.

## Open points
- The approver's list of open requests and its Approve button (user pages of a later release): an approval is made by calling the route until then.
- Mail provider account and settings (`SMTP_*`, `CONSOLE_BASE_URL`): the sender is tested against a fake mail server only; without them no approval can complete.
- The deadlock when the only Super Administrator is locked (TBD-LGN01-08) is still open; the unlock itself is still a command on the host.
- `PasswordService.request_reset` (earlier sprint) issues a link with no approver; nothing calls it; remove it in a clean-up.
- The cache is in memory in one API process; a Redis-backed store is for the deployment release.
- Sign-in limits are the built-in defaults until the settings page story keeps its own.
- Two error shapes (`code` at the top level on login, code, refresh; `error.code` on the credential and tenant routes).
- Audit entries are written after the commit (a failure there is logged, the action stands).
- Tenant list page and the other console pages (users, usage, settings) are later releases.
- Wording `[S]` still goes to ABC for confirmation, including the new choice (password, app, both) and the confirmation text of the forgot-password page.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3034 passed, 0 skipped, 3 xfailed; Vitest 464) |
| Regression of this release | Pass (Playwright 104 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; no self-service link, only the named approver, refusal audited, double send one link, same answer for every username, limit, link used once) |
| PostgreSQL 16 run (PA-01) | Pass (37 passed, includes the recovery journey) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-08) |

Results: `test-results/regression/2026-12-08_release/` and the sprint folders.
