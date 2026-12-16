# Device API test report - Railway, 16 December 2026 (round 1 and round 2)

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

## Round 2: new photos, independent accuracy (16 December 2026, later)
The owner added more straight photos for Akhil, Baldev, Dharmendra, Samarth, Saurabh and Shubham. Each is a different photo from the enrolment photos, so these results are independent. 26 photos passed the quick check; each was used on verify against every enrolled id (6 ids) and on identify: 182 calls. 13 calls hit the per-minute limit and were repeated after a pause.

| Measure | Result |
|---|---|
| Same person, new photo, passed the gate | 12 of 12 matched; similarity 0.515 to 0.79, mean 0.69, against the 0.42 threshold |
| Different person, passed the gate | 60 calls, 0 accepted; highest similarity 0.261, mean 0.098 |
| Identify, passed the gate | 12 of 12 right person, 0 wrong |
| Look-alike flag | `ambiguous_match` false in every answer (no look-alikes in the group) |
| Speed | average 0.92 s, 95th percentile 1.35 s |

The gap between the lowest same-person similarity (0.515) and the highest different-person one (0.261) is wide, and the threshold 0.42 sits inside it. This is a small sample (5 people, 12 genuine and 60 impostor comparisons that reached matching), not the ABC evaluation.

**Photos refused by the gate (about half of the new ones).** 13 of the 25 genuine verify calls and 14 of 26 identify calls were refused before matching: 8 HEAD_TILTED_AWAY (head tilted up or down about 21 to 25 degrees; photos up to 19.9 degrees passed), 4 TOO_BLURRY, 1 MULTIPLE_FACES (a second face in the background), 1 SPOOF_DETECTED_PASSIVE_PAD. The last is a real photo of Saurabh flagged as a fake by the single-photo live-person model: one false rejection in 13 checks of that kind, to be watched when the ABC photos are measured. Camera at eye level and chin level would avoid most of these.

**Finding: the quick check is more lenient than the real check.** `inspect-frame` answered ready for photos with a head tilt of 20.7 to 24.6 degrees (and for blurry, two-face and flagged photos), which verify and identify then refused. A terminal that uses the quick check to decide when to send would send photos that fail. To review: make inspect-frame use the same limits and the same blur, face-count and live checks as the real call, or say in the guide that it is only a guide.

**Still not shown:** an unknown person (Baldev) answered `not_matched`, because all four of his photos have the head tilted up or down more than about 20 degrees. One photo of him with the chin level, and one for Naresh (not enrolled yet), would complete the picture.

**Test data in the kesri tenant** is now about 330 check calls in all.
