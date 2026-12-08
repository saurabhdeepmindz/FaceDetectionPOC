# Release R35 - Admin application, part 7 (EPIC-PLT-01, EPIC-LGN-01), result page tests and the link check

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-07)**.

## Scope
Browser and UX tests of the Tenant created page (closes US-PLT01-011); the link check of invitation and reset links (US-LGN01-007): request schema, link purposes and states, the invalid-link error, the flow value held in the cache, the check service and route; the password rules for the set-password step (US-LGN01-008 foundations). Decisions applied: CD-14 (short code 2 to 8) and CD-15 (role looked up after every page load; the back end route `GET /admin/v1/auth/me` is built in S69, the console half is planned for R36 S71).

| Story | Title | Sprints |
|---|---|---|
| US-PLT01-011 | Result page tests (closes the story) | S69 |
| US-LGN01-007 | Invitation and reset links are created, checked and used once | S69, S70 |
| US-LGN01-008 | Set password: rules and refusal | S70 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S69 | PLT01-011 tests, LGN01-007 foundations, who-am-I route | 10 | **Done 2026-12-07** (backend 2797, Vitest 290, Playwright 66) |
| S70 | flow value, link check service and route, password schema | 10 | **Done 2026-12-07** (backend 2841) |

Rule: at most 10 tasks a sprint and 2 sprints a release.

## Open points
- The existing invitation_links table is reused (no second link table); its check constraint allows only invitation and reset, so the new purposes mfa_reset and both need a migration.
- Routes are not yet attached to a running app; no console shell or tenant list page.
- Mail sender is the placeholder of CD-12.
- Console half of CD-15 planned for R36 S71.
- The password policy still answers 400 INVALID_REQUEST; PASSWORD_REJECTED (422) is used when the set-password route is built.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 2841 passed, 2 skipped, 3 xfailed; Vitest 290) |
| Regression of this release | Pass (Playwright 66 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; TC-LGN01-007-S01, TC-LGN01-008-S03 pass) |
| PostgreSQL 16 run (PA-01) | Pass (23 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-07) |
