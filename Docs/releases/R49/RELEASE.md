# Release R49 - Admin application, part 21 (EPIC-TEN-02): Employee list

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-08)**.

## Scope
Cut on the owner's instruction "go R49 as you recommend": the second step of the customer-visible flow (sites and groups, then employees, then photos). The employee tables already existed for the device API; the console had no way to see or manage the people.

| Story | Title | Sprints |
|---|---|---|
| US-TEN02-001, 005 | List, search, filter, sort and page the employees (Administrator or Viewer) | S97, S98 |
| US-TEN02-002, 006 | Edit name, group and custom details | S97, S98 |
| US-TEN02-003, 007 | Deactivate and reactivate | S97, S98 |
| US-TEN02-009 | A viewer reads the list with no change action | S98 |
| US-TEN02-012 | Test pack: roles and tenant separation | covered by the route tests, the journey and the page tests |
| US-TEN02-004, 008, 011 | Start the removal of face data | **not in this release** (EPIC-API-07) |
| US-TEN02-010 | Recognition skips a deactivated person | hand-off to EPIC-API-02: the state is written here |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S97 | Repository, console service, schemas, three routes, composition, journey | 10 | **Done 2026-12-08** (backend 3212, PostgreSQL 37) |
| S98 | Readers, service, hook, page and route, page file, browser tests, gates | 9 | **Done 2026-12-08** (Vitest 904, Playwright 161) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
1. **Employee List** (menu: tenant administrator and viewer) shows employee ID, name, group, whether face data exists, and state. It never shows a face template, image or vector.
2. **Search** by employee ID, name or group name; filter by state or group; sort by ID or name; **Show more** for the next page (50 at a time).
3. The administrator **edits** name, group and custom details in the row. The group must be an active group of the tenant (a person may keep the group they already have). Face data is not touched. If someone else changed the person since the list was read, the save is refused with a message to search again.
4. **Deactivate** and **Activate** change only the state; the face data and records are kept.
5. A viewer sees the list with no Action column; a platform person is refused everywhere; another tenant's person gives the same answer as an unknown one.
6. Every change is audited (who, which person, which fields; no name or detail is written to the audit).

## What running the code found
- The employee ID is unique only inside a group, so the page and the routes name a person by the internal id.
- A group from a terminal that has no entry in Sites and Groups shows as "Not in a listed group"; that person can still be edited and keeps the group. Adopting those ids is the open point carried from R48.

## Client UAT
See `Docs/runbook/RUN-LOCAL.md` step 15: search by part of a name and by a group, edit a person's name and group, deactivate and activate, then sign in as a viewer and check the list is read-only.

## Open points
- Removing a person's face data (US-TEN02-004, 008, 011) comes with the privacy release (EPIC-API-07): it needs the deletion record and the retention rule.
- Recognition reading the deactivated state (US-TEN02-010) and a check refused for a deactivated group (US-TEN04-005) come with the device API releases.
- Existing group ids from terminals have no entry in Sites and Groups (see R48).
- Mail provider settings (`SMTP_*`, `CONSOLE_BASE_URL`): Deepmindz IT will supply them; until set, every invite, send again and approval answers 503.
- Removal of an account that has signed in, and the action log of platform administrators.
- Inviting a further tenant Administrator from the platform side.
- The tenant state is read from the database on every request of a tenant person; a short cache is possible if load shows the need.
- Clean-up list: `PasswordService.request_reset`, the unused `SignInService`, the unused `UserService.change_role`.
- The limits are stored; reading them into the limiter and the monthly counter is the platform settings release.
- The cache is in memory in one API process; two error shapes; the audit is written on its own session (a failed audit write stops the change, tested; a failure after the audit write could leave an audit entry for a change that was not saved).
- Wording `[S]` of the new page, the limits (page size, 500 characters of details) still go to ABC for confirmation.
- Next in the suggested order: photo upload (EPIC-TEN-03). The remaining work is in `Docs/releases/planned/REMAINING-WORK-2026-12-08.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3212 passed, 0 skipped, 3 xfailed; Vitest 904) |
| Regression of this release | Pass (Playwright 161 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; tenant from the session, viewer read only, platform refused, same 404 for another tenant's person, no face data in any reply, names as text, typed wildcards escaped, audit without personal data) |
| PostgreSQL 16 run (PA-01) | Pass (37 passed, includes list, search, edit, stale save, deactivate, reactivate, audit) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-08) |

Results: `test-results/regression/2026-12-08_release/` and the sprint folders.
