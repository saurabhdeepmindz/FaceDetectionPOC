# Tasks R49 / S97 - Employee list (back end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Cut by the owner's instruction "go R49 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S96 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 — baseline = R48 gate (backend 3172 / Vitest 828 / Playwright 152 + 2 known + 1 skipped / PostgreSQL 37)

- [x] Task 2: Repository: one page with search, state, group, sort and order; get one; read a group's state; save the details with a version check; change the state (PostgreSQL and memory versions) (P0)  [US-TEN02-001 to 003]
  - Tests first: `apps/admin_api/routers/employees/test_employees_router.py`
  - Files: `libs/employees/repositories/employee_console/*`
  - Acceptance: tests pass; typed % and _ are plain characters; the group name and the 'has face data' mark come from one join and one exists, with no template in any row.
  - Completed: 2026-12-08 — contract, database, fakes

- [x] Task 3: Console service: list (Administrator or Viewer), edit and change state (Administrator only) (P0)  [US-TEN02-001 to 003]
  - Tests first: same
  - Files: `libs/employees/services/employee_console_service.py`, `employee_not_found_exception.py`
  - Acceptance: tests pass; page size 50 default and 200 largest; an opaque cursor; a bad parameter is 400 naming it; a group must be an active group of the tenant unless the person is already in it; a changed row is 409; another tenant's person and an unknown one give the same 404.
  - Completed: 2026-12-08 — `EmployeeConsoleService`

- [x] Task 4: Schemas: edit takes name, group, details and the version; the state change takes one state; nothing else (P0)  [US-TEN02-002, 003]
  - Tests first: same
  - Files: `apps/admin_api/schemas/employees/employee_schema.py`
  - Acceptance: tests pass; an employee ID, a state, face data or a tenant in the edit body is refused.
  - Completed: 2026-12-08 — two strict models

- [x] Task 5: Routes: `GET /admin/v1/employees`, `PUT /admin/v1/employees/{id}`, `PATCH /admin/v1/employees/{id}` (P0)  [US-TEN02-001 to 003]
  - Tests first: same (42 route tests)
  - Files: `apps/admin_api/routers/employees/employees_router.py`
  - Acceptance: tests pass; nothing cached; the path is the internal id (a UUID), so one employee ID may exist in two groups.
  - Completed: 2026-12-08 — three routes

- [x] Task 6: Composition: build the employee routes on the platform pool; audit with the field names only (P0)  [US-TEN02-002]
  - Tests first: `test_admin_api_main`
  - Files: `employees_composition.py`, `main.py`
  - Acceptance: tests pass; the audit holds the tenant, the person's internal id and the names of the changed fields, never a name or a detail.
  - Completed: 2026-12-08 — `EmployeesComposition`

- [x] Task 7: A failed audit write leaves the old values (P0)  [US-TEN02-002]
  - Tests first: `test_a_failed_audit_leaves_the_old_values`
  - Files: same
  - Acceptance: test passes.
  - Completed: 2026-12-08 — rollback test

- [x] Task 8: Whole-stack journey on PostgreSQL 16: list with the group name and the face-data mark, search by name and a typed %, edit with the version, a stale save, a bad group, deactivate (face data kept), reactivate, platform refused, audit (P0)  [PA-01]
  - Tests first: `tests/postgres/test_recovery_on_postgres.py`
  - Files: same
  - Acceptance: passes on PostgreSQL 16.
  - Completed: 2026-12-08 — passes (37)

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S97; write `test-results/summary.md` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 — closing: backend 3212 passed / 0 skipped / 3 xfailed; PostgreSQL 37

- [x] Task 10: Change list, runbook and release note for the back-end half (P1)  [none]
  - Tests first: none
  - Files: `LLD-CHANGE-LIST-R1-S01.md`, `RUN-LOCAL.md`
  - Acceptance: every change since the LLD is on the list.
  - Completed: 2026-12-08 — items 157 to 159
