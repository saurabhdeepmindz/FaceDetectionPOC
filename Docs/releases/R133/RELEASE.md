# Release R133 - Stored-photo tuning (sprints S258, S259)

Built on tag `R132` on branch `release/R133-stored-photo-tuning`, merged into main (f4d8d74) and pushed on 23 Dec 2026. Deployed to Railway on 23 Dec 2026 from main 5de19dc: admin-api (migration 0039 ran), recognition-api and console, all SUCCESS. No tenant has the preset yet.

## Why
Customer testing of 22 Dec 2026 refused many photos for head tilt, face size and position, and the live-person check. Evidence: `Docs/reports/CUSTOMER-FEEDBACK-ANALYSIS-2026-12-23.md`. Change request: CR-FDAPI-0003.

## Scope
- Five tenant gate limits (face height, centre offset, yaw, pitch, roll) as catalogue parameters, mirrored into `tenant_policy` (migration 0039). Set only through the parameters flow; the platform range stays the ceiling.
- Live-person pass-mark floor lowered from 0.58 to 0.45 (platform setting `FDAPI_POLICY_LIVENESS_FLOOR_PCT`); the default stays 0.58.
- Console: nine values on the Match Strictness and Policy page and a "photos from phones" preset. Every change is audited.
- Customer release note with the parameter values, runbook, testing steps and checklist rows R133-8.1 to R133-9.6.
- Stories US-TEN06-020, US-TEN06-021, US-PLT05-030, US-API04-020, US-API03-030, US-SEC01-030 (36 mapped test cases). FRD addendum v0.13, HLD v0.16, epics, LLD changes, RTM updated.

## Test results
| Check | Result |
|---|---|
| Backend full suite | all pass. The one earlier failure (`test_create_app_sets_enrolment_pipeline_when_stand_ins_enabled`) was a test fixture missing a valid cipher key; fixed, test now passes |
| Frontend vitest | 1411 passed |
| Frontend typecheck, unsafe-html lint, structure check | clean |
| Backend structure check | 0 violations |
| Playwright `policy.spec.ts` | 12 passed |
| PostgreSQL gate (migrations up/down/up, tests/postgres) | 106 passed on the re-run. The earlier timing failure (`test_recall_and_search_time`, 5.16 ms against 5.0 ms) was machine noise and did not repeat; the limit is unchanged |
| Acceptance replay on the customer's original photos | see `Docs/reports/R133-ACCEPTANCE-REPLAY-2026-12-23.md`: with the preset, 141 of 171 enrolled and 46 of 59 found, 0 wrong person |

## End-to-end run (23 Dec 2026)
Cases and results: `Docs/releases/R133/test-results/TESTCASES-R133-E2E-v0.1.md`. On a complete local copy with the customer's photos: 0 of 40 enrolled with the standard values, 28 of 40 with the preset; 23 of 29 enrolled people found as the right person, 0 wrong person, 0 of 30 non-enrolled people accepted. The same run on the deployed Railway services gave the same figures (test tenant offboarded afterwards). Not run: fake photos, independent strangers, a real camera.

## Open points
- The preset is not applied to the customer's tenant until they run the stranger and fake-photo test.
- Wireframe WF-13 still shows four values; regenerate after review.
- Generated story, test-case and RTM files were appended to by hand because the generators are not in the repo. Epic .docx files were not rebuilt.
- Customer release note uses the placeholder "Customer Name: XYZ"; replace it by hand before sending.
- Tag `R132` is local until pushed.

## Pending epics
See `Docs/releases/planned/PENDING-EPICS.md` and `Docs/Pipeline/PIPELINE-STATUS.html`.
