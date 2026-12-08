# Sub-tasks US-API01-006: Integrator developer can retry an enrolment safely

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: no screen, so no HF reference row.

## 1. Purpose and status

This document is the work list of one story. It names, for each reserved sub-task, the file, the class and method, what to do, what it needs, the test written first and when it is done. IDs come from the LLD and are not changed. Where the decision register (`docs/foundation/DECISIONS-LLD-v0.1.md`) differs from the LLD, the register wins and the card says so. The story: *As an integrator developer, I want a repeated call with the same Idempotency-Key to return the first result, so that a retry or a double send never creates a second employee, template or log entry.*

| Item | Value |
|---|---|
| Story | US-API01-006 Integrator developer can retry an enrolment safely (BE) |
| Epic | EPIC-API-01 Enrolment API |
| Built from | LLD-EPIC-API-01-enrolment-api-v0.1.md; stories.json (v0.1); decision register DR-01..DR-22 |
| Contracts | none owned; uses C-API01-01 |
| Sub-tasks (cards) | 3 (BE-01, BE-02, BE-03) |
| Test-pack card | ST-API01-006-BE-02 |
| Version | v0.1, 5 December 2026, draft for review |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD method steps instead. |

## 2. Acceptance criteria and tests

Test case id form: `TC-API01-006-<letter><nn>`. J = unit test (pytest, beside the code), P = API test (pytest and httpx), E = end-to-end journey (pytest and httpx in `backend/tests/e2e`, per DR-19), S = security test (one per security criterion, in `backend/tests/security`). The J, P and E numbers count the functional criteria only; the S numbers count the security criteria.

| Criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API01-006-01 | AC-API-01-14 | Given the same Idempotency-Key is sent twice (retry or double send), when the second call arrives, then the first result is returned and no second employee, template or log entry is created. | TC-API01-006-J01 (unit, `backend/apps/recognition_api/dependencies/test_idempotency_dependency.py`); TC-API01-006-P01 (API, `backend/tests/api/test_enroll.py` (class per story; file owned by ST-API01-013-IN-01)) | ST-API01-006-BE-03, ST-API01-006-BE-02 |
| AC-US-API01-006-02 | AC-SEC-API-01-15 | Given two enrolment calls for the same new ID arrive at the same moment, when both are processed, then exactly one employee exists afterwards and the other call gets the first result or a refusal; the double send never creates two current templates. | TC-API01-006-S01 (security test, `backend/tests/security/`) | ST-API01-006-BE-03, ST-API01-006-BE-02 |

## 3. What must exist first

This epic reserves no foundation sub-tasks with story number 000. Its thin foundation is slice 6.0 of the LLD; those cards carry their own story numbers and are listed here when this story needs them.

| Needed first | Used by | Note |
|---|---|---|
| ST-API01-001-BE-05 | ST-API01-006-BE-01 | backend/apps/recognition_api/presenters/enroll_response_presenter.py |

Platform classes this story reuses and does not rebuild:

| Platform class | Used by |
|---|---|
| Reuse IdempotencyStoreService.reserve (EPIC-SEC-01) | ST-API01-006-BE-03 |

Stand-ins: the presence gate, the live-person check, the tenant policy, the check log and the usage counter are other epics. They are reached through ports and stand-ins of the LLD (section 8); a stand-in is bound only when `PIPELINE_STAND_INS=true` and never in the production profile.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API01-006-BE-02 | all cases of the story as placeholders: TC-API01-006-J01/TC-API01-006-P01, TC-API01-006-S01 | tests of backend/apps/recognition_api/dependencies/test_idempotency_dependency.py |
| 2 | ST-API01-006-BE-01 | cases of the test-pack card stay green | backend/apps/recognition_api/dependencies/idempotency_dependency.py |
| 3 | ST-API01-006-BE-03 | TC-API01-006-J01, TC-API01-006-P01, TC-API01-006-S01 | IdempotencyStoreService.reserve |

## 5. The sub-tasks

### ST-API01-006-BE-01 idempotency_dependency.require_idempotency

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/dependencies/idempotency_dependency.py` (New) |
| Classes and methods | idempotency_dependency.require_idempotency; idempotency_dependency.complete_idempotency |
| What to do | Write the dependency function named.<br>Steps (from LLD 6.1, faces_router.enroll (US-API01-001, C-API01-01); idempotency_dependency (US-API01-006)):<br>1. Reserve the Idempotency-Key when one is sent; return the stored reply when it is a repeat (US-API01-006) (idempotency_dependency.require_idempotency)<br>2. Shape the reply; the headers are added by the middleware; complete the idempotency record (EnrollResponsePresenter.present; idempotency_dependency.complete_idempotency)<br>3. Read Idempotency-Key. When absent, run the call normally (idempotency_dependency.require_idempotency)<br>4. If the key exists with another body hash: 400 {blue}(suggested){/blue} (idempotency_dependency.require_idempotency)<br>5. After the call, store the reply (success or refusal) with its lifetime {blue}(suggested 24 hours){/blue} (idempotency_dependency.complete_idempotency) |
| Depends on | ST-API01-001-BE-05 |
| Test first | No case of its own; the cases of ST-API01-006-BE-02 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 table "Steps: faces_router.enroll (US-API01-001, C-API01-01)" |
| Prevention checks | Date rule: record lifetime (suggested 24 hours) counted with the shared clock helper; test with the clock at 23:00 local time. |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-006-BE-02 TestIdempotency.test_repeat_returns_first_result

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/dependencies/test_idempotency_dependency.py` (New) |
| Classes and methods | TestIdempotency.test_repeat_returns_first_result; TestIdempotency.test_same_key_other_body_is_400 |
| What to do | Write the tests named in Class and methods first. They fail until the cards they cover are built, and then they pass. |
| Depends on | None to start (written first). |
| Test first | Writes all cases of the story first: TC-API01-006-J01/TC-API01-006-P01, TC-API01-006-S01; named tests: TestIdempotency.test_repeat_returns_first_result; TestIdempotency.test_same_key_other_body_is_400 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-006-BE-03 Wire IdempotencyStoreService.reserve

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Extend `backend/apps/recognition_api/dependencies/idempotency_dependency.py` (the wiring site, idempotency_dependency.require_idempotency); built in backend/libs/cache/services/idempotency_store_service.py (EPIC-SEC-01, repeat-protection helper; name suggested) (not changed here) |
| Classes and methods | IdempotencyStoreService.reserve (platform class; contract -) |
| What to do | Do not rebuild `IdempotencyStoreService.reserve`. Call it from idempotency_dependency.require_idempotency (built by backend/libs/cache/services/idempotency_store_service.py (EPIC-SEC-01, repeat-protection helper; name suggested)). The card is the wiring and the test that proves the control.<br>Controls to prove: A repeated Idempotency-Key returns the first result; two calls for the same new ID create one employee (key claim plus row lock)<br>**Per DR-11:** Migration 0002 idempotency_records belongs to EPIC-SEC-01. This epic keeps its idempotency record in Redis and adds no table. |
| Depends on | Reuse IdempotencyStoreService.reserve (EPIC-SEC-01) |
| Test first | TC-API01-006-J01, TC-API01-006-P01, TC-API01-006-S01 (written first in ST-API01-006-BE-02) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 reuse table (wiring row of IdempotencyStoreService.reserve) |
| OWASP | A04 · AC-SEC-API-01-15 · A repeated Idempotency-Key returns the first result; two calls for the same new ID create one employee (key claim plus row lock) |
| Prevention checks | Branch table: same key and body: stored reply; same key other body: 400; in progress: wait then answer; cache down: 503; one case each (TC-API01-006-J01, TC-API01-006-P01, TC-API01-006-S01). Date rule: record lifetime (suggested 24 hours) counted with the shared clock helper; test with the clock at 23:00 local time. |
| Done when | the security test `S01` of `AC-SEC-API-01-15` passes, and `@owasp A04 AC-SEC-API-01-15` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-11 value above is used, not the LLD value. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API01-006-BE-01 | supporting | covered by ST-API01-006-BE-02 | backend/apps/recognition_api/dependencies/idempotency_dependency.py | 6.4 |
| ST-API01-006-BE-02 | supporting | covered by ST-API01-006-BE-02 | backend/apps/recognition_api/dependencies/test_idempotency_dependency.py | 6.4 |
| ST-API01-006-BE-03 | AC-US-API01-006-01, AC-US-API01-006-02 | TC-API01-006-J01, TC-API01-006-P01, TC-API01-006-S01 | IdempotencyStoreService.reserve | 6.4 |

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
| 1 | LLD open point 12: Field rules not stated. Length of external_user_id (64 is only an assumption, Q-010), full_name, metadata size and content; whether group_id must exist; Idempotency-Key lifetime and whether it is required. | {blue}Fix in the OpenAPI file; keep metadata to a small, plain-text allow-list.{/blue} | |
| 2 | The LLD names no API-test file for this story; its P cases go in `backend/tests/api/test_enroll.py` (owned by ST-API01-013-IN-01), one class per story. | {blue}Keep one API test file per epic with a class per story{/blue} | |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First draft of the sub-tasks (written from LLD v0.1, stories v0.1 and the decision register). |
