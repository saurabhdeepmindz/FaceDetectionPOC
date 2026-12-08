# Release R36 - Admin application, part 8 (EPIC-LGN-01), set password, app registration and the role lookup

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-07)**.

## Scope
Back end: the set-password step (`POST /admin/v1/auth/password/set`), the authenticator-app registration (`POST /admin/v1/auth/mfa/setup` and `/mfa/register`), the no-store marker, the sealed app secret, `PasswordRejectedException` in use, and the letter-and-digit password rule. Front end: the form check, the link-check and set-password hooks, the Set your password page, the rule line and the invalid-link notice (US-LGN01-018), and the role lookup after a page load (CD-15) used by the Create Tenant route.

| Story | Title | Sprints |
|---|---|---|
| US-LGN01-008 | Person sets a new password from an invitation or an approved reset | S71 |
| US-LGN01-009 | Person registers the authenticator app and the first code signs them in | S71, S72 |
| US-LGN01-018 | Set password page and its parts (page file, service call, browser tests come next) | S72 |
| US-LGN01-021 | Role lookup after a page load (CD-15, console half) | S71 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S71 | LGN01-008 and 009 back end, role lookup | 10 | **Done 2026-12-07** (backend 2894, Vitest 305, Playwright 69) |
| S72 | LGN01-009 API tests, LGN01-018 parts | 10 | **Done 2026-12-07** (Vitest 360, Playwright 69) |

Rule: at most 10 tasks a sprint and 2 sprints a release.

## Client UAT
Not yet: the `/set-password` page file, the browser tests of the story and the composition root that attaches the routes to a running app are still to come.

## Open points
- The password and app steps store in separate calls (no single unit of work); a failure between them would need a new link (the card asks for one unit of work).
- The error replies of the set-password route do not carry no-store (the shared error presenter); the success replies do.
- `mfa_reset` and `both` links cannot be stored until a migration widens the check constraint of `invitation_links` (the tests put them in the in-memory store directly).
- Wording of the invalid-link notice, the reset intro and the rule sentences is suggested and to be confirmed.
- The reset flow's use of the link and the app after a reset is built only as far as the flow value; the reset request and approval stories come later.
- A lookup that the server cannot answer leaves the page working (the server still decides each action).

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 2894 passed, 2 skipped, 3 xfailed; Vitest 360) |
| Regression of this release | Pass (Playwright 69 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; TC-LGN01-008-S01, S02, S03 and TC-LGN01-009-S01 pass) |
| PostgreSQL 16 run (PA-01) | Pass (23 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-07) |
