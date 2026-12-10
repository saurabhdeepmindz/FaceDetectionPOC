# Tasks R92 / S183 - Terminal result block

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Cut by the owner's instruction "go R92 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S182 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R91.
  - Completed: 2026-12-10 - baseline = R91 gate (backend 3851, Vitest 1337, Playwright 290, PostgreSQL 84)

- [x] Task 2: Terminal result block: `CheckResult` schema and `CheckResultPresenter` (decision, reason on a completed non-match, message, hint; no attendance field) (P0)  [US-API05-012]
  - Tests first: `test_check_result_block.py` (`TC-API05-012-P01`, `J01`, `J02`, `S01`, `S02`)
  - Files: `check_result_schema.py`, `check_result_presenter.py`
  - Acceptance: a non-match is 200 and says why; an extra field is refused.
  - Completed: 2026-12-10 - built

- [x] Task 3: Verify and identify replies carry `data.result` (P0)  [US-API05-012]
  - Tests first: `test_check_result_block.py`; the existing verify and identify route tests
  - Files: `verify_response_schema.py`, `identify_response_schema.py`, `verify_response_presenter.py`, `identify_response_presenter.py`
  - Acceptance: both replies carry the block; nothing else changed.
  - Completed: 2026-12-10 - built

- [x] Task 4: Documents: integration guide (example reply and the meaning of the block), OpenAPI files made again (P1)  [US-API05-012]
  - Tests first: `TC-API05-001-P34`
  - Files: `Docs/integration/INTEGRATION-GUIDE.md`, `Docs/openapi/*`
  - Acceptance: the guide shows the block.
  - Completed: 2026-12-10 - written
