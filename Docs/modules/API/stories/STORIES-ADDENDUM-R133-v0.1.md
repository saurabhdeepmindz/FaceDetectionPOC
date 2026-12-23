# Stories addendum R133 (v0.1, 23 December 2026)

Change request CR-FDAPI-0003. Story ids follow the existing epics. Test case ids are the `@tc` tags found in the code. Results: see `Docs/releases/R133/RELEASE.md`.

## US-TEN06-020 - Tenant asks for, and sees, five photo-quality limits  (R133, EPIC-TEN-06)
The Match Strictness and Policy page and the policy view now carry nine values. The five new ones are the smallest face height (percent of the picture), the largest distance of the face from the centre (percent), and the largest head turn (yaw), nod (pitch) and roll (degrees). A tenant asks for each with a reason; the platform administrator approves or sets it; every step is recorded with the old and the new value. A tenant that saves nothing sees and gets the platform standard. Migration 0039 adds five nullable columns to `tenant_policy`.

FRD: FR-021.7, FR-009.3

Acceptance criteria:
- TEN06-020-AC01 (AC-TEN-13-13): Given a tenant Administrator, when the policy is read, then the reply holds nine values with nine standard values and nine ranges, and a limit that nobody set shows the platform standard; the page shows the five photo-quality limits with their ranges after the four older values.
- TEN06-020-AC02 (AC-TEN-13-14): Given an Administrator who changes any of the five limits and writes a reason, when they ask for approval, then each changed value goes into the approval flow under its own key in whole numbers, shows as waiting under its field, and every step is recorded with the old and the new value; a limit left out keeps its value and null goes back to the standard.
- TEN06-020-AC03 (AC-TEN-13-15): Given a limit outside its range or of the wrong kind, when the request is made, then the whole request is stopped, nothing changes, the refusal is recorded and the page says it in words.
- TEN06-020-AC04 (AC-TEN-13-16): Given migration 0039, when it runs up, down and up again, then five nullable columns appear on `tenant_policy` and go; an existing row stays valid and means the platform standard.

Sub-tasks: ST-TEN06-020-BE-01, ST-TEN06-020-BE-02, ST-TEN06-020-FE-01, ST-TEN06-020-FE-02, ST-TEN06-020-FE-03

Test cases: TC-TEN06-020-P01, TC-TEN06-020-P02, TC-TEN06-020-P03, TC-TEN06-020-P04, TC-TEN06-020-P05, TC-TEN06-020-P06, TC-TEN06-020-P07, TC-TEN06-020-S01, TC-TEN06-020-C01, TC-TEN06-020-C02, TC-TEN06-020-C03, TC-TEN06-020-F01, TC-TEN06-020-F02, TC-TEN06-020-H01, TC-TEN06-020-J21, TC-TEN06-020-J30

Known limits:
- The ranges are the ranges of the group limits; a value outside stops the whole request.
- Applied to the customer's tenant only after their stranger and fake-photo test (customer release note R133).

## US-TEN06-021 - One-click preset for photos from phones  (R133, EPIC-TEN-06)
A button "Fill in the values for photos from phones" fills the whole form with the tested phone values. It sends nothing; the Administrator still writes a reason and asks for approval, or presses Cancel.

FRD: FR-021.9

Acceptance criteria:
- TEN06-021-AC01 (AC-TEN-13-17): Given an Administrator on the page, when they press "Fill in the values for photos from phones", then all nine fields take the phone values and nothing is sent to the server.
- TEN06-021-AC02 (AC-TEN-13-18): Given the form filled by the preset, when the Administrator presses Cancel, then every field goes back to the values in force; when they write one reason and ask for approval, then the five photo-quality limits are asked for with that one reason.

Sub-tasks: ST-TEN06-021-FE-01, ST-TEN06-021-FE-02

Test cases: TC-TEN06-021-H01, TC-TEN06-021-J21, TC-TEN06-021-J30

Known limits:
- The values are a preset for photos taken on phones; they are not the platform standard for other tenants.

## US-API04-020 - Photo gate and frame guide use the tenant's saved limits  (R133, EPIC-API-04)
The photo gate of enrol, verify and identify, and the frame guide (inspect-frame), use the tenant's saved limits: platform standard first, then the tenant's values, then the calling group's own limits. A per-axis tenant limit replaces the single head angle for that axis and may loosen it. A tenant with no saved limit behaves exactly as in R132.

FRD: FR-021.8, FR-021.5, FR-021.6

Acceptance criteria:
- SC-API04-020-01 (AC-API-04-18): Given a tenant that saved a limit for one axis, when a check (enrol, verify or identify) or an inspect-frame call runs the gate, then that limit replaces the platform standard for that axis and the other limits keep the standard.
- SC-API04-020-02 (AC-API-04-19): Given a saved yaw, pitch or roll limit and the single head angle, when the gate profile is built, then the per-axis limit overrides the single head angle and may loosen it.
- SC-API04-020-03 (AC-API-04-20): Given a limit of the calling group, when the tenant also saved a limit for the same axis, then the group's limit still wins.
- SC-API04-020-04 (AC-API-04-21): Given a tenant with no saved limit, when a check runs, then the gate behaves exactly as in release R132.
- SC-API04-020-05 (AC-SEC-API-04-12): Given two tenants, when one saves limits, then the other tenant's checks never use them.

Sub-tasks: ST-API04-020-BE-01, ST-API04-020-BE-02, ST-API04-020-BE-03

Test cases: TC-API04-020-P01, TC-API04-020-P02, TC-API04-020-P03, TC-API04-020-P04, TC-API04-020-P05, TC-API04-020-S01

Known limits:
- No device-API request or reply changes.
- Limits are read through the saved-policy reader (kept 30 seconds), so a newly approved value reaches the gate within that time.

## US-API03-030 - Live-person pass mark floor is a platform setting (0.45)  (R133, EPIC-API-03)
The lowest live-person pass mark a tenant may hold moves from 0.58 to 0.45. It is a platform setting `FDAPI_POLICY_LIVENESS_FLOOR_PCT` (default 45, allowed 30 to 58, read at start). The default pass mark stays 0.58 for every tenant that has not changed it.

FRD: FR-017.12

Acceptance criteria:
- AC-US-API03-030-01 (AC-API-03-21): Given no setting, when the platform starts, then the floor is 45 hundredths (0.45).
- AC-US-API03-030-02 (AC-API-03-22): Given `FDAPI_POLICY_LIVENESS_FLOOR_PCT` set by the platform, when it starts, then the floor takes that value.
- AC-US-API03-030-03 (AC-API-03-23): Given a floor outside 30 to 58, when the platform starts, then the setting is refused.
- AC-US-API03-030-04 (AC-API-03-24): Given the catalogue and the policy save, when a pass mark is asked for, then 0.45 is accepted, anything below the floor is refused, the standard stays 0.58 and the highest is 0.95.

Sub-tasks: ST-API03-030-BE-01, ST-API03-030-BE-02

Test cases: TC-API03-030-P01, TC-API03-030-P02, TC-API03-030-S01, TC-API03-030-P03, TC-API03-030-P04

Known limits:
- Lowering a pass mark below 0.58 is the only change that can raise false accepts; it is held back for the customer until their stranger and fake-photo test and is set per tenant.
- The floor is not a console value.

## US-PLT05-030 - Five photo-quality limits in the parameter catalogue  (R133, EPIC-PLT-05)
The parameter catalogue holds five more tenant parameters (`min_face_height_percent` 20, `max_centre_offset_percent` 25, `max_yaw_deg` 25, `max_pitch_deg` 20, `max_roll_deg` 20) with ranges equal to the group-limit ranges, so the existing request, approval, direct-set and history flow applies. The catalogue now has twelve entries.

FRD: FR-009.5

Acceptance criteria:
- AC-PLT05-030.1 (AC-PLT05-030.1): Given the catalogue, when it is read, then it holds the five keys with the platform standard as default, none of the keys ends in `_pct`, and the catalogue has twelve entries.
- AC-PLT05-030.2 (AC-PLT05-030.2): Given a value for one of the five keys, when it is checked, then a whole number inside the range (equal to the group-limit range) is accepted either way and a value outside or of the wrong kind is refused.
- AC-PLT05-030.3 (AC-PLT05-030.3): Given the platform parameter pages, when they list names, then the five keys have their names and show as whole numbers.

Sub-tasks: ST-PLT05-030-BE-01, ST-PLT05-030-FE-01

Test cases: TC-PLT05-030-P01, TC-PLT05-030-P02, TC-PLT05-030-P03, TC-PLT05-030-P04, TC-PLT05-030-P05, TC-PLT05-030-C01

Known limits:
- The platform parameter pages in the console know the five names.

## US-SEC01-030 - Customer release note and testing pack for a release that changes values  (R133, EPIC-SEC-01)
A dedicated customer release note names every value set for the customer's tenant (old value, new value, allowed range), when it is applied and what it does not change. The customer testing pack is updated with the new limits and the stranger and fake-photo test.

FRD: FR-045.4

Acceptance criteria:
- AC-SEC01-030-01 (AC-SEC-PLT-54): Given release R133, when the customer release note is read, then it names every value set for the customer's tenant with the old value, the new value and the allowed range.
- AC-SEC01-030-02 (AC-SEC-PLT-55): Given the same note, when it is read, then it says when the values are applied (after the customer's stranger and fake-photo test) and what is not changed (other tenants, the device API request and reply).
- AC-SEC01-030-03 (AC-SEC-PLT-56): Given the customer testing pack, when it is read, then it covers the new limits and the stranger and fake-photo test.

Sub-tasks: ST-SEC01-030-DOC-01, ST-SEC01-030-DOC-02

Test cases: none automated (documents; reviewed at the release gate)

Known limits:
- No automated test; both documents are reviewed at the release gate.
