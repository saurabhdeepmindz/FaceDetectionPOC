# Sub-tasks US-API01-015: Test engineer measures the quality gate and the enrolment time on ABC pictures

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: no screen, so no HF reference row.

## 1. Purpose and status

This document is the work list of one story. It names, for each reserved sub-task, the file, the class and method, what to do, what it needs, the test written first and when it is done. IDs come from the LLD and are not changed. Where the decision register (`docs/foundation/DECISIONS-LLD-v0.1.md`) differs from the LLD, the register wins and the card says so. The story: *As a test engineer, I want a quality-set run and a timing run for enrolment, so that the gate settings and the speed are measured before they become a promise.*

| Item | Value |
|---|---|
| Story | US-API01-015 Test engineer measures the quality gate and the enrolment time on ABC pictures (INT) |
| Epic | EPIC-API-01 Enrolment API |
| Built from | LLD-EPIC-API-01-enrolment-api-v0.1.md; stories.json (v0.1); decision register DR-01..DR-22 |
| Contracts | none owned; uses C-API01-01 |
| Sub-tasks (cards) | 4 (IN-01, IN-02, IN-03, IN-04) |
| Test-pack card | ST-API01-015-IN-01 |
| Version | v0.1, 5 December 2026, draft for review |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD method steps instead. |

## 2. Acceptance criteria and tests

Test case id form: `TC-API01-015-<letter><nn>`. J = unit test (pytest, beside the code), P = API test (pytest and httpx), E = end-to-end journey (pytest and httpx in `backend/tests/e2e`, per DR-19), S = security test (one per security criterion, in `backend/tests/security`). The J, P and E numbers count the functional criteria only; the S numbers count the security criteria.

| Criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API01-015-01 | AC-API-01-05 | Given pictures that are blurry, dark, bright, small or off-centre, when each is enrolled, then the matching code is returned for each and no employee or template is written. | TC-API01-015-P01 (API, `backend/tests/api/test_enroll.py` (class per story; file owned by ST-API01-013-IN-01)); TC-API01-015-E01 (journey, `backend/tests/e2e/test_enroll_verify_list_journey.py` (ST-API01-013-IN-02)) | ST-API01-015-IN-01 |
| AC-US-API01-015-02 | AC-API-01-06 | Given pictures with no face, a damaged file or a second face of 20 percent or more, when each is enrolled, then NO_FACE, INVALID_IMAGE or MULTIPLE_FACES is returned and nothing is stored. | TC-API01-015-P02 (API, `backend/tests/api/test_enroll.py` (class per story; file owned by ST-API01-013-IN-01)); TC-API01-015-E02 (journey, `backend/tests/e2e/test_enroll_verify_list_journey.py` (ST-API01-013-IN-02)) | ST-API01-015-IN-01 |
| AC-US-API01-015-03 | AC-API-01-07 | Given printed photos and phone screens, when each is enrolled, then a spoof code is returned and no template is stored. | TC-API01-015-P03 (API, `backend/tests/api/test_enroll.py` (class per story; file owned by ST-API01-013-IN-01)); TC-API01-015-E03 (journey, `backend/tests/e2e/test_enroll_verify_list_journey.py` (ST-API01-013-IN-02)) | ST-API01-015-IN-01 |
| {blue}AC-US-API01-015-04{/blue} | {blue}AC-API-01-19{/blue} | {blue}Given 1,000 enrolment requests on a warm service on the reference server, when they are timed, then the mean, p50, p95, p99 and the stage times are reported; no target time is stated for enrolment (Requires Customer Input).{/blue} | TC-API01-015-P04 (API, `backend/tests/api/test_enroll.py` (class per story; file owned by ST-API01-013-IN-01)); TC-API01-015-E04 (journey, `backend/tests/e2e/test_enroll_verify_list_journey.py` (ST-API01-013-IN-02)) | ST-API01-015-IN-02, ST-API01-015-IN-01 |

## 3. What must exist first

This epic reserves no foundation sub-tasks with story number 000. Its thin foundation is slice 6.0 of the LLD; those cards carry their own story numbers and are listed here when this story needs them.

No card of another story is needed first.

Stand-ins: the presence gate, the live-person check, the tenant policy, the check log and the usage counter are other epics. They are reached through ports and stand-ins of the LLD (section 8); a stand-in is bound only when `PIPELINE_STAND_INS=true` and never in the production profile.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API01-015-IN-01 | all cases of the story as placeholders: TC-API01-015-P01/TC-API01-015-E01, TC-API01-015-P02/TC-API01-015-E02, TC-API01-015-P03/TC-API01-015-E03, TC-API01-015-P04/TC-API01-015-E04 | tests of backend/tests/accuracy/test_enrollment_quality_set.py |
| 2 | ST-API01-015-IN-02 | TC-API01-015-P04, TC-API01-015-E04 | backend/tests/load/enroll_load_test.py |
| 3 | ST-API01-015-IN-03 | cases of the test-pack card stay green | backend/tests/data/datasets.json |
| 4 | ST-API01-015-IN-04 | cases of the test-pack card stay green | backend/pyproject.toml |

## 5. The sub-tasks

### ST-API01-015-IN-01 TestEnrollmentQualitySet.test_codes_on_labelled_pictures

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/accuracy/test_enrollment_quality_set.py` (New) |
| Classes and methods | TestEnrollmentQualitySet.test_codes_on_labelled_pictures |
| What to do | Write the tests named in Class and methods first. They fail until the cards they cover are built, and then they pass. |
| Depends on | None to start (written first). |
| Test first | Writes all cases of the story first: TC-API01-015-P01/TC-API01-015-E01, TC-API01-015-P02/TC-API01-015-E02, TC-API01-015-P03/TC-API01-015-E03, TC-API01-015-P04/TC-API01-015-E04; named tests: TestEnrollmentQualitySet.test_codes_on_labelled_pictures |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-015-IN-02 EnrollLoadScript.run

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/load/enroll_load_test.py` (New) |
| Classes and methods | EnrollLoadScript.run (1,000 requests; mean, p50, p95, p99, stage times) |
| What to do | Write the tests named in Class and methods first. They fail until the cards they cover are built, and then they pass. |
| Depends on | None to start (written first). |
| Test first | TC-API01-015-P04, TC-API01-015-E04 (written first in ST-API01-015-IN-01) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the tests named in Class and methods are written first, run and fail for the right reason, then pass when the covered cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-015-IN-03 add

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/data/datasets.json` (Extend; exists; sets are accounts, tenants, states, masters, employees, check-log, evaluations, volumes) |
| Classes and methods | add set enrollment-quality (labelled pictures list; made-up people) |
| What to do | Write the code named in Class and methods.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none). |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API01-015-IN-01 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-015-IN-04 add

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/pyproject.toml` (Extend; exists; dev group has pytest, ruff, mypy, httpx) |
| Classes and methods | add load-test tool to the dev group; lock file refreshed |
| What to do | Write the code named in Class and methods.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none). |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API01-015-IN-01 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API01-015-IN-01 | AC-US-API01-015-01, AC-US-API01-015-02, AC-US-API01-015-03 | TC-API01-015-P01, TC-API01-015-E01, TC-API01-015-P02, TC-API01-015-E02, TC-API01-015-P03, TC-API01-015-E03 | backend/tests/accuracy/test_enrollment_quality_set.py | 6.6 |
| ST-API01-015-IN-02 | AC-US-API01-015-04 | TC-API01-015-P04, TC-API01-015-E04 | backend/tests/load/enroll_load_test.py | 6.6 |
| ST-API01-015-IN-03 | supporting | covered by ST-API01-015-IN-01 | backend/tests/data/datasets.json | 6.6 |
| ST-API01-015-IN-04 | supporting | covered by ST-API01-015-IN-01 | backend/pyproject.toml | 6.6 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2 gives the file; until then use the LLD method steps named on the card). `@status` moves pseudo -> elaborated -> built; `/dev` does not mark a class built before its security test passes.
- Test first: the test-pack card writes every case of the story as a placeholder; each other card starts by making its own cases real.
- Update the LLD with the code when a name, path or step changes; the register of decisions wins over the LLD.
- A method stays under 30 lines and a service under 250 lines; split as the card says.
- No secrets, photos, templates or vectors in logs, errors or replies (secure coding baseline). Reuse the platform classes; do not copy them.
- The routes have no identifier in the path; the credential question (forms) and the late call after a sign-out do not apply to this API-only story.
- Sizes are relative; hours are shared out at sprint planning.

## 8. Open points

| # | Open point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | None for this story beyond the LLD open points. | - | |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First draft of the sub-tasks (written from LLD v0.1, stories v0.1 and the decision register). |
