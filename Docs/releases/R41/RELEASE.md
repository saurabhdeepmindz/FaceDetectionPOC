# Release R41 - Admin application, part 13 (EPIC-LGN-01, EPIC-PLT-01), the first user pages: Reset Requests and Tenant List

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-08)**.

## Scope
Cut on the owner's instruction "go R41 as you recommend". After R40 an approver had to approve a reset by calling a route by hand, and the tenant list menu item opened a "built in a later release" page. This release builds two pages. Back end: the approver's list of open reset requests (cut by rule L-D3 on the server) and the tenant list with a search, a status filter and a page. Front end: the Reset Requests page (with the Approve button) and the Tenant List and Status page, both behind the console menu.

| Story | Title | Sprints |
|---|---|---|
| US-LGN01-011 | Named approver sees the open requests and approves one | S81, S82 |
| US-PLT01-007 | Platform roles see the tenant list, search it and filter by status | S81, S82 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S81 | Repository list, list service, two list routes, composition, whole-stack journey | 10 | **Done 2026-12-08** (backend 3059, PostgreSQL 37) |
| S82 | Approvals feature, tenant list feature, browser and look-and-layout tests, gates, release gate | 10 | **Done 2026-12-08** (Vitest 536, Playwright 115) |

Rule: at most 10 tasks a sprint and 2 sprints a release.

## What the pages do
1. **Reset Requests** (menu item for a Platform Super Administrator and a Tenant Administrator; not for support or a viewer). A table of who is waiting: person, role, what to reset (password, app or both), when asked, when it runs out, a Locked mark and an Approve button. Each click sends one call with its own key; a second click while it runs does nothing; each row shows its own outcome (approved, already decided, not found, mail not set up, not allowed). The server decides again on every approval.
2. **Tenant List and Status** (Platform Super Administrator and support). Search by name or short code, filter by status, 25 to a page, Tenant / Code (TEN-nnn) / Delivery / Status. Only a Super Administrator sees Create tenant; support sees a view-only note. An empty answer shows "No tenants found" with Clear filter.

## What running the code found
- The tenant list route was first written with `search` and `page`; the front-end client already used `q` and `offset`. The route was aligned to the client.
- The first menu draft let support see Reset Requests, because support shares the platform page list. A separate support list now keeps it out (the server list and the test mirror agree).

## Client UAT
Ready for a walk-through (see `Docs/runbook/RUN-LOCAL.md` step 8): ask for a reset on the sign-in page, sign in as the approver, open Reset Requests and press Approve; open the mailed link. Open Tenant List and Status as a Super Administrator and as support.

## Open points
- The unlock action for a locked account (the Locked mark is shown; the unlock is still a command on the host) and the deadlock when the only Super Administrator is locked (TBD-LGN01-08).
- Mail provider account and settings (`SMTP_*`, `CONSOLE_BASE_URL`): without them an approval answers 503 and the request stays open.
- Changing a tenant's state (suspend, offboard), the Limits page, the user lists and usage pages: later releases. The Last activity column of the tenant list is left out until there is data.
- `PasswordService.request_reset` (earlier sprint) issues a link with no approver; nothing calls it; remove it in a clean-up.
- The cache is in memory in one API process; a Redis-backed store is for the deployment release.
- Two error shapes (`code` at the top level on login, code, refresh; `error.code` on the credential and tenant routes).
- Audit entries are written after the commit (a failure there is logged, the action stands).
- Wording `[S]` still goes to ABC for confirmation, including the new page texts.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3059 passed, 0 skipped, 3 xfailed; Vitest 536) |
| Regression of this release | Pass (Playwright 115 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; list cut by rule L-D3, no address or link in the list, support and viewers see no requests, tenant roles refused the tenant list, bad filters 400, names shown as text) |
| PostgreSQL 16 run (PA-01) | Pass (37 passed, includes the approver's list and the tenant list) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-08) |

Results: `test-results/regression/2026-12-08_release/` and the sprint folders.
