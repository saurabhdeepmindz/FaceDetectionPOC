# Sub-tasks US-API01-001: Integrator developer enrols an employee with one photo or a burst

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: no screen, so no HF reference row.

## 1. Purpose and status

This document is the work list of one story. It names, for each reserved sub-task, the file, the class and method, what to do, what it needs, the test written first and when it is done. IDs come from the LLD and are not changed. Where the decision register (`docs/foundation/DECISIONS-LLD-v0.1.md`) differs from the LLD, the register wins and the card says so. The story: *As an integrator developer, I want to send one employee's ID, name, group and photo(s) to POST /v1/faces/enroll, so that the employee can be recognised later at a gate.*

| Item | Value |
|---|---|
| Story | US-API01-001 Integrator developer enrols an employee with one photo or a burst (BE) |
| Epic | EPIC-API-01 Enrolment API |
| Built from | LLD-EPIC-API-01-enrolment-api-v0.1.md; stories.json (v0.1); decision register DR-01..DR-22 |
| Contracts | C-API01-01 |
| Sub-tasks (cards) | 9 (BE-01, BE-02, BE-03, BE-04, BE-05, BE-06, BE-07, BE-08, BE-09) |
| Test-pack card | ST-API01-001-BE-08 |
| Version | v0.1, 5 December 2026, draft for review |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD method steps instead. |

## 2. Acceptance criteria and tests

Test case id form: `TC-API01-001-<letter><nn>`. J = unit test (pytest, beside the code), P = API test (pytest and httpx), E = end-to-end journey (pytest and httpx in `backend/tests/e2e`, per DR-19), S = security test (one per security criterion, in `backend/tests/security`). The J, P and E numbers count the functional criteria only; the S numbers count the security criteria.

| Criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API01-001-01 | AC-API-01-01 | Given a valid key of the tenant and a request with external_user_id, full_name, group_id and one good photo (frames of 2 to 5, or image), when the caller posts to /v1/faces/enroll, then the reply is HTTP 200 with outcome enrolled and carries the template version, the quality figures and the live-person result, and the employee can then be verified and identified in that group. | TC-API01-001-J01 (unit, `backend/apps/recognition_api/schemas/enrollment/test_enroll_request_schema.py`); TC-API01-001-P01 (API, `backend/tests/api/test_enroll_contract.py`) | ST-API01-001-BE-03, ST-API01-001-BE-01, ST-API01-001-BE-02, ST-API01-001-BE-08 |
| AC-US-API01-001-02 | AC-API-01-02 | Given optional custom details (metadata), when enrolment succeeds, then they are kept with the employee and are shown by the employee list (EPIC-TEN-02). | TC-API01-001-J02 (unit, `backend/apps/recognition_api/schemas/enrollment/test_enroll_request_schema.py`); TC-API01-001-P02 (API, `backend/tests/api/test_enroll_contract.py`) | ST-API01-001-BE-03, ST-API01-001-BE-08 |
| AC-US-API01-001-03 | AC-API-01-03 | Given a burst of 2 to 5 photos, one single photo, or a photo with an infrared image (ir_image), when it is sent to the same call, then it is accepted and the reply states which live-person tier ran; a frames list with fewer than 2 or more than 5 photos is refused with 400 naming the field. | TC-API01-001-J03 (unit, `backend/apps/recognition_api/schemas/enrollment/test_enroll_request_schema.py`); TC-API01-001-P03 (API, `backend/tests/api/test_enroll_contract.py`) | ST-API01-001-BE-02, ST-API01-001-BE-01, ST-API01-001-BE-08 |
| AC-US-API01-001-04 | AC-SEC-API-01-04 | Given a request with a field of the wrong type, length, format or range (external_user_id, full_name, group_id, frames, metadata, challenge_id), when it is sent, then the server answers 400 naming the field and nothing is saved; hostile text (quotes, comment marks, line breaks, script) in any text field is kept as plain text, changes no query and no log line. | TC-API01-001-S01 (security test, `backend/tests/security/`) | ST-API01-001-BE-03, ST-API01-001-BE-08 |
| AC-US-API01-001-05 | AC-SEC-API-01-06 | Given a request that carries a web address where an image is expected, when it is sent, then it is refused with INVALID_IMAGE and the server makes no outside call to that address. | TC-API01-001-S02 (security test, `backend/tests/security/`) | ST-API01-001-BE-02, ST-API01-001-BE-08 |

## 3. What must exist first

This epic reserves no foundation sub-tasks with story number 000. Its thin foundation is slice 6.0 of the LLD; those cards carry their own story numbers and are listed here when this story needs them.

| Needed first | Used by | Note |
|---|---|---|
| ST-API01-006-BE-01 | ST-API01-001-BE-01, ST-API01-001-BE-05 | backend/apps/recognition_api/dependencies/idempotency_dependency.py |
| ST-API01-002-BE-10 | ST-API01-001-BE-01 | backend/libs/pipeline/services/enrollment_pipeline_service.py |

Platform classes this story reuses and does not rebuild:

| Platform class | Used by |
|---|---|
| Reuse api_key_dependency.require_api_key (EPIC-SEC-01) | ST-API01-001-BE-01 |
| Reuse tenant_dependency.require_tenant (EPIC-SEC-01) | ST-API01-001-BE-01 |
| Reuse rate_limit_dependency.require_rate_limit (EPIC-SEC-01) | ST-API01-001-BE-01 |

Stand-ins: the presence gate, the live-person check, the tenant policy, the check log and the usage counter are other epics. They are reached through ports and stand-ins of the LLD (section 8); a stand-in is bound only when `PIPELINE_STAND_INS=true` and never in the production profile.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API01-001-BE-08 | all cases of the story as placeholders: TC-API01-001-J01/TC-API01-001-P01, TC-API01-001-J02/TC-API01-001-P02, TC-API01-001-J03/TC-API01-001-P03, TC-API01-001-S01, TC-API01-001-S02 | tests of backend/apps/recognition_api/schemas/enrollment/test_enroll_request_schema.py |
| 2 | ST-API01-001-BE-03 | TC-API01-001-J01, TC-API01-001-P01, TC-API01-001-J02, TC-API01-001-P02, TC-API01-001-S01 | backend/apps/recognition_api/schemas/enrollment/enroll_request_schema.py |
| 3 | ST-API01-001-BE-02 | TC-API01-001-J01, TC-API01-001-P01, TC-API01-001-J03, TC-API01-001-P03, TC-API01-001-S02 | backend/apps/recognition_api/schemas/common/photo_input_schema.py |
| 4 | ST-API01-001-BE-04 | cases of the test-pack card stay green | backend/apps/recognition_api/schemas/enrollment/enroll_response_schema.py |
| 5 | ST-API01-001-BE-05 | cases of the test-pack card stay green | backend/apps/recognition_api/presenters/enroll_response_presenter.py |
| 6 | ST-API01-001-BE-01 | TC-API01-001-J01, TC-API01-001-P01, TC-API01-001-J03, TC-API01-001-P03 | backend/apps/recognition_api/routers/enrollment/faces_router.py |
| 7 | ST-API01-001-BE-06 | cases of the test-pack card stay green | backend/apps/recognition_api/dependencies/pipeline_dependency.py |
| 8 | ST-API01-001-BE-07 | cases of the test-pack card stay green | backend/apps/recognition_api/main.py |
| 9 | ST-API01-001-BE-09 | cases of the test-pack card stay green | backend/tests/api/test_enroll_contract.py |

## 5. The sub-tasks

### ST-API01-001-BE-01 faces_router.enroll

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/routers/enrollment/faces_router.py` (Extend; stub with prefix /faces today) |
| Classes and methods | faces_router.enroll |
| What to do | Write the thin route: guard, schema, one service call, presenter. No repository and no database tool is imported (rule B4).<br>Steps (from LLD 6.1, faces_router.enroll (US-API01-001, C-API01-01)):<br>1. Guards run first: key, tenant, rate limit, body size (platform; section 6.4) (api_key_dependency.require_api_key; tenant_dependency.require_tenant; rate_limit_dependency.require_rate_limit)<br>2. Reserve the Idempotency-Key when one is sent; return the stored reply when it is a repeat (US-API01-006) (idempotency_dependency.require_idempotency)<br>3. Validate headers and body. First failure gives 400 with the field name; unknown fields are refused (EnrollRequest (Pydantic); PhotoInput.check_photos)<br>4. Build the command from the validated request plus the tenant and key taken from the key (EnrollRequest.to_command)<br>5. One service call: gate, live person, embed, store (EnrollmentPipelineService.enroll)<br>6. Shape the reply; the headers are added by the middleware; complete the idempotency record (EnrollResponsePresenter.present; idempotency_dependency.complete_idempotency) |
| Depends on | ST-API01-006-BE-01; ST-API01-001-BE-03; ST-API01-001-BE-02; ST-API01-002-BE-10; ST-API01-001-BE-05; Reuse api_key_dependency.require_api_key (EPIC-SEC-01); Reuse tenant_dependency.require_tenant (EPIC-SEC-01); Reuse rate_limit_dependency.require_rate_limit (EPIC-SEC-01) |
| Test first | TC-API01-001-J01, TC-API01-001-P01, TC-API01-001-J03, TC-API01-001-P03 (written first in ST-API01-001-BE-08) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 table "Steps: faces_router.enroll (US-API01-001, C-API01-01)" |
| Prevention checks | Identifiers in the path: not applicable (the path has no identifier; employee and group ids are in the body and checked by the schema); the route is added to the hostile-input sweep and to the company-scope manifest. |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-001-BE-02 PhotoInput.check_photos

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/schemas/common/photo_input_schema.py` (New) |
| Classes and methods | PhotoInput.check_photos; PhotoInput.check_challenge_id |
| What to do | Write the Pydantic schema. Unknown fields are refused (extra=forbid), each field has type, length and range, text stays plain text.<br>Steps (from LLD 6.1, Request validation (US-API01-001; AC-SEC-API-01-04, 06); faces_router.enroll (US-API01-001, C-API01-01)):<br>1. Validate headers and body. First failure gives 400 with the field name; unknown fields are refused (EnrollRequest (Pydantic); PhotoInput.check_photos)<br>2. frames holds 2 to 5 items, or image is present; frames wins when both are sent; a value that is not base64 (for example a web address) is INVALID_IMAGE and is never fetched (PhotoInput.check_photos)<br>3. challenge_id has a fixed length and character set (PhotoInput.check_challenge_id)<br>Controls built here: A web address where an image is expected is refused INVALID_IMAGE; the server has no code that fetches an image address |
| Depends on | ST-API01-001-BE-03 |
| Test first | TC-API01-001-J01, TC-API01-001-P01, TC-API01-001-J03, TC-API01-001-P03, TC-API01-001-S02 (written first in ST-API01-001-BE-08) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 table "Steps: faces_router.enroll (US-API01-001, C-API01-01)" |
| OWASP | A10 · AC-SEC-API-01-06 · A web address where an image is expected is refused INVALID_IMAGE; the server has no code that fetches an image address |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the security test `S02` of `AC-SEC-API-01-06` passes, and `@owasp A10 AC-SEC-API-01-06` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-001-BE-03 EnrollRequest.check_text_fields

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/schemas/enrollment/enroll_request_schema.py` (New) |
| Classes and methods | EnrollRequest.check_text_fields; EnrollRequest.check_metadata; EnrollRequest.to_command |
| What to do | Write the Pydantic schema. Unknown fields are refused (extra=forbid), each field has type, length and range, text stays plain text.<br>Steps (from LLD 6.1, Request validation (US-API01-001; AC-SEC-API-01-04, 06); faces_router.enroll (US-API01-001, C-API01-01)):<br>1. Build the command from the validated request plus the tenant and key taken from the key (EnrollRequest.to_command)<br>2. Each text field has a type, length and character rule: external_user_id (suggested 1 to 64), full_name (suggested 1 to 200), group_id. Line breaks and control characters are refused or removed (EnrollRequest.check_text_fields)<br>3. metadata is a flat object of plain-text values inside a size limit; nothing is evaluated (EnrollRequest.check_metadata)<br>Controls built here: Every field has type, length, format and range; hostile text is kept as plain text; unknown fields are refused<br>**Per DR-08:** The group id is the site id as text (the flat group model); there is no groups table in Phase 1 and no foreign key to one. One group per employee. |
| Depends on | None (no other card needed) |
| Test first | TC-API01-001-J01, TC-API01-001-P01, TC-API01-001-J02, TC-API01-001-P02, TC-API01-001-S01 (written first in ST-API01-001-BE-08) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 table "Steps: faces_router.enroll (US-API01-001, C-API01-01)" |
| OWASP | A03 · AC-SEC-API-01-04 · Every field has type, length, format and range; hostile text is kept as plain text; unknown fields are refused |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the security test `S01` of `AC-SEC-API-01-04` passes, and `@owasp A03 AC-SEC-API-01-04` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-08 value above is used, not the LLD value. |

### ST-API01-001-BE-04 EnrollResponse.from_result

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/schemas/enrollment/enroll_response_schema.py` (New) |
| Classes and methods | EnrollResponse.from_result; EnrollData; QualityFigures; LivenessResult |
| What to do | Write the Pydantic schema. Unknown fields are refused (extra=forbid), each field has type, length and range, text stays plain text.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract C-API01-01. |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API01-001-BE-08 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-001-BE-05 EnrollResponsePresenter.present

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/presenters/enroll_response_presenter.py` (New) |
| Classes and methods | EnrollResponsePresenter.present |
| What to do | Write the presenter. The reply is built from named fields only; no template, vector, photo or secret can leave through it.<br>Steps (from LLD 6.1, faces_router.enroll (US-API01-001, C-API01-01)):<br>1. Shape the reply; the headers are added by the middleware; complete the idempotency record (EnrollResponsePresenter.present; idempotency_dependency.complete_idempotency)<br>Controls built here: No template, vector, photo or key secret in any reply; the presenter builds the reply from named fields only |
| Depends on | ST-API01-006-BE-01 |
| Test first | No case of its own; the cases of ST-API01-001-BE-08 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 table "Steps: faces_router.enroll (US-API01-001, C-API01-01)" |
| OWASP | A02 · AC-SEC-API-01-08 · No template, vector, photo or key secret in any reply; the presenter builds the reply from named fields only |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the security test `TC-API01-004-S01` of `AC-SEC-API-01-08` passes, and `@owasp A02 AC-SEC-API-01-08` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-001-BE-06 pipeline_dependency.get_enrollment_pipeline

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/dependencies/pipeline_dependency.py` (New) |
| Classes and methods | pipeline_dependency.get_enrollment_pipeline |
| What to do | Write the dependency function named.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract C-API01-01. |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API01-001-BE-08 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-001-BE-07 main.create_app

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/main.py` (Extend; create_app raises NotImplementedError today); the same file is also touched by ST-API01-009-BE-01, ST-API01-011-BE-01 |
| Classes and methods | main.create_app (mount /v1, add the faces router) |
| What to do | Write the code named in Class and methods.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract C-API01-01. |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API01-001-BE-08 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this card) |
| Prevention checks | Identifiers in the path: not applicable (the path has no identifier; employee and group ids are in the body and checked by the schema); the route is added to the hostile-input sweep and to the company-scope manifest. |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-001-BE-08 TestEnrollRequest.test_bad_fields_named

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/schemas/enrollment/test_enroll_request_schema.py` (New) |
| Classes and methods | TestEnrollRequest.test_bad_fields_named; TestEnrollRequest.test_frames_2_to_5; TestEnrollRequest.test_hostile_text_is_plain |
| What to do | Write the tests named in Class and methods first. They fail until the cards they cover are built, and then they pass. |
| Depends on | None to start (written first). |
| Test first | Writes all cases of the story first: TC-API01-001-J01/TC-API01-001-P01, TC-API01-001-J02/TC-API01-001-P02, TC-API01-001-J03/TC-API01-001-P03, TC-API01-001-S01, TC-API01-001-S02; named tests: TestEnrollRequest.test_bad_fields_named; TestEnrollRequest.test_frames_2_to_5; TestEnrollRequest.test_hostile_text_is_plain |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-001-BE-09 TestEnrollContract.test_reply_matches_openapi

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_enroll_contract.py` (New) |
| Classes and methods | TestEnrollContract.test_reply_matches_openapi (one case per story) |
| What to do | Write the tests named in Class and methods first. They fail until the cards they cover are built, and then they pass. |
| Depends on | None to start (written first). |
| Test first | No case of its own; the cases of ST-API01-001-BE-08 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the tests named in Class and methods are written first, run and fail for the right reason, then pass when the covered cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API01-001-BE-01 | AC-US-API01-001-01, AC-US-API01-001-03 | TC-API01-001-J01, TC-API01-001-P01, TC-API01-001-J03, TC-API01-001-P03 | backend/apps/recognition_api/routers/enrollment/faces_router.py | 6.1 |
| ST-API01-001-BE-02 | AC-US-API01-001-01, AC-US-API01-001-03, AC-US-API01-001-05 | TC-API01-001-J01, TC-API01-001-P01, TC-API01-001-J03, TC-API01-001-P03, TC-API01-001-S02 | backend/apps/recognition_api/schemas/common/photo_input_schema.py | 6.1 |
| ST-API01-001-BE-03 | AC-US-API01-001-01, AC-US-API01-001-02, AC-US-API01-001-04 | TC-API01-001-J01, TC-API01-001-P01, TC-API01-001-J02, TC-API01-001-P02, TC-API01-001-S01 | backend/apps/recognition_api/schemas/enrollment/enroll_request_schema.py | 6.1 |
| ST-API01-001-BE-04 | supporting | covered by ST-API01-001-BE-08 | backend/apps/recognition_api/schemas/enrollment/enroll_response_schema.py | 6.1 |
| ST-API01-001-BE-05 | supporting | covered by ST-API01-001-BE-08 | backend/apps/recognition_api/presenters/enroll_response_presenter.py | 6.1 |
| ST-API01-001-BE-06 | supporting | covered by ST-API01-001-BE-08 | backend/apps/recognition_api/dependencies/pipeline_dependency.py | 6.1 |
| ST-API01-001-BE-07 | supporting | covered by ST-API01-001-BE-08 | backend/apps/recognition_api/main.py | 6.1 |
| ST-API01-001-BE-08 | supporting | covered by ST-API01-001-BE-08 | backend/apps/recognition_api/schemas/enrollment/test_enroll_request_schema.py | 6.1 |
| ST-API01-001-BE-09 | supporting | covered by ST-API01-001-BE-08 | backend/tests/api/test_enroll_contract.py | 6.6 |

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
| 1 | TBD-API01-01 (EPIC-API-03 live-person and EPIC-API-04 presence gate ports) | {blue}Stand-in `FakeLivePerson`, `FakePresenceGate`; tenant policy by `DefaultPolicyReader` behind `LivePersonPort`, `PresenceGatePort` in `libs/pipeline/ports` until: Those epics reach their LLD or build{/blue} | |
| 2 | LLD open point 4: Which key scope may enrol. HLD 11 says a terminal or integrator key may enrol, and key calls need an administrator-scope key. Whether an administrator-scope key may also enrol is not stated. | {blue}State the scope-by-route table in Annex D; refuse any other scope with 403.{/blue} | |
| 3 | LLD open point 12: Field rules not stated. Length of external_user_id (64 is only an assumption, Q-010), full_name, metadata size and content; whether group_id must exist; Idempotency-Key lifetime and whether it is required. | {blue}Fix in the OpenAPI file; keep metadata to a small, plain-text allow-list.{/blue} | |
| 4 | ST-API01-001-BE-03: LLD says (tenant, group_id, external_user_id) after Annex C groups. The register (DR-08) is used on the card. | {blue}Fold DR-08 into LLD v0.2{/blue} | |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First draft of the sub-tasks (written from LLD v0.1, stories v0.1 and the decision register). |
