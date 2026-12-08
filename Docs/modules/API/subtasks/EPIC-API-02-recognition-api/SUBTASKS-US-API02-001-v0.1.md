# Sub-tasks US-API02-001: Integrator developer verifies a person against one named employee

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: no screen, so no HF reference row.

## 1. Purpose and status

This document is the work list of one story. It names, for each reserved sub-task, the file, the class and method, what to do, what it needs, the test written first and when it is done. IDs come from the LLD and are not changed. Where the decision register (`docs/foundation/DECISIONS-LLD-v0.1.md`) differs from the LLD, the register wins and the card says so. The story: *As an integrator developer, I want to send live photos and an employee ID to POST /v1/faces/verify and get a clear yes or no, so that a gate that first reads a card or number can confirm the person.*

| Item | Value |
|---|---|
| Story | US-API02-001 Integrator developer verifies a person against one named employee (BE) |
| Epic | EPIC-API-02 Recognition API |
| Built from | LLD-EPIC-API-02-recognition-api-v0.1.md; stories.json (v0.1); decision register DR-01..DR-22 |
| Contracts | C-API02-01 |
| Sub-tasks (cards) | 10 (BE-01, BE-02, BE-03, BE-04, BE-05, BE-06, BE-07, BE-08, BE-09, BE-10) |
| Test-pack card | ST-API02-001-BE-09 |
| Version | v0.1, 5 December 2026, draft for review |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD method steps instead. |

## 2. Acceptance criteria and tests

Test case id form: `TC-API02-001-<letter><nn>`. J = unit test (pytest, beside the code), P = API test (pytest and httpx), E = end-to-end journey (pytest and httpx in `backend/tests/e2e`, per DR-19), S = security test (one per security criterion, in `backend/tests/security`). The J, P and E numbers count the functional criteria only; the S numbers count the security criteria.

| Criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API02-001-01 | AC-API-02-01 | Given a valid key, an enrolled external_user_id, a group_id and live photos, when the caller posts to /v1/faces/verify, then the reply is HTTP 200 and decides matched or not matched for that one employee only; only that employee's stored face is compared. | TC-API02-001-J01 (unit, `backend/libs/recognition/services/test_verify_service.py`); TC-API02-001-P01 (API, `backend/tests/api/test_verify_identify_contract.py`) | ST-API02-001-BE-07, ST-API02-001-BE-02, ST-API02-001-BE-06, ST-API02-001-BE-04, ST-API02-001-BE-09 |
| AC-US-API02-001-02 | AC-API-02-02 | Given an external_user_id that is not enrolled in the tenant (or is enrolled only in another tenant), when it is verified, then the reply is a refusal with USER_NOT_ENROLLED and no comparison is made. The HTTP status (404 or 422) is an open point. | TC-API02-001-J02 (unit, `backend/libs/recognition/services/test_verify_service.py`); TC-API02-001-P02 (API, `backend/tests/api/test_verify_identify_contract.py`) | ST-API02-001-BE-07, ST-API02-001-BE-02, ST-API02-001-BE-09 |
| AC-US-API02-001-03 | AC-API-02-03 | Given a completed verification, when the reply is read, then it holds a clear yes or no (matched), the closeness score from 0.0 to 1.0, the threshold used, the live-person result and the stage timings. | TC-API02-001-J03 (unit, `backend/libs/recognition/services/test_verify_service.py`); TC-API02-001-P03 (API, `backend/tests/api/test_verify_identify_contract.py`) | ST-API02-001-BE-07, ST-API02-001-BE-09 |
| AC-US-API02-001-04 | AC-API-02-07 | Given a person whose face is not close enough to the named employee, when the check completes, then the reply is HTTP 200 with matched no and the score; a non-match is a normal result, not an error. | TC-API02-001-J04 (unit, `backend/libs/recognition/services/test_verify_service.py`); TC-API02-001-P04 (API, `backend/tests/api/test_verify_identify_contract.py`) | ST-API02-001-BE-07, ST-API02-001-BE-06, ST-API02-001-BE-09 |
| AC-US-API02-001-05 | AC-SEC-API-02-16 | Given an ID that exists only in tenant B, when tenant A verifies it, then the reply is identical to the reply for an ID that exists nowhere (USER_NOT_ENROLLED), so a key cannot probe other tenants' staff lists. | TC-API02-001-S01 (security test, `backend/tests/security/`) | ST-API02-001-BE-07, ST-API02-001-BE-09 |

## 3. What must exist first

This epic reserves no foundation sub-tasks with story number 000. Its thin foundation is slice 6.0 of the LLD; those cards carry their own story numbers and are listed here when this story needs them.

| Needed first | Used by | Note |
|---|---|---|
| ST-API02-003-BE-04 | ST-API02-001-BE-01 | backend/libs/recognition/services/identify_service.py |
| ST-API02-006-BE-02 | ST-API02-001-BE-01, ST-API02-001-BE-07 | backend/libs/recognition/services/decision_service.py |
| ST-API02-004-BE-02 | ST-API02-001-BE-01, ST-API02-001-BE-07 | backend/libs/recognition/repositories/vector_search/contract.py |
| ST-API02-002-BE-01 | ST-API02-001-BE-03, ST-API02-001-BE-07 | backend/libs/pipeline/services/check_pipeline_service.py |

Stand-ins: the presence gate, the live-person check, the tenant policy, the check log and the usage counter are other epics. They are reached through ports and stand-ins of the LLD (section 8); a stand-in is bound only when `PIPELINE_STAND_INS=true` and never in the production profile.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API02-001-BE-09 | all cases of the story as placeholders: TC-API02-001-J01/TC-API02-001-P01, TC-API02-001-J02/TC-API02-001-P02, TC-API02-001-J03/TC-API02-001-P03, TC-API02-001-J04/TC-API02-001-P04, TC-API02-001-S01 | tests of backend/libs/recognition/services/test_verify_service.py |
| 2 | ST-API02-001-BE-02 | TC-API02-001-J01, TC-API02-001-P01, TC-API02-001-J02, TC-API02-001-P02 | backend/libs/recognition/errors/user_not_enrolled_exception.py |
| 3 | ST-API02-001-BE-03 | cases of the test-pack card stay green | backend/libs/pipeline/__init__.py |
| 4 | ST-API02-001-BE-04 | TC-API02-001-J01, TC-API02-001-P01 | backend/apps/recognition_api/routers/recognition/verify_router.py |
| 5 | ST-API02-001-BE-05 | cases of the test-pack card stay green | backend/apps/recognition_api/schemas/recognition/verify_response_schema.py |
| 6 | ST-API02-001-BE-06 | TC-API02-001-J01, TC-API02-001-P01, TC-API02-001-J04, TC-API02-001-P04 | backend/apps/recognition_api/presenters/verify_response_presenter.py |
| 7 | ST-API02-001-BE-07 | TC-API02-001-J01, TC-API02-001-P01, TC-API02-001-J02, TC-API02-001-P02, TC-API02-001-J03, TC-API02-001-P03, TC-API02-001-J04, TC-API02-001-P04, TC-API02-001-S01 | backend/libs/recognition/services/verify_service.py |
| 8 | ST-API02-001-BE-01 | cases of the test-pack card stay green | backend/libs/recognition/__init__.py |
| 9 | ST-API02-001-BE-08 | cases of the test-pack card stay green | backend/apps/recognition_api/dependencies/pipeline_dependency.py |
| 10 | ST-API02-001-BE-10 | cases of the test-pack card stay green | backend/tests/api/test_verify_identify_contract.py |

## 5. The sub-tasks

### ST-API02-001-BE-01 __init__.py

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/recognition/__init__.py` (Extend; empty door today) |
| Classes and methods | __all__ = VerifyService, IdentifyService, DecisionService, VectorSearchRepository |
| What to do | Replace the empty `__all__` with the names listed in the LLD and import each from its file. Nothing else goes in this file; the door lists what other libraries may import (rule B17).<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none). |
| Depends on | ST-API02-001-BE-07; ST-API02-003-BE-04; ST-API02-006-BE-02; ST-API02-004-BE-02 |
| Test first | No case of its own; the cases of ST-API02-001-BE-09 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-001-BE-02 UserNotEnrolledException.__init__

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/recognition/errors/user_not_enrolled_exception.py` (New) |
| Classes and methods | UserNotEnrolledException.__init__ |
| What to do | Write the exception class named. It carries the code and a message that is safe to show.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract C-API02-01. |
| Depends on | None (no other card needed) |
| Test first | TC-API02-001-J01, TC-API02-001-P01, TC-API02-001-J02, TC-API02-001-P02 (written first in ST-API02-001-BE-09) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-001-BE-03 __init__.py

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/pipeline/__init__.py` (Extend; empty door today; EPIC-API-01 also extends it) |
| Classes and methods | __all__ add CheckPipelineService |
| What to do | Replace the empty `__all__` with the names listed in the LLD and import each from its file. Nothing else goes in this file; the door lists what other libraries may import (rule B17).<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none). |
| Depends on | ST-API02-002-BE-01 |
| Test first | No case of its own; the cases of ST-API02-001-BE-09 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-001-BE-04 verify_router.verify

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/routers/recognition/verify_router.py` (Extend; stub with prefix /verify today) |
| Classes and methods | verify_router.verify |
| What to do | Write the thin route: guard, schema, one service call, presenter. No repository and no database tool is imported (rule B4).<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract C-API02-01. |
| Depends on | None (no other card needed) |
| Test first | TC-API02-001-J01, TC-API02-001-P01 (written first in ST-API02-001-BE-09) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this card) |
| Prevention checks | Identifiers in the path: not applicable (the path has no identifier; employee and group ids are in the body and checked by the schema); the route is added to the hostile-input sweep and to the company-scope manifest. |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-001-BE-05 VerifyResponse.from_result

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/schemas/recognition/verify_response_schema.py` (New) |
| Classes and methods | VerifyResponse.from_result; VerifyData |
| What to do | Write the Pydantic schema. Unknown fields are refused (extra=forbid), each field has type, length and range, text stays plain text.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract C-API02-01. |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API02-001-BE-09 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-001-BE-06 VerifyResponsePresenter.present

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/presenters/verify_response_presenter.py` (New) |
| Classes and methods | VerifyResponsePresenter.present; VerifyResponsePresenter._clamp |
| What to do | Write the presenter. The reply is built from named fields only; no template, vector, photo or secret can leave through it.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract C-API02-01.<br>Controls built here: No template, vector, photo, key secret or token in a reply, error or log line; the presenter builds the reply from named fields only |
| Depends on | None (no other card needed) |
| Test first | TC-API02-001-J01, TC-API02-001-P01, TC-API02-001-J04, TC-API02-001-P04 (written first in ST-API02-001-BE-09) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this card) |
| OWASP | A02 · AC-SEC-API-02-08 · No template, vector, photo, key secret or token in a reply, error or log line; the presenter builds the reply from named fields only |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the security test `TC-API02-012-S01` of `AC-SEC-API-02-08` passes, and `@owasp A02 AC-SEC-API-02-08` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-001-BE-07 VerifyService.verify

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/recognition/services/verify_service.py` (New) |
| Classes and methods | VerifyService.verify; VerifyService._compare |
| What to do | Write the service class. Keep every method under 30 lines; split a long method into the private helpers named.<br>Steps (from LLD 6.1, VerifyService.verify (US-API02-001)):<br>1. Take the tenant from the key (never the body) and the checked request: group_id, external_user_id, the best photo's vector (CheckPipelineService.verify)<br>2. Ask the repository for the similarity between the vector and the one current, active template of that employee in that group (VectorSearchRepository.similarity_to_employee)<br>3. If there is no such active employee in this tenant, raise USER_NOT_ENROLLED. The reply is identical for an ID that exists only in another tenant (AC-SEC-API-02-16) (UserNotEnrolledException)<br>4. Hand the score to the decision step with the threshold (DecisionService.decide)<br>5. Return matched or not matched with the score. A non-match is an ordinary result, HTTP 200 (VerifyResult)<br>Controls built here: An ID that exists only in another tenant gets the same reply as an ID that exists nowhere (USER_NOT_ENROLLED) |
| Depends on | ST-API02-002-BE-01; ST-API02-004-BE-02; ST-API02-001-BE-02; ST-API02-006-BE-02 |
| Test first | TC-API02-001-J01, TC-API02-001-P01, TC-API02-001-J02, TC-API02-001-P02, TC-API02-001-J03, TC-API02-001-P03, TC-API02-001-J04, TC-API02-001-P04, TC-API02-001-S01 (written first in ST-API02-001-BE-09) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 table "Steps: VerifyService.verify (US-API02-001)" |
| OWASP | A01 · AC-SEC-API-02-16 · An ID that exists only in another tenant gets the same reply as an ID that exists nowhere (USER_NOT_ENROLLED) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the security test `S01` of `AC-SEC-API-02-16` passes, and `@owasp A01 AC-SEC-API-02-16` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-001-BE-08 pipeline_dependency.get_check_pipeline

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/dependencies/pipeline_dependency.py` (Extend; created by EPIC-API-01) |
| Classes and methods | pipeline_dependency.get_check_pipeline |
| What to do | Write the dependency function named.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract C-API02-01. |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API02-001-BE-09 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-001-BE-09 TestVerifyService.test_only_named_employee_compared

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/recognition/services/test_verify_service.py` (New) |
| Classes and methods | TestVerifyService.test_only_named_employee_compared; TestVerifyService.test_not_enrolled_same_for_other_tenant; TestVerifyService.test_non_match_is_normal; TestVerifyService.test_no_vector_in_result |
| What to do | Write the tests named in Class and methods first. They fail until the cards they cover are built, and then they pass. |
| Depends on | None to start (written first). |
| Test first | Writes all cases of the story first: TC-API02-001-J01/TC-API02-001-P01, TC-API02-001-J02/TC-API02-001-P02, TC-API02-001-J03/TC-API02-001-P03, TC-API02-001-J04/TC-API02-001-P04, TC-API02-001-S01; named tests: TestVerifyService.test_only_named_employee_compared; TestVerifyService.test_not_enrolled_same_for_other_tenant; TestVerifyService.test_non_match_is_normal; TestVerifyService.test_no_vector_in_result |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-001-BE-10 TestRecognitionContract.test_reply_matches_openapi

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_verify_identify_contract.py` (New) |
| Classes and methods | TestRecognitionContract.test_reply_matches_openapi (one case per story, both routes) |
| What to do | Write the tests named in Class and methods first. They fail until the cards they cover are built, and then they pass. |
| Depends on | None to start (written first). |
| Test first | No case of its own; the cases of ST-API02-001-BE-09 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the tests named in Class and methods are written first, run and fail for the right reason, then pass when the covered cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API02-001-BE-01 | supporting | covered by ST-API02-001-BE-09 | backend/libs/recognition/__init__.py | 6.0 |
| ST-API02-001-BE-02 | AC-US-API02-001-01, AC-US-API02-001-02 | TC-API02-001-J01, TC-API02-001-P01, TC-API02-001-J02, TC-API02-001-P02 | backend/libs/recognition/errors/user_not_enrolled_exception.py | 6.0 |
| ST-API02-001-BE-03 | supporting | covered by ST-API02-001-BE-09 | backend/libs/pipeline/__init__.py | 6.0 |
| ST-API02-001-BE-04 | AC-US-API02-001-01 | TC-API02-001-J01, TC-API02-001-P01 | backend/apps/recognition_api/routers/recognition/verify_router.py | 6.1 |
| ST-API02-001-BE-05 | supporting | covered by ST-API02-001-BE-09 | backend/apps/recognition_api/schemas/recognition/verify_response_schema.py | 6.1 |
| ST-API02-001-BE-06 | AC-US-API02-001-01, AC-US-API02-001-04 | TC-API02-001-J01, TC-API02-001-P01, TC-API02-001-J04, TC-API02-001-P04 | backend/apps/recognition_api/presenters/verify_response_presenter.py | 6.1 |
| ST-API02-001-BE-07 | AC-US-API02-001-01, AC-US-API02-001-02, AC-US-API02-001-03, AC-US-API02-001-04, AC-US-API02-001-05 | TC-API02-001-J01, TC-API02-001-P01, TC-API02-001-J02, TC-API02-001-P02, TC-API02-001-J03, TC-API02-001-P03, TC-API02-001-J04, TC-API02-001-P04, TC-API02-001-S01 | backend/libs/recognition/services/verify_service.py | 6.1 |
| ST-API02-001-BE-08 | supporting | covered by ST-API02-001-BE-09 | backend/apps/recognition_api/dependencies/pipeline_dependency.py | 6.1 |
| ST-API02-001-BE-09 | supporting | covered by ST-API02-001-BE-09 | backend/libs/recognition/services/test_verify_service.py | 6.1 |
| ST-API02-001-BE-10 | supporting | covered by ST-API02-001-BE-09 | backend/tests/api/test_verify_identify_contract.py | 6.1 |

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
| 1 | TBD-API02-01 (EPIC-API-03 live-person and EPIC-API-04 presence gate ports) | {blue}Stand-in `FakePresenceGate`, `FakeLivePerson` behind `PresenceGatePort`, `LivePersonPort` until: Their LLD or build{/blue} | |
| 2 | TBD-API02-02 (EPIC-TEN-06 match strictness and policy) | {blue}Stand-in `DefaultPolicyReader` behind `PolicyReaderPort.read` until: EPIC-TEN-06 built{/blue} | |
| 3 | LLD open point 4: Unknown employee. Annex D D.2 says 404 when the employee is not found; D.5 lists USER_NOT_ENROLLED as a code and D.2 says 422 for a refused check. | {blue}Pick one status for USER_NOT_ENROLLED (suggested 422 with the code).{/blue} | |
| 4 | LLD open point 16: Similarity range. FR-014.2 says 0.0 to 1.0; cosine similarity can be negative. | {blue}Clamp to 0.0 to 1.0 in the reply.{/blue} | |
| 5 | LLD open point 3: Reply fields. FR-014.2 wants the threshold used in the reply; Annex D verify reply does not list it. FR-016.3 wants the processing time; Annex D D.1 names X-Request-Id only. The outcome value for a completed non-match is not named (D.2 names matched, rejected, error). | {blue}Add the threshold, the processing time and an outcome value (suggested not_matched) to Annex D.{/blue} | |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First draft of the sub-tasks (written from LLD v0.1, stories v0.1 and the decision register). |
