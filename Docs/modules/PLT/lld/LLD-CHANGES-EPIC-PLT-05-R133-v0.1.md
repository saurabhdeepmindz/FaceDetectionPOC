# LLD change list EPIC-PLT-05 R133 v0.1 (23 December 2026)

Change request CR-FDAPI-0003. Stories US-PLT05-030. The base design is no LLD file of its own (EPIC-PLT-05 has stories and a test pack; its design is in `Docs/releases/R62` to `R68`); it is not rewritten. This file is the change list for release R133 (sprints S258 and S259) and the code headers of the new files point to it.

### R133 - US-PLT05-030

#### What changed, file by file

| File | Change |
|---|---|
| `libs/parameters/policies/parameter_catalogue_policy.py` | five new entries (`min_face_height_percent` 20 with range 5 to 60, `max_centre_offset_percent` 25 with 10 to 50, `max_yaw_deg` 25, `max_pitch_deg` 20, `max_roll_deg` 20 with 5 to 45), `GATE_KEYS`; the catalogue has twelve entries. No key ends in `_pct`. |
| `libs/parameters/repositories/parameter_store/database.py` | the mirror into `tenant_policy` for the five keys (fixed catalogue keys only, never taken from the request). |
| front end `features/parameters/constants/parameters.constants.ts` and `features/monitoring/constants/auditLog.constants.ts` | names of the five keys on the platform parameter pages and in the audit log; shown as whole numbers. |

#### Contract change

Four more `key` values accepted by `/admin/v1/parameters` and `/admin/v1/parameter-requests` (five new keys in all, whole numbers). Nothing else changes.

#### Data change

The values are stored in `parameter_values` as for the other keys and mirrored into the five columns of `tenant_policy` (migration 0039).

#### Sequence of a check with the tenant limits

1. A tenant asks for a key with a reason.
2. The service checks the key against the catalogue (range and kind).
3. The platform administrator approves or sets directly.
4. The store writes the value and mirrors it; the audit log records who, key, old and new value.

#### Tests

Test case ids: TC-PLT05-030-P01, TC-PLT05-030-P02, TC-PLT05-030-P03, TC-PLT05-030-P04, TC-PLT05-030-P05, TC-PLT05-030-C01. Results: see `Docs/releases/R133/RELEASE.md`.
