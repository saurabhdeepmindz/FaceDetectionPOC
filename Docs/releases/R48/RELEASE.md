# Release R48 - Admin application, part 20 (EPIC-TEN-04): Sites and groups

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-08)**.

## Scope
Cut on the owner's instruction "go R48 as you recommend": the first step of the customer-visible flow (sites and groups, then employees, then photos). The server had no list of groups; a group was only a text on an employee.

| Story | Title | Sprints |
|---|---|---|
| US-TEN04-001, 006 | Read the sites and groups (Administrator or Viewer) | S95, S96 |
| US-TEN04-002, 007 | Add a site or group | S95, S96 |
| US-TEN04-003, 008 | Rename | S95, S96 |
| US-TEN04-004, 009 | Deactivate and activate | S95, S96 |
| US-TEN04-010 | A viewer reads with no change action | S96 |
| US-TEN04-005, 011 | A check names an active group; forms offer active groups | **not in this release** (device API and employee list) |
| US-TEN04-012 | Test pack: roles and tenant separation | covered by the route tests, the journey and the page tests |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S95 | Table and migration 0020, repository, console service, schemas, three routes, composition, journey | 10 | **Done 2026-12-08** (backend 3172, PostgreSQL 37) |
| S96 | Readers, service, hook, page and route, page file and menu, browser tests, gates | 9 | **Done 2026-12-08** (Vitest 828, Playwright 152) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
1. **Sites and Groups** in the menu (for the tenant administrator and the viewer) lists name, group ID (the identifier terminals send), number of employees and state.
2. The administrator **adds** an entry (name 3 to 60 characters, unique ignoring capitals and spaces, at most 100 entries). The server makes the group ID; it never changes.
3. **Rename** changes only the name; employees, records and the group ID stay.
4. **Deactivate** and **Activate** change only the state; employees and face data are kept and the count does not change. The page warns when the last active group is deactivated.
5. A viewer sees the table with no form and no button; a platform person is refused everywhere; another tenant's entry gives the same refusal as an unknown one.
6. Every change is audited with the tenant and the entry; add needs an Idempotency-Key.

## What running the code found
- The group list is new on the server; existing group ids on employees have no entry. How they are adopted is decided with the employee list (R49 or later).
- The 409 reason travels in the hint (`duplicate_name`, `too_many`, `invalid_transition`).

## Client UAT
See `Docs/runbook/RUN-LOCAL.md` step 14: add two groups, try the same name in other capitals, rename one, deactivate it and activate it again, then sign in as a viewer and check the list is read-only.

## Open points
- A check that names a deactivated group is not yet refused (US-TEN04-005), and the employee form does not yet offer only active groups (US-TEN04-011): they come with the device API and employee list releases, with the state cache (B-09).
- Mail provider settings (`SMTP_*`, `CONSOLE_BASE_URL`): Deepmindz IT will supply them; until set, every invite, send again and approval answers 503.
- Removal of an account that has signed in, and the action log of platform administrators.
- Inviting a further tenant Administrator from the platform side.
- The tenant state is read from the database on every request of a tenant person; a short cache is possible if load shows the need.
- Clean-up list: `PasswordService.request_reset`, the unused `SignInService`, the unused `UserService.change_role`.
- The limits are stored; reading them into the limiter and the monthly counter is the platform settings release.
- The cache is in memory in one API process; two error shapes; the audit is written on its own session: if the audit write fails, the entry is not saved (tested), but a failure after the audit write could leave an audit entry for a change that was not saved.
- Wording `[S]` of the new page and the name rules (B-08) still go to ABC for confirmation.
- Next in the suggested order: the employee list (EPIC-TEN-02), then photo upload (EPIC-TEN-03). The remaining work is in `Docs/releases/planned/REMAINING-WORK-2026-12-08.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3172 passed, 0 skipped, 3 xfailed; Vitest 828) |
| Regression of this release | Pass (Playwright 152 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; tenant from the session, viewer read only, platform refused, same 403 for another tenant's entry, names as text, row-level security on the table) |
| PostgreSQL 16 run (PA-01) | Pass (37 passed, includes add, list with count, rename, deactivate, activate, audit) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-08) |

Results: `test-results/regression/2026-12-08_release/` and the sprint folders.
