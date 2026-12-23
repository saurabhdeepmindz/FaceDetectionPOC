# R133 end-to-end test cases and results

Version 0.1, 23 December 2026. Release R133 (S258, S259). Run twice by the project team: first on a complete local copy of the release, then (23 December 2026, evening) on the deployed Railway services with a test tenant `R133E2E` that was offboarded afterwards. The local copy had: PostgreSQL 16 with migrations to 0039, Redis, admin API, recognition API with the real models, and the console in a browser. A new test tenant was used each time (not a customer tenant). The photos are the customer's originals of 22 December 2026; they are customer data and are not in the repository. The script is `Docs/customer-testing-feedback/analysis/e2e_r133.py`.

Method: the tenant started with the platform standard values. The 40 first-dataset enrolment photos and the 59 search photos were sent through the device API. The tenant Administrator then pressed the preset, asked for approval, a platform administrator approved, and the same photos were sent again after 45 seconds (the check reads saved values within 30 seconds). 29 of the 59 people were enrolled (the stored photo of each); the other 30 were not enrolled and act as strangers.

| Test case | Story | Steps and expected result | Result on 23 Dec 2026 |
|---|---|---|---|
| TC-TEN06-021-E01 | US-TEN06-021 | Open Match Strictness and Policy as tenant Administrator; press "Fill in the values for photos from phones". The nine fields show 0.50, 60, 35, 0.50, 15, 35, 35, 35, 25 and nothing is sent. | Passed |
| TC-TEN06-020-E01 | US-TEN06-020 | Type head turn 60 (range 5 to 45). The page says the value is outside the range and "Ask for approval" stays off. | Passed |
| TC-PLT05-030-E01 | US-PLT05-030 | Ask for approval with a reason; as platform administrator approve all nine. Each shows old and new value. The values are stored in the tenant policy (15, 35, 35, 35, 25, 0.5, 60, 35, 0.5) and the tenant's page shows them. Parameter History lists who asked, who decided, the old and new value, reason and note. | Passed (9 of 9 approved) |
| TC-API04-020-E01 | US-API04-020 | Standard values: the 40 enrolment photos and 29 enrolled people's search photos are refused as in the customer's run (head tilt, too far, off centre, live check). | Passed: 0 of 40 enrolled; 0 of 29 searches reached the matcher |
| TC-API04-020-E02 | US-API04-020 | After approval, the 40 enrolment photos: most are accepted. | Passed: 28 of 40 enrolled (12 refused: live check 4, tilt 2, off centre 2, other 4) |
| TC-API04-020-E03 | US-API04-020 | After approval, search with the 29 enrolled people: the right person is found, no wrong person. | Passed: 23 found correctly, 0 wrong person, 6 refused (live check 5, several faces 1) |
| TC-TEN06-020-E02 | US-TEN06-020 | After approval, search with the 30 people who are not enrolled: nobody is accepted. | Passed: 0 accepted (26 not matched, 4 refused) |
| TC-API03-030-E01 | US-API03-030 | Floor setting `FDAPI_POLICY_LIVENESS_FLOOR_PCT`: 30, 45 and 58 accepted; 29, 59 and text refused at start; the lowest pass mark follows it (45 gives 0.45; 40 gives 0.40). | Passed (run by hand against the settings and range code) |
| TC-PLT05-030-E02 | US-PLT05-030 | Migration 0039 up, down to 0038 and up again on a database holding a tenant policy row: the row keeps its four values; the five new columns are empty and are dropped by the downgrade. | Passed |
| TC-SEC01-030-E01 | US-SEC01-030 | The customer release note holds the nine values with old value and range, the measured results, the cautions and risks (section 10) and the end-to-end results (section 11). | Passed (document review) |
| TC-API03-030-E90 | US-API03-030 | Fake photos (printed, on a phone screen) are not accepted as live at pass mark 0.50. | **Not run.** This is the customer's acceptance test (section 7 of the release note). No fake photos were available to us. |
| TC-TEN06-020-E90 | US-TEN06-020 | About 100 independent strangers are not accepted at match line 0.50. | **Not run.** The people used here are other people from the customer's own sheet. |
| TC-API04-020-E04 | US-API04-020 | The same run on the deployed Railway services (console, admin API, recognition API) with a new test tenant: standard values, preset, approval, same photos. | Passed: identical to the local run: standard 0 of 40 enrolled and 0 of 29 found; after approval 28 of 40 enrolled, 23 of 29 found as the right person, 0 wrong person, 0 of 30 non-enrolled people accepted; range error shown; 9 of 9 approved and in force on the page |

## Findings
- **Railway gave the same figures as the local run**, photo by photo.
- **Live check is the largest remaining refuser.** With the new values 4 of 40 enrolment photos and 5 of 29 search photos still fail the live check, 6 genuine people in the 29 searches were not found for that reason or for several faces.
- **No wrong person was found** before or after, and none of the 30 non-enrolled people was accepted.
- The audit "Policy changes" table in the Audit Log Viewer stays empty for changes made through approval; they are listed in Parameter History. The release note and the runbook say so.
- The platform limit of 60 calls a minute for one key applies to a test run; the script waits between calls.

## Not in scope of this run
Real camera or phone use; fake photos; independent strangers; the group limits screen; the value-outside-range refusal for the other eight fields (covered by automated tests TC-TEN06-020-J30 and the unit tests).
