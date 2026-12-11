# Release R125 - Gate limits of the group used by the live check, and a console section to set them

Version 0.1 - cut 11 December 2026. Customer: ABC (placeholder). Status: **Closed - Go (11 December 2026)**, code-complete and local; not yet pushed or deployed. Change request: CR-FDAPI-0002 addendum. Built after the owner said "start with items 1 and 2" from the list of the next epics that do not depend on ABC.

## Scope
| Story | Title | Epic | Sprints |
|---|---|---|---|
| US-API04-003, US-API04-004 | Gate limits per group used by the live check; console section | EPIC-API-04 | S247, S248 |

Requirement (FRD addendum v0.12, Suggested until ABC confirms):
- FR-021.6: The limits a group sets for itself shall be used by the photo gate of enrol, verify and identify for calls of that group, on top of the tenant's values; and a tenant Administrator shall be able to see, set and reset them on the Match Strictness and Policy page.

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S247 | Tests first and the building | 3 | **Done 11 December 2026** |
| S248 | Gate and close | 2 | **Done 11 December 2026** |

## What changed
- **The live check reads the group's limits (item 1).** The capture stage is now told the group of the call (enrol, verify, identify). The group's limits go on top of the tenant's profile: face height (percent and pixels), distance from the centre, and the three head angles. What the group did not set stays the tenant's value, and another group, or a call with no group, is untouched. The group's limits are read with the same 30-second keep as the tenant's values; a failed read keeps the last ones. The two limits that belong only to the on-screen guide (how much larger the front face must be, and face detection confidence) are not used by the photo gate.
- **Console section (item 2).** The Match Strictness and Policy page has a new card "Gate limits for each group" for the tenant Administrator: the groups that have limits of their own, a form with the eight limits (each box shows the standard value and the allowed range; an empty box means the standard), Edit, Save limits and "Use the standard values" (reset). A value out of range gets a plain message and nothing is saved; a 401 ends the session as on other pages. The change is audited by the server (R122).

Files: libs/pipeline (services/capture_stage_service.py, check_pipeline_service.py, enrollment_pipeline_service.py), apps/recognition_api/runtime (saved_policy_reader.py, pipeline_wiring.py), frontend src/features/policy (services/groupLimits.service.ts, constants/groupLimits.constants.ts, components/GroupLimitsPanel, MatchPolicyRoute), tests/e2e/policy.spec.ts

Tests: 2 reader tests and 1 pipeline test for the group in the live check (TC-API04-003-P05 to P07, S03); 6 service and 6 panel tests, 1 route test (TC-API04-003-F10, F11, J10); 2 Playwright journeys (TC-API04-003-J31, TC-API04-004-J31)

## Not in this release
- The stand-alone live-person check (`/v1/liveness`) has no group in its request, so it uses the tenant's values.
- Calibration of the limits on ABC pictures (A5): still blocked on the pictures.

## Open points
- Not pushed or deployed. The front end needs a console deploy and the recognition API a deploy for the group limits to take effect on Railway; no migration is needed (table from R122).
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `Docs/Pipeline/PIPELINE-STATUS.html`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 4216 passed, 3 xfailed; capture agent 46 passed; Vitest 1370 passed; structure checks pass; typecheck and lint clean) |
| Regression of this release | Pass (see Tests above) |
| Security (S) cases | Pass (a group never sees another group's limits; the tenant comes from the key) |
| PostgreSQL 16 run | Not needed (no migration) |
| Playwright | Policy spec 10 passed (8 earlier, 2 new) with the admin API stood in for by stubbed routes |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** for local use (11 December 2026) |
