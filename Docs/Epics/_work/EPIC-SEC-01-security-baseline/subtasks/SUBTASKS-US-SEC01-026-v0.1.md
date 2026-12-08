# Sub-tasks US-SEC01-026 Error handling: one standard failure body - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-SEC01-026 Error handling: one standard failure body (BE) |
| Epic | EPIC-SEC-01 Security baseline |
| Built from | `LLD-EPIC-SEC-01-security-baseline-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 6 (026-BE-01, 026-BE-02, 026-BE-03, 026-BE-04, 026-BE-05, 026-BE-06) |
| Cards changed by the register | 1 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As an integrator developer I want every failure to answer with the one standard body with no stack, query, path or library name so that nothing internal leaks and my code handles one shape.

## 2. Acceptance criteria and tests

Test case ids: `TC-SEC01-026-<letter><nn>`. S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-SEC01-026-01 | AC-SEC-PLT-28 (security) | Given any failure, when the server answers, then the body is the standard failure body without stack, query, path or library names. | TC-SEC01-026-S01 | `TC-SEC01-026-S01`: `backend/tests/security/test_forced_errors.py` (ST-SEC01-026-BE-06): `test_no_stack_query_path_or_library_name` | ST-SEC01-026-BE-03, ST-SEC01-026-BE-06 |

Contract owned: C-SEC01-01. It is a rule every call follows, not a route.

## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| ST-SEC01-017-BE-02 | US-SEC01-017 - LogMaskingService | ST-SEC01-026-BE-03 |
| ST-SEC01-019-BE-02 | US-SEC01-019 - SecurityLogService, LogSinkPort | ST-SEC01-026-BE-03 |
| ST-SEC01-020-BE-01 | US-SEC01-020 - SecuritySettings | ST-SEC01-026-BE-05 |
| ST-SEC01-022-BE-01 | US-SEC01-022 - ProductionProfileValidator | ST-SEC01-026-BE-05 |
| ST-SEC01-028-IN-01 | US-SEC01-028 - SecurityTestKit | ST-SEC01-026-BE-06 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-SEC01-026-BE-06: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-SEC01-026-BE-06 | TC-SEC01-026-S01 (all cases of the story, as placeholders) | `backend/tests/security/test_forced_errors.py` |
| 2 | ST-SEC01-026-BE-01 | unit file `test_request_id_middleware.py` | RequestIdMiddleware |
| 3 | ST-SEC01-026-BE-02 | unit file `test_base_exception.py` | BaseApiException, ServiceUnavailableException |
| 4 | ST-SEC01-026-BE-03 | TC-SEC01-026-S01; unit file `test_error_body_model.py` | ErrorBodyModel, ErrorBodyService |
| 5 | ST-SEC01-026-BE-04 | unit file `test_error_presenter.py` | ErrorPresenter |
| 6 | ST-SEC01-026-BE-05 | supporting test only | create_app |

## 5. The sub-tasks

### ST-SEC01-026-BE-01 - RequestIdMiddleware

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/middleware/request_id_middleware.py` - New<br>`backend/apps/admin_api/middleware/request_id_middleware.py` - New<br>`backend/apps/recognition_api/middleware/test_request_id_middleware.py` - New (unit test beside the class) |
| Classes and methods | **RequestIdMiddleware**: `__call__(scope, receive, send)` sets the request id (context and `X-Request-Id`); one file in each app |
| What to do | 1. Write the unit test file `backend/apps/recognition_api/middleware/test_request_id_middleware.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/apps/recognition_api/middleware/request_id_middleware.py`; Create `backend/apps/admin_api/middleware/request_id_middleware.py`.<br>3. Build what the LLD names: RequestIdMiddleware: `__call__(scope, receive, send)` sets the request id (context and `X-Request-Id`); one file in each app.<br>4. **Register DR-10:** `RequestIdMiddleware` belongs to this epic; the incoming `X-Request-Id` value is checked by `SafeHeaderService` of EPIC-API-05 (the one owner of request-id header safety), not by a copy here.<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/apps/recognition_api/middleware/test_request_id_middleware.py` (supporting, no TC id; carries US-SEC01-026 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401, 403, 500, network failure, late call; one supporting case each (see ST-SEC01-026-BE-06); {blue}test_<branch> names are Suggested{/blue} |


### ST-SEC01-026-BE-02 - BaseApiException, ServiceUnavailableException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/errors/base_exception.py` - New<br>`backend/libs/common/errors/service_unavailable_exception.py` - New<br>`backend/libs/common/errors/test_base_exception.py` - New (unit test beside the class) |
| Classes and methods | **BaseApiException**, **ServiceUnavailableException**: `code`, `http_status`, `hint`; `SERVICE_UNAVAILABLE` (503) |
| What to do | 1. Write the unit test file `backend/libs/common/errors/test_base_exception.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/common/errors/base_exception.py`; Create `backend/libs/common/errors/service_unavailable_exception.py`.<br>3. Build what the LLD names: BaseApiException, ServiceUnavailableException: `code`, `http_status`, `hint`; `SERVICE_UNAVAILABLE` (503).<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/libs/common/errors/test_base_exception.py` (supporting, no TC id; carries US-SEC01-026 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-026-BE-03 - ErrorBodyModel, ErrorBodyService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/common/models/error_body_model.py` - New<br>`backend/libs/common/services/error_body_service.py` - New<br>`backend/libs/common/models/test_error_body_model.py` - New (unit test beside the class) |
| Classes and methods | **ErrorBodyModel**, **ErrorBodyService**: `ErrorBodyModel{request_id, outcome, data, error{code, message, hint}}`; `build(exc, request_id)` maps unknown errors to a generic body |
| What to do | 1. Write the unit test file `backend/libs/common/models/test_error_body_model.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/common/models/error_body_model.py`; Create `backend/libs/common/services/error_body_service.py`.<br>3. Build what the LLD names: ErrorBodyModel, ErrorBodyService: `ErrorBodyModel{request_id, outcome, data, error{code, message, hint}}`; `build(exc, request_id)` maps unknown errors to a generic body.<br>4. Steps of `ErrorBodyService.build` (LLD 6.6): 1. Map a `BaseApiException` to its code, status and hint; **map any other exception to the generic `INTERNAL_ERROR` body** 2. **control:** The body holds the request id and the fixed message of the code; no `str(exc)`, no traceback, no SQL, no path 3. The full detail goes to the log with the same request id (masked)<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-017-BE-02 (LogMaskingService) - story 017<br>ST-SEC01-019-BE-02 (SecurityLogService) - story 019<br>ST-SEC01-026-BE-02 (BaseApiException) |
| Test first | Unit test beside the class: `backend/libs/common/models/test_error_body_model.py` (supporting, no TC id; carries US-SEC01-026 and the criterion).<br>`TC-SEC01-026-S01` (AC-SEC-PLT-28) in `backend/tests/security/test_forced_errors.py` (card ST-SEC01-026-BE-06) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 steps table (`ErrorBodyService.build`) |
| OWASP | A05 · AC-SEC-PLT-28 · One standard failure body, no stack, query, path or library name (ErrorBodyService.build) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-28` passes, and `@owasp A05 AC-SEC-PLT-28` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-026-BE-04 - ErrorPresenter

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/presenters/error_presenter.py` - New<br>`backend/apps/admin_api/presenters/error_presenter.py` - New<br>`backend/apps/recognition_api/presenters/test_error_presenter.py` - New (unit test beside the class) |
| Classes and methods | **ErrorPresenter**: `present(request, exc)` returns the JSON response; registered in `create_app` |
| What to do | 1. Write the unit test file `backend/apps/recognition_api/presenters/test_error_presenter.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/apps/recognition_api/presenters/error_presenter.py`; Create `backend/apps/admin_api/presenters/error_presenter.py`.<br>3. Build what the LLD names: ErrorPresenter: `present(request, exc)` returns the JSON response; registered in `create_app`.<br>4. Steps of `ErrorPresenter.present` (LLD 6.6): 1. Registered for `BaseApiException`, request validation and `Exception` in `create_app`<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-026-BE-02 (BaseApiException)<br>ST-SEC01-026-BE-03 (ErrorBodyService) |
| Test first | Unit test beside the class: `backend/apps/recognition_api/presenters/test_error_presenter.py` (supporting, no TC id; carries US-SEC01-026 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 steps table (`ErrorPresenter.present`) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401, 403, 500, network failure, late call; one supporting case each (see ST-SEC01-026-BE-06); {blue}test_<branch> names are Suggested{/blue} |


### ST-SEC01-026-BE-05 - create_app

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/main.py` - Extend (exists in skeleton)<br>`backend/apps/admin_api/main.py` - Extend (exists in skeleton) |
| Classes and methods | **create_app**: `create_app()` loads `SecuritySettings`, runs `ProductionProfileValidator`, adds the middleware in order and the three handlers (`BaseApiException`, validation, any other error) |
| What to do | 1. Extend `backend/apps/recognition_api/main.py`; Extend `backend/apps/admin_api/main.py`.<br>2. Build what the LLD names: create_app: `create_app()` loads `SecuritySettings`, runs `ProductionProfileValidator`, adds the middleware in order and the three handlers (`BaseApiException`, validation, any other error).<br>3. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-020-BE-01 (SecuritySettings) - story 020<br>ST-SEC01-022-BE-01 (ProductionProfileValidator) - story 022<br>ST-SEC01-026-BE-02 (BaseApiException) |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a pytest unit test beside the class{/blue} that carries US-SEC01-026; the story's cases are closed in ST-SEC01-026-BE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table row (no steps table for this card) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-026-BE-06 - TestForcedErrors

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_forced_errors.py` - New |
| Classes and methods | **TestForcedErrors**: `test_no_stack_query_path_or_library_name(layer)` forced error in guard, schema, rule, repository, dependency |
| What to do | 1. Create `backend/tests/security/test_forced_errors.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | ST-SEC01-028-IN-01 (SecurityTestKit) - story 028 |
| Test first | This card holds the tests; write them first.<br>`TC-SEC01-026-S01` (AC-SEC-PLT-28): `test_no_stack_query_path_or_library_name`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-026-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-SEC01-026-BE-01 | - | - | `backend/apps/recognition_api/middleware/request_id_middleware.py` | EPIC-SEC-01 LLD 6.5 |
| ST-SEC01-026-BE-02 | - | - | `backend/libs/common/errors/base_exception.py` | EPIC-SEC-01 LLD 6.6 |
| ST-SEC01-026-BE-03 | AC-SEC01-026-01 | TC-SEC01-026-S01 | `backend/libs/common/models/error_body_model.py` | EPIC-SEC-01 LLD 6.6 |
| ST-SEC01-026-BE-04 | - | - | `backend/apps/recognition_api/presenters/error_presenter.py` | EPIC-SEC-01 LLD 6.6 |
| ST-SEC01-026-BE-05 | - | - | `backend/apps/recognition_api/main.py` | EPIC-SEC-01 LLD 6.6 |
| ST-SEC01-026-BE-06 | AC-SEC01-026-01 | TC-SEC01-026-S01 | `backend/tests/security/test_forced_errors.py` | EPIC-SEC-01 LLD 6.6 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2 adds it to each card). Until then use the LLD steps table named in the card.
- Write the test first. The test-pack card holds the cases; each other card starts by turning its own cases from placeholder to real.
- Reuse, do not rebuild: where a card says `Reuse <class> (EPIC-...)`, call the class and test only the behaviour (DR-01).
- Update the LLD with the code. Status values in the class block: `pseudo`, `elaborated`, `built`. A control class is not `built` before its security test passes and `@owasp <code> <criterion>` is in its block.
- No secret, key, token, image or template in a log line, a reply or a test report.
- Class under 250 lines, method under 30 lines. Where the decision register and the LLD differ, the register applies.

## 8. Open points

| # | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | ST-SEC01-026-BE-01: register DR-10 applied. | {blue}`RequestIdMiddleware` belongs to this epic; the incoming `X-Request-Id` value is checked by `SafeHeaderService` of EPIC-API-05 (the one owner of request-id header safety), not by a copy here.{/blue} | Register DR-10 (decided) |
| 2 | LLD point 15: Same class name in both apps for the thin middleware and dependencies | {blue}Keep (apps never import each other); the two files stay under 25 lines{/blue} | Open |
| 3 | LLD point 16: New reason codes `INVALID_REQUEST`, `PAYLOAD_TOO_LARGE`, `CONFLICT`, `INTERNAL_ERROR` | {blue}Add to Annex D.5 in the next HLD version{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
