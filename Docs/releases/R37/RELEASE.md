# Release R37 - Admin application, part 9 (EPIC-LGN-01), data hardening and the set-password page

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-07)**.

## Scope
This release was cut on the owner's instruction "as you recommend" for the open points of R36. Back end: migration 0016 (tenant onboarding columns, `tenant_limits`, display-number sequence, the four link purposes, and the database grants the earlier migrations lacked), `no-store` on the error replies of `/admin/v1/auth/*`, and set-password in one unit of work. Front end: the link value leaves the address bar, the `/set-password` page file (inside the public shell) and its browser and UX tests.

| Story | Title | Sprints |
|---|---|---|
| PLT-01 migration card (pulled forward from old S111) | Tenant records and limits in the database | S73 |
| US-LGN01-007 / 008 | Link purposes `mfa_reset` and `both` stored; set password all-or-nothing | S73, S74 |
| US-LGN01-018 | Set password page: link check, form or notice, way on | S74 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S73 | Migration 0016, link purposes, no-store on auth errors, PostgreSQL tests | 7 | **Done 2026-12-07** (backend 2918, PostgreSQL 29) |
| S74 | One unit of work, link value util, page file, browser and UX tests, release gate | 8 | **Done 2026-12-07** (backend 2921, Vitest 376, Playwright 78, PostgreSQL 31) |

Rule: at most 10 tasks a sprint and 2 sprints a release.

## Client UAT
Not yet. The routes are not attached to a running app (composition root, first sprint of R38), so a browser cannot yet go from the mailed link to the API.

## Open points
- **Composition root (R38, first sprint).** Pre-sign-in services (set password, link check, onboarding) need a session factory connected as the platform role: the app role cannot `SET ROLE fdapi_platform` (found by the PostgreSQL test).
- The app-registration page (`/set-up-app`, US-LGN01-019 front end) is not built; the set-password page already sends people there. The roadmap cards of the old S73 and S74 move to R38 and later.
- Wording of the invalid-link notice, the reset intro and the rule sentences is suggested (`[S]`) and goes to ABC for confirmation; the text stays meanwhile.
- A role lookup the server cannot answer leaves the page working; the server decides each action.
- The audit entry of a tenant creation and of a password set is written after the commit; a failure there is logged, not undone.
- There is no console shell or tenant list page yet.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 2921 passed, 2 skipped, 3 xfailed; Vitest 376) |
| Regression of this release | Pass (Playwright 78 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; TC-LGN01-018-S01, no-store error test, set-password controls) |
| PostgreSQL 16 run (PA-01) | Pass (31 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-07) |

Results: `test-results/regression/2026-12-07_release/` and the sprint folders.
