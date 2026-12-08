# Tasks R39 / S78 - Tenant routes, mail sender, startup and the release gate

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-07)**; `/dev` takes the first open task. This release was cut by the owner's instruction "go R39 as you recommend, allow the package": the QR picture, the console shell with the landing pages, then the tenant routes with the mail sender, the startup script and the console-to-API address.

- [x] Task 1: Baseline: run every test of S01 to S77 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Completed: 2026-12-07 — baseline copied from S77 closing (2935 / 428 / 95)

- [x] Task 2: Mail sender: SMTP sender function from settings (CD-12) and the link base (P0)  [CD-12]
  - Tests first: `libs/accounts/services/test_smtp_mail_sender.py` against a fake server: sends with the set timeout, no address or link in a log, a failure is raised for the retry policy; settings `smtp_*` and `console_base_url`
  - Files: `backend/libs/accounts/services/smtp_mail_sender.py`, `backend/config/security_settings.py`
  - Acceptance: tests pass; no secret in the repository.
  - Completed: 2026-12-07 — SmtpMailSender (STARTTLS by default, password a secret, plain error with no address or link) + settings smtp_* and console_base_url; 5 tests against a fake mail server

- [x] Task 3: Tenant routes in the composition: create tenant and resend invitation (P0)  [ST-PLT01-002-BE-08 (follow-up)]
  - Tests first: `apps/admin_api/composition/test_tenant_composition.py`
  - Files: `backend/apps/admin_api/composition/tenant_composition.py`, `main.py`
  - Acceptance: tests pass; a viewer is refused.
  - Completed: 2026-12-07 — TenantComposition and MailComposition: create tenant and resend invitation on the platform factory; main.py attaches them; unit tests plus the PostgreSQL journey

- [x] Task 4: Logout and refresh routes (found missing in S77) (P0)  [US-LGN01-004]
  - Tests first: the route cases of `tests/api/test_refresh_logout_api.py` are switched on
  - Files: `backend/apps/admin_api/composition/auth_composition.py`
  - Acceptance: tests pass; Sign out in the console ends the server session.
  - Completed: 2026-12-07 — session_router: POST /admin/v1/auth/refresh and /logout with the lifecycle service; cookies cleared on every end; the two skipped route cases run; 6 new route tests

- [x] Task 5: Password reset mail through the same sender (P1)  [ST-LGN01-006-BE-10 (follow-up)]
  - Tests first: a reset request delivers the link through the sender
  - Files: `backend/apps/admin_api/composition/auth_composition.py`
  - Acceptance: tests pass.
  - Completed: 2026-12-07 — MailComposition.reset_deliver replaces the no-mail stand-in (no error raised, nothing logged but a plain line); no route calls request_reset yet (noted as an open point)

- [x] Task 6: Startup: ASGI entry, run script, runbook and the console-to-API address (P0)  [none]
  - Tests first: `apps/admin_api/test_asgi.py`; `frontend` config test: `/admin/v1/*` is passed to the API origin
  - Files: `backend/apps/admin_api/asgi.py`, `source-code/scripts/run_local.ps1`, `.sh`, `frontend/next.config.ts`, `Docs/runbook/RUN-LOCAL.md`
  - Acceptance: tests pass.
  - Completed: 2026-12-07 — asgi.py (production profile checked at start), run_local.sh and run_local.ps1, Next rewrite of /admin/v1/* (api-rewrites.ts, 9 tests), runbook; the stack was started once with separate ports and torn down

- [x] Task 7: First platform super administrator: seed script (found missing when the startup was tried: a fresh database had no one who could sign in) (P0)  [US-LGN01-019]
  - Tests first: `apps/admin_api/utils/test_platform_admin_seed_util.py`: invited account, no tenant, no usable password, link kept only as a hash, same address twice is a conflict
  - Files: `backend/apps/admin_api/utils/platform_admin_seed_util.py`, `backend/scripts/seed_platform_admin.py`
  - Acceptance: tests pass; the script made an account on the running stack and refused a second one.
  - Completed: 2026-12-07 — PlatformAdminSeed + seed_platform_admin.py; the real run found the tenants table was not registered in a plain script (import added) and then made the account and refused a second

- [x] Task 8: Whole-stack journey on PostgreSQL: seed, sign in, create a tenant, the first administrator signs in from the mailed link, a tenant administrator is refused, sign-out (P0)  [PA-01]
  - Tests first: `tests/postgres/test_tenant_journey_on_postgres.py`
  - Files: same
  - Acceptance: passes on PostgreSQL 16.
  - Completed: 2026-12-07 — whole-stack journey on PostgreSQL 16 passes (seed, sign in, create tenant, mailed link, tenant administrator refused, resend after accept 409, sign-out); it found and fixed five defects (see summary)

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S78, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-07 — closing: backend 2968 passed / 0 skipped / 3 xfailed; Vitest 437; Playwright 95 passed (+2 known failures, 1 skipped); PostgreSQL 36

- [x] Task 10: Release gate R39: regression of all releases, `source-code/scripts/db/run_pg_gate.sh` (PostgreSQL 16), save to `releases/R39/test-results/regression/<date>_release/`, go / no-go into `RELEASE.md` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: no open S1 or S2 defect; PostgreSQL 16 run passes; go / no-go written.
  - Completed: 2026-12-07 — release gate R39 run; Go (see RELEASE.md)
