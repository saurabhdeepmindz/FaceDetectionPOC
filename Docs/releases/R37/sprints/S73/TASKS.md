# Tasks R37 / S73 - Data and security hardening (migration, link purposes, no-store on auth errors)

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-07)**; `/dev` takes the first open task. This release was cut by the owner's instruction "as you recommend" (the open points of R36), not from the frozen roadmap; the roadmap cards of S73 and S74 move to R38 and later.

- [x] Task 1: Baseline: run every test of S01 to S72 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Completed: 2026-12-07 — baseline copied from S72 closing (2894 / 360 / 69)
- [x] Task 2: Migration 0016: tenant onboarding columns, tenant_limits, widened link purposes (P0)  [PLT-01 migration card, pulled forward from S111]
  - Tests first: `tests/migrations/test_tenant_onboarding_migration.py`: up, down, up on an empty database; every table equals its model; the short code is unique in any letter case; display_no unique; the link purposes `mfa_reset` and `both` are accepted and others refused.
  - Files: `backend/migrations/versions/0016_tenant_onboarding.py` : New (tenants columns short_code, display_no, delivery_type, region, primary_contact, offboarded_at, usage_retain_until; unique index on lower(short_code); unique display_no; table tenant_limits with row-level security and grants; the check constraint of invitation_links widened)
  - Acceptance: the migration test passes on SQLite and on PostgreSQL 16; downgrade removes everything it added.
  - Completed: 2026-12-07 — migration 0016 with up/down/up and parity tests
- [x] Task 3: Link purposes in the model and the link service (P0)  [ST-LGN01-007-BE-08 (follow-up of the reuse note of R35)]
  - Tests first: `libs/accounts/models/test_invitation_link_model.py` and `libs/accounts/services/test_invitation_link_service.py`: a link of purpose mfa_reset or both can be issued and read; a purpose outside the four is refused.
  - Files: `backend/libs/accounts/models/invitation_link_model.py`, `backend/libs/accounts/services/invitation_link_service.py`, `backend/tests/api/credential_kit.py` (uses the real issue for every purpose)
  - Acceptance: tests pass; the credential kit no longer puts links in the store by hand.
  - Completed: 2026-12-07 — purposes mfa_reset and both in model, check constraint and service tests
- [x] Task 4: No-store on the error replies of the auth routes (P0)  [ST-LGN01-008-BE-09 (follow-up)]
  - Tests first: `apps/admin_api/presenters/test_error_presenter.py` and a security case in `tests/security/test_set_password_controls.py`: an error reply of a path under `/admin/v1/auth/` has Cache-Control no-store and Pragma no-cache; other paths are unchanged.
  - Files: `backend/apps/admin_api/presenters/error_presenter.py`
  - Acceptance: tests pass; the 410, 422, 400, 401 and 429 replies of the set-password and app routes carry the headers.
  - Completed: 2026-12-07 — no-store and Pragma no-cache on auth error replies; two tests
- [x] Task 5: PostgreSQL gate: tenant creation records and link purposes (P0)  [PA-01]
  - Tests first: `tests/postgres/test_tenant_onboarding_on_postgres.py`: the tenant and its limits are written by the platform role through the repositories; a second short code in another letter case is refused; display numbers do not repeat; the application role cannot read another tenant's limits; links of the four purposes are stored and found by hash.
  - Files: `backend/tests/postgres/test_tenant_onboarding_on_postgres.py` : New
  - Acceptance: the PostgreSQL 16 gate passes.
  - Completed: 2026-12-07 — 6 PG tests; gate 29 passed
- [x] Task 6: Show the new migration in the structure and parity checks (P0)  [none]
  - Tests first: the existing structure and parity tests list revision 0016
  - Files: `backend/tests/migrations/test_tenant_onboarding_migration.py` (chain and parity)
  - Acceptance: tests pass.
  - Completed: 2026-12-07 — chain and parity tests cover revision 0016; structure check passes
- [x] Task 7: Regression and close of the sprint: re-run every test of S01 to S73, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
  - Completed: 2026-12-07 — closing 2918 passed; gates pass; summary.md written