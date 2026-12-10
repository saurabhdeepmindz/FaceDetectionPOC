# Tasks R65 / S129 - Device registry back end

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. Cut by the owner's instruction "go R65 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S128; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R64.
  - Completed: 2026-12-09 - baseline = R64 gate (backend 3575 / Vitest 1218 / Playwright 260 + 2 known + 1 skipped / PostgreSQL 63)

- [x] Task 2: Device table (migration 0028) with row-level security; device types and their profiles; pairing-code and device-key rules (P0)  [US-API10-001, 002]
  - Tests first: `test_device_services.py` (`TC-API10-003-U01`, `U02`, `TC-API10-004-U01`, `TC-API10-001-U01`)
  - Files: `0028_devices.py`, `device_type_policy.py`, `pairing_code_policy.py`
  - Acceptance: only the hash of a code and of a key is kept; a code is 8 characters without look-alikes.
  - Completed: 2026-12-09 - 4 device types; code valid 15 minutes, single use

- [x] Task 3: Device store with literal SQL; conditional pairing and revoking (P0)  [US-API10-003, 004]
  - Tests first: `test_devices_on_postgres.py` (`TC-API10-003-P01`, `P02`, `TC-API10-004-P01`, `P02`)
  - Files: `repositories/device_store/*`
  - Acceptance: five devices racing for one code give one winner; revoking forgets the code and the key; the application role cannot delete.
  - Completed: 2026-12-09 - PostgreSQL 4 cases

- [x] Task 4: DeviceService: register, list, rename, revoke, new code, audited, per-tenant limit, hourly limit; Viewer reads, platform refused (P0)  [US-API10-003, 005]
  - Tests first: `test_device_services.py` (`TC-API10-003-F01` to `F04`, `S01` to `S03`)
  - Files: `device_service.py`
  - Acceptance: a device of another tenant is 404; the code is returned once and never in the audit.
  - Completed: 2026-12-09 - 7 cases

- [x] Task 5: DevicePairingService and the one public route `POST /admin/v1/devices/pair` (P0)  [US-API10-004]
  - Tests first: `test_device_services.py` (`TC-API10-004-F01`, `S01`, `S02`), `test_devices_router.py`
  - Files: `device_pairing_service.py`, `devices_router.py`, `public_routes_dependency.py`
  - Acceptance: a wrong, used or expired code all give the same refusal; ten tries a minute for one place.
  - Completed: 2026-12-09 - key shown once

- [x] Task 6: Routes, schemas, composition and the console page list (`/devices` for tenant roles) (P0)  [US-API10-003]
  - Tests first: `test_devices_router.py`, route inventory and `test_console_routes.py`
  - Files: `devices_router.py`, `device_schema.py`, `devices_composition.py`, `main.py`, `console_routes.py`
  - Acceptance: every answer is no-store; a platform person is 403.
  - Completed: 2026-12-09 - 5 routes + 1 public

- [x] Task 7: Gates, PostgreSQL run and close of the sprint; change list (P0)  [none]
  - Tests first: none
  - Files: `LLD-CHANGE-LIST-R1-S01.md`
  - Acceptance: all gates pass; no test lost.
  - Completed: 2026-12-09 - closing: backend 3593 passed; PostgreSQL 67
