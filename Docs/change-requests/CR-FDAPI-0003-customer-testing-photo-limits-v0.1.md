# CR-FDAPI-0003 - Customer testing of December 2026: photo-quality limits per tenant and a lower live-person floor (v0.1)

Raised 23 December 2026 by the project team after the customer's testing report of 22 December 2026 (`Docs/customer-testing-feedback/`). Follows CR-FDAPI-0002. Release **R133** (sprints S258, S259), branch `release/R133-stored-photo-tuning`, cut from the tag `R132`. Owner decisions of 23 December 2026: approach A, floor 0.45 (a platform setting), console preset, a dedicated customer release note with the values, push the branch after tests and merge after full testing.

## 1. The customer's request
558 people in three datasets: 69.4 percent enrolled, 30.6 percent refused at enrolment (head tilt 79, face too far 35, live face 26, off centre 23, duplicate 3, blurry 2, several faces 2, head turned 1); 84.8 percent right person found among the enrolled; 56 of the 59 search failures were refusals before any search. The customer asked to "tune the system to suit our requirement" (head tilt, face distance and position, the live face check). Evidence and method: `Docs/reports/CUSTOMER-FEEDBACK-ANALYSIS-2026-12-23.md`; acceptance: `Docs/reports/R133-ACCEPTANCE-REPLAY-2026-12-23.md`.

## 2. What the analysis showed (original photos, real pipeline)
- The photos are phone selfies from the field. The replay reproduces the server's decisions (168 of 171 and 56 of 56).
- Head tilt: refused photos measure 20.1 to 35.2 degrees of pitch against a limit of 20 (only 8 above 30).
- Distance: refused faces are 95 to 127 px tall (minimum 80) and 14.8 to 19.9 percent of the picture height (minimum 20); the percent rule refuses them.
- Position: refused faces lie 25.0 to 38.8 percent from the centre (limit 25).
- Live face: 26 real faces scored 0.0 to 0.6 against 0.58; 19 lie between 0.40 and 0.58.
- Matching: every refused search photo matches its own enrolled photo (lowest similarity 0.56, line 0.42); with a line of 0.50 no different-person pair of 3,306 reaches it, and the real misses stay at 3 of 58.
- Gaps in the product: a tenant could hold only four values (match line, smallest face in pixels, one head angle, live pass mark). Face height in percent and distance from the centre could not be set per tenant; the one head angle could only tighten pitch and roll; the live pass mark could not go below 0.58.

## 3. Change (approach A)
| # | Change | Where |
|---|---|---|
| 1 | Five new tenant parameters (whole numbers), entries of the parameter catalogue (PLT-05): `min_face_height_percent` 20 (5 to 60), `max_centre_offset_percent` 25 (10 to 50), `max_yaw_deg` 25 (5 to 45), `max_pitch_deg` 20 (5 to 45), `max_roll_deg` 20 (5 to 45). The ranges equal the group-limit ranges. The tenant asks with a reason, the platform administrator approves or sets directly; every step is recorded (as for the four older values). | libs/parameters |
| 2 | Migration **0039**: five nullable columns on `tenant_policy` (NULL = platform standard). An approved value is mirrored into its column. | migrations, libs/parameters |
| 3 | Policy view `GET /admin/v1/policy` returns nine values, nine defaults and nine ranges. | libs/policy |
| 4 | The photo gate of enrol, verify and identify, and the frame guide (`inspect-frame`), use the tenant's limits: platform standard, then tenant, then the group's own limits (R125). A per-axis tenant limit overrides the single head angle and may loosen it. | libs/pipeline, apps/recognition_api, apps/admin_api |
| 5 | The lowest live-person pass mark moves from 0.58 to **0.45**; the default stays 0.58. The floor is a platform setting `FDAPI_POLICY_LIVENESS_FLOOR_PCT` (default 45, allowed 30 to 58), read at start; it is not a console value. | config/policy.py, catalogue |
| 6 | Console (Match Strictness and Policy): nine fields in two sections ("Matching and the live-person check", "Photo quality limits"), and the button "Fill in the values for photos from phones" (a preset, nothing is sent until the Administrator asks for approval). Platform parameter pages know the five new keys. | frontend |
| 7 | Dedicated customer release note with the values set for the customer's tenant; testing pack updated. | Docs/customer-testing, Docs/releases/R133 |

## 4. Values (phone preset, for the customer's tenant)
Match line 0.50; live-person pass mark 0.50; smallest face 60 px; head angle 35; face height 15 percent; distance from the centre 35 percent; yaw 35; pitch 35; roll 25. Applied to the customer's tenant **after** their stranger and fake-photo test. Platform standard values are unchanged for every other tenant.

## 5. Contract and data change
Additive. `GET /admin/v1/policy` has four more values in `policy`, `defaults` and `ranges` (clients that read four keep working). Four more keys of `/admin/v1/parameters` and `/admin/v1/parameter-requests` (`key` values). The lowest accepted value of `liveness_threshold_pct` is 45 (was 58). No device-API request or reply changes. Migration 0039 adds nullable columns only (down: drops them).

## 6. Safety
- Ranges stay the ceiling: a value outside stops the request; a tenant Viewer, a platform person without the approval right and a device key cannot change a tenant's values; the tenant always comes from the session or key.
- Lowering the live pass mark below 0.58 is the only change that can raise false accepts; it is held back for the customer until their fake-photo test (print and screen attacks) and, even then, is set per tenant.
- Tenants that save nothing behave exactly as R132 (tested).

## 7. Artifacts changed or added
FRD addendum v0.13 (FR-021.7, FR-021.8, FR-021.9, FR-033.7); HLD v0.16; workflows; EPIC-TEN-06, EPIC-API-04, EPIC-PLT-05, EPIC-API-03, EPIC-SEC-01 (stories US-TEN06-020, US-TEN06-021, US-API04-020, US-PLT05-030, US-API03-030, US-SEC01-030, with sub-tasks and test cases); LLD changes; RTM; OpenAPI export; runbook; customer testing pack; release R133 (RELEASE, PRD and TASKS of S258 and S259, customer release note); pipeline status; pending epics; master index; review site.

## 8. Status
Built and tested on the branch (back end, front end, replay). Pushed on the branch; merged to main after the owner's review; not deployed until the owner says so.
