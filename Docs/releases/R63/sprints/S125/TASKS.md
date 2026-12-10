# Tasks R63 / S125 - Match strictness through approval, back end

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. Cut by the owner's instruction "go R63 as you recommend, and keep the three services".

- [x] Task 1: Baseline: run every test of S01 to S124; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous release.
  - Completed: 2026-12-09 - baseline = R62 gate (backend 3575 / Vitest 1156 / Playwright 246 + 2 known + 1 skipped / PostgreSQL 62)

- [x] Task 2: The four strictness values join the catalogue as whole numbers (the two thresholds in hundredths) with the ranges of the policy page (P0)  [US-PLT05-020]
  - Tests first: `test_parameter_services.py`
  - Files: `parameter_catalogue_policy.py`
  - Acceptance: ranges equal the policy ranges; a value outside is refused.
  - Completed: 2026-12-09 - match 30-60 (42), face 40-300 (80), angle 5-45 (25), liveness 50-95 (85)

- [x] Task 3: An approved or directly set strictness value is written to `tenant_policy` in the same unit, and the value in force is read from it (P0)  [US-PLT05-020]
  - Tests first: `test_parameters_on_postgres.py` (`TC-PLT05-020-P01`)
  - Files: `parameter_store/database.py`
  - Acceptance: a check reads the approved value; the other three keep their values.
  - Completed: 2026-12-09 - four literal upserts; overlay of the saved policy on read

- [x] Task 4: The direct save of the policy is removed: a tenant person can only ask (P0)  [US-PLT05-020]
  - Tests first: `test_policy_router.py` (`TC-PLT05-020-J01`)
  - Files: `policy_router.py`
  - Acceptance: a PUT on the policy address is 405 for every role.
  - Completed: 2026-12-09 - route removed; `PolicyService.save` kept with its tests

- [x] Task 5: Console pages of each role: Parameters, Parameter History for tenants; Parameter Approvals and Parameter History for the platform (Support reads) (P0)  [US-PLT05-003, 006, 008]
  - Tests first: `test_console_routes.py`
  - Files: `console_routes.py`
  - Acceptance: a platform person and a tenant person do not share a page.
  - Completed: 2026-12-09 - 4 new addresses

- [x] Task 6: Gates, PostgreSQL run and close of the sprint; change list (P0)  [none]
  - Tests first: none
  - Files: `LLD-CHANGE-LIST-R1-S01.md`
  - Acceptance: all gates pass; no test lost.
  - Completed: 2026-12-09 - closing: backend 3575 passed; PostgreSQL 63
