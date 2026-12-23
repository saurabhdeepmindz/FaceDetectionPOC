# Customer Release Notes (CRN) - Release R133, 23 December 2026

Customer Name: XYZ

Status: the new version is live on our platform since 23 December 2026. The values in section 4 are prepared; they are applied to your tenant as described in section 7 and section 8.

Release note for your organisation's project and operations team. Product: FaceDetectAPI (FDAPI).

## 1. What you reported
Your test of 22 December 2026 used 558 people in three datasets.

| | Result |
|---|---|
| Enrolled | 387 of 558 (69.4 percent) |
| Refused at enrolment | 171 (30.6 percent) |
| Right person found, among those enrolled | 328 of 387 (84.8 percent) |
| Search photos refused before any search | 56 of the 59 searches that failed |

The reasons for the 171 refused enrolments: head tilt 79, face too far 35, live-face check 26, face off centre 23, duplicate 3, blurry 2, several faces 2, head turned 1.

You asked us to tune the system for your photos, mainly for head tilt, face distance and position, and the live-face check.

## 2. What we found in your photos
We ran your original photos (not the small copies in the workbook) through the same checks the service uses. We reproduced the service's decisions for 168 of the 171 refused enrolments and for all 56 refused searches. This shows that our test matches what the service did.

1. **Head tilt.** The refused photos tilt 20.1 to 35.2 degrees up or down. The standard limit is 20. Most are ordinary front-facing phone selfies.
2. **Face size rule.** The refused faces are 95 to 127 pixels tall, so the pixel rule (80) was met. They fill 14.8 to 19.9 percent of the picture height, and the standard asks for 20 percent. The percent rule refused them. The same type of rule refused faces 25 to 39 percent from the centre (standard limit 25 percent).
3. **Live check.** All 26 refused photos look like real people taking a selfie. Their scores were 0.0 to 0.6 against a pass mark of 0.58. Nineteen of them scored between 0.40 and 0.58.

The matcher itself was not the problem. Every refused search photo does match the person's own enrolled photo.

## 3. What we changed
- **Five new limits for each tenant.** Smallest face height (percent of the picture), largest distance from the centre, and the largest head turn, head nod and head roll. Until now only four values could be set per tenant, and these five could not.
- **A lower floor for the live-person pass mark.** The lowest value your tenant may hold goes from 0.58 to 0.45. The standard value stays 0.58.
- **A preset button** on the page Match Strictness and Policy: "Fill in the values for photos from phones". It fills the form with the values in section 4. Nothing is sent until your Administrator asks for approval.

The standard values for every other tenant do not change. A tenant that saves nothing behaves exactly as before.

## 4. The values for your tenant
Names are as shown on the console page Match Strictness and Policy.

| Name on the console | Old standard value | New value | Allowed range |
|---|---|---|---|
| Match strictness | 0.42 | 0.50 | 0.30 to 0.60 |
| Minimum face size (pixels) | 80 | 60 | 40 to 300 |
| Largest head angle (degrees) | 25 | 35 | 5 to 45 |
| Live-person pass mark | 0.58 | 0.50 | 0.45 to 0.95 |
| Smallest face height (percent of the picture) | 20 | 15 | 5 to 60 |
| Largest distance from the centre (percent) | 25 | 35 | 10 to 50 |
| Largest head turn left or right (degrees) | 25 | 35 | 5 to 45 |
| Largest head nod up or down (degrees) | 20 | 35 | 5 to 45 |
| Largest head roll (degrees) | 20 | 25 | 5 to 45 |

A value outside its range is refused and nothing is saved.

## 5. What we measured on your own photos
We replayed your 289 original photos with the values above and with the old standard values.

| | Your run | With the new values (estimate) |
|---|---|---|
| Enrolled, of 558 | 387 (69.4 percent) | about 525 to 528 (about 94 percent) |
| Right person found, of those enrolled | 328 of 387 (84.8 percent) | about 374 of 387 (about 96.6 percent) |
| Wrong person found | none seen | none |

- Of the 171 photos refused at enrolment, 141 now pass the photo checks.
- Of the 59 search photos, 49 now pass the photo and live checks. Of these, 46 find the right person, 3 find nobody (the same three real misses as in your run) and none finds the wrong person.
- Different people: we compared 3,306 pairs of different people from your sheet. At match strictness 0.50, no pair reached the line.
- Head tilt, distance and position are no longer the main reasons for refusal. Refusals for these three fall from 79, 35 and 23 to 3, 1 and 2.

These numbers are an estimate. They come from one site and from 171 enrolment photos and 59 search photos. They compare only the people in your sheet, not strangers. This is why we ask for the test in section 7.

## 6. What stays refused, and why
These refusals are deliberate and the new values do not change them.

- **Blurry photos.** The face cannot be matched reliably.
- **More than one face.** The service cannot tell whose face to use.
- **Very small or very far faces.** Below 60 pixels or 15 percent of the picture height, the face has too little detail.
- **The strictest live-check cases.** Photos that score under the pass mark still fail. About 17 of your 171 refused photos still fail the live check with the new values.
- **Duplicates.** A person who is already enrolled is not enrolled twice (3 in your test).

## 7. What we need from you before the live-person pass mark and match line are switched on
The lower live-person pass mark (0.50) and the stricter match line (0.50) are the only changes that need proof on strangers and fake photos. We will apply them to your tenant after you send us the result of this test.

1. About **100 people who are not enrolled**. Send each one's photos as a search (identify) and as a check against another person's ID (verify). Nobody should be accepted.
2. About **50 fake attempts**: a printed photo of an enrolled person and a photo of a person shown on a phone screen. Send them as normal checks. None should be accepted as a live person.

The exact steps are in "Test for strangers and fake photos" (section 9) of `TESTING-STEPS.md` in the customer testing pack. Send us the filled checklist and the request_id of any call that gave an unexpected answer, the same way you sent your report of 22 December 2026.

Your test passes when no stranger is accepted and no printed or screen photo is accepted as live. If one is accepted, we will not switch the new values on for those two settings. We will talk with you first.

## 8. How the values are applied, and how to go back
**To apply.** Your Administrator opens Match Strictness and Policy, presses "Fill in the values for photos from phones", changes any value if needed, writes a reason and asks for approval. Our platform administrator approves it. Or, on your request, our platform administrator sets the values for your tenant directly. The new values are in use within about 30 seconds of the approval. Every change is recorded and listed in **Parameter History**: who asked, who decided, when, the old and the new value, the reason and the note. (The "Policy changes" table in the Audit Log Viewer does not list these changes.)

**To go back.** Ask us for the standard values (the old column in section 4). We set them and they are in use within about 30 seconds. Nothing is lost: people already enrolled stay enrolled.

## 9. What you will see
- The page Match Strictness and Policy shows nine values in two groups: "Matching and the live-person check" and "Photo quality limits".
- A new button "Fill in the values for photos from phones". It only fills the form.
- After approval, more phone selfies are accepted at enrolment and at search. Refusals for head tilt, distance and position drop sharply.
- The refusal messages and their codes are the same as before. Blurry photos, photos with several faces and very small faces still get their usual refusal.
- The device API (the calls you send) does not change. No new setting is needed in your own systems.

## 10. Cautions and risks of what you asked for
You asked for more tolerance on head tilt, distance and position, and for an easier live-face check. Each of these trades some safety or accuracy for more accepted photos. Please read this section before the values are switched on.

| What was loosened | What you gain | What you risk | What we advise |
|---|---|---|---|
| **Head tilt, turn and roll** (nod 20 to 35, turn 25 to 35, roll 20 to 25 degrees) | Ordinary phone selfies are accepted. | A face seen at a large angle gives a weaker record. The same person, later seen straight on, scores lower and may not be found. | Where you can, enrol the straightest photo you have. Treat the photos near the limit as lower quality. |
| **Face size and position** (height 20 to 15 percent, centre 25 to 35 percent, size 80 to 60 pixels) | Farther and off-centre faces are accepted. | Small faces carry less detail, so matches are less certain and more people are not found. A face near the edge may be partly cut. | Keep 60 pixels and 15 percent as the lowest values. Do not go lower. |
| **Live-person pass mark** (0.58 to 0.50) | Real people photographed on phones are no longer refused as fakes. | This is the main safety trade-off. The lower the pass mark, the more likely a good fake, such as a printed photo or a face on a phone screen, is accepted as a live person. The check works on one photo and cannot stop every fake. | Switch it on only after your fake-photo test (section 7). Keep 0.58 where a fake would matter most. Use the head-turn or flash step at gates that need more safety. |
| **Match strictness** (0.42 to 0.50, stricter) | Fewer wrong people accepted. None of 3,306 pairs of different people reached 0.50. | Some real people are no longer found, because their two photos differ in angle or light. In your sheet 3 real people were still missed. | We recommend this value together with the looser photo limits, since the looser limits bring in weaker photos. |

**Stored photos are not live people.** The live-person check is built for a camera that sees a person in front of it. Photos kept on file, or photos of photos, can look like fakes to it, and a lower pass mark also lets real fakes pass more easily. If photos are uploaded from files, the result of the live check is not proof that the person was present.

**The evidence is limited.** The figures come from one site, 171 enrolment photos and 59 search photos, and compare only the people in your sheet. We have not tested strangers outside your sheet, fake photos, or a live camera. Section 7 is the test that closes this gap.

**What to watch after switching on.**

- the share of people who are not found (in the Dashboard); a rise means the match line is too strict for your photos;
- search results with a similarity close to the match line, which are the least certain;
- any report of a person accepted who should not have been. Tell us at once with the request_id, and we will set the standard values back within about 30 seconds.

**How to lower the risk.** Start with one gate or one group; keep the standard values on gates where a wrong acceptance matters most (a group can hold its own stricter limits); review the first two weeks of results with us; and go back to the standard values if anything looks wrong (section 8).

## 11. Test of the new version before release (23 December 2026)
We ran your photos through a complete copy of the new version: console, approval, device API and database. We used a test tenant, not yours, first on a local copy and then on the live platform; both gave the same results. The service started with the standard values; then the tenant asked for the section 4 values and the platform administrator approved them.

| | With the standard values | With the section 4 values |
|---|---|---|
| Enrolment, 40 of your photos (new people) | 0 enrolled (40 refused: head tilt 20, live check 7, off centre 6, too far 5, other 2) | 28 enrolled (12 refused: live check 4, head tilt 2, off centre 2, other 4) |
| Search, 29 people who are enrolled | 0 found (all refused before the search) | 23 found as the right person; 6 refused (live check 5, several faces 1) |
| Search, 30 people who are not enrolled | 0 accepted (3 searched, none found; 27 refused) | 0 accepted (26 searched, none found; 4 refused) |
| Wrong person found | 0 | 0 |

- A value outside its range (head turn 60 against 5 to 45) was refused on the page in words, and the request button stayed off.
- All nine values were approved, saved and listed in Parameter History with who asked, who decided and the old and new value.
- With the standard values the service gave the same refusals as in your test of 22 December 2026 (head tilt, too far, off centre, live check).
- The people "not enrolled" in this test are other people from your sheet, not independent strangers; no fake photos were used. This is why section 7 remains your acceptance test.
