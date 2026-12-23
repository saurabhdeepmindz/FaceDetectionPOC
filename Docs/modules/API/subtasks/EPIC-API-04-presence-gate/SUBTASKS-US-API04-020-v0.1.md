# Sub-tasks US-API04-020 Photo gate and frame guide use the tenant's saved limits

FaceDetectAPI (FDAPI) - R133 addendum, v0.1, 23 December 2026, added for release R133. Change request CR-FDAPI-0003.

## 1. Purpose and status

As a device I want the photo gate of enrol, verify and identify, and the frame guide, to use my tenant's saved limits, so that the refusals match what my tenant asked for. This document breaks the story into sub-tasks. Each card names the file, what to do, the test written first and when it is done. Sub-task ids that appear in the code headers are kept.

| Item | Value |
|---|---|
| Story | US-API04-020 Photo gate and frame guide use the tenant's saved limits |
| Epic | EPIC-API-04 Presence gate |
| Story type and size | BE, size Medium |
| Actor and trigger | Device (terminal or capture agent) of a tenant. A check or an inspect-frame call arrives from a tenant that has saved photo-quality limits. |
| Built from | `stories.json` (US-API04-020); `Docs/change-requests/CR-FDAPI-0003-customer-testing-photo-limits-v0.1.md`; `Docs/releases/R133/sprints/S258/PRD.md` and `S259/PRD.md` |
| FRD | FR-021.8, FR-021.5, FR-021.6 |
| Sub-tasks | 3 (020-BE-01, 020-BE-02, 020-BE-03) |
| Acceptance criteria | 5 |
| Release and sprint | R133, S258, S259 |
| Version | v0.1, 23 December 2026, added for release R133 |

## 2. Acceptance criteria and tests

Test case ids follow the code (`@tc` tags). Results: see `Docs/releases/R133/RELEASE.md`.

| Story criterion | Epic criterion | Meaning (Given / When / Then) | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API04-020-01 | AC-API-04-18 | Given a tenant that saved a limit for one axis, when a check (enrol, verify or identify) or an inspect-frame call runs the gate, then that limit replaces the platform standard for that axis and the other limits keep the standard. | TC-API04-020-P01, TC-API04-020-P04 | ST-API04-020-BE-01, ST-API04-020-BE-02, ST-API04-020-BE-03 |
| SC-API04-020-02 | AC-API-04-19 | Given a saved yaw, pitch or roll limit and the single head angle, when the gate profile is built, then the per-axis limit overrides the single head angle and may loosen it. | TC-API04-020-P02 | ST-API04-020-BE-01 |
| SC-API04-020-03 | AC-API-04-20 | Given a limit of the calling group, when the tenant also saved a limit for the same axis, then the group's limit still wins. | TC-API04-020-P05 | ST-API04-020-BE-02 |
| SC-API04-020-04 | AC-API-04-21 | Given a tenant with no saved limit, when a check runs, then the gate behaves exactly as in release R132. | TC-API04-020-P03 | ST-API04-020-BE-01 |
| SC-API04-020-05 | AC-SEC-API-04-12 | Given two tenants, when one saves limits, then the other tenant's checks never use them. | TC-API04-020-S01 | ST-API04-020-BE-02 |

## 3. Sub-task cards

### ST-API04-020-BE-01 Gate profile takes the tenant's limits (per-axis override of the single head angle)

| Item | Value |
|---|---|
| Files | `libs/pipeline/policies/gate_profile_policy.py` |
| What to do | Gate profile takes the tenant's limits (per-axis override of the single head angle) |
| Test first | TC-API04-020-P01, TC-API04-020-P02, TC-API04-020-P03 |
| Done when | the listed tests pass and the lint, type and structure checks are clean |

### ST-API04-020-BE-02 Saved-policy reader hands the limits to the gate and the frame guide; group limits stay on top

| Item | Value |
|---|---|
| Files | `apps/recognition_api/runtime/saved_policy_reader.py` |
| What to do | Saved-policy reader hands the limits to the gate and the frame guide; group limits stay on top |
| Test first | TC-API04-020-P04, TC-API04-020-P05, TC-API04-020-S01 |
| Done when | the listed tests pass and the lint, type and structure checks are clean |

### ST-API04-020-BE-03 Console enrolment composition passes the tenant's limits to the gate

| Item | Value |
|---|---|
| Files | `apps/admin_api/composition/enrolment_composition.py` |
| What to do | Console enrolment composition passes the tenant's limits to the gate |
| Test first | TC-API04-020-P04 |
| Done when | the listed tests pass and the lint, type and structure checks are clean |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first |
|---|---|---|
| 1 | ST-API04-020-BE-01 | TC-API04-020-P01, TC-API04-020-P02, TC-API04-020-P03 |
| 2 | ST-API04-020-BE-02 | TC-API04-020-P04, TC-API04-020-P05, TC-API04-020-S01 |
| 3 | ST-API04-020-BE-03 | TC-API04-020-P04 |
