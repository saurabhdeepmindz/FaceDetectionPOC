# Release R122 - Gate limits for each group, with a protected change

Version 0.1 - cut 11 December 2026. Customer: ABC (placeholder). Status: **Closed - Go (11 December 2026)**, code-complete and local; not yet pushed or deployed. Change request: CR-FDAPI-0002 addendum. Built after the owner asked for the epics that do not depend on ABC to be implemented.

## Scope
| Story | Title | Epic | Sprints |
|---|---|---|---|
| US-API04-003, US-API04-004 | Gate limits for each group, with a protected change | EPIC-API-04 | S241, S242 |

Requirement (FRD addendum v0.12, Suggested until ABC confirms):
- FR-021.5: A tenant Administrator shall be able to set gate limits for each group inside a platform range, with the standard values where none are set; every change shall be recorded with who, which limit, the old and the new value, and a limit outside the range shall stop the whole save.

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S241 | Tests first and the building | 3 | **Done 11 December 2026** |
| S242 | Gate and close | 2 | **Done 11 December 2026** |

## What changed
New table group_gate_limits (migration 0037, row-level security, one row for each tenant and group, the tenant purge function widened). Routes under /admin/v1/policy/groups: GET lists the groups that set their own limits with the standard values and the platform ranges; PUT /{group_id} saves a set of limits; DELETE /{group_id} makes the group use the standard values again (404 when it had none). Only a tenant Administrator may use them (a Viewer, a platform person and any device key are refused). Ranges: face height 5 to 60 per cent, 40 to 300 pixels, centre offset 10 to 50 per cent, yaw, pitch and roll 5 to 45 degrees, dominance 1.2 to 4.0, confidence 0.5 to 0.95; an unknown name, a text, true/false, a number that is not finite or fractional pixels is refused with the field name and the old values stay. Each changed limit writes one audit entry (the old value is the standard the first time); a refusal is audited too. The device API reads the group's limits for the inspect-frame call (30-second keep, like the policy; a failed read keeps the last limits), on top of the tenant's saved face size and head angle.

Files: libs/policy (models/group_gate_limit_model, repositories/group_gate_limit, services/group_gate_limit_service, errors), libs/presence_gate/policies/gate_limit_range_policy.py, apps/admin_api (routers/workspace/policy_router.py, schemas/policy, composition), apps/recognition_api/runtime/saved_policy_reader.py and pipeline_wiring.py, migrations/versions/0037_group_gate_limits.py, scripts/privacy_proof.py

Tests: 22 service tests, 4 route tests, 4 migration tests (sqlite), 3 reader tests (TC-API04-003-P01..P04, S01, S02, F01, J01, C01..C04; TC-API04-004-P01, S01..S03, C01, J01..J03)

## Not in this release
- **The live capture check** (enrol, verify, identify) still reads the tenant's saved values, not the group's: the capture stage is not told the group yet. The inspect-frame call (the guide shown to the person) does read them.
- A console screen for the group limits: the routes exist; the page is a later release.
- Calibration of the values on ABC pictures (A5): still blocked on the pictures.

## Open points
- Migration 0037 (R122) passed the PostgreSQL 16 gate on 11 December 2026 (migrations up, down, up; 101 tests, including the tenant purge with group_gate_limits). Nothing of R121 to R123 is pushed or deployed yet; the admin API needs migration 0037 on Railway before R122 works there.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `Docs/Pipeline/PIPELINE-STATUS.html`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 4207 passed, 3 xfailed (libs, apps, tests, scripts); capture agent 43 passed; structure check pass) |
| PostgreSQL 16 run | Pass on 11 December 2026 (101 passed; migration 0037 up, down, up) |
| Regression of this release | Pass (see Tests above) |
| Security (S) cases | Pass (structure and security suites clean; route inventory has no open route) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** for local use (11 December 2026) |
