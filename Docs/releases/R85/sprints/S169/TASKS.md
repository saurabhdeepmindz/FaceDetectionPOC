# Tasks R85 / S169 - The reason code reference and the OpenAPI files

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Cut by the owner's instruction "go R85 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S168 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R84.
  - Completed: 2026-12-10 - baseline = R84 gate (backend 3751, Vitest 1332, Playwright 290, PostgreSQL 80)

- [x] Task 2: Reason code reference made from the code: photo refusal codes with status, message, hint and action; platform codes with status (P0)  [US-API05-001]
  - Tests first: `test_export_reason_codes.py` (`TC-API05-001-P30`..`P33`)
  - Files: `scripts/export_reason_codes.py`, `Docs/integration/REASON-CODES.md`
  - Acceptance: every code of `RejectionCode` has an action; the file equals the generated text.
  - Completed: 2026-12-10 - built

- [x] Task 3: OpenAPI files made again from the code and the Swagger page rebuilt (P1)  [US-API05-009]
  - Tests first: `test_openapi_contract.py` (existing)
  - Files: `Docs/openapi/*`
  - Acceptance: every route of the device API is in the file.
  - Completed: 2026-12-10 - done (the device API file was already current)
