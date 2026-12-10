# Tasks R70 / S139 - Images and compose

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. Cut by the owner's instruction "go deploy readiness".

- [x] Task 1: Baseline: run every test of S01 to S138; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R69.
  - Completed: 2026-12-09 - baseline = R69 gate (backend 3629 / Vitest 1267 / Playwright 275 + 2 known + 1 skipped / PostgreSQL 73)

- [x] Task 2: The database link applies its TLS mode (it was read but never applied) (P0)  [US-SEC01-020]
  - Tests first: `test_session_factory_service.py` (`TC-SEC01-020-J10` to `J15`)
  - Files: `session_factory_service.py`, `libs/database/__init__.py`, `admin_api/main.py`, `recognition_api/runtime/real_wiring.py`
  - Acceptance: verify-full checks chain and host name; require encrypts; prefer keeps the driver default.
  - Completed: 2026-12-09 - tls_context_of; every connection gets the context

- [x] Task 3: A setting for the private certificate authority file (P0)  [US-SEC01-020]
  - Tests first: `test_main.py` (`TC-API08-001-J09`)
  - Files: `config/security_settings.py`, `redis_cache_store_service.py`
  - Acceptance: the file is used for the database and for Redis.
  - Completed: 2026-12-09 - tls_ca_file (TLS_CA_FILE)

- [x] Task 4: The admin API keeps its sign-in limits and revoked-key marks in Redis when a link is set (P0)  [US-API08-001]
  - Tests first: `test_main.py` (`TC-API08-001-J09`, `J10`)
  - Files: `apps/admin_api/main.py`
  - Acceptance: no link keeps the memory cache; a link replaces it; the device API sees a revoked key.
  - Completed: 2026-12-09 - shared state across restarts

- [x] Task 5: Gates of the sprint (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: all gates pass; no test lost.
  - Completed: 2026-12-09 - closing: backend 3643 passed
