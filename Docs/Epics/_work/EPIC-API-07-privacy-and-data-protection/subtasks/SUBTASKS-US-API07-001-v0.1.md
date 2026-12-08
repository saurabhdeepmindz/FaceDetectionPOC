# Sub-tasks US-API07-001: Delete an employee's face data from a device call

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Colour: black is stated or agreed; {blue}blue{/blue} is Suggested, to confirm.

## 1. Purpose and status

This document lists the sub-tasks of story US-API07-001. Each card names the file, class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD): the card's steps come from the LLD steps table.

| Item | Value |
|---|---|
| Story | US-API07-001 Delete an employee's face data from a device call (BE) |
| Epic | EPIC-API-07 |
| Built from | `LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md` (slice 6.1), `stories.json`, decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22) |
| Sub-task count | 9 |
| Criteria | 6 (3 functional, 3 security) |
| Register decisions applied | DR-08, DR-16 |
| Version | v0.1 |
| Status | Draft for review, pass 1 (no pseudo-code yet) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-API07-001-<letter><nn>`. Letters: J = unit test (pytest), P = API test (pytest and httpx), S = security test (`tests/security`). Security criteria have one `S` case; the J, P and E numbers count only the other criteria.

| Story criterion | Epic criterion | Meaning | Given, when, then | Test cases | Test file and class | Made to pass by |
|---|---|---|---|---|---|---|
| AC-API07-001-01 | AC-API-07-01 | Delete at once | Given an employee enrolled in tenant T and a key (or Tenant Admin session) of tenant T, when `DELETE /v1/faces/{external_user_id}` is called with the employee's id and group, then the template and the employee record are removed, the reply is the standard envelope with the deletion record id, and the employee is no longer recognised from that moment. | TC-API07-001-J01 and TC-API07-001-P01 | `test_identifier_format_policy.py` `TestIdentifierFormatPolicy` (001-BE-09) and `test_delete_face.py` `TestDeleteFace` (001-BE-07) | ST-API07-001-BE-01, ST-API07-001-BE-02, ST-API07-001-BE-04, ST-API07-001-BE-05 |
| AC-API07-001-02 | AC-API-07-02 | Tenant only | Given tenant T calls delete for an id that exists only in tenant U (or does not exist), when the call is made, then the reply is `NOT_FOUND`, the same as for an unknown id, and nothing of tenant U changes. | TC-API07-001-J02 and TC-API07-001-P02 | `test_identifier_format_policy.py` `TestIdentifierFormatPolicy` (001-BE-09) and `test_delete_face.py` `TestDeleteFace` (001-BE-07) | ST-API07-001-BE-01, ST-API07-001-BE-06 |
| AC-API07-001-03 | AC-API-07-06 | No certificate in Phase 1 | Given a deletion has completed, when the reply and the console are checked, then they carry the deletion record id only; no deletion certificate is produced (it is part of FR-030). | TC-API07-001-J03 and TC-API07-001-P03 | `test_identifier_format_policy.py` `TestIdentifierFormatPolicy` (001-BE-09) and `test_delete_face.py` `TestDeleteFace` (001-BE-07) | ST-API07-001-BE-03, ST-API07-001-BE-04 |
| AC-API07-001-04 | AC-SEC-API-07-01 | Refuse without a valid key | Given a request with no key, a wrong key or a revoked key, when the delete call is made, then the server refuses with `UNAUTHORIZED` in the standard error body, deletes nothing, and writes a security-log entry. | TC-API07-001-S01 | `test_delete_face_security.py` `TestDeleteFaceSecurity` (001-BE-08) | ST-API07-001-BE-08 |
| AC-API07-001-05 | AC-SEC-API-07-02 | Another tenant's record cannot be reached | Given a signed-in or keyed caller of tenant A, when they change the employee id or group in the delete call to one of tenant B, then nothing of tenant B is read or removed and the answer is `NOT_FOUND`. | TC-API07-001-S02 | `test_delete_face_security.py` `TestDeleteFaceSecurity` (001-BE-08) | ST-API07-001-BE-08 |
| AC-API07-001-06 | AC-SEC-API-07-05 | Input checked | Given an employee id or group id that is too long, has the wrong format or holds query or script text, when the call is made, then it is refused with a message naming the field and treated as plain text; nothing is deleted. (field rules of this call: contract C-API07-01). | TC-API07-001-S03 | `test_delete_face_security.py` `TestDeleteFaceSecurity` (001-BE-08) | ST-API07-001-BE-02 |

The test-pack card of the story is **ST-API07-001-BE-07** (`backend/tests/api/test_delete_face.py`). It lists every case above as a placeholder before any code is written. Supporting tests without their own case id (for example contract checks of the routes) carry the story id and the criterion.

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (section 6.0): the shared items below are built by the epic named, and this story reuses them, never rebuilds them (DR-01).

| Needed item | Owner | Used by cards | Stand-in until it exists |
|---|---|---|---|
| `ApiKeyAuthenticationService` | EPIC-SEC-01 | 001-BE-01 | Fakes in `*_fakes.py` (LLD 8.1) |
| `RolePermissionPolicy` | EPIC-SEC-01 | 001-BE-01, 001-BE-05 | Fakes in `*_fakes.py` (LLD 8.1) |
| `TenantScopeService` | EPIC-SEC-01 | 001-BE-01 | Fakes in `*_fakes.py` (LLD 8.1) |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code to write |
|---|---|---|---|
| 1 | ST-API07-001-BE-07 | J01, J02, J03, P01, P02, P03, S01, S02, S03 | Nothing yet: this card only holds the tests of the whole story. |
| 2 | ST-API07-001-BE-08 | S01, S02, S03 | The test file itself (see Test first). |
| 3 | ST-API07-001-BE-09 | J01, J02, J03 | The test file itself (see Test first). |
| 4 | ST-API07-001-BE-06 | J02, P02 | `identifier_format_policy.py` (IdentifierFormatPolicy) |
| 5 | ST-API07-001-BE-02 | J01, P01, S03 | `delete_face_request_schema.py` (DeleteFaceRequestSchema) |
| 6 | ST-API07-001-BE-03 | J03, P03 | `delete_face_response_schema.py` (DeleteFaceResponseSchema) |
| 7 | ST-API07-001-BE-04 | J01, P01, J03, P03 | `delete_face_response_presenter.py` (DeleteFaceResponsePresenter) |
| 8 | ST-API07-001-BE-01 | J01, P01, J02, P02 | `faces_router.py` (FacesRouter) |
| 9 | ST-API07-001-BE-05 | J01, P01 | `delete_scope_dependency.py` (DeleteScopeDependency, RolePermissionPolicy.is_allowed) |

## 5. The sub-tasks

### ST-API07-001-BE-01 FacesRouter (faces_router.py)

| Row | Content |
|---|---|
| Relative size | Large |
| Files | `backend/apps/recognition_api/routers/enrollment/faces_router.py` - Extend (keep: file exists as a skeleton with `router = APIRouter(prefix="/faces")`) |
| Classes and methods | `FacesRouter`: `delete_face`. Route function `delete_face` added; the enrol routes of EPIC-API-01 stay in the same file |
| What to do | 1. Open `backend/apps/recognition_api/routers/enrollment/faces_router.py` (keep: file exists as a skeleton with `router = APIRouter(prefix="/faces")`).<br>2. Write: `FacesRouter`: `delete_face`.<br>3. Rule from the LLD: Route function `delete_face` added; the enrol routes of EPIC-API-01 stay in the same file.<br>4. Follow these method steps (LLD steps table of `FacesRouter.delete_face`):<br>&nbsp;&nbsp;1. Guard: `api_key_dependency` finds tenant and scope; wrong, missing or revoked key gives `UNAUTHORIZED` and a security-log entry (control A01, A09). Uses: ApiKeyAuthenticationService.authenticate, rate_limit_dependency (EPIC-SEC-01).<br>&nbsp;&nbsp;2. Guard: `DeleteScopeDependency.require_delete_scope` refuses a key whose scope may not delete (`FORBIDDEN`, refusal logged). Uses: RolePermissionPolicy.is_allowed.<br>&nbsp;&nbsp;3. Schema: `DeleteFaceRequestSchema` checks `external_user_id` (path) and `group_id` (query, suggested) and names the bad field (control A03). Uses: IdentifierFormatPolicy.check_external_user_id.<br>&nbsp;&nbsp;4. Take the tenant from the key, never from the path or query (control A01). Uses: TenantScopeService.resolve_tenant.<br>&nbsp;&nbsp;5. One call: `DeleteEmployeeDataService.execute(tenant, external_user_id, group_id, requested_by=key id)`. Uses: DeleteEmployeeDataService.execute (slice 6.3, C-API07-03).<br>&nbsp;&nbsp;6. Map `EmployeeNotFoundException` to `NOT_FOUND` and a failed unit of work to `SERVICE_UNAVAILABLE` through the standard handler; present the record id. Uses: DeleteFaceResponsePresenter.present, base exception handler (EPIC-SEC-01).<br>5. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-001-BE-07 (the story's tests are written first); ST-API07-001-BE-02; ST-API07-001-BE-04; ST-API07-001-BE-05; ST-API07-001-BE-06; ST-API07-002-BE-04; ST-API07-003-BE-01; ST-API07-003-BE-06; Reuse ApiKeyAuthenticationService (EPIC-SEC-01); Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse TenantScopeService (EPIC-SEC-01) |
| Test first | Write first, from ST-API07-001-BE-07 (`backend/tests/api/test_delete_face.py`): TC-API07-001-J01, TC-API07-001-P01, TC-API07-001-J02, TC-API07-001-P02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 / steps table of `FacesRouter.delete_face` |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: answer classes UNAUTHORIZED, NOT_FOUND, FORBIDDEN each have a test (P01, P02, P03, S01, S02, S03 in `test_delete_face.py`); Identifiers in the path: 1 to 64 characters of letters, digits, `-`, `_`, `.` checked by `IdentifierFormatPolicy`; the route is added to the hostile-input sweep and to the company-scope manifest. Other prevention rows (credential form, late call at sign-out, front-end date rule): not applicable, no screen and no sign-out in this card. |

### ST-API07-001-BE-02 DeleteFaceRequestSchema (delete_face_request_schema.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/schemas/enrollment/delete_face_request_schema.py` - New |
| Classes and methods | `DeleteFaceRequestSchema`: `check_external_user_id`, `check_group_id` |
| What to do | 1. Create `backend/apps/recognition_api/schemas/enrollment/delete_face_request_schema.py`.<br>2. Write: `DeleteFaceRequestSchema`: `check_external_user_id`, `check_group_id`.<br>3. Per DR-08: `group_id` is the `site_id` as text; the `groups` table is not built in Phase 1.<br>4. Per DR-16: A refused id gives reason code `INVALID_REQUEST` and names the field.<br>5. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-001-BE-07 (the story's tests are written first) |
| Test first | Write first, from ST-API07-001-BE-07 (`backend/tests/api/test_delete_face.py`): TC-API07-001-J01, TC-API07-001-P01, TC-API07-001-S03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 / file table row of this card |
| OWASP | A03 · AC-SEC-API-07-05 · Ids checked for length and characters; hostile text treated as text; field named in the refusal |
| Done when | the code does what the steps above say and the cases named in Test first pass; the security test `S03` (TC-API07-001-S03) of `AC-SEC-API-07-05` passes, and `@owasp A03 AC-SEC-API-07-05` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Identifiers in the path: 1 to 64 characters of letters, digits, `-`, `_`, `.` checked by `IdentifierFormatPolicy`; the route is added to the hostile-input sweep and to the company-scope manifest. Other prevention rows (credential form, late call at sign-out, front-end date rule): not applicable, no screen and no sign-out in this card. |
| Register | DR-08, DR-16: `group_id` is the `site_id` as text; the `groups` table is not built in Phase 1.; A refused id gives reason code `INVALID_REQUEST` and names the field. |

### ST-API07-001-BE-03 DeleteFaceResponseSchema (delete_face_response_schema.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/schemas/enrollment/delete_face_response_schema.py` - New |
| Classes and methods | `DeleteFaceResponseSchema`. Only `deletion_record_id`; no template, no name, no photo |
| What to do | 1. Create `backend/apps/recognition_api/schemas/enrollment/delete_face_response_schema.py`.<br>2. Write: `DeleteFaceResponseSchema`.<br>3. Rule from the LLD: Only `deletion_record_id`; no template, no name, no photo.<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-001-BE-07 (the story's tests are written first) |
| Test first | Write first, from ST-API07-001-BE-07 (`backend/tests/api/test_delete_face.py`): TC-API07-001-J03, TC-API07-001-P03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-001-BE-04 DeleteFaceResponsePresenter (delete_face_response_presenter.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/presenters/delete_face_response_presenter.py` - New |
| Classes and methods | `DeleteFaceResponsePresenter`: `present`. Wraps the id in the standard envelope of EPIC-API-05 |
| What to do | 1. Create `backend/apps/recognition_api/presenters/delete_face_response_presenter.py`.<br>2. Write: `DeleteFaceResponsePresenter`: `present`.<br>3. Rule from the LLD: Wraps the id in the standard envelope of EPIC-API-05.<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-001-BE-07 (the story's tests are written first) |
| Test first | Write first, from ST-API07-001-BE-07 (`backend/tests/api/test_delete_face.py`): TC-API07-001-J01, TC-API07-001-P01, TC-API07-001-J03, TC-API07-001-P03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-001-BE-05 DeleteScopeDependency (delete_scope_dependency.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/dependencies/delete_scope_dependency.py` - New |
| Classes and methods | `DeleteScopeDependency`: `require_delete_scope`. Calls `RolePermissionPolicy.is_allowed` for `face_data.delete`; suggested: administrator-scope key only (TBD-API07-B04) |
| What to do | 1. Create `backend/apps/recognition_api/dependencies/delete_scope_dependency.py`.<br>2. Write: `DeleteScopeDependency`: `require_delete_scope`.<br>3. Rule from the LLD: Calls `RolePermissionPolicy.is_allowed` for `face_data.delete`; suggested: administrator-scope key only (TBD-API07-B04).<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-001-BE-07 (the story's tests are written first); ST-API07-002-BE-04; Reuse RolePermissionPolicy (EPIC-SEC-01) |
| Test first | Write first, from ST-API07-001-BE-07 (`backend/tests/api/test_delete_face.py`): TC-API07-001-J01, TC-API07-001-P01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: answer classes UNAUTHORIZED, NOT_FOUND, FORBIDDEN each have a test (P01, P02, P03, S01, S02, S03 in `test_delete_face.py`). Other prevention rows (credential form, late call at sign-out, front-end date rule): not applicable, no screen and no sign-out in this card. |

### ST-API07-001-BE-06 IdentifierFormatPolicy (identifier_format_policy.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/privacy/policies/identifier_format_policy.py` - New |
| Classes and methods | `IdentifierFormatPolicy`: `check_external_user_id`, `check_group_id`. Suggested rule: 1 to 64 characters, letters, digits, `-`, `_`, `.` |
| What to do | 1. Create `backend/libs/privacy/policies/identifier_format_policy.py`.<br>2. Write: `IdentifierFormatPolicy`: `check_external_user_id`, `check_group_id`.<br>3. Rule from the LLD: Suggested rule: 1 to 64 characters, letters, digits, `-`, `_`, `.`.<br>4. Per DR-08: One group per employee in Phase 1; the group id a terminal sends is the `site_id` as text.<br>5. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-001-BE-07 (the story's tests are written first) |
| Test first | Write first, from ST-API07-001-BE-07 (`backend/tests/api/test_delete_face.py`): TC-API07-001-J02, TC-API07-001-P02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Identifiers in the path: 1 to 64 characters of letters, digits, `-`, `_`, `.` checked by `IdentifierFormatPolicy`; the route is added to the hostile-input sweep and to the company-scope manifest. Other prevention rows (credential form, late call at sign-out, front-end date rule): not applicable, no screen and no sign-out in this card. |
| Register | DR-08: One group per employee in Phase 1; the group id a terminal sends is the `site_id` as text. |

### ST-API07-001-BE-07 Tests TestDeleteFace

| Row | Content |
|---|---|
| Relative size | Large |
| Files | `backend/tests/api/test_delete_face.py` - New |
| Classes and methods | `TestDeleteFace`: `test_delete_at_once`, `test_unknown_other_tenant_and_deleted_same_answer`, `test_no_certificate_only_record_id`; `TestDeleteFaceContract`: `test_envelope_and_codes` |
| What to do | 1. Create `backend/tests/api/test_delete_face.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_delete_at_once`: delete at once.<br>3. Write `test_unknown_other_tenant_and_deleted_same_answer`: unknown other tenant and deleted same answer.<br>4. Write `test_no_certificate_only_record_id`: no certificate only record id.<br>5. Write `test_envelope_and_codes`: envelope and codes.<br>6. This is the test-pack card of the story: record every test case id of section 2 here (J01, J02, J03, P01, P02, P03, S01, S02, S03) as a placeholder, so each other card starts from it.<br>7. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | None |
| Test first | This card is a test file. Cases it holds: TC-API07-001-J01, TC-API07-001-J02, TC-API07-001-J03, TC-API07-001-P01, TC-API07-001-P02, TC-API07-001-P03, TC-API07-001-S01, TC-API07-001-S02, TC-API07-001-S03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-001-BE-08 Tests TestDeleteFaceSecurity

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_delete_face_security.py` - New |
| Classes and methods | `TestDeleteFaceSecurity`: `test_no_wrong_revoked_key_refused`, `test_other_tenant_id_not_found`, `test_bad_id_refused_naming_field` |
| What to do | 1. Create `backend/tests/security/test_delete_face_security.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_no_wrong_revoked_key_refused`: no wrong revoked key refused.<br>3. Write `test_other_tenant_id_not_found`: other tenant id not found.<br>4. Write `test_bad_id_refused_naming_field`: bad id refused naming field.<br>5. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API07-001-BE-07 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API07-001-S01, TC-API07-001-S02, TC-API07-001-S03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 / file table row of this card |
| OWASP | A01 · AC-SEC-API-07-01 · Refuse a request with no, wrong or revoked key; nothing deleted; A09 · AC-SEC-API-07-01 · The refused call writes a security-log entry; A01 · AC-SEC-API-07-02 · Tenant comes from the key; another tenant's id gives NOT_FOUND |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); the security test `S01` (TC-API07-001-S01) of `AC-SEC-API-07-01` passes, and `@owasp A01 AC-SEC-API-07-01` is in the class block of the pseudo-code; the security test `S01` (TC-API07-001-S01) of `AC-SEC-API-07-01` passes, and `@owasp A09 AC-SEC-API-07-01` is in the class block of the pseudo-code; the security test `S02` (TC-API07-001-S02) of `AC-SEC-API-07-02` passes, and `@owasp A01 AC-SEC-API-07-02` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-001-BE-09 Tests TestIdentifierFormatPolicy

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/privacy/policies/test_identifier_format_policy.py` - New |
| Classes and methods | `TestIdentifierFormatPolicy`: `test_accepts_allowed_characters`, `test_refuses_query_and_script_text` |
| What to do | 1. Create `backend/libs/privacy/policies/test_identifier_format_policy.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_accepts_allowed_characters`: accepts allowed characters.<br>3. Write `test_refuses_query_and_script_text`: refuses query and script text.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API07-001-BE-07 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API07-001-J01, TC-API07-001-J02, TC-API07-001-J03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API07-001-BE-01 | AC-API07-001-01, AC-API07-001-02 | J01, P01, J02, P02 | `backend/apps/recognition_api/routers/enrollment/faces_router.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.1 |
| ST-API07-001-BE-02 | AC-API07-001-01, AC-API07-001-06 | J01, P01, S03 | `backend/apps/recognition_api/schemas/enrollment/delete_face_request_schema.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.1 |
| ST-API07-001-BE-03 | AC-API07-001-03 | J03, P03 | `backend/apps/recognition_api/schemas/enrollment/delete_face_response_schema.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.1 |
| ST-API07-001-BE-04 | AC-API07-001-01, AC-API07-001-03 | J01, P01, J03, P03 | `backend/apps/recognition_api/presenters/delete_face_response_presenter.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.1 |
| ST-API07-001-BE-05 | AC-API07-001-01 | J01, P01 | `backend/apps/recognition_api/dependencies/delete_scope_dependency.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.1 |
| ST-API07-001-BE-06 | AC-API07-001-02 | J02, P02 | `backend/libs/privacy/policies/identifier_format_policy.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.1 |
| ST-API07-001-BE-07 | AC-API07-001-01, AC-API07-001-02, AC-API07-001-03, AC-API07-001-04, AC-API07-001-05, AC-API07-001-06 | J01, J02, J03, P01, P02, P03, S01, S02, S03 | `backend/tests/api/test_delete_face.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.1 |
| ST-API07-001-BE-08 | AC-API07-001-04, AC-API07-001-05 | S01, S02, S03 | `backend/tests/security/test_delete_face_security.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.1 |
| ST-API07-001-BE-09 | AC-API07-001-01, AC-API07-001-02, AC-API07-001-03 | J01, J02, J03 | `backend/libs/privacy/policies/test_identifier_format_policy.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.1 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists each card gains the path of its pseudo-code file.
- Test first: open ST-API07-001-BE-07, take your cases, write them red, then write the code.
- Update the LLD with the code in the same change; `@status` moves pseudo -> elaborated -> built, and a control card is not `built` before its security test passes.
- Reuse the platform classes named in Depends on; do not rebuild them (DR-01). Platform method names are LLD suggestions until the EPIC-SEC-01 LLD fixes them.
- No secret, key, image or template in a log, a reply or a test fixture. Keep to the secure coding baseline (`SECURITY-BASELINE-v0.1.md`).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| OP-001-01 | TBD-API07-B04: key scope allowed to delete (Appendix B B-04) | Stand-in: {blue}Administrator-scope key and Tenant Admin only{/blue}. Resolved when: ABC answers B-04. | Open |
| OP-001-02 | ST-API07-001-BE-02: DR-08 adds a duty to this card: `group_id` is the `site_id` as text; the `groups` table is not built in Phase 1. | {blue}Built as written in the card; LLD v0.2 folds it in.{/blue} | Open |
| OP-001-03 | ST-API07-001-BE-02: DR-16 adds a duty to this card: A refused id gives reason code `INVALID_REQUEST` and names the field. | {blue}Built as written in the card; LLD v0.2 folds it in.{/blue} | Open |
| OP-001-04 | ST-API07-001-BE-06: DR-08 adds a duty to this card: One group per employee in Phase 1; the group id a terminal sends is the `site_id` as text. | {blue}Built as written in the card; LLD v0.2 folds it in.{/blue} | Open |
| OP-001-05 | ST-API07-001-BE-01: the LLD uses `RolePermissionPolicy.is_allowed`. | EPIC-SEC-01 LLD names `RolePermissionPolicy.allows` and `require`. {blue}Use the platform name once the EPIC-SEC-01 LLD is final; the behaviour is the same.{/blue} | Open |
| OP-001-06 | ST-API07-001-BE-01: the LLD uses `TenantScopeService.resolve_tenant`. | EPIC-SEC-01 LLD names `TenantScopeService.scope_for(principal, route_tenant_id)`. {blue}Use the platform name once the EPIC-SEC-01 LLD is final; the behaviour is the same.{/blue} | Open |
| OP-001-07 | ST-API07-001-BE-05: the LLD uses `RolePermissionPolicy.is_allowed`. | EPIC-SEC-01 LLD names `RolePermissionPolicy.allows` and `require`. {blue}Use the platform name once the EPIC-SEC-01 LLD is final; the behaviour is the same.{/blue} | Open |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First draft of the sub-tasks (pass 1, no pseudo-code). |
