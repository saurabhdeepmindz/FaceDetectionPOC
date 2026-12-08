# Tasks R48 / S95 - Sites and groups (back end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Cut by the owner's instruction "go R48 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S94 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 — baseline = R47 gate (backend 3129 / Vitest 756 / Playwright 144 + 2 known + 1 skipped / PostgreSQL 37)

- [x] Task 2: Table `sites` (migration 0020) with row-level security; the model (P0)  [US-TEN04-001, US-TEN04-002]
  - Tests first: PostgreSQL gate
  - Files: `migrations/versions/0020_sites_and_groups.py`, `libs/sites/models/site_model.py`
  - Acceptance: applies and reverses on PostgreSQL 16; SELECT, INSERT, UPDATE only (an entry is deactivated, never deleted); one name key and one identifier per tenant.
  - Completed: 2026-12-08 — table, constraints, RLS, grants

- [x] Task 3: Repository: list with employee counts, count, find, find by name key, insert, rename, change state (PostgreSQL and memory versions) (P0)  [US-TEN04-001]
  - Tests first: `apps/admin_api/routers/sites/test_sites_router.py`
  - Files: `libs/sites/repositories/site/*`
  - Acceptance: tests pass; the counts come from one grouped read; a raced duplicate name is a 409.
  - Completed: 2026-12-08 — contract, database, fakes

- [x] Task 4: Console service: list (Administrator or Viewer), add, rename, deactivate and activate (Administrator only) (P0)  [US-TEN04-001 to 004]
  - Tests first: same
  - Files: `libs/sites/services/site_console_service.py`
  - Acceptance: tests pass; names 3 to 60 plain characters; unique ignoring case and spaces; at most 100 entries; allowed transitions only; one 403 for another tenant's entry and an unknown one.
  - Completed: 2026-12-08 — `SiteConsoleService`

- [x] Task 5: Schemas: add takes a name; change takes exactly one of a name or a state (P0)  [US-TEN04-002 to 004]
  - Tests first: same
  - Files: `apps/admin_api/schemas/sites/site_schema.py`
  - Acceptance: tests pass; any other field is refused.
  - Completed: 2026-12-08 — two strict models

- [x] Task 6: Routes: `GET /admin/v1/sites` (state filter), `POST /admin/v1/sites` (201, Idempotency-Key), `PATCH /admin/v1/sites/{site_id}` (P0)  [US-TEN04-001 to 004]
  - Tests first: same (43 route tests)
  - Files: `apps/admin_api/routers/sites/sites_router.py`
  - Acceptance: tests pass; nothing cached; the identifier shape is checked before any lookup; the same key and body twice give the first answer.
  - Completed: 2026-12-08 — three routes

- [x] Task 7: Composition: build the sites routes on the platform pool (P0)  [US-TEN04-001]
  - Tests first: `test_admin_api_main`
  - Files: `sites_composition.py`, `main.py`
  - Acceptance: tests pass; every change writes an audit entry naming the tenant and the entry.
  - Completed: 2026-12-08 — `SitesComposition`

- [x] Task 8: Whole-stack journey on PostgreSQL 16: add (and repeat with the same key), list with an employee count, duplicate, rename, deactivate, activate, platform refused, audit (P0)  [PA-01]
  - Tests first: `tests/postgres/test_recovery_on_postgres.py`
  - Files: same
  - Acceptance: passes on PostgreSQL 16.
  - Completed: 2026-12-08 — passes (37)

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S95; write `test-results/summary.md` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 — closing: backend 3172 passed / 0 skipped / 3 xfailed; PostgreSQL 37

- [x] Task 10: Change list, runbook and release note for the back-end half (P1)  [none]
  - Tests first: none
  - Files: `LLD-CHANGE-LIST-R1-S01.md`, `RUN-LOCAL.md`
  - Acceptance: every change since the LLD is on the list.
  - Completed: 2026-12-08 — items 154 to 156
