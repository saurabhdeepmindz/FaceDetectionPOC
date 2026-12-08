# Sub-tasks US-SEC01-005 Input handling: every field is checked by a request schema - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-SEC01-005 Input handling: every field is checked by a request schema (BE) |
| Epic | EPIC-SEC-01 Security baseline |
| Built from | `LLD-EPIC-SEC-01-security-baseline-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 8 (005-BE-01, 005-BE-02, 005-BE-03, 005-BE-04, 005-BE-05, 005-BE-06, 005-BE-07, 005-BE-08) |
| Cards changed by the register | 0 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As an integrator developer I want a wrong type, length, format or range in any field to be refused with the field named, and a sort or filter name that is not on the list to be refused, so that nothing bad is saved.

## 2. Acceptance criteria and tests

Test case ids: `TC-SEC01-005-<letter><nn>`. S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-SEC01-005-01 | AC-SEC-PLT-12 (security) | Given a request with a wrong type, length, format or range in any field, when it is sent, then the server refuses it with the standard error naming the field and nothing is saved. | TC-SEC01-005-S01 | `TC-SEC01-005-S01`: `backend/tests/security/test_input_validation.py`, `backend/tests/security/test_list_contracts.py` (ST-SEC01-005-BE-07): `test_bad_field_refused_and_nothing_saved` | ST-SEC01-005-BE-04, ST-SEC01-005-BE-07 |
| AC-SEC01-005-02 | AC-SEC-PLT-16 (security) | {blue}Given a sort or filter name that is not on the list, when it is sent, then it is refused.{/blue} | TC-SEC01-005-S02 | `TC-SEC01-005-S02`: `backend/tests/security/test_input_validation.py`, `backend/tests/security/test_list_contracts.py` (ST-SEC01-005-BE-07): `test_unlisted_sort_or_filter_refused` | ST-SEC01-005-BE-02, ST-SEC01-005-BE-07 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| ST-SEC01-011-BE-01 | US-SEC01-011 - RequestLimitService | ST-SEC01-005-BE-02, ST-SEC01-005-BE-08 |
| ST-SEC01-028-IN-01 | US-SEC01-028 - SecurityTestKit | ST-SEC01-005-BE-07 |
| ST-SEC01-002-BE-01 | US-SEC01-002 - TenantScope | ST-SEC01-005-BE-08 |
| ST-SEC01-001-BE-01 | US-SEC01-001 - Principal | ST-SEC01-005-BE-08 |
| ST-SEC01-003-BE-01 | US-SEC01-003 - RoleCode, PermissionCode | ST-SEC01-005-BE-08 |
| ST-SEC01-006-BE-02 | US-SEC01-006 - LineBreakSanitizerService | ST-SEC01-005-BE-08 |
| ST-SEC01-006-BE-03 | US-SEC01-006 - MailHeaderService | ST-SEC01-005-BE-08 |
| ST-SEC01-008-BE-03 | US-SEC01-008 - PayloadTooLargeException, InvalidImageException | ST-SEC01-005-BE-08 |
| ST-SEC01-009-BE-01 | US-SEC01-009 - StatusTransitionPolicy | ST-SEC01-005-BE-08 |
| ST-SEC01-009-BE-04 | US-SEC01-009 - ConflictException | ST-SEC01-005-BE-08 |
| ST-SEC01-013-BE-01 | US-SEC01-013 - SecureTokenService | ST-SEC01-005-BE-08 |
| ST-SEC01-016-BE-01 | US-SEC01-016 - SecretCipherService | ST-SEC01-005-BE-08 |
| ST-SEC01-014-BE-01 | US-SEC01-014 - ClockService | ST-SEC01-005-BE-08 |
| ST-SEC01-017-BE-01 | US-SEC01-017 - SensitiveFieldPolicy | ST-SEC01-005-BE-08 |
| ST-SEC01-020-BE-02 | US-SEC01-020 - TransportGuardService | ST-SEC01-005-BE-08 |
| ST-SEC01-021-BE-01 | US-SEC01-021 - SecurityHeaderService, NoStorePolicy | ST-SEC01-005-BE-08 |
| ST-SEC01-026-BE-02 | US-SEC01-026 - BaseApiException, ServiceUnavailableException | ST-SEC01-005-BE-08 |
| ST-SEC01-026-BE-03 | US-SEC01-026 - ErrorBodyModel, ErrorBodyService | ST-SEC01-005-BE-08 |
| ST-SEC01-027-BE-01 | US-SEC01-027 - OutsideCallService | ST-SEC01-005-BE-08 |
| ST-SEC01-027-BE-02 | US-SEC01-027 - CircuitBreakerService, RetryPolicy | ST-SEC01-005-BE-08 |
| ST-SEC01-027-BE-03 | US-SEC01-027 - OutsideSystemPort, OutsideSystemFake | ST-SEC01-005-BE-08 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-SEC01-005-BE-07: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-SEC01-005-BE-07 | TC-SEC01-005-S01, TC-SEC01-005-S02 (all cases of the story, as placeholders) | `backend/tests/security/helpers/schema_negative_case_helper.py` |
| 2 | ST-SEC01-005-BE-02 | TC-SEC01-005-S02; unit file `test_list_query_model.py` | ListQueryModel |
| 3 | ST-SEC01-005-BE-03 | unit file `test_identifier_policy.py` | IdentifierPolicy |
| 4 | ST-SEC01-005-BE-01 | unit file `test_strict_request_model.py` | StrictRequestModel |
| 5 | ST-SEC01-005-BE-05 | supporting test only | InvalidRequestException |
| 6 | ST-SEC01-005-BE-04 | TC-SEC01-005-S01; unit file `test_validation_error_service.py` | ValidationErrorService |
| 7 | ST-SEC01-005-BE-06 | supporting test only | PageQuerySchema |
| 8 | ST-SEC01-005-BE-08 | supporting test only | (door) |

## 5. The sub-tasks

### ST-SEC01-005-BE-01 - StrictRequestModel

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/models/strict_request_model.py` - New<br>`backend/libs/common/models/test_strict_request_model.py` - New (unit test beside the class) |
| Classes and methods | **StrictRequestModel**: base of every request schema: `extra=forbid`, trims text, `reject_control_characters(value)` |
| What to do | 1. Write the unit test file `backend/libs/common/models/test_strict_request_model.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/common/models/strict_request_model.py`.<br>3. Build what the LLD names: StrictRequestModel: base of every request schema: `extra=forbid`, trims text, `reject_control_characters(value)`.<br>4. Steps of `StrictRequestModel` (validation) (LLD 6.2): 1. `extra=forbid`, text trimmed, control characters refused, maximum length on every string 2. Path and body identifiers use `IdentifierPolicy.require`<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-005-BE-03 (IdentifierPolicy) |
| Test first | Unit test beside the class: `backend/libs/common/models/test_strict_request_model.py` (supporting, no TC id; carries US-SEC01-005 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table (`StrictRequestModel` (validation)) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-005-BE-02 - ListQueryModel

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/models/list_query_model.py` - New<br>`backend/libs/common/models/test_list_query_model.py` - New (unit test beside the class) |
| Classes and methods | **ListQueryModel**: `check_sort_and_filters()` refuses names off `ALLOWED_SORT` / `ALLOWED_FILTERS`; `limit` 1..200 (default 50); opaque `cursor` |
| What to do | 1. Write the unit test file `backend/libs/common/models/test_list_query_model.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/common/models/list_query_model.py`.<br>3. Build what the LLD names: ListQueryModel: `check_sort_and_filters()` refuses names off `ALLOWED_SORT` / `ALLOWED_FILTERS`; `limit` 1..200 (default 50); opaque `cursor`.<br>4. Steps of `ListQueryModel.check_sort_and_filters` (LLD 6.2): 1. **control:** Refuse a sort or filter name that is not in the contract's allowed list 2. `limit` 1 to 200 (default 50); an out-of-range value is refused, not clipped<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-011-BE-01 (RequestLimitService) - story 011 |
| Test first | Unit test beside the class: `backend/libs/common/models/test_list_query_model.py` (supporting, no TC id; carries US-SEC01-005 and the criterion).<br>`TC-SEC01-005-S02` (AC-SEC-PLT-16) in `backend/tests/security/test_input_validation.py`, `backend/tests/security/test_list_contracts.py` (card ST-SEC01-005-BE-07) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table (`ListQueryModel.check_sort_and_filters`) |
| OWASP | {blue}A03 · AC-SEC-PLT-16 · Sort and filter names must be on the allowed list (ListQueryModel.check_sort_and_filters){/blue} |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-16` passes, and `@owasp A03 AC-SEC-PLT-16` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-005-BE-03 - IdentifierPolicy

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/policies/identifier_policy.py` - New<br>`backend/libs/common/policies/test_identifier_policy.py` - New (unit test beside the class) |
| Classes and methods | **IdentifierPolicy**: `is_valid(value)`, `require(value)` for path and body identifiers (`^[A-Za-z0-9_-]{1,64}$`) |
| What to do | 1. Write the unit test file `backend/libs/common/policies/test_identifier_policy.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/common/policies/identifier_policy.py`.<br>3. Build what the LLD names: IdentifierPolicy: `is_valid(value)`, `require(value)` for path and body identifiers (`^[A-Za-z0-9_-]{1,64}$`).<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/libs/common/policies/test_identifier_policy.py` (supporting, no TC id; carries US-SEC01-005 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Identifiers in the path: format `^[A-Za-z0-9_-]{1,64}$` refused by `IdentifierPolicy` before the service; the route joins the hostile-input sweep and the company-scope manifest |


### ST-SEC01-005-BE-04 - ValidationErrorService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/services/validation_error_service.py` - New<br>`backend/libs/common/services/test_validation_error_service.py` - New (unit test beside the class) |
| Classes and methods | **ValidationErrorService**: `to_field_issues(errors)` names the field and rule, never echoes the value |
| What to do | 1. Write the unit test file `backend/libs/common/services/test_validation_error_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/common/services/validation_error_service.py`.<br>3. Build what the LLD names: ValidationErrorService: `to_field_issues(errors)` names the field and rule, never echoes the value.<br>4. Steps of `ValidationErrorService.to_field_issues` (LLD 6.2): 1. **control:** Turn each pydantic error into field name plus rule name; the submitted value is never echoed 2. Raise `InvalidRequestException` (400, `INVALID_REQUEST`); nothing is saved because no service ran<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-005-BE-05 (InvalidRequestException) |
| Test first | Unit test beside the class: `backend/libs/common/services/test_validation_error_service.py` (supporting, no TC id; carries US-SEC01-005 and the criterion).<br>`TC-SEC01-005-S01` (AC-SEC-PLT-12) in `backend/tests/security/test_input_validation.py`, `backend/tests/security/test_list_contracts.py` (card ST-SEC01-005-BE-07) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table (`ValidationErrorService.to_field_issues`) |
| OWASP | A03 · AC-SEC-PLT-12 · Every field checked by a strict request schema; the error names the field (ValidationErrorService.to_field_issues) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-12` passes, and `@owasp A03 AC-SEC-PLT-12` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-005-BE-05 - InvalidRequestException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/errors/invalid_request_exception.py` - New |
| Classes and methods | **InvalidRequestException**: reason code `INVALID_REQUEST` (400), carries the field issues |
| What to do | 1. Create `backend/libs/common/errors/invalid_request_exception.py`.<br>2. Build what the LLD names: InvalidRequestException: reason code `INVALID_REQUEST` (400), carries the field issues.<br>3. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a pytest unit test beside the class{/blue} that carries US-SEC01-005; the story's cases are closed in ST-SEC01-005-BE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-005-BE-06 - PageQuerySchema

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/common/page_query_schema.py` - New |
| Classes and methods | **PageQuerySchema**: extends `ListQueryModel`; each list epic subclasses it with its own allowed names |
| What to do | 1. Create `backend/apps/admin_api/schemas/common/page_query_schema.py`.<br>2. Build what the LLD names: PageQuerySchema: extends `ListQueryModel`; each list epic subclasses it with its own allowed names.<br>3. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-005-BE-02 (ListQueryModel) |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a pytest unit test beside the class{/blue} that carries US-SEC01-005; the story's cases are closed in ST-SEC01-005-BE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-005-BE-07 - SchemaNegativeCaseHelper, TestInputValidation, TestListContracts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/helpers/schema_negative_case_helper.py` - New<br>`backend/tests/security/test_input_validation.py` - New<br>`backend/tests/security/test_list_contracts.py` - New |
| Classes and methods | **SchemaNegativeCaseHelper**, **TestInputValidation**, **TestListContracts**: `cases_for(openapi_schema)` builds wrong type, length, format, range cases; `test_bad_field_refused_and_nothing_saved`; `test_unlisted_sort_or_filter_refused` |
| What to do | 1. Create `backend/tests/security/helpers/schema_negative_case_helper.py`, `backend/tests/security/test_input_validation.py`, `backend/tests/security/test_list_contracts.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | ST-SEC01-028-IN-01 (SecurityTestKit) - story 028 |
| Test first | This card holds the tests; write them first.<br>`TC-SEC01-005-S01` (AC-SEC-PLT-12): `test_bad_field_refused_and_nothing_saved`<br>`TC-SEC01-005-S02` (AC-SEC-PLT-16): `test_unlisted_sort_or_filter_refused`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-005-S01, TC-SEC01-005-S02; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-005-BE-08 - (door)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/__init__.py` - Extend (exists in skeleton) |
| Classes and methods | (door): `__all__` lists the common classes above |
| What to do | 1. Open `backend/libs/common/__init__.py`. Replace the empty `__all__` with the public names of the library: `TenantScope`, `Principal`, `RoleCode`, `PermissionCode`, `StrictRequestModel`, `ListQueryModel`, `IdentifierPolicy`, `ValidationErrorService`, `InvalidRequestException`, `LineBreakSanitizerService`, `MailHeaderService`, `PayloadTooLargeException`, `InvalidImageException`, `StatusTransitionPolicy`, `ConflictException`, `RequestLimitService`, `SecureTokenService`, `SecretCipherService`, `ClockService`, `SensitiveFieldPolicy`, `TransportGuardService`, `SecurityHeaderService`, `NoStorePolicy`, `BaseApiException`, `ServiceUnavailableException`, `ErrorBodyModel`, `ErrorBodyService`, `OutsideCallService`, `CircuitBreakerService`, `RetryPolicy`, `OutsideSystemPort`, `OutsideSystemFake`. |
| Depends on | ST-SEC01-002-BE-01 (TenantScope) - story 002<br>ST-SEC01-001-BE-01 (Principal) - story 001<br>ST-SEC01-003-BE-01 (RoleCode) - story 003<br>ST-SEC01-005-BE-01 (StrictRequestModel)<br>ST-SEC01-005-BE-02 (ListQueryModel)<br>ST-SEC01-005-BE-03 (IdentifierPolicy)<br>ST-SEC01-005-BE-04 (ValidationErrorService)<br>ST-SEC01-005-BE-05 (InvalidRequestException)<br>ST-SEC01-006-BE-02 (LineBreakSanitizerService) - story 006<br>ST-SEC01-006-BE-03 (MailHeaderService) - story 006<br>ST-SEC01-008-BE-03 (PayloadTooLargeException) - story 008<br>ST-SEC01-009-BE-01 (StatusTransitionPolicy) - story 009<br>ST-SEC01-009-BE-04 (ConflictException) - story 009<br>ST-SEC01-011-BE-01 (RequestLimitService) - story 011<br>ST-SEC01-013-BE-01 (SecureTokenService) - story 013<br>ST-SEC01-016-BE-01 (SecretCipherService) - story 016<br>ST-SEC01-014-BE-01 (ClockService) - story 014<br>ST-SEC01-017-BE-01 (SensitiveFieldPolicy) - story 017<br>ST-SEC01-020-BE-02 (TransportGuardService) - story 020<br>ST-SEC01-021-BE-01 (SecurityHeaderService) - story 021<br>ST-SEC01-026-BE-02 (BaseApiException) - story 026<br>ST-SEC01-026-BE-03 (ErrorBodyModel) - story 026<br>ST-SEC01-027-BE-01 (OutsideCallService) - story 027<br>ST-SEC01-027-BE-02 (CircuitBreakerService) - story 027<br>ST-SEC01-027-BE-03 (OutsideSystemPort) - story 027 |
| Test first | No test case of its own. Supporting test (no TC id): {blue}an import check that every name in `__all__` resolves{/blue} that carries US-SEC01-005; the story's cases are closed in ST-SEC01-005-BE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-SEC01-005-BE-01 | - | - | `backend/libs/common/models/strict_request_model.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-005-BE-02 | AC-SEC01-005-02 | TC-SEC01-005-S02 | `backend/libs/common/models/list_query_model.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-005-BE-03 | - | - | `backend/libs/common/policies/identifier_policy.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-005-BE-04 | AC-SEC01-005-01 | TC-SEC01-005-S01 | `backend/libs/common/services/validation_error_service.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-005-BE-05 | - | - | `backend/libs/common/errors/invalid_request_exception.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-005-BE-06 | - | - | `backend/apps/admin_api/schemas/common/page_query_schema.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-005-BE-07 | AC-SEC01-005-01, AC-SEC01-005-02 | TC-SEC01-005-S01, TC-SEC01-005-S02 | `backend/tests/security/helpers/schema_negative_case_helper.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-005-BE-08 | - | - | `backend/libs/common/__init__.py` | EPIC-SEC-01 LLD 6.2 |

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
| 1 | LLD point 14: Plain data classes under `libs/common/models` (the structure document uses `models/` for tables) | {blue}Allow plain data classes there, or move them to `libs/common/ports`; the checker only needs the suffix{/blue} | Open |
| 2 | LLD point 16: New reason codes `INVALID_REQUEST`, `PAYLOAD_TOO_LARGE`, `CONFLICT`, `INTERNAL_ERROR` | {blue}Add to Annex D.5 in the next HLD version{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
