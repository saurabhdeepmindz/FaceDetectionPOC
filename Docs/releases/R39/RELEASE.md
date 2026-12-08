# Release R39 - Admin application, part 11 (EPIC-LGN-01, EPIC-PLT-01), console shell and a runnable stack

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-07)**.

## Scope
Cut on the owner's instruction "go R39 as you recommend, allow the package". Front end: the QR picture on the set-up page (package `qrcode-generator`, drawn here, no outside call), the console shell (side menu per role, top bar, Sign out) with the landing pages. Back end: the SMTP sender function (CD-12), tenant routes (create, resend invitation) in the composition, refresh and logout routes, reset mail through the sender, an ASGI entry that refuses to start in production with an open setting, the first platform super administrator seed, the run scripts and runbook, and the console-to-API address (`/admin/v1/*` passed to the API so the cookies stay on one site).

| Story | Title | Sprints |
|---|---|---|
| US-LGN01-019 / 021 | QR picture, console shell, landing pages, Sign out | S77 |
| US-LGN01-004 | Refresh and logout routes | S78 |
| US-PLT01-002 / 003 | Tenant routes in the running app, mail sender, invitation mail | S78 |
| US-LGN01-019 | First platform super administrator (seed) | S78 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S77 | QR picture, navigation per role, shell, layout and landing pages, browser and UX specs | 8 | **Done 2026-12-07** (Vitest 428, Playwright 95) |
| S78 | SMTP sender, tenant routes, logout and refresh, reset mail, startup, seed, whole-stack journey, release gate | 10 | **Done 2026-12-07** (backend 2968, Vitest 437, PostgreSQL 36) |

Rule: at most 10 tasks a sprint and 2 sprints a release.

## What running the whole stack found
Nine defects that no test of a single piece could see (listed in `sprints/S78/test-results/summary.md`); the serious ones: an invited account never became active after its password was set (no first administrator could have signed in), create-tenant always answered 409 (the idempotency insert read a row count the driver does not give), a fresh database had no way to create the first super administrator, and a PostgreSQL test dropped the real audit table for the tests after it. All fixed; migration 0017 grants the platform role DELETE on the idempotency keys.

## Client UAT
Ready for a first walk-through on a laptop: `Docs/runbook/RUN-LOCAL.md` starts the database, the API and the console; the seed script makes the first super administrator and prints one set-up address; from there set password, register the app (with the picture), sign in, land on the overview, create a tenant, see the invitation go out (when mail settings are set) and sign out. Pages other than the sign-in family, the tenant creation and the landing pages show "built in a later release".

## Open points
- Mail provider account and settings (`SMTP_*`, `CONSOLE_BASE_URL`): the sender is tested against a fake mail server only. Without them a created tenant is saved and `invitation_sent` is false.
- Reset request and second-factor reset have no route yet (the reset mail function is ready and is called by `PasswordService.request_reset`).
- The cache is in memory in one API process; a Redis-backed store is for the deployment release.
- Sign-in limits are the built-in defaults until the settings page story keeps its own.
- Two error shapes (`code` at the top level on login, code, refresh; `error.code` on the credential and tenant routes); unifying them is a later clean-up.
- Audit entries are written after the commit (a failure there is logged, the action stands).
- Tenant list page and the other console pages (users, usage, settings) are later releases; the menu addresses show the "built in a later release" page.
- Wording `[S]` still goes to ABC for confirmation.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 2968 passed, 0 skipped, 3 xfailed; Vitest 437) |
| Regression of this release | Pass (Playwright 95 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; seed link kept only as a hash, retry-safe idempotency, tenant administrator refused on create tenant, logout needs a live session) |
| PostgreSQL 16 run (PA-01) | Pass (36 passed, includes the whole-stack journey) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-07) |

Results: `test-results/regression/2026-12-07_release/` and the sprint folders.
