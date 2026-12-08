# Sub-tasks US-TEN03-009 Uploads use the same quality and live-person gate as the enrolment API (v0.1)

FaceDetectAPI (FDAPI) - Phase 1 - draft v0.1 - 5 December 2026 - Author: Deepmindz

Colours: text in {blue}blue{/blue} is Suggested - to confirm; text in black is stated in the story, the LLD or the decision register. Paths are relative to `source-code/`. Sizes are relative; hours are shared out at sprint planning.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives the cards of one story: the file, the class and method, what to do, what it needs, the test written first and when it is done. The LLD reserved the IDs; none is changed here.

| Item | Value |
|---|---|
| Story | US-TEN03-009 Uploads use the same quality and live-person gate as the enrolment API (INT) |
| Epic | EPIC-TEN-03 |
| Built from | LLD-EPIC-TEN-03-employee-photo-upload-v0.1.md (slices 6.9); stories.json v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`) |
| Sub-tasks (cards) | 2 |
| Criteria | 3 (2 functional, 1 security) |
| Pseudo-code | Not yet written (pass 2). Each card points to the LLD steps; the pseudo-code is copied from the LLD when pass 2 exists |
| Version | v0.1 draft, 5 December 2026 |

**Test-letter note.** J is a unit test (pytest for the back end, Vitest for the front end), P a pytest API test, E a Playwright journey, S a security test, UX a screen-state check. A full test id is `TC-TEN03-009-<letter><nn>`.

## 2. Acceptance criteria and tests

One row per criterion. A functional criterion has the pair P (API) and E (journey); a security criterion has one security test S. The functional numbers count in order; security criteria are counted separately.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN03-009-A1 | AC-TEN-10-03 | Given a single photo that is refused by the quality or live-person check, when the admin enrols it through the console, then it is refused with the same reason code as the same photo sent to the enrolment API. | TC-TEN03-009-P01, TC-TEN03-009-E01 | ST-TEN03-009-IN-01 |
| TEN03-009-A2 | AC-TEN-10-07 | {blue}Given a bulk upload, when each photo is processed, then it passes the same gate as one made through the API (FR-011), and a refusal of one photo does not stop the others.{/blue} | TC-TEN03-009-P02, TC-TEN03-009-E02 | ST-TEN03-009-IN-01 |
| TEN03-009-A3 | AC-SEC-TEN-10-09 | Given the logs, error replies, job results and storage after a single and a bulk upload, when they are scanned, then no photo, face template or vector is found, and error messages do not echo the photo. | TC-TEN03-009-S01 | ST-TEN03-009-IN-01 |

Test files. J: ST-TEN03-009-IN-01 (file named on the card).
The test files are the cards of this story (section 5).

## 3. What must exist first

| Needed | From | Why | Stand-in until it exists |
|---|---|---|---|

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN03-009-IN-01 | P01, E01, P02, E02, S01 | Write these tests first; they close the story |
| 2 | ST-TEN03-009-IN-02 | none of its own | FakeQualityGate: assess (good, no face, two faces, too small, spoof by file name) |

## 5. The sub-tasks

### ST-TEN03-009-IN-01 EnrolParityJourney: same photos through console single, bulk and the enrolment A

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_enrol_console_vs_api_parity.py` (New) |
| Classes and methods | EnrolParityJourney: same photos through console single, bulk and the enrolment API; same reason codes; scan for photo bytes |
| What to do | Write the tests of the story from the criteria in section 2: EnrolParityJourney: same photos through console single, bulk and the enrolment API; same reason codes; scan for photo bytes. Each test starts as a failing placeholder and becomes real as the cards are built.<br>What the LLD says this test proves: sample photos (good, no face, two faces, too small, photo of a photo) through single, bulk and the enrolment API give the same reason codes and quality figures, and a scan of logs, queue, staging and reports finds no photo bytes; the test records the tier of each run (B-08). |
| Depends on | Nothing in this story |
| Test first | This card holds: P01, E01, P02, E02, S01. Full ids `TC-TEN03-009-...`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 |
| OWASP | A02 · AC-SEC-TEN-10-09 · Given the logs, error replies, job results and storage after a single and a bulk upload, when they are scanned, then no photo, face template or vector is found, and error messages do not echo the photo. The control class is built in ST-TEN03-001-BE-07, ST-TEN03-001-BE-18, ST-TEN03-003-BE-13, ST-TEN03-004-BE-03; this card keeps it true on this story's route or screen. |
| Done when | every test of the story exists, failed for the right reason before the code, and passes at the end; S tests are saved under `.../test-results/security/`; the security test S01 of AC-SEC-TEN-10-09 passes, and `@owasp A02 AC-SEC-TEN-10-09` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-009-IN-02 FakeQualityGate: assess (good, no face, two faces, too small, spoof by file name

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/fakes/fake_quality_gate.py` (New) |
| Classes and methods | FakeQualityGate: assess (good, no face, two faces, too small, spoof by file name) |
| What to do | Write the stand-in: FakeQualityGate: assess (good, no face, two faces, too small, spoof by file name). Used only in tests and only when the stand-in switch is on.<br>DR-17: The stand-in is bound only when `PIPELINE_STAND_INS=true`; the production profile refuses it.<br>Behaviour: as the LLD 6.9 class row says. |
| Depends on | ST-TEN03-009-IN-01 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN03-009-IN-01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 |
| Done when | the stand-in answers every case the tests name and the production profile refuses it; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

## 6. Trace of the sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-TEN03-009-IN-01 | TEN03-009-A1, TEN03-009-A2, TEN03-009-A3 | P01, E01, P02, E02, S01 | backend/tests/api/test_enrol_console_vs_api_parity.py | 6.9 |
| ST-TEN03-009-IN-02 | - | - | backend/tests/api/fakes/fake_quality_gate.py | 6.9 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD when pass 2 exists; until then build from the LLD steps named on the card.
- Test first: write the tests of the test-pack card from the criteria, watch them fail, then write the code.
- Update the LLD in the same change when the code differs from it. Where the decision register and the LLD differ, the register wins.
- Status values in the class block: pseudo, then elaborated, then built. A control class is built only when its S test passes.
- No secret, photo, template or personal value in a log line, an error body or a test output.
- Reuse the platform classes of EPIC-SEC-01 by name; do not copy them. Their method names are placeholders until its LLD is accepted.
- Keep to the limits: no class over 250 lines, no method over 30.

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| B-08 | A single photo gives a weaker live-person check than the API burst | {blue}Uploads use the single-photo check and the page says so; the reply carries the tier{/blue} | Not yet; the owner decides |
| B-09 | Console and device enrolment are two routes to one pipeline | {blue}Confirm both call the same pipeline service through QualityGatePort{/blue} | Decided by the register: DR-17 |
| B-10 | Where the report (personal data) is stored | {blue}Table enrolment_job_rows, encrypted at rest, deleted with the tenant and after 3 months{/blue} | Not yet; the owner decides |
| D-03 | The stories say upload_jobs; HLD has enrolment_jobs with result_ref in object storage | {blue}Use enrolment_jobs and a table enrolment_job_rows; no object storage in Phase 1{/blue} | Decided by the register: DR-14 |
| T-01 | The LLD names the J test file only; the P, E, S and UX test files of this story are not in its tables | {blue}Use the suggested names in section 2 and add them to the LLD v0.2{/blue} | Not yet; the owner decides |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First sub-task document, written from LLD v0.1 pass 1 (no pseudo-code files yet) |
