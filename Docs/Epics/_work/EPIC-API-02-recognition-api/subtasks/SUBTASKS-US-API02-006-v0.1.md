# Sub-tasks US-API02-006: Integrator developer gets the decision in the same call, with the threshold named

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: no screen, so no HF reference row.

## 1. Purpose and status

This document is the work list of one story. It names, for each reserved sub-task, the file, the class and method, what to do, what it needs, the test written first and when it is done. IDs come from the LLD and are not changed. Where the decision register (`docs/foundation/DECISIONS-LLD-v0.1.md`) differs from the LLD, the register wins and the card says so. The story: *As an integrator developer, I want the decision (matched, not matched, or refused with a reason code) in the same reply and made with the site's threshold, so that the terminal does not wait for a later message and a caller cannot loosen matching.*

| Item | Value |
|---|---|
| Story | US-API02-006 Integrator developer gets the decision in the same call, with the threshold named (BE) |
| Epic | EPIC-API-02 Recognition API |
| Built from | LLD-EPIC-API-02-recognition-api-v0.1.md; stories.json (v0.1); decision register DR-01..DR-22 |
| Contracts | none owned; uses C-API02-01, C-API02-02 |
| Sub-tasks (cards) | 4 (BE-01, BE-02, BE-03, BE-04) |
| Test-pack card | ST-API02-006-BE-03 |
| Version | v0.1, 5 December 2026, draft for review |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD method steps instead. |

## 2. Acceptance criteria and tests

Test case id form: `TC-API02-006-<letter><nn>`. J = unit test (pytest, beside the code), P = API test (pytest and httpx), E = end-to-end journey (pytest and httpx in `backend/tests/e2e`, per DR-19), S = security test (one per security criterion, in `backend/tests/security`). The J, P and E numbers count the functional criteria only; the S numbers count the security criteria.

| Criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API02-006-01 | AC-API-02-14 | Given a check that completes, when the reply is sent, then the decision (matched, not matched, or refused with a reason code) is in that same reply; the terminal does not wait for a later message or poll. | TC-API02-006-J01 (unit, `backend/libs/recognition/services/test_decision_service.py`); TC-API02-006-P01 (API, `backend/tests/api/test_verify_identify.py` (class per story; file owned by ST-API02-015-IN-01)) | ST-API02-006-BE-02, ST-API02-006-BE-04, ST-API02-006-BE-03 |
| AC-US-API02-006-02 | AC-API-02-15 | Given a full check of 3 photos on the reference server, when it is timed, then the server time is about 145 to 180 ms on CPU and 20 to 30 ms on a GPU, and p95 is under 250 ms (targets, to be validated on ABC's site; the wait shown to the person is Q-007). | TC-API02-006-J02 (unit, `backend/libs/recognition/services/test_decision_service.py`); TC-API02-006-P02 (API, `backend/tests/api/test_verify_identify.py` (class per story; file owned by ST-API02-015-IN-01)) | ST-API02-006-BE-02, ST-API02-006-BE-03 |
| AC-US-API02-006-03 | AC-API-02-19 | Given no threshold in the request, when a decision is made, then the site's match threshold applies (default 0.42, cosine similarity, higher is stricter) and the reply names the threshold used. | TC-API02-006-J03 (unit, `backend/libs/recognition/services/test_decision_service.py`); TC-API02-006-P03 (API, `backend/tests/api/test_verify_identify.py` (class per story; file owned by ST-API02-015-IN-01)) | ST-API02-006-BE-02, ST-API02-006-BE-01, ST-API02-006-BE-04, ST-API02-006-BE-03 |
| {blue}AC-US-API02-006-04{/blue} | {blue}AC-SEC-API-02-14{/blue} | {blue}Given a request that carries its own threshold, when the value is below the lowest the platform allows for the tenant (FR-009.1), then it is refused or raised to the limit, the reply names the threshold used, and the use is logged; a caller cannot make matching looser than the tenant policy.{/blue} | TC-API02-006-S01 (security test, `backend/tests/security/`) | ST-API02-006-BE-02, ST-API02-006-BE-03 |

## 3. What must exist first

This epic reserves no foundation sub-tasks with story number 000. Its thin foundation is slice 6.0 of the LLD; those cards carry their own story numbers and are listed here when this story needs them.

| Needed first | Used by | Note |
|---|---|---|
| ST-API01-003-BE-03 (EPIC-API-01) | ST-API02-006-BE-02 | backend/libs/pipeline/ports/policy_reader_port.py |

Platform classes this story reuses and does not rebuild:

| Platform class | Used by |
|---|---|
| Reuse PolicyReaderPort.read (EPIC-API-01) | ST-API02-006-BE-04 |

Stand-ins: the presence gate, the live-person check, the tenant policy, the check log and the usage counter are other epics. They are reached through ports and stand-ins of the LLD (section 8); a stand-in is bound only when `PIPELINE_STAND_INS=true` and never in the production profile.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API02-006-BE-03 | all cases of the story as placeholders: TC-API02-006-J01/TC-API02-006-P01, TC-API02-006-J02/TC-API02-006-P02, TC-API02-006-J03/TC-API02-006-P03, TC-API02-006-S01 | tests of backend/libs/recognition/services/test_decision_service.py |
| 2 | ST-API02-006-BE-01 | TC-API02-006-J03, TC-API02-006-P03 | backend/config/recognition.py |
| 3 | ST-API02-006-BE-02 | TC-API02-006-J01, TC-API02-006-P01, TC-API02-006-J02, TC-API02-006-P02, TC-API02-006-J03, TC-API02-006-P03, TC-API02-006-S01 | backend/libs/recognition/services/decision_service.py |
| 4 | ST-API02-006-BE-04 | TC-API02-006-J01, TC-API02-006-P01, TC-API02-006-J03, TC-API02-006-P03 | PolicyReaderPort.read |

## 5. The sub-tasks

### ST-API02-006-BE-01 RecognitionSettings

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/config/recognition.py` (New) |
| Classes and methods | RecognitionSettings (default threshold 0.42, platform minimum, top_k default and limit, ef_search 40, exact-scan limit 5,000) |
| What to do | Write the settings class. Settings are read from `config/` only (rule B12); nothing is read from the environment elsewhere.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none). |
| Depends on | None (no other card needed) |
| Test first | TC-API02-006-J03, TC-API02-006-P03 (written first in ST-API02-006-BE-03) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-006-BE-02 DecisionService.decide

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/recognition/services/decision_service.py` (New) |
| Classes and methods | DecisionService.decide; DecisionService.effective_threshold; Decision |
| What to do | Write the service class. Keep every method under 30 lines; split a long method into the private helpers named.<br>Steps (from LLD 6.3, DecisionService.effective_threshold (US-API02-006; AC-SEC-API-02-14, blue)):<br>1. Read the site threshold (default 0.42) and the lowest value the platform allows for the tenant (PolicyReaderPort.read)<br>2. If the request carries a threshold below the platform minimum, raise it to the minimum (or refuse; open point 2) and note that it was changed (DecisionService.effective_threshold)<br>3. A threshold above the site value is allowed: a caller can only make matching stricter (DecisionService.effective_threshold)<br>4. The reply names the threshold used; the log row notes the use of a request threshold (DecisionService.decide)<br>Controls built here: {blue}A request threshold below the platform minimum is raised or refused; a caller cannot loosen matching{/blue} |
| Depends on | ST-API01-003-BE-03 (EPIC-API-01) |
| Test first | TC-API02-006-J01, TC-API02-006-P01, TC-API02-006-J02, TC-API02-006-P02, TC-API02-006-J03, TC-API02-006-P03, TC-API02-006-S01 (written first in ST-API02-006-BE-03) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 table "Steps: DecisionService.effective_threshold (US-API02-006; AC-SEC-API-02-14, blue)" |
| OWASP | A01 · AC-SEC-API-02-14 · {blue}A request threshold below the platform minimum is raised or refused; a caller cannot loosen matching{/blue} |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the security test `S01` of `AC-SEC-API-02-14` passes, and `@owasp A01 AC-SEC-API-02-14` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-006-BE-03 TestDecision.test_default_threshold_042

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/recognition/services/test_decision_service.py` (New) |
| Classes and methods | TestDecision.test_default_threshold_042; TestDecision.test_request_threshold_clamped; TestDecision.test_reply_names_threshold |
| What to do | Write the tests named in Class and methods first. They fail until the cards they cover are built, and then they pass. |
| Depends on | None to start (written first). |
| Test first | Writes all cases of the story first: TC-API02-006-J01/TC-API02-006-P01, TC-API02-006-J02/TC-API02-006-P02, TC-API02-006-J03/TC-API02-006-P03, TC-API02-006-S01; named tests: TestDecision.test_default_threshold_042; TestDecision.test_request_threshold_clamped; TestDecision.test_reply_names_threshold |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-006-BE-04 Wire PolicyReaderPort.read

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Extend `backend/libs/pipeline/services/check_pipeline_service.py` (the wiring site, CheckPipelineService.skipped_checks; DecisionService.effective_threshold); built in backend/libs/pipeline/ports/policy_reader_port.py (EPIC-API-01; real PolicyService by EPIC-TEN-06) (not changed here) |
| Classes and methods | PolicyReaderPort.read (platform class; contract -) |
| What to do | Do not rebuild `PolicyReaderPort.read`. Call it from CheckPipelineService.skipped_checks; DecisionService.effective_threshold (built by backend/libs/pipeline/ports/policy_reader_port.py (EPIC-API-01; real PolicyService by EPIC-TEN-06)). The card is the wiring and the test that proves the control. |
| Depends on | Reuse PolicyReaderPort.read (EPIC-API-01) |
| Test first | TC-API02-006-J01, TC-API02-006-P01, TC-API02-006-J03, TC-API02-006-P03 (written first in ST-API02-006-BE-03) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 reuse table (wiring row of PolicyReaderPort.read) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API02-006-BE-01 | AC-US-API02-006-03 | TC-API02-006-J03, TC-API02-006-P03 | backend/config/recognition.py | 6.0 |
| ST-API02-006-BE-02 | AC-US-API02-006-01, AC-US-API02-006-02, AC-US-API02-006-03, AC-US-API02-006-04 | TC-API02-006-J01, TC-API02-006-P01, TC-API02-006-J02, TC-API02-006-P02, TC-API02-006-J03, TC-API02-006-P03, TC-API02-006-S01 | backend/libs/recognition/services/decision_service.py | 6.3 |
| ST-API02-006-BE-03 | supporting | covered by ST-API02-006-BE-03 | backend/libs/recognition/services/test_decision_service.py | 6.3 |
| ST-API02-006-BE-04 | AC-US-API02-006-01, AC-US-API02-006-03 | TC-API02-006-J01, TC-API02-006-P01, TC-API02-006-J03, TC-API02-006-P03 | PolicyReaderPort.read | 6.3 |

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
| 1 | TBD-API02-02 (EPIC-TEN-06 match strictness and policy) | {blue}Stand-in `DefaultPolicyReader` behind `PolicyReaderPort.read` until: EPIC-TEN-06 built{/blue} | |
| 2 | The LLD names no API-test file for this story; its P cases go in `backend/tests/api/test_verify_identify.py` (owned by ST-API02-015-IN-01), one class per story. | {blue}Keep one API test file per epic with a class per story{/blue} | |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First draft of the sub-tasks (written from LLD v0.1, stories v0.1 and the decision register). |
