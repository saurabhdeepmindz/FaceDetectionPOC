# LLD change list EPIC-TEN-06 R133 v0.1 (23 December 2026)

Change request CR-FDAPI-0003. Stories US-TEN06-020, US-TEN06-021. The base design is LLD-EPIC-TEN-06-match-strictness-and-policy-v0.1.md; it is not rewritten. This file is the change list for release R133 (sprints S258 and S259) and the code headers of the new files point to it.

### R133 - US-TEN06-020, US-TEN06-021

#### What changed, file by file

| File | Change |
|---|---|
| `libs/policy/models/policy_values_model.py` | `PolicyValues` gains five optional whole-number fields (`min_face_height_percent`, `max_centre_offset_percent`, `max_yaw_deg`, `max_pitch_deg`, `max_roll_deg`), `GATE_FIELDS`, `gate_limits()` (only the limits that are set) and the standard values; `PolicyRanges` gains the five ranges (equal to the group-limit ranges); the live-person low bound reads the platform floor. |
| `libs/policy/policies/platform_limits_policy.py` | `check` also checks each gate limit that was sent (whole number, inside its range; null means back to the standard); `clean_gate` returns the limits as whole numbers. |
| `libs/policy/repositories/policy_value/database.py` | reads and writes the five nullable columns; NULL is shown as the platform standard. |
| `libs/policy/services/policy_service.py` | `read` returns nine values, nine defaults and nine ranges; `save` takes the five optional limits (a limit left out keeps its saved value, null clears it), refuses the whole request on one bad value and records the old and the new value of every change. |
| `libs/parameters/repositories/parameter_store/database.py` | an approved or directly set value of one of the five catalogue keys is mirrored into its column of `tenant_policy` (a row is made from the defaults when none exists). |
| `migrations/versions/0039_tenant_gate_limits.py` | adds the five nullable columns; downgrade drops them. |
| front end `features/policy` (`policy.types.ts`, `policy.service.ts`, `usePolicy.ts`, `policy.constants.ts`, `MatchPolicyPage.tsx`, `MatchPolicyRoute.tsx`) | reads nine values; maps each limit to its catalogue key in whole numbers; the page shows two sections ("Matching and the live-person check", "Photo quality limits"), waiting changes under each field, and the button "Fill in the values for photos from phones" (US-TEN06-021: fills the form from constants, sends nothing, Cancel restores). |

#### Contract change

`GET /admin/v1/policy` returns four more values in `policy`, `defaults` and `ranges` (nine in all). The save asks for each changed value under its catalogue key (`/admin/v1/parameter-requests`, `key` values) in whole numbers. Clients that read four keys keep working. No device-API change.

#### Data change

Migration 0039: `tenant_policy` gets `min_face_height_percent`, `max_centre_offset_percent`, `max_yaw_deg`, `max_pitch_deg`, `max_roll_deg`, all nullable integers (NULL = platform standard). Down: drops them. Row-level security and grants are unchanged.

#### Sequence of a check with the tenant limits

1. The Administrator opens the page: `GET /admin/v1/policy` returns nine values (NULL as standard), defaults and ranges.
2. The Administrator changes a limit, writes a reason and asks: one request per changed key goes to the approval flow (PLT-05).
3. The platform administrator approves; the parameter store writes the value and mirrors it into `tenant_policy`.
4. Within 30 seconds the saved-policy reader of the device API holds the new value; the next check builds its gate profile from it (see LLD-CHANGES-EPIC-API-04-R133).
5. A check from a tenant that saved nothing uses the platform standard, as in R132.

#### Tests

Test case ids: TC-TEN06-020-P01, TC-TEN06-020-P02, TC-TEN06-020-P03, TC-TEN06-020-P04, TC-TEN06-020-P05, TC-TEN06-020-P06, TC-TEN06-020-P07, TC-TEN06-020-S01, TC-TEN06-020-C01, TC-TEN06-020-C02, TC-TEN06-020-C03, TC-TEN06-020-F01, TC-TEN06-020-F02, TC-TEN06-020-H01, TC-TEN06-020-J21, TC-TEN06-020-J30, TC-TEN06-021-H01, TC-TEN06-021-J21, TC-TEN06-021-J30. Results: see `Docs/releases/R133/RELEASE.md`.
