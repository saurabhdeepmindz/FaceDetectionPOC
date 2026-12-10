# Tasks R67 / S133 - Limit per device, saved sign-in settings, expiry job

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. Cut by the owner's instruction "go R67 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S132; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R66.
  - Completed: 2026-12-09 - baseline = R66 gate (backend 3597 / Vitest 1234 / Playwright 265 + 2 known + 1 skipped / PostgreSQL 69)

- [x] Task 2: Migration 0030: a request limit on a device and the table of platform sign-in settings (P0)  [US-API10-008, US-LGN01-005]
  - Tests first: `test_auth_settings_on_postgres.py` (`TC-LGN01-005-P01`, `P02`), `test_device_keys_on_postgres.py` (`TC-API10-008-P01`)
  - Files: `0030_device_limit_and_auth_settings.py`
  - Acceptance: the application role reads the settings and cannot write them; a name that is not a setting is refused by the table.
  - Completed: 2026-12-09 - devices.rate_limit_per_minute, platform_auth_settings

- [x] Task 3: A request limit per device: set and removed by the Tenant Administrator, read by the rate limit; the lower of the device limit and the tenant limit counts (P0)  [US-API10-008]
  - Tests first: `test_device_services.py` (`TC-API10-008-F01`, `N01`, `F02`), `test_rate_limit_dependency.py` (`TC-API10-008-F03`, `F04`), `test_devices_router.py` (`TC-API10-008-J01`)
  - Files: `device_service.py`, `device_key_lookup_service.py` (DeviceLimitReader), `rate_limit_dependency.py`, `devices_router.py`
  - Acceptance: a device limit never raises the tenant limit; a change reaches the door within a minute; every change is audited.
  - Completed: 2026-12-09 - route POST /devices/{id}/limit

- [x] Task 4: Saved sign-in settings: the lock limit and the idle minutes are read from the database and changed by a Super Administrator (P0)  [US-LGN01-005]
  - Tests first: `test_auth_settings_router.py` (`TC-LGN01-005-J01`, `S01`, `F01`)
  - Files: `auth_settings_repository`, `auth_settings_admin_service.py`, `auth_settings_router.py`, `auth_composition.py`
  - Acceptance: Support may read, a tenant person is refused; a number outside its range is 400; a change is audited with old and new values.
  - Completed: 2026-12-09 - routes GET and PUT /platform/auth-settings

- [x] Task 5: Read the parameters of one tenant for the platform (needed by the direct-change screen) (P0)  [US-PLT05-005]
  - Tests first: `test_parameters_router.py` (`TC-PLT05-005-J22`)
  - Files: `parameter_decision_service.py`, `parameters_router.py`
  - Acceptance: both platform roles read; a tenant person is 403; an unknown tenant is 404.
  - Completed: 2026-12-09 - route GET /platform/tenants/{id}/parameters

- [x] Task 6: The expiry job: requests waiting more than 14 days expire every hour, with an audit entry each (P0)  [US-PLT05-008]
  - Tests first: `test_parameter_expiry_job_service.py` (`TC-PLT05-008-J01`, `F01`)
  - Files: `parameter_expiry_job_service.py`, `parameters_composition.py`, `main.py`
  - Acceptance: a failed pass is logged and the loop goes on; a value is never changed by it.
  - Completed: 2026-12-09 - runs beside the API like the allowance job

- [x] Task 7: Gates, PostgreSQL run and close of the sprint; change list (P0)  [none]
  - Tests first: none
  - Files: `LLD-CHANGE-LIST-R1-S01.md`
  - Acceptance: all gates pass; no test lost.
  - Completed: 2026-12-09 - closing: backend 3609 passed; PostgreSQL 72
