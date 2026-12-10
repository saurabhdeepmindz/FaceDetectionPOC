# Tasks R62 / S123 - Tenant parameters with approval, rules and storage

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Cut by the owner's instruction "go R62 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S122; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 - baseline = R61 gate (backend 3536 / Vitest 1156 / Playwright 246 + 2 known + 1 skipped / PostgreSQL 58)

- [x] Task 2: Tables `parameter_requests` and `parameter_values` with row-level security and grants (migration 0027) (P0)  [US-PLT05-001, 008]
  - Tests first: `test_parameters_on_postgres.py`
  - Files: `0027_tenant_parameters.py`
  - Acceptance: the tenant role cannot write a value or delete a request.
  - Completed: 2026-12-08 - one waiting request per tenant and parameter (partial unique index)

- [x] Task 3: Parameter catalogue: three tenant-adjustable parameters with default, range and safe direction; value check (P0)  [US-PLT05-001, 002]
  - Tests first: `test_parameter_services.py`
  - Files: `parameter_catalogue_policy.py`
  - Acceptance: type, range and unsafe values refused.
  - Completed: 2026-12-08 - check retention, dashboard default days, export row limit

- [x] Task 4: Tenant Administrator asks for a change with a reason; withdraw; view with the effective value (P0)  [US-PLT05-003, 004, 005]
  - Tests first: `test_parameter_services.py`, `test_parameters_router.py`
  - Files: `parameter_request_service.py`, `parameters_router.py`
  - Acceptance: one waiting request per parameter, 30 asks an hour a person.
  - Completed: 2026-12-08 - ask, withdraw, view

- [x] Task 5: Platform administrator approves or rejects; only a Super Administrator decides, Support reads; two decisions at once give one winner (P0)  [US-PLT05-006, 007]
  - Tests first: same, and the race test on PostgreSQL
  - Files: `parameter_decision_service.py`
  - Acceptance: the second decision is 409.
  - Completed: 2026-12-08 - approve, reject, queue

- [x] Task 6: Direct platform change with a reason; expiry of requests waiting 14 days (P0)  [US-PLT05-010, 011]
  - Tests first: `test_parameter_services.py`, PostgreSQL
  - Files: `parameter_decision_service.py`
  - Acceptance: a waiting request is closed by a direct change; expiry is audited.
  - Completed: 2026-12-08 - `set_direct`, `expire_waiting`

- [x] Task 7: Audit of every step (who, old and new value, reason, time) and the history with filters and CSV export (P0)  [US-PLT05-008, 009]
  - Tests first: `test_parameter_services.py`, `test_parameters_router.py`
  - Files: `parameter_history_service.py`
  - Acceptance: the tenant sees only its own history; a CSV cell cannot start a formula.
  - Completed: 2026-12-08 - history route, 20 exports a minute

- [x] Task 8: The effective value is read by the dashboard window and the audit-log export cap (P0)  [US-PLT05-012]
  - Tests first: `test_parameter_services.py`, existing dashboard and log tests
  - Files: `parameter_reader_service.py`, `dashboard_service.py`, `check_log_query_service.py`
  - Acceptance: an approved value takes effect at once; nothing set means the default.
  - Completed: 2026-12-08 - two consumers wired

- [x] Task 9: PostgreSQL fix: the state comparison in the insert needs an explicit type; library placed in a layer (P0)  [none]
  - Tests first: PostgreSQL gate
  - Files: `database.py`, `structure.config.json`
  - Acceptance: gate passes.
  - Completed: 2026-12-08 - `CAST(:s AS varchar)`; `parameters` in the third layer

- [x] Task 10: Gates, regression and close of the sprint; change list (P0)  [none]
  - Tests first: none
  - Files: `LLD-CHANGE-LIST-R1-S01.md`
  - Acceptance: all gates pass; no test lost.
  - Completed: 2026-12-08 - closing: backend 3575 passed / 0 skipped / 3 xfailed; PostgreSQL 62
