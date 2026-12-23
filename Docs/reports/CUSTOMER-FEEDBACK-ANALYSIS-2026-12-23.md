# Customer testing feedback: analysis of the rejected photos (23 December 2026)

Source: `Docs/customer-testing-feedback/` (Customer-Feedback.txt and the workbook "FDAPI - Face Recognition Service Dec2026.xlsx", generated 22 December 2026). Scripts: `Docs/customer-testing-feedback/analysis/` (read-only; their paths point to a local scratch folder and need the models in `source-code/models`).

## The customer's request
"Identification works well for most enrolled faces, but many images are being rejected, mainly due to head tilt, face distance/position and the live face check. Can you tune the system to suit our requirement?"

## Test result (558 people, three datasets)
| Dataset | People | Enrolled | Enrol rejected | Search success (enrolled only) |
|---|---|---|---|---|
| 1 (photos 1 month old) | 280 | 82.5% | 17.5% | 90.0% |
| 2 (latest photos) | 78 | 50.0% | 50.0% | 94.9% |
| 3 (older photos) | 200 | 58.5% | 41.5% | 70.9% |
| Total | 558 | 69.4% | 30.6% | 84.8% |

Enrolment rejections (171): head tilt 79, too far 35, live face 26, off centre 23, duplicate 3, blurry 2, several faces 2, head turned 1. Search failures (59): 56 refused by a gate before any search; 3 searched and nobody found.

## Method
All 289 photos of the workbook (171 enrolment, 59 enrolled and 59 search photos) were downloaded from the S3 links of the workbook (the embedded copies are 82x110 thumbnails and do not reproduce the server). The project's own detector, head-pose reader, live-person model and matcher were run on each. The server decisions were reproduced for 168 of 171 enrolment rejections (the other 3 are database duplicate cases) and 56 of 56 search refusals. Customer photos are not stored in the repository.

## Findings
1. Head tilt: the 79 refused photos measure 20.1 to 35.2 degrees of pitch (median 23.5) against a limit of 20; only 8 are above 30. They are ordinary frontal selfies.
2. Face distance: the 35 refused faces are 95 to 127 px tall (minimum 80 px) and 14.8 to 19.9 percent of the picture height (minimum 20 percent). The percent rule, not the pixel size, refuses them.
3. Position: the 23 off-centre faces are 25.0 to 38.8 percent from the centre (limit 25).
4. Live face: all 26 refused photos look like real live selfies. Their scores are 0.0 to 0.6; 19 of 26 lie between 0.40 and 0.58 (pass mark 0.58). Most passing photos score 0.9 or more.
5. Matching: every refused search photo matches its own enrolled photo (lowest similarity 0.56, median 0.73, line 0.42), so relaxing the gates costs no matching accuracy. The 3 "nobody found" are genuine misses (0.07 to 0.31).
6. Different people: with a line of 0.42, 8 of 3306 different-person pairs (0.24%) reach the line; at 0.45: 2; at 0.48: 1; at 0.50: 0. Real people missed stay at 3 of 58 for lines 0.42 to 0.55. In 171 enrolment photos, 42 photos have a different person at or above 0.42 (look-alikes). A line of 0.50 is recommended for this tenant.

## What the settings would rescue (originals, all 171 enrolment and 56 refused search photos)
| Setting | Enrolments rescued | Search refusals rescued |
|---|---|---|
| Tilt 30 degrees | 67 | 27 |
| Tilt 35 | 74 | 27 |
| Tilt 35, height 15% and 60 px, centre 35% | 122 | 40 |
| plus yaw 35 | 124 | 42 |
| plus live pass mark 0.50 | 137 | 46 |
| same, pass mark 0.40 | 146 | 47 |

## Limits of this analysis
- One site, 171 and 59 photos; the different-person check uses only the people in the report, not strangers.
- No fake-photo samples (print, screen), so the lower live pass mark is not yet proven safe.

## Decision (owner, 23 December 2026)
Approach A: tenant-level gate limits (height percent, centre offset, yaw, pitch, roll) and a lower platform floor for the live pass mark (0.45; default stays 0.58), per tenant and configurable; a console preset; a dedicated customer release note with the values set; release R133 on its own branch; values for the customer's tenant are applied after the customer's stranger and fake-photo test. Change request: CR-FDAPI-0003.
