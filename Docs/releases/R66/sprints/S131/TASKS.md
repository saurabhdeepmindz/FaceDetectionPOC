# Tasks R66 / S131 - The device key on the device API

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. Cut by the owner's instruction "go R66 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S130; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R65.
  - Completed: 2026-12-09 - baseline = R65 gate (backend 3593 / Vitest 1231 / Playwright 264 + 2 known + 1 skipped / PostgreSQL 67)

- [x] Task 2: Migration 0029: two narrow policies so the application role can read and mark seen only the one device whose key id the server declared in this transaction (P0)  [US-API10-006]
  - Tests first: `test_device_keys_on_postgres.py` (`TC-API10-006-P01`)
  - Files: `0029_device_key_lookup.py`, `device_store/{contract,database}.py`
  - Acceptance: with nothing declared the application role sees no device.
  - Completed: 2026-12-09 - bind_key, find_key, touch

- [x] Task 3: DeviceKeyLookup and ChainedKeyLookup: a key id starting with `fdd_` goes to devices, every other to API keys; a device may only recognise (P0)  [US-API10-006]
  - Tests first: `test_device_services.py` (`TC-API10-006-F01`, `F02`, `S01`)
  - Files: `device_key_lookup_service.py`
  - Acceptance: a wrong secret, an unknown id, a waiting and a revoked device all get the one refusal.
  - Completed: 2026-12-09 - scopes: recognize only

- [x] Task 4: The device API checks keys through the chain; every active use marks the device seen (P0)  [US-API10-006]
  - Tests first: route inventory, `test_device_keys_on_postgres.py`
  - Files: `real_guards.py`
  - Acceptance: a paired device key is accepted by the same guard as an API key; the rate limit already counts each key (so each device) on its own.
  - Completed: 2026-12-09 - wired

- [x] Task 5: Revoking a device forgets its cached key at once and says so in the audit entry (P0)  [US-API10-007]
  - Tests first: `test_device_services.py` (`TC-API10-007-F01`)
  - Files: `device_service.py`, `devices_composition.py`, `main.py`
  - Acceptance: a cache that cannot be reached is recorded (`key_forgotten: false`) and the entry ends within a minute.
  - Completed: 2026-12-09 - audit detail

- [x] Task 6: The check log read gives the device name of a call made with a device key (P0)  [US-API10-007]
  - Tests first: `test_device_keys_on_postgres.py` (`TC-API10-007-P01`)
  - Files: `check_log_read/{contract,database}.py`, `check_log_query_service.py`
  - Acceptance: a call made with an API key has no device name.
  - Completed: 2026-12-09 - field `device`

- [x] Task 7: Gates, PostgreSQL run and close of the sprint; change list (P0)  [none]
  - Tests first: none
  - Files: `LLD-CHANGE-LIST-R1-S01.md`
  - Acceptance: all gates pass; no test lost.
  - Completed: 2026-12-09 - closing: backend 3597 passed; PostgreSQL 69
