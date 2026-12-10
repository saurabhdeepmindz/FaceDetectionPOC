# Tasks R91 / S181 - Erase scope (owner decision)

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Cut by the owner's decision on TBD-API07-B04 (10 December 2026).

- [x] Task 1: Baseline: run every test of S01 to S180 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R90.
  - Completed: 2026-12-10 - baseline = R90 gate (backend 3836, Vitest 1337, Playwright 290, PostgreSQL 84)

- [x] Task 2: Owner decision TBD-API07-B04: the device delete door needs its own key scope `erase` (guard `erase_guard`; key scopes list; API Keys page option "Erase people's data") (P0)  [US-API07-001]
  - Tests first: `test_erase_face_route.py` (`TC-API07-001-S66`), key page tests
  - Files: `key_console_service.py`, `real_guards.py`, `faces_router.py`, `keys.constants.ts`
  - Acceptance: a key with only enrol or recognise cannot erase; a new key can carry the scope.
  - Completed: 2026-12-10 - built

- [x] Task 3: Documents: integration guide (erase scope, `/metrics` row), OpenAPI files, privacy pack made again (P1)  [US-API07-001]
  - Tests first: `TC-API05-001-P34`, `TC-API07-013-P04`
  - Files: `Docs/integration/*`, `Docs/openapi/*`, `Docs/privacy/*`
  - Acceptance: the guide and the pack match the code.
  - Completed: 2026-12-10 - written
