# Sub-tasks US-TEN05-005 List and create keys with an administrator-scope key

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Text in {blue}blue{/blue} is Suggested by Deepmindz for ABC to confirm; black is stated in the FRD, HLD or a workflow, or agreed.

## 1. Purpose and status

As an integrator, list and create keys by API with an administrator-scope key. This document breaks the story into small sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The IDs come from the LLD and are not changed.

| Item | Value |
|---|---|
| Story | US-TEN05-005 List and create keys with an administrator-scope key |
| Epic | EPIC-TEN-05 API keys |
| Story type and size | BE (back end), size Medium |
| Actor and trigger | Integrator developer. A script or application calls `GET` or `POST /v1/api-keys`. |
| Built from | `stories.json` (US-TEN05-005); LLD `LLD-EPIC-TEN-05-api-keys-v0.1.md` (6.5 Slice E); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Contracts | owns C-TEN05-04, C-TEN05-05 |
| FRD | FR-008.4, FR-008.1, FR-008.2 |
| Sub-tasks | 6 (BE-01 to BE-06) |
| Acceptance criteria | 4 (2 functional, 2 security) |
| Version | v0.1, 5 December 2026, draft |

Pseudo-code does not exist yet (pass 2 of the LLD comes later). Each card points to the LLD steps table of its method; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Test case ids follow `TC-TEN05-005-<letter><nn>`. J = unit test (pytest), P = API test (pytest); S = security test (one per security criterion, counted separately, run in the security suite, results under `test-results/security/`). The numbers J, P and E count only the functional criteria, the same as the story page.

| Story criterion | Epic criterion | Meaning (Given / When / Then) | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN05-005-AC01 | AC-TEN-12-13 | Given a key is created through the key-management calls, when the admin opens the console, then the key is listed there, and the same rules apply as when it is created in the console. | TC-TEN05-005-J01, TC-TEN05-005-P01 | BE-03, BE-04, BE-05 |
| TEN05-005-AC02 | AC-TEN-12-12 | Given a device-scope key calls the list or create of keys, when it arrives, then it is refused. | TC-TEN05-005-J02, TC-TEN05-005-P02 | BE-01 |
| TEN05-005-AC03 | AC-SEC-TEN-12-03 | Given a key of device scope, when it calls create or list of keys, then it is refused with the standard error. | TC-TEN05-005-S01 (security) | BE-01 |
| TEN05-005-AC04 | AC-SEC-TEN-12-12 | Given a key is created through the key-management call, or a refused attempt is made (wrong scope), when it happens, then an audit entry with who (the key's prefix), what, when and result is written; the secret never. | TC-TEN05-005-S02 (security) | BE-01, BE-05 |

Contract checks (C): the LLD test plan counts 2 for this story, named `TC-TEN05-005-C01` and on; they check the reply shape against the contract and are written in the test-pack card ST-TEN05-005-BE-05. LLD counts for this story: J 2, P 2, E 0, C 2, S 2.

## 3. What must exist first

This epic reserves no foundation sub-task (story number 000). What every slice stands on is the thin foundation of LLD section 6.0. Each item is built by another epic, so it is not a card here; until it exists the stand-in below is used in the tests.

| Item | Owner | Stand-in until it exists |
|---|---|---|
| `AuditService.record`, audit log model and repository | EPIC-SEC-01 (US-SEC01-018) | `FakeAuditService` in the tests |
| `ApiKeyAuthenticationService`, `api_key_dependency`, `rate_limit_dependency`, `RateLimitService` | EPIC-SEC-01 (US-SEC01-001, 011) | Fake caller and in-memory counter |

Cards of other stories of this epic that these cards build on:

| Sub-task | What it is |
|---|---|
| ST-TEN05-002-BE-07 | KeyAuditService (file `backend/libs/api_keys/services/key_audit_service.py`) |

## 4. Work order (test first)

Step 1 is the test-pack card ST-TEN05-005-BE-05: it writes every test case of section 2 as a failing test. Each later card starts from those tests and writes only what makes its own cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN05-005-BE-05 (test pack) | all cases of section 2 (J, P or E, S and C), as failing tests | none yet |
| 2 | ST-TEN05-005-BE-01 | TC-TEN05-005-J02, TC-TEN05-005-P02, TC-TEN05-005-S01, TC-TEN05-005-S02 | `backend/apps/recognition_api/dependencies/admin_scope_dependency.py`: AdminScopeDependency |
| 3 | ST-TEN05-005-BE-02 | supporting test beside the file | `backend/apps/recognition_api/schemas/keys/create_key_request_schema.py`: CreateKeyRequestSchema |
| 4 | ST-TEN05-005-BE-03 | TC-TEN05-005-J01, TC-TEN05-005-P01 | `backend/apps/recognition_api/schemas/keys/key_response_schema.py`: KeyResponseSchema, KeyListResponseSchema, CreatedKeyResponseSchema |
| 5 | ST-TEN05-005-BE-04 | TC-TEN05-005-J01, TC-TEN05-005-P01 | `backend/apps/recognition_api/presenters/device_api_key_presenter.py`: DeviceApiKeyPresenter |
| 6 | ST-TEN05-005-BE-05 | TC-TEN05-005-J01, TC-TEN05-005-P01, TC-TEN05-005-S02 | `backend/apps/recognition_api/routers/keys/keys_router.py`: keys_router |
| 7 | ST-TEN05-005-BE-06 | supporting test beside the file | `backend/apps/recognition_api/main.py`: create_app |

## 5. The sub-tasks

### ST-TEN05-005-BE-01 AdminScopeDependency

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/dependencies/admin_scope_dependency.py` (New) |
| Classes and methods | AdminScopeDependency: `require_admin_scope` |
| What to do | Create the file named above. Calls `api_key_dependency` of EPIC-SEC-01 (which calls `ApiKeyAuthenticationService`) and requires scope `admin`; returns the caller (tenant, key id). A device-scope key gets FORBIDDEN.<br>Method steps (from the LLD, plain words):<br>1. Verify the key through the platform dependency (header only)<br>2. Require scope `admin`; a device-scope key gets FORBIDDEN and the attempt is audited<br>3. Return the caller: tenant id and the id of the presented key<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | Reuse api_key_dependency (EPIC-SEC-01); ST-TEN05-004-BE-07 (KeyVerificationService.verify); ST-TEN05-002-BE-07 (KeyAuditService.record_refused); stand-in until it exists: Fake caller and in-memory counter |
| Test first | TC-TEN05-005-J02, TC-TEN05-005-P02, TC-TEN05-005-S01, TC-TEN05-005-S02 (file `backend/apps/recognition_api/dependencies/test_admin_scope_dependency.py`); supporting tests without their own id carry story US-TEN05-005 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 Slice E, steps table `AdminScopeDependency.require_admin_scope` |
| OWASP | A01 · AC-SEC-TEN-12-03 · Device-scope key is refused on list, create and revoke of keys; A09 · AC-SEC-TEN-12-12 · a refused attempt (device-scope key) is audited through KeyAuditService.record_refused (ST-TEN05-002-BE-07) |
| Prevention checks | Branch table (answer class -> test id): 403 FORBIDDEN -> TC-TEN05-005-S01; 403 FORBIDDEN -> TC-TEN05-005-S02; 503 SERVICE_UNAVAILABLE and late call: refused with the standard body -> supporting test. Other prevention rows: not applicable to this card. |
| Done when | tests TC-TEN05-005-J02, TC-TEN05-005-P02, TC-TEN05-005-S01, TC-TEN05-005-S02 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S01` of `AC-SEC-TEN-12-03`, `S02` of `AC-SEC-TEN-12-12` passes, and `@owasp A01 AC-SEC-TEN-12-03`, `@owasp A09 AC-SEC-TEN-12-12` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that. |

### ST-TEN05-005-BE-02 CreateKeyRequestSchema

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/schemas/keys/create_key_request_schema.py` (New) |
| Classes and methods | CreateKeyRequestSchema: `validate_fields` |
| What to do | Create the file named above. Same rules as the console schema; a second file because an app never imports another app (rule B3). A contract test (story 012) keeps the two equal.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-005-BE-05 |
| Test first | no case of its own (file `backend/apps/recognition_api/schemas/keys/test_create_key_request_schema.py`); supporting tests without their own id carry story US-TEN05-005 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 Slice E, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-005-BE-03 KeyResponseSchema, KeyListResponseSchema, CreatedKeyResponseSchema

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/schemas/keys/key_response_schema.py` (New) |
| Classes and methods | KeyResponseSchema, KeyListResponseSchema, CreatedKeyResponseSchema |
| What to do | Create the file named above. Reply shapes in the device-API envelope (EPIC-API-05).<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-005-BE-05 |
| Test first | TC-TEN05-005-J01, TC-TEN05-005-P01 (file `backend/apps/recognition_api/schemas/keys/test_key_response_schema.py`); supporting tests without their own id carry story US-TEN05-005 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 Slice E, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-005-J01, TC-TEN05-005-P01 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-005-BE-04 DeviceApiKeyPresenter

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/presenters/device_api_key_presenter.py` (New) |
| Classes and methods | DeviceApiKeyPresenter: `present_list`, `present_created`, `present_revoked` |
| What to do | Create the file named above. Same fields as the console presenter; `no-store` on create.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-005-BE-05 |
| Test first | TC-TEN05-005-J01, TC-TEN05-005-P01 (file `backend/apps/recognition_api/presenters/test_device_api_key_presenter.py`); supporting tests without their own id carry story US-TEN05-005 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 Slice E, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-005-J01, TC-TEN05-005-P01 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-005-BE-05 keys_router

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/routers/keys/keys_router.py` (Extend) |
| Classes and methods | keys_router: `list_keys`, `create_key` |
| What to do | Extend the file named above. Skeleton has `APIRouter(prefix="/keys")`; prefix becomes `/api-keys` to give `/v1/api-keys` (Annex D.3). Each route is one `KeyService` call. Per DR-01 and `contract-overlaps.md`, POST /v1/api-keys has one owner, this epic (C-TEN05-05); EPIC-API-05 keeps only a reference.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7).<br>This is the test-pack card of the story: it holds the failing tests of section 2 (J, P or E, S and C cases) and closes the story when they all pass. |
| Depends on | none |
| Test first | All cases: TC-TEN05-005-J01, TC-TEN05-005-P01, TC-TEN05-005-J02, TC-TEN05-005-P02, TC-TEN05-005-S01, TC-TEN05-005-S02; contract checks TC-TEN05-005-C01 to C02. Unit cases (J) beside the code, API cases (P) in `backend/tests/api/`, end-to-end (E) in `backend/tests/e2e/`, security cases (S) in `backend/tests/security/` (results under `test-results/security/`); each written first as a failing test and made real as the control cards are built. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 Slice E, file table row (no steps table for this method) |
| OWASP | A09 · AC-SEC-TEN-12-12 · a key made through POST /v1/api-keys is audited by the same KeyService.create, with the key's prefix as the actor, never the secret |
| Prevention checks | Identifiers in the path: none in the path (tenant from the session or the key); `limit` and `cursor` in the query are checked by the shared pipe; the shared pipe refuses a bad one with VALIDATION_ERROR (NOT_FOUND for an unknown or foreign id); the route is added to the hostile-input sweep and to the company-scope manifest. Other prevention rows: not applicable to this card. |
| Done when | every case of section 2 is written first and seen to fail, then passes as the other cards are built; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S02` of `AC-SEC-TEN-12-12` passes, and `@owasp A09 AC-SEC-TEN-12-12` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that; the results are saved under `test-results/`. |

### ST-TEN05-005-BE-06 create_app

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/main.py` (Extend) |
| Classes and methods | create_app: `include keys router` |
| What to do | Extend the file named above. Mounts the router; the rest belongs to EPIC-SEC-01 and EPIC-API-05.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-005-BE-05 |
| Test first | no case of its own (file `backend/apps/recognition_api/test_main.py`); supporting tests without their own id carry story US-TEN05-005 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 Slice E, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN05-005-BE-01 | TEN05-005-AC02, TEN05-005-AC03, TEN05-005-AC04 | TC-TEN05-005-J02, TC-TEN05-005-P02, TC-TEN05-005-S01, TC-TEN05-005-S02 | `backend/apps/recognition_api/dependencies/admin_scope_dependency.py` | 6.5 Slice E |
| ST-TEN05-005-BE-02 | - | - | `backend/apps/recognition_api/schemas/keys/create_key_request_schema.py` | 6.5 Slice E |
| ST-TEN05-005-BE-03 | TEN05-005-AC01 | TC-TEN05-005-J01, TC-TEN05-005-P01 | `backend/apps/recognition_api/schemas/keys/key_response_schema.py` | 6.5 Slice E |
| ST-TEN05-005-BE-04 | TEN05-005-AC01 | TC-TEN05-005-J01, TC-TEN05-005-P01 | `backend/apps/recognition_api/presenters/device_api_key_presenter.py` | 6.5 Slice E |
| ST-TEN05-005-BE-05 | TEN05-005-AC01, TEN05-005-AC04 | TC-TEN05-005-J01, TC-TEN05-005-P01, TC-TEN05-005-S02 | `backend/apps/recognition_api/routers/keys/keys_router.py` | 6.5 Slice E |
| ST-TEN05-005-BE-06 | - | - | `backend/apps/recognition_api/main.py` | 6.5 Slice E |

## 7. Rules for the developer

- Start each card from the copied pseudo-code of the LLD steps table named in the card (pass 2 files, when they exist); until then build from the numbered steps in the card.
- Test first: write the cases of section 2 from the test-pack card, see them fail, then write the code.
- Update the LLD with the code in the same change (class, method and file names must match).
- Status values of a class: pseudo -> elaborated -> built. A control class is not built until its security test passes.
- No secret, key, password or token in a log, an audit entry, an error body or a test report.
- Reuse the platform classes named in the cards (EPIC-SEC-01); never write a second copy. Stand-ins are used only in tests and local wiring.
- One owner per class and route: where this document and the LLD differ, the decision register applies.

## 8. Open points

| No. | Open point | Suggested answer | Decision made |
|---|---|---|---|
| B-09 | Console and `/v1/api-keys` manage keys | Confirmed by design: one `KeyService`, one `KeyView` | Open |
| T-2 | Some security criteria of this story are built in cards of another story (for example the Viewer guard in ST-TEN05-002-BE-12) | The cards of this story that call the control carry an OWASP row marked 'wired here'; the control card keeps the main row. | Open |
| P-1 | Pseudo-code (pass 2 of the LLD) does not exist yet | Cards point to the LLD steps tables; add the pseudo-code file path to each card when pass 2 is accepted. | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of the story, written from the LLD v0.1 and the decision register. | Deepmindz |
