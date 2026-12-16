# Device API test report - Railway, 16 December 2026

Run by Claude against the device API on Railway (https://recognition-api-production-85723788.up.railway.app) with a key of the test tenant "kesri". The local PC run was skipped by the owner. Console steps were not run (no browser tool). Results per step are in `TESTING-CHECKLIST-RESULTS-2026-12-16.xlsx`; every call is on its second sheet.

## Result in one line
27 steps Done, 19 Not possible (console and e-mail steps, or a photo that the gate refuses), 0 Failed. No wrong person was accepted in 42 impostor calls.

## What was proven
| Area | Result |
|---|---|
| Enrol | 6 of 7 people enrolled; the seventh (Naresh) refused HEAD_TILTED_AWAY on every combination of his photos (frontal photo tilted up or down about 21 degrees) |
| Verify | Matched with similarity 1.0 (threshold 0.42) for the same file used at enrolment; also with a 2-photo burst |
| Wrong person | 42 impostor calls: 25 `not_matched` (highest similarity 0.366), 17 refused by the gate, 0 accepted |
| Identify | Right person for 5 of 6; `ambiguous_match` field present and false |
| Refusals | Tiny face ROAMING_TOO_FAR; blank and black pictures NO_FACE; head turned about 62 degrees HEAD_TURNED_AWAY; mismatched sizes INVALID_IMAGE; wrong or missing key 401; id never enrolled USER_NOT_ENROLLED |
| Frame guidance | Good picture ready; tiny face not ready with the hint "Step closer." |
| Live-person | `live`, LIVE_MULTI_FRAME_VERIFIED |
| Duplicate guard | DUPLICATE_FACE_DETECTED, nothing saved |
| Telemetry | summary, parameters, evaluations and steps answer 200 with the key and 401 without |
| Speed | 79 calls: average 1.15 s, 95th percentile 2.25 s, slowest 3.9 s on the small Railway server |

## What this does not prove
- The 1.0 similarities use the same photo as at enrolment. Each person has only one frontal photo, so an independent same-person match could not be measured. The only independent same-person sample, Saurabh's webcam photo, was refused as too blurry, and his phone photo has the face too small.
- An unknown person identified as `not_matched` could not be shown: Baldev's only frontal photo is refused for head tilt.
- Accuracy figures (false accept and false reject rates) need ABC photos and the evaluation run.

## Findings to act on
1. **Railway runs real models** (`PIPELINE_STAND_INS=false`). Our documents still say Railway runs stand-ins: the pending-epics list, the pipeline status, `Docs/runbook/DEVICE-API-TEST.md` and the note in step 24 of the testing steps. They need a correction.
2. **The helper cannot send one photo.** `fdapi_test.py` always sends `frames`, which needs 2 to 5 photos. A one-photo check (the gate PC case) uses the field `image`. Suggest a `--single` option and a line in the steps.
3. **The three photos per person are a head-turn sequence** (frontal, left, right). Good for the head-turn challenge, but a single-photo check needs a second frontal photo of each person to measure accuracy.
4. **A key without the erase permission gets 403** on `DELETE /v1/faces/{id}`. The testing steps should say which key scopes the erase test needs.
5. **Credential note:** during the run, the kesri key was shown once in my working output (a mistake in a command that was meant to hide values). It is a test key; please revoke it in the console now. The folder `Docs/customer-testing/testing-keys/` is excluded from git on this machine and must never be committed.
6. **Local stack:** the local device API served a blank `/docs` page because its image was from 10 December. I rebuilt it from the current code (migrated to 0038). `/docs` now has the corrected content policy. Local console sign-in needs a new Super Admin set-up link, as the old one expired.

## Test data left in the kesri tenant
Enrolled people E-T01, E-T02, E-T03, E-T05, E-T06 and E-T07 in group site-1, and about 130 check calls from my runs. They show on the tenant's Dashboard (Recent checks, decision mix) and in Usage. Delete the people from the Registered directory, or offboard the tenant, when you are done.
