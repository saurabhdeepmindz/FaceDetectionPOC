# Tasks R50 / S99 - Photo upload of one employee (back end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Cut by the owner's instruction "go R50 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S98 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 — baseline = R49 gate (backend 3212 / Vitest 904 / Playwright 161 + 2 known + 1 skipped / PostgreSQL 37)

- [x] Task 2: Repository: find an employee by employee ID inside a group, and read the whole details record (memory and PostgreSQL versions) (P0)  [US-TEN03-001, 002]
  - Tests first: `test_employee_photos_router.py`, PostgreSQL journey
  - Files: `libs/employees/repositories/employee_console/*`
  - Acceptance: tests pass; a replace passes on every key a terminal wrote, so no detail is lost.
  - Completed: 2026-12-08 — `find`, `attributes_of`

- [x] Task 3: Console photo service: enrol one employee and replace a photo through the same enrolment pipeline as the device API (P0)  [US-TEN03-001, 002, 009]
  - Tests first: same (23 route tests)
  - Files: `libs/employees/services/employee_photo_service.py`
  - Acceptance: tests pass; Administrator only; the group must be an active group; the same ID in the group is 409 `duplicate_id`; a deactivated person is 409 `deactivated`; no pipeline is 503; the photo is plain base64 up to 5 MB and never opened by the console.
  - Completed: 2026-12-08 — `EmployeePhotoService`, `ConsoleEnrolCommand`

- [x] Task 4: Schemas: enrol takes employee ID, name, group, optional details and one photo; replace takes only the photo (P0)  [US-TEN03-001, 002]
  - Tests first: same
  - Files: `apps/admin_api/schemas/employees/employee_schema.py`
  - Acceptance: tests pass; a tenant, a state, face data or a vector in the body is refused.
  - Completed: 2026-12-08 — two strict models

- [x] Task 5: Routes: `POST /admin/v1/employees` (201) and `PUT /admin/v1/employees/{id}/photo`, both with an Idempotency-Key (P0)  [US-TEN03-001, 002]
  - Tests first: same
  - Files: `apps/admin_api/routers/employees/employees_router.py`
  - Acceptance: tests pass; nothing cached; the same key and body twice runs the pipeline once; no key is 400; a refused photo is the pipeline's 422 with its code and hint and nothing is stored.
  - Completed: 2026-12-08 — two routes

- [x] Task 6: Composition: the enrolment pipeline is read from `app.state.enrolment_pipeline`; none installed answers 503 (fail closed) (P0)  [US-TEN03-009]
  - Tests first: `test_main`, route tests
  - Files: `employees_composition.py`, `main.py`
  - Acceptance: tests pass; the real picture models are the open item (no model files yet).
  - Completed: 2026-12-08 — fail-closed wiring

- [x] Task 7: The console API now has its own body-size cap (found: the middleware existed but was not installed) (P0)  [US-TEN03-011]
  - Tests first: `test_main`
  - Files: `apps/admin_api/main.py`
  - Acceptance: a body above `max_request_megabytes` is 413 before it is read.
  - Completed: 2026-12-08 — middleware installed

- [x] Task 8: Audit: the person's internal id and the field names only; never the photo, a name or a detail (P0)  [US-TEN03-001]
  - Tests first: `test_the_audit_names_the_person_and_the_fields_and_never_the_photo_or_the_name`
  - Files: same
  - Acceptance: test passes.
  - Completed: 2026-12-08 — audit

- [x] Task 9: Whole-stack journey on PostgreSQL 16 with the real store: enrol, repeat key, duplicate, bad group, platform refused, replace (history kept, one current), unknown 404, audit 2, no photo text in the audit (P0)  [PA-01]
  - Tests first: `tests/postgres/test_recovery_on_postgres.py`
  - Files: same
  - Acceptance: passes on PostgreSQL 16.
  - Completed: 2026-12-08 — passes (37)

- [x] Task 10: Regression and close of the sprint; change list, runbook and release note for the back-end half (P0)  [none]
  - Tests first: none
  - Files: `LLD-CHANGE-LIST-R1-S01.md`, `RUN-LOCAL.md`
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 — closing: backend 3238 passed / 0 skipped / 3 xfailed; PostgreSQL 37; items 160 to 162
