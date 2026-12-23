# PRD R133 / S258 - Tenant gate limits and the lower live-person floor (back end)

Version 0.1 - cut 23 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **In progress**. Branch: `release/R133-stored-photo-tuning` (cut from main, source identical to tag R132). Change request: CR-FDAPI-0003. Evidence: `Docs/reports/CUSTOMER-FEEDBACK-ANALYSIS-2026-12-23.md`.

## 1. Overview
The customer tested 558 people and 30.6 percent were refused at enrolment (head tilt 79, face too far 35, live face 26, off centre 23). Their photos are phone selfies taken in the field. Replaying the original photos through the real pipeline reproduced the server decisions (168 of 171 and 56 of 56) and showed that a narrow set of limits causes almost all refusals. Today a tenant can set only four values (match line, smallest face in pixels, one head angle, live-person pass mark); face height in percent, distance from the centre and the three head angles cannot be set per tenant, the one head angle can only tighten pitch and roll, and the live-person pass mark cannot go below 0.58.

## 2. Goals
- A tenant can hold its own value for five more limits: smallest face height (percent), largest distance from the centre (percent), largest head turn (yaw), nod (pitch) and roll (degrees). They are new entries of the parameter catalogue, so the existing flow applies: the tenant asks with a reason, the platform administrator approves or sets directly, every step is recorded.
- The values are used by the photo gate of enrol, verify and identify and by the frame guide, under the group's own limits (R125) and over the platform standard.
- The lowest live-person pass mark moves from 0.58 to **0.45** (default stays 0.58). The floor is a platform setting (`FDAPI_POLICY_LIVENESS_FLOOR_PCT`, default 45, allowed 30 to 58), not a console value.
- Nothing changes for a tenant that saves nothing (standard values, behaviour of R132).
- Every change is audited with the old and the new value; a Viewer, a platform person without the right and a device key cannot change a tenant's values.

## 3. User stories
- US-TEN06-020: As a tenant Administrator I want to ask for my own face height, centre and head angle limits so that photos taken on phones and at gates are not refused for small differences.
- US-TEN06-021: As a tenant Administrator I want a one-click "stored photos" preset that fills the form with tested values so that I do not have to find the numbers myself.
- US-PLT05-030: As a platform administrator I want the five new limits in the parameter catalogue, with ranges, so that I approve or set them like the other values.
- US-API04-020: As a device I want the photo gate to use my tenant's saved limits so that the refusals match what my tenant asked for.
- US-API03-030: As an operator I want the live-person pass mark floor to be a platform setting so that it can be tightened or loosened without code.

## 4. Technical architecture
```
Console (Match Strictness and Policy)  --ask-->  /admin/v1/parameter-requests  --approve/direct-->  parameter_values + tenant_policy (new columns)
                                                                                                          |
Device API (enrol, verify, identify, inspect-frame) -- SavedPolicyReader (30 s keep) -- tenant limits --> GateProfile  (+ group limits on top)
```
- Catalogue (libs/parameters): five new whole-number parameters (keys without the `_pct` suffix so the console does not divide them by 100): `min_face_height_percent` 20 (5-60), `max_centre_offset_percent` 25 (10-50), `max_yaw_deg` 25 (5-45), `max_pitch_deg` 20 (5-45), `max_roll_deg` 20 (5-45). Ranges equal the group-limit ranges (test).
- Live floor: catalogue entry `liveness_threshold_pct` low = floor (45), and the policy ranges use the same setting.
- Migration 0039: five nullable columns on `tenant_policy` (NULL = standard). The parameter store mirrors an approved value into its column, as it does for the four strictness values.
- Policy view (`GET /admin/v1/policy`) returns nine values, nine defaults and nine ranges.
- Gate profile: `GateProfilePolicy.with_saved` takes the tenant's limits; a per-axis limit overrides the single head angle and can loosen it.

## 5. Out of scope
Console fields and the preset (S259); the replay and the documents (S259); changing the match line or the live pass mark of the customer's tenant (done after the customer's stranger and fake-photo test, with the values of the customer release note); calibration of burst-liveness rules; a platform console editor for the floor.

## 6. Dependencies
Release R132 (tag), migration 0038, R122 and R125 (group limits), PLT-05 parameters flow.
