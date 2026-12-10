# Tasks R81 / S162 - Customer testing pack

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. The testing pack for the tenant.

- [x] Task 1: Baseline: run every test of S01 to S161 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S161.
  - Completed: 2026-12-10 - baseline = S161 closing

- [x] Task 2: Customer testing pack: TESTING-STEPS.md and .html (9 prerequisites, 21 steps), TESTING-CHECKLIST.xlsx with a blank Done column (P0)  [US-API05-001]
  - Tests first: pack tried against the PC device API
  - Files: `Docs/customer-testing/*`
  - Acceptance: a tenant can follow it step by step.
  - Completed: 2026-12-10 - written

- [x] Task 3: Helper `fdapi_test.py` (standard library only) that sends photos to enrol, verify and identify (P1)  [US-API05-001]
  - Tests first: run against the PC device API with real photos
  - Files: `Docs/customer-testing/fdapi_test.py`
  - Acceptance: prints outcome, similarity, liveness, time and request id.
  - Completed: 2026-12-10 - built

- [x] Task 4: Release note (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R81/`
  - Acceptance: release note written and rendered.
  - Completed: 2026-12-10 - closing: Vitest 1332, Playwright 290
