# Sub-tasks US-API01-009: Integrator developer gets safe replies and no half-written data when something fails

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: no screen, so no HF reference row.

## 1. Purpose and status

This document is the work list of one story. It names, for each reserved sub-task, the file, the class and method, what to do, what it needs, the test written first and when it is done. IDs come from the LLD and are not changed. Where the decision register (`docs/foundation/DECISIONS-LLD-v0.1.md`) differs from the LLD, the register wins and the card says so. The story: *As an integrator developer, I want every failure to end in the standard error body and every reply to be free of secrets, so that nothing sensitive leaks and no check is ever allowed by mistake.*

| Item | Value |
|---|---|
| Story | US-API01-009 Integrator developer gets safe replies and no half-written data when something fails (BE) |
| Epic | EPIC-API-01 Enrolment API |
| Built from | LLD-EPIC-API-01-enrolment-api-v0.1.md; stories.json (v0.1); decision register DR-01..DR-22 |
| Contracts | none owned; uses C-API01-01 |
| Sub-tasks (cards) | 6 (BE-01, BE-02, BE-03, BE-04, BE-05, BE-06) |
| Test-pack card | ST-API01-009-BE-02 |
| Version | v0.1, 5 December 2026, draft for review |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD method steps instead. |

## 2. Acceptance criteria and tests

Test case id form: `TC-API01-009-<letter><nn>`. J = unit test (pytest, beside the code), P = API test (pytest and httpx), E = end-to-end journey (pytest and httpx in `backend/tests/e2e`, per DR-19), S = security test (one per security criterion, in `backend/tests/security`). The J, P and E numbers count the functional criteria only; the S numbers count the security criteria.

| Criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API01-009-01 | AC-API-01-15 | Given the database is unavailable, when an enrolment is sent, then the reply is HTTP 503 SERVICE_UNAVAILABLE and nothing is half-written (employee and template are written together or not at all). | TC-API01-009-J01 (unit, `backend/apps/recognition_api/presenters/test_enroll_error_mapping.py`); TC-API01-009-P01 (API, `backend/tests/api/test_enroll.py` (class per story; file owned by ST-API01-013-IN-01)) | ST-API01-009-BE-04, ST-API01-009-BE-02 |
| AC-US-API01-009-02 | AC-SEC-API-01-08 | Given any reply, error body, log line or trace of POST /v1/faces/enroll, when it is read, then it holds no photo, no face template, no key secret, no token and no stack, query, path or library name; the log scan of the pipeline finds none. | TC-API01-009-S01 (security test, `backend/tests/security/`) | ST-API01-009-BE-03, ST-API01-009-BE-02 |
| AC-US-API01-009-03 | AC-SEC-API-01-09 | Given a request made over plain HTTP, when it reaches the entry point, then it is refused or redirected and no image is read; the database, cache and outside connections use secure transport. | TC-API01-009-S02 (security test, `backend/tests/security/`) | ST-API01-009-BE-04, ST-API01-009-BE-02 |
| AC-US-API01-009-04 | AC-SEC-API-01-11 | Given an error inside a security check (key lookup, scope check, cache) or in the service, when the request is handled, then it is refused or answered 503 with the standard failure body and is never allowed; a multi-step write is undone completely. | TC-API01-009-S03 (security test, `backend/tests/security/`) | ST-API01-009-BE-06, ST-API01-009-BE-02 |

## 3. What must exist first

This epic reserves no foundation sub-tasks with story number 000. Its thin foundation is slice 6.0 of the LLD; those cards carry their own story numbers and are listed here when this story needs them.

No card of another story is needed first.

Platform classes this story reuses and does not rebuild:

| Platform class | Used by |
|---|---|
| Reuse ErrorBodyService and ErrorPresenter (EPIC-SEC-01) | ST-API01-009-BE-03 |
| Reuse AppSettings.require_secure_transport (EPIC-SEC-01) | ST-API01-009-BE-04 |
| Reuse LogMaskingService.filter (EPIC-SEC-01) | ST-API01-009-BE-05 |
| Reuse api_key_dependency.require_api_key (EPIC-SEC-01) | ST-API01-009-BE-06 |

Stand-ins: the presence gate, the live-person check, the tenant policy, the check log and the usage counter are other epics. They are reached through ports and stand-ins of the LLD (section 8); a stand-in is bound only when `PIPELINE_STAND_INS=true` and never in the production profile.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API01-009-BE-02 | all cases of the story as placeholders: TC-API01-009-J01/TC-API01-009-P01, TC-API01-009-S01, TC-API01-009-S02, TC-API01-009-S03 | tests of backend/apps/recognition_api/presenters/test_enroll_error_mapping.py |
| 2 | ST-API01-009-BE-01 | cases of the test-pack card stay green | backend/apps/recognition_api/main.py |
| 3 | ST-API01-009-BE-03 | TC-API01-009-S01 | BaseApiException.to_failure_body |
| 4 | ST-API01-009-BE-04 | TC-API01-009-J01, TC-API01-009-P01, TC-API01-009-S02 | AppSettings.require_secure_transport |
| 5 | ST-API01-009-BE-05 | cases of the test-pack card stay green | LogMaskingService.filter |
| 6 | ST-API01-009-BE-06 | TC-API01-009-S03 | api_key_dependency.require_api_key |

## 5. The sub-tasks

### ST-API01-009-BE-01 main.create_app

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/main.py` (Extend; same file, error and transport wiring); the same file is also touched by ST-API01-001-BE-07, ST-API01-011-BE-01 |
| Classes and methods | main.create_app (register the standard error handler; refuse plain HTTP) |
| What to do | Write the code named in Class and methods.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none). |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API01-009-BE-02 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-009-BE-02 TestEnrollErrorMapping.test_unexpected_error_is_503_body

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/presenters/test_enroll_error_mapping.py` (New) |
| Classes and methods | TestEnrollErrorMapping.test_unexpected_error_is_503_body |
| What to do | Write the tests named in Class and methods first. They fail until the cards they cover are built, and then they pass. |
| Depends on | None to start (written first). |
| Test first | Writes all cases of the story first: TC-API01-009-J01/TC-API01-009-P01, TC-API01-009-S01, TC-API01-009-S02, TC-API01-009-S03; named tests: TestEnrollErrorMapping.test_unexpected_error_is_503_body |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-009-BE-03 Wire ErrorBodyService and ErrorPresenter (EPIC-SEC-01)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Extend `backend/apps/recognition_api/main.py` (the wiring site, main.create_app handler; every refusal of this route); built in EPIC-SEC-01 (ErrorBodyService and ErrorPresenter; the LLD says backend/libs/common/errors/base_exception.py (EPIC-SEC-01)) (not changed here) |
| Classes and methods | ErrorBodyService and ErrorPresenter (EPIC-SEC-01) per DR-10; the LLD says BaseApiException.to_failure_body (platform class; contract -) |
| What to do | Do not rebuild `ErrorBodyService and ErrorPresenter` (EPIC-SEC-01). Call it from main.create_app handler; every refusal of this route. The card is the wiring and the test that proves the control (the LLD named `BaseApiException.to_failure_body`).<br>**Per DR-10:** The one failure body is built by ErrorBodyService and ErrorPresenter (EPIC-SEC-01); BaseApiException only carries the code. Register the handler with those two classes. |
| Depends on | Reuse ErrorBodyService and ErrorPresenter (EPIC-SEC-01) |
| Test first | TC-API01-009-S01 (written first in ST-API01-009-BE-02) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 reuse table (wiring row of BaseApiException.to_failure_body) |
| OWASP | A05 · AC-SEC-API-01-08 · One standard failure body; no stack, query, path or library name in a reply, error or trace |
| Prevention checks | Branch table: 400, 401, 403, 413, 429, 500 and 503 all use the one failure body; no stack or path; one case each (TC-API01-009-S01). |
| Done when | the security test `S01` of `AC-SEC-API-01-08` passes, and `@owasp A05 AC-SEC-API-01-08` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-10 value above is used, not the LLD value. |

### ST-API01-009-BE-04 Wire AppSettings.require_secure_transport

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Extend `backend/apps/recognition_api/main.py` (the wiring site, main.create_app); built in backend/config/ (EPIC-SEC-01, Settings) (not changed here) |
| Classes and methods | AppSettings.require_secure_transport (platform class; contract -) |
| What to do | Do not rebuild `AppSettings.require_secure_transport`. Call it from main.create_app (built by backend/config/ (EPIC-SEC-01, Settings)). The card is the wiring and the test that proves the control.<br>Controls to prove: Plain HTTP is refused or redirected before any image is read; database, cache and outside links use secure transport |
| Depends on | Reuse AppSettings.require_secure_transport (EPIC-SEC-01) |
| Test first | TC-API01-009-J01, TC-API01-009-P01, TC-API01-009-S02 (written first in ST-API01-009-BE-02) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 reuse table (wiring row of AppSettings.require_secure_transport) |
| OWASP | A02 · AC-SEC-API-01-09 · Plain HTTP is refused or redirected before any image is read; database, cache and outside links use secure transport |
| Prevention checks | Branch table: plain HTTP refused or redirected before any image is read; one case each (TC-API01-009-J01, TC-API01-009-P01, TC-API01-009-S02). |
| Done when | the security test `S02` of `AC-SEC-API-01-09` passes, and `@owasp A02 AC-SEC-API-01-09` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-009-BE-05 Wire LogMaskingService.filter

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Extend `backend/apps/recognition_api/main.py` (the wiring site, main.create_app logging set-up); built in backend/libs/observability/services/ (EPIC-SEC-01) (not changed here) |
| Classes and methods | LogMaskingService.filter (platform class; contract -) |
| What to do | Do not rebuild `LogMaskingService.filter`. Call it from main.create_app logging set-up (built by backend/libs/observability/services/ (EPIC-SEC-01)). The card is the wiring and the test that proves the control. |
| Depends on | Reuse LogMaskingService.filter (EPIC-SEC-01) |
| Test first | No case of its own; the cases of ST-API01-009-BE-02 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 reuse table (wiring row of LogMaskingService.filter) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-009-BE-06 Wire api_key_dependency.require_api_key

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Extend `backend/apps/recognition_api/routers/enrollment/faces_router.py` (the wiring site, faces_router.enroll (a failure inside the key check refuses; it never allows)); built in backend/apps/recognition_api/dependencies/ (EPIC-SEC-01) (not changed here) |
| Classes and methods | api_key_dependency.require_api_key (platform class; contract -) |
| What to do | Do not rebuild `api_key_dependency.require_api_key`. Call it from faces_router.enroll (a failure inside the key check refuses; it never allows) (built by backend/apps/recognition_api/dependencies/ (EPIC-SEC-01)). The card is the wiring and the test that proves the control.<br>Controls to prove: An error inside the key, scope or cache check refuses or answers 503; it never allows the call |
| Depends on | Reuse api_key_dependency.require_api_key (EPIC-SEC-01) |
| Test first | TC-API01-009-S03 (written first in ST-API01-009-BE-02) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 reuse table (wiring row of api_key_dependency.require_api_key) |
| OWASP | A05 · AC-SEC-API-01-11 · An error inside the key, scope or cache check refuses or answers 503; it never allows the call |
| Prevention checks | Branch table: 401, 403 and 503: an error inside the check refuses, never allows; one case each (TC-API01-009-S03). |
| Done when | the security test `S03` of `AC-SEC-API-01-11` passes, and `@owasp A05 AC-SEC-API-01-11` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API01-009-BE-01 | supporting | covered by ST-API01-009-BE-02 | backend/apps/recognition_api/main.py | 6.1 |
| ST-API01-009-BE-02 | supporting | covered by ST-API01-009-BE-02 | backend/apps/recognition_api/presenters/test_enroll_error_mapping.py | 6.1 |
| ST-API01-009-BE-03 | AC-US-API01-009-02 | TC-API01-009-S01 | BaseApiException.to_failure_body | 6.1 |
| ST-API01-009-BE-04 | AC-US-API01-009-01, AC-US-API01-009-03 | TC-API01-009-J01, TC-API01-009-P01, TC-API01-009-S02 | AppSettings.require_secure_transport | 6.1 |
| ST-API01-009-BE-05 | supporting | covered by ST-API01-009-BE-02 | LogMaskingService.filter | 6.1 |
| ST-API01-009-BE-06 | AC-US-API01-009-04 | TC-API01-009-S03 | api_key_dependency.require_api_key | 6.1 |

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
| 1 | LLD open point 9: TLS version. FR-044.2 says TLS 1.3; HLD 11, Annex G G.4 and the baseline say TLS 1.2 or higher. | {blue}Decide the minimum (suggested 1.2 or higher, 1.3 preferred) and correct the other text.{/blue} | |
| 2 | ST-API01-009-BE-03: LLD says BaseApiException.to_failure_body. The register (DR-10) is used on the card. | {blue}Fold DR-10 into LLD v0.2{/blue} | |
| 3 | The LLD names no API-test file for this story; its P cases go in `backend/tests/api/test_enroll.py` (owned by ST-API01-013-IN-01), one class per story. | {blue}Keep one API test file per epic with a class per story{/blue} | |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First draft of the sub-tasks (written from LLD v0.1, stories v0.1 and the decision register). |
