# Tasks R64 / S127 - Support reads the action log; test packs

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. Cut by the owner's instruction "go R65 as you recommend" after R64 was recommended; R64 is built first because R65 follows it.

- [x] Task 1: Baseline: run every test of S01 to S126; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R63.
  - Completed: 2026-12-09 - baseline = R63 gate (backend 3575 / Vitest 1209 / Playwright 257 + 2 known + 1 skipped / PostgreSQL 63)

- [x] Task 2: A Support person may read the action log of the platform administrators; a tenant person is still refused (P0)  [US-PLT04-007]
  - Tests first: `test_platform_audit_read_service.py` (`TC-PLT04-007-S11`), `test_platform_audit_router.py`
  - Files: `platform_audit_read_service.py`, `platform_audit_router.py`
  - Acceptance: Support 200, tenant roles 403, no session 401.
  - Completed: 2026-12-09 - decision TBD-PLT04-01 closed

- [x] Task 3: The Action Log page is on the list of pages of both platform roles (P0)  [US-PLT04-007]
  - Tests first: `test_console_routes.py`
  - Files: `console_routes.py`
  - Acceptance: a platform page is never a tenant page.
  - Completed: 2026-12-09 - `/platform/action-log`

- [x] Task 4: Test packs of EPIC-PLT-04, EPIC-TEN-09, EPIC-PLT-01 and EPIC-PLT-05 written from the cases that exist in the code, with the stories that have no case listed (P1)  [US-PLT04-015, 016, US-TEN09 pack, US-PLT01-014]
  - Tests first: none (documents)
  - Files: `Docs/modules/*/testcases/TEST-PACK-*-v0.1.md`
  - Acceptance: each story is either covered or listed as a gap.
  - Completed: 2026-12-09 - 4 packs

- [x] Task 5: Gates, PostgreSQL run and close of the sprint; change list (P0)  [none]
  - Tests first: none
  - Files: `LLD-CHANGE-LIST-R1-S01.md`
  - Acceptance: all gates pass; no test lost.
  - Completed: 2026-12-09 - closing: backend 3575 passed; PostgreSQL 63
