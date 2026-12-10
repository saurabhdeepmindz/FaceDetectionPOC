# Tasks R89 / S177 - Face data erased at offboarding

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Cut by the owner's instruction "go R89 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S176 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R88.
  - Completed: 2026-12-10 - baseline = R88 gate (backend 3816, Vitest 1332, Playwright 290, PostgreSQL 83)

- [x] Task 2: Offboarding erases the face data: `erase_all_faces` in the erasure repository, `erase_tenant_faces` in the service, `erase_faces` hook in `TenantLifecycleService` (same unit of work as the status change; people stay inactive; the audit entry names the number of face rows) (P0)  [US-API07-004, US-PLT01-004]
  - Tests first: `test_offboarding_erases_faces.py` (`TC-API07-004-P80`, `S80`, `S81`), `test_erasure_on_postgres.py` (`TC-API07-004-P81`)
  - Files: `employee_erasure/*`, `employee_erasure_service.py`, `tenant_lifecycle_service.py`, `tenant_composition.py`
  - Acceptance: an offboarded tenant has no face data left; a suspended one keeps it; a wrong confirmation erases nothing.
  - Completed: 2026-12-10 - built
