# Sub-tasks US-API02-003: Integrator developer identifies a person in one group

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: no screen, so no HF reference row.

## 1. Purpose and status

This document is the work list of one story. It names, for each reserved sub-task, the file, the class and method, what to do, what it needs, the test written first and when it is done. IDs come from the LLD and are not changed. Where the decision register (`docs/foundation/DECISIONS-LLD-v0.1.md`) differs from the LLD, the register wins and the card says so. The story: *As an integrator developer, I want to send live photos and a group to POST /v1/faces/identify and get the matched employee and the ranked closest candidates, so that a person who just walks up is recognised.*

| Item | Value |
|---|---|
| Story | US-API02-003 Integrator developer identifies a person in one group (BE) |
| Epic | EPIC-API-02 Recognition API |
| Built from | LLD-EPIC-API-02-recognition-api-v0.1.md; stories.json (v0.1); decision register DR-01..DR-22 |
| Contracts | C-API02-02 |
| Sub-tasks (cards) | 5 (BE-01, BE-02, BE-03, BE-04, BE-05) |
| Test-pack card | ST-API02-003-BE-05 |
| Version | v0.1, 5 December 2026, draft for review |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD method steps instead. |

## 2. Acceptance criteria and tests

Test case id form: `TC-API02-003-<letter><nn>`. J = unit test (pytest, beside the code), P = API test (pytest and httpx), E = end-to-end journey (pytest and httpx in `backend/tests/e2e`, per DR-19), S = security test (one per security criterion, in `backend/tests/security`). The J, P and E numbers count the functional criteria only; the S numbers count the security criteria.

| Criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API02-003-01 | AC-API-02-08 | Given a valid key, a group_id and live photos, when the caller posts to /v1/faces/identify, then the reply holds the matched user (when the best score reaches the threshold) and the ranked top candidates, each with its similarity; top_k is 1 to 10. | TC-API02-003-J01 (unit, `backend/libs/recognition/services/test_identify_service.py`); TC-API02-003-P01 (API, `backend/tests/api/test_verify_identify.py` (class per story; file owned by ST-API02-015-IN-01)) | ST-API02-003-BE-04, ST-API02-003-BE-03, ST-API02-003-BE-02, ST-API02-003-BE-01, ST-API02-003-BE-05 |
| AC-US-API02-003-02 | AC-API-02-09 | Given employees enrolled in other groups or other tenants, when an identification is made, then only the faces of the tenant behind the key and only the group named in the request are searched; a better score elsewhere is never returned. | TC-API02-003-J02 (unit, `backend/libs/recognition/services/test_identify_service.py`); TC-API02-003-P02 (API, `backend/tests/api/test_verify_identify.py` (class per story; file owned by ST-API02-015-IN-01)) | ST-API02-003-BE-04, ST-API02-003-BE-03, ST-API02-003-BE-05 |
| AC-US-API02-003-03 | AC-API-02-11 | Given an identification, when the reply is read, then it includes the live-person result, the presence results (including how many background faces were ignored) and the stage timings. | TC-API02-003-J03 (unit, `backend/libs/recognition/services/test_identify_service.py`); TC-API02-003-P03 (API, `backend/tests/api/test_verify_identify.py` (class per story; file owned by ST-API02-015-IN-01)) | ST-API02-003-BE-03, ST-API02-003-BE-04, ST-API02-003-BE-05 |
| AC-US-API02-003-04 | AC-API-02-12 | Given no stored face reaches the threshold, when the check completes, then the reply is HTTP 200 not matched with the best score, and the presence or live-person refusal paths are unchanged. | TC-API02-003-J04 (unit, `backend/libs/recognition/services/test_identify_service.py`); TC-API02-003-P04 (API, `backend/tests/api/test_verify_identify.py` (class per story; file owned by ST-API02-015-IN-01)) | ST-API02-003-BE-04, ST-API02-003-BE-03, ST-API02-003-BE-05 |
| AC-US-API02-003-05 | AC-SEC-API-02-15 | Given the reply of any identify or verify call, when it is read, then it names only employees of the caller's tenant and group, holds no face template and no vector, and the similarity is clamped to 0.0 to 1.0. | TC-API02-003-S01 (security test, `backend/tests/security/`) | ST-API02-003-BE-03, ST-API02-003-BE-05 |
| {blue}AC-US-API02-003-06{/blue} | {blue}AC-SEC-API-02-18{/blue} | {blue}Given a not-matched result, when the reply is read, then it shows the best score but does not name the closest other person to the terminal; the names of the ranked candidates are shown to a key only where the tenant policy allows (suggested: administrator-scope keys and the console log).{/blue} | TC-API02-003-S02 (security test, `backend/tests/security/`) | ST-API02-003-BE-03, ST-API02-003-BE-05 |

## 3. What must exist first

This epic reserves no foundation sub-tasks with story number 000. Its thin foundation is slice 6.0 of the LLD; those cards carry their own story numbers and are listed here when this story needs them.

| Needed first | Used by | Note |
|---|---|---|
| ST-API02-002-BE-01 | ST-API02-003-BE-04 | backend/libs/pipeline/services/check_pipeline_service.py |
| ST-API02-004-BE-05 | ST-API02-003-BE-04 | backend/libs/recognition/services/group_size_service.py |
| ST-API02-004-BE-06 | ST-API02-003-BE-04 | backend/libs/recognition/policies/search_mode_policy.py |
| ST-API02-004-BE-03 | ST-API02-003-BE-04 | backend/libs/recognition/repositories/vector_search/database.py |
| ST-API02-006-BE-02 | ST-API02-003-BE-04 | backend/libs/recognition/services/decision_service.py |

Stand-ins: the presence gate, the live-person check, the tenant policy, the check log and the usage counter are other epics. They are reached through ports and stand-ins of the LLD (section 8); a stand-in is bound only when `PIPELINE_STAND_INS=true` and never in the production profile.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API02-003-BE-05 | all cases of the story as placeholders: TC-API02-003-J01/TC-API02-003-P01, TC-API02-003-J02/TC-API02-003-P02, TC-API02-003-J03/TC-API02-003-P03, TC-API02-003-J04/TC-API02-003-P04, TC-API02-003-S01, TC-API02-003-S02 | tests of backend/libs/recognition/services/test_identify_service.py |
| 2 | ST-API02-003-BE-01 | TC-API02-003-J01, TC-API02-003-P01 | backend/apps/recognition_api/routers/recognition/identify_router.py |
| 3 | ST-API02-003-BE-02 | TC-API02-003-J01, TC-API02-003-P01 | backend/apps/recognition_api/schemas/recognition/identify_response_schema.py |
| 4 | ST-API02-003-BE-03 | TC-API02-003-J01, TC-API02-003-P01, TC-API02-003-J02, TC-API02-003-P02, TC-API02-003-J03, TC-API02-003-P03, TC-API02-003-J04, TC-API02-003-P04, TC-API02-003-S01, TC-API02-003-S02 | backend/apps/recognition_api/presenters/identify_response_presenter.py |
| 5 | ST-API02-003-BE-04 | TC-API02-003-J01, TC-API02-003-P01, TC-API02-003-J02, TC-API02-003-P02, TC-API02-003-J03, TC-API02-003-P03, TC-API02-003-J04, TC-API02-003-P04 | backend/libs/recognition/services/identify_service.py |

## 5. The sub-tasks

### ST-API02-003-BE-01 identify_router.identify

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/routers/recognition/identify_router.py` (Extend; stub with prefix /identify today) |
| Classes and methods | identify_router.identify |
| What to do | Write the thin route: guard, schema, one service call, presenter. No repository and no database tool is imported (rule B4).<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract C-API02-02. |
| Depends on | None (no other card needed) |
| Test first | TC-API02-003-J01, TC-API02-003-P01 (written first in ST-API02-003-BE-05) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table (no steps table for this card) |
| Prevention checks | Identifiers in the path: not applicable (the path has no identifier; employee and group ids are in the body and checked by the schema); the route is added to the hostile-input sweep and to the company-scope manifest. |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-003-BE-02 IdentifyResponse.from_result

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/schemas/recognition/identify_response_schema.py` (New) |
| Classes and methods | IdentifyResponse.from_result; Candidate |
| What to do | Write the Pydantic schema. Unknown fields are refused (extra=forbid), each field has type, length and range, text stays plain text.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract C-API02-02. |
| Depends on | None (no other card needed) |
| Test first | TC-API02-003-J01, TC-API02-003-P01 (written first in ST-API02-003-BE-05) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-003-BE-03 IdentifyResponsePresenter.present

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/presenters/identify_response_presenter.py` (New) |
| Classes and methods | IdentifyResponsePresenter.present; IdentifyResponsePresenter.visible_candidates |
| What to do | Write the presenter. The reply is built from named fields only; no template, vector, photo or secret can leave through it.<br>Steps (from LLD 6.2, IdentifyService.identify and the search (US-API02-003 and 004)):<br>1. Shape the reply: candidates by key scope, similarity clamped to 0.0 to 1.0, background faces ignored, timings (IdentifyResponsePresenter.present)<br>Controls built here: The reply names only employees of the caller's tenant and group; no template or vector; similarity clamped 0.0 to 1.0 / {blue}Names of ranked candidates go only to administrator-scope keys; a device key sees the best score and the decision{/blue} / Similarity is clamped and no vector leaves the database or the server / {blue}The names of lookalike staff are not shown to a device key on a non-match{/blue} |
| Depends on | None (no other card needed) |
| Test first | TC-API02-003-J01, TC-API02-003-P01, TC-API02-003-J02, TC-API02-003-P02, TC-API02-003-J03, TC-API02-003-P03, TC-API02-003-J04, TC-API02-003-P04, TC-API02-003-S01, TC-API02-003-S02 (written first in ST-API02-003-BE-05) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 table "Steps: IdentifyService.identify and the search (US-API02-003 and 004)" |
| OWASP | A01, A02 · AC-SEC-API-02-15 · The reply names only employees of the caller's tenant and group; no template or vector; similarity clamped 0.0 to 1.0 / Similarity is clamped and no vector leaves the database or the server ; A01, A02 · AC-SEC-API-02-18 · {blue}Names of ranked candidates go only to administrator-scope keys; a device key sees the best score and the decision{/blue} / {blue}The names of lookalike staff are not shown to a device key on a non-match{/blue} |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the security test `S01` of `AC-SEC-API-02-15` and `S02` of `AC-SEC-API-02-18` passes, and `@owasp A01, A02 AC-SEC-API-02-15, AC-SEC-API-02-18` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-003-BE-04 IdentifyService.identify

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/recognition/services/identify_service.py` (New) |
| Classes and methods | IdentifyService.identify; IdentifyService._best |
| What to do | Write the service class. Keep every method under 30 lines; split a long method into the private helpers named.<br>Steps (from LLD 6.2, IdentifyService.identify and the search (US-API02-003 and 004)):<br>1. Receive the vector, the tenant (from the key), the group and top_k (1 to 10; suggested default 3) (CheckPipelineService.identify)<br>2. Count the faces of the group; the count is cached for a short time (GroupSizeService.count)<br>3. Choose exact scan for groups below about 5,000 faces, the HNSW index above (SearchModePolicy.choose)<br>4. Set the search options inside the transaction: `hnsw.ef_search = 40`, `hnsw.iterative_scan = relaxed_order` (DatabaseVectorSearchRepository._set_search_options)<br>5. Run the query filtered by tenant, group, `is_current` and active status, ordered by cosine distance, limit top_k. Return ids and scores only, never vectors (DatabaseVectorSearchRepository.nearest)<br>6. Take the best candidate and let the decision step compare it with the threshold. Name the matched employee only when it reaches the threshold (DecisionService.decide)<br>7. Shape the reply: candidates by key scope, similarity clamped to 0.0 to 1.0, background faces ignored, timings (IdentifyResponsePresenter.present) |
| Depends on | ST-API02-002-BE-01; ST-API02-004-BE-05; ST-API02-004-BE-06; ST-API02-004-BE-03; ST-API02-006-BE-02; ST-API02-003-BE-03 |
| Test first | TC-API02-003-J01, TC-API02-003-P01, TC-API02-003-J02, TC-API02-003-P02, TC-API02-003-J03, TC-API02-003-P03, TC-API02-003-J04, TC-API02-003-P04 (written first in ST-API02-003-BE-05) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 table "Steps: IdentifyService.identify and the search (US-API02-003 and 004)" |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-003-BE-05 TestIdentifyService.test_matched_above_threshold

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/recognition/services/test_identify_service.py` (New) |
| Classes and methods | TestIdentifyService.test_matched_above_threshold; TestIdentifyService.test_not_matched_best_score; TestIdentifyService.test_top_k_range; TestIdentifyService.test_other_group_never_returned |
| What to do | Write the tests named in Class and methods first. They fail until the cards they cover are built, and then they pass. |
| Depends on | None to start (written first). |
| Test first | Writes all cases of the story first: TC-API02-003-J01/TC-API02-003-P01, TC-API02-003-J02/TC-API02-003-P02, TC-API02-003-J03/TC-API02-003-P03, TC-API02-003-J04/TC-API02-003-P04, TC-API02-003-S01, TC-API02-003-S02; named tests: TestIdentifyService.test_matched_above_threshold; TestIdentifyService.test_not_matched_best_score; TestIdentifyService.test_top_k_range; TestIdentifyService.test_other_group_never_returned |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API02-003-BE-01 | AC-US-API02-003-01 | TC-API02-003-J01, TC-API02-003-P01 | backend/apps/recognition_api/routers/recognition/identify_router.py | 6.2 |
| ST-API02-003-BE-02 | AC-US-API02-003-01 | TC-API02-003-J01, TC-API02-003-P01 | backend/apps/recognition_api/schemas/recognition/identify_response_schema.py | 6.2 |
| ST-API02-003-BE-03 | AC-US-API02-003-01, AC-US-API02-003-02, AC-US-API02-003-03, AC-US-API02-003-04, AC-US-API02-003-05, AC-US-API02-003-06 | TC-API02-003-J01, TC-API02-003-P01, TC-API02-003-J02, TC-API02-003-P02, TC-API02-003-J03, TC-API02-003-P03, TC-API02-003-J04, TC-API02-003-P04, TC-API02-003-S01, TC-API02-003-S02 | backend/apps/recognition_api/presenters/identify_response_presenter.py | 6.2 |
| ST-API02-003-BE-04 | AC-US-API02-003-01, AC-US-API02-003-02, AC-US-API02-003-03, AC-US-API02-003-04 | TC-API02-003-J01, TC-API02-003-P01, TC-API02-003-J02, TC-API02-003-P02, TC-API02-003-J03, TC-API02-003-P03, TC-API02-003-J04, TC-API02-003-P04 | backend/libs/recognition/services/identify_service.py | 6.2 |
| ST-API02-003-BE-05 | supporting | covered by ST-API02-003-BE-05 | backend/libs/recognition/services/test_identify_service.py | 6.2 |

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
| 3 | LLD open point 6: Names of candidates. On a non-match the identify reply returns ranked candidates; this shows the terminal who looks like the person. | {blue}Show the best score only to a device key; show candidates to an administrator-scope key and in the console log (blue criterion).{/blue} | |
| 4 | LLD open point 1: Group on identify. FR-015.1 says search across the tenant or the named group; FR-015.4 says only the group named; Annex D lists group_id as the search scope. | {blue}Decide: group_id required (suggested), or whole-tenant search allowed for some keys.{/blue} | |
| 5 | The LLD names no API-test file for this story; its P cases go in `backend/tests/api/test_verify_identify.py` (owned by ST-API02-015-IN-01), one class per story. | {blue}Keep one API test file per epic with a class per story{/blue} | |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First draft of the sub-tasks (written from LLD v0.1, stories v0.1 and the decision register). |
