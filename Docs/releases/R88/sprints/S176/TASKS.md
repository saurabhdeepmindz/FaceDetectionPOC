# Tasks R88 / S176 - Erase a person's data and close

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Cut by the owner's instruction "go R88 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S175 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S175.
  - Completed: 2026-12-10 - baseline = S175 closing

- [x] Task 2: Erase a person's data: `EmployeeErasureService`, repository (`employee_erasure`), table `deletion_records` (migration 0034, forced row-level security, no name or face data), all or nothing, second call 404 (P0)  [US-API07-001, US-API07-003]
  - Tests first: `test_employee_erasure_service.py` (`TC-API07-001-P60`, `P61`, `S60`..`S62`, `TC-API07-002-P60`, `S60`..`S62`), `test_erasure_on_postgres.py` (`TC-API07-003-P70`, `S70`, `S71`)
  - Files: `employee_erasure_service.py`, `employee_erasure/*`, `deletion_record_model.py`, `0034_deletion_records.py`
  - Acceptance: the person and every face version go together; a record is written; another tenant's person is 404.
  - Completed: 2026-12-10 - built

- [x] Task 3: Device door `DELETE /v1/faces/{external_user_id}` (key with scope enroll; optional `group_id`; reply holds only `deletion_record_id`) (P0)  [US-API07-001]
  - Tests first: `test_erase_face_route.py` (`TC-API07-001-P62`, `S63`..`S65`)
  - Files: `faces_router.py`, `real_wiring.py`, `openapi_enrichment` via the route description
  - Acceptance: the tenant is the key's; no key 401; flood 429; no service 503; unknown person 404.
  - Completed: 2026-12-10 - built

- [x] Task 4: Console door `DELETE /admin/v1/employees/{id}` (Tenant Administrator only); audit entry with ids only (P0)  [US-API07-002, US-API07-004]
  - Tests first: `test_employee_erase_route.py` (`TC-API07-002-J60`, `S63`..`S65`)
  - Files: `employees_router.py`, `employees_composition.py`
  - Acceptance: a Viewer and a platform person are 403; a second call is 404; the audit entry holds no name.
  - Completed: 2026-12-10 - built

- [x] Task 5: Documents: integration guide row, OpenAPI files made again (P1)  [US-API07-001]
  - Tests first: `TC-API05-001-P34`
  - Files: `Docs/integration/INTEGRATION-GUIDE.md`, `Docs/openapi/*`
  - Acceptance: the guide names the new route.
  - Completed: 2026-12-10 - written

- [x] Task 6: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R88/`
  - Acceptance: all gates clean; release note written and rendered.
  - Completed: 2026-12-10 - closing: backend 3816, Vitest 1332, Playwright 290, PostgreSQL 83
