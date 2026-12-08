# Release R38 - Admin application, part 10 (EPIC-LGN-01), composition root and the second-factor set-up page

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-07), with the QR picture outstanding**.

## Scope
This release was cut on the owner's instruction "as you recommend" for the open points of R37. Back end: the composition root (`AuthComposition`) that joins the login, code, link-check, set-password, app-registration and `me` routes to real services on PostgreSQL; `PerCallRepositoryService`; `create_app` attaches the routes when a platform database link is set; new setting `platform_database_url`. Front end: `useMfaSetup`, `SecondFactorSetupPage`, `SecondFactorSetupRoute` and the `/set-up-app` page file with browser and UX tests.

| Story | Title | Sprints |
|---|---|---|
| US-LGN01-001 / 008 / 018 | Sign-in and credential routes on a running app; invitation link to signed-in session proven on PostgreSQL 16 | S75 |
| US-LGN01-019 | Second-factor set-up page (without the QR picture) | S76 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S75 | PerCallRepository, AuthComposition, create_app, PostgreSQL journey | 6 | **Done 2026-12-07** (backend 2935, PostgreSQL 35) |
| S76 | Set-up page, route, page file, browser and UX tests, release gate | 8 (7 done) | **Done except Task 3 (QR picture)** (Vitest 400, Playwright 86) |

Rule: at most 10 tasks a sprint and 2 sprints a release.

## Client UAT
Closer but not ready. The whole mailed-link journey now runs on a real app and database in the test (S75), and both pages exist in the browser tests; what a browser run still lacks is a console shell (landing pages after sign-in), the QR picture, the mail sender and a startup script that sets the database link, keys and cache.

## Open points
- **QR picture (owner decision).** The page shows the key to type, in groups of four, and takes a `picture` slot. Drawing the picture needs a QR encoder: either the small npm package `qrcode-generator` (draws locally, no outside call; my install was refused by the permission check, so I did not add it) or an encoder written here (no decoder is available here to prove it scans). Recommendation: the package.
- Mail sender and link base (CD-12): not attached; the tenant and reset-mail routes are not part of the composition yet. A reset request would make the link and deliver nothing.
- The cache is in memory (one process) unless a store is handed in; a Redis-backed store is for the deployment release.
- The sign-in limits are the built-in defaults until the settings page story keeps its own.
- Services that run before sign-in need the platform database link (`PLATFORM_DATABASE_URL`); the app role cannot switch to the platform role.
- The code-step routes answer errors in their own shape (`code` at the top level); the credential routes use the standard error body (`error.code`). Both are handled by their hooks; unifying them is a later clean-up.
- Wording `[S]` still goes to ABC for confirmation.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 2935 passed, 2 skipped, 3 xfailed; Vitest 400) |
| Regression of this release | Pass (Playwright 86 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; TC-LGN01-019-S01, the same-link-twice journey test) |
| PostgreSQL 16 run (PA-01) | Pass (35 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-07), QR picture outstanding |

Results: `test-results/regression/2026-12-07_release/` and the sprint folders.
