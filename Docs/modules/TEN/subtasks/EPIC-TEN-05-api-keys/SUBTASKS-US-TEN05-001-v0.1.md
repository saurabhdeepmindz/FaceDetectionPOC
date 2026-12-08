# Sub-tasks US-TEN05-001 List the tenant's API keys (server)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Text in {blue}blue{/blue} is Suggested by Deepmindz for ABC to confirm; black is stated in the FRD, HLD or a workflow, or agreed.

## 1. Purpose and status

As the server, answer the key list for the signed-in tenant and nobody else's, without any secret. This document breaks the story into small sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The IDs come from the LLD and are not changed.

| Item | Value |
|---|---|
| Story | US-TEN05-001 List the tenant's API keys (server) |
| Epic | EPIC-TEN-05 API keys |
| Story type and size | BE (back end), size Low |
| Actor and trigger | Tenant Admin or Viewer (through the console). The API Keys page loads. |
| Built from | `stories.json` (US-TEN05-001); LLD `LLD-EPIC-TEN-05-api-keys-v0.1.md` (6.1 Slice A); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Contracts | owns C-TEN05-01 |
| FRD | FR-008.2 |
| Sub-tasks | 17 (BE-01 to BE-17) |
| Acceptance criteria | 5 (2 functional, 3 security) |
| Version | v0.1, 5 December 2026, draft |

Pseudo-code does not exist yet (pass 2 of the LLD comes later). Each card points to the LLD steps table of its method; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Test case ids follow `TC-TEN05-001-<letter><nn>`. J = unit test (pytest), P = API test (pytest); S = security test (one per security criterion, counted separately, run in the security suite, results under `test-results/security/`). The numbers J, P and E count only the functional criteria, the same as the story page.

| Story criterion | Epic criterion | Meaning (Given / When / Then) | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN05-001-AC01 | AC-TEN-12-01 | Given a Tenant Admin or Viewer calls the list, when it is answered, then it holds the tenant's keys with key prefix, name, requests-per-minute limit, state and last used; the full secret and the hash are never in the reply. | TC-TEN05-001-J01, TC-TEN05-001-P01 | BE-11, BE-12, BE-13, BE-15 |
| TEN05-001-AC02 | AC-TEN-12-06 | Given a key was created, when the list is read later, then only the key prefix is returned for it. | TC-TEN05-001-J02, TC-TEN05-001-P02 | BE-05, BE-13 |
| TEN05-001-AC03 | AC-SEC-TEN-12-02 | Given a signed-in user of tenant A, when they send the identifier or prefix of a key of tenant B in a list or revoke call, then nothing of tenant B is returned or changed. | TC-TEN05-001-S01 (security) | BE-05, BE-14 |
| TEN05-001-AC04 | AC-SEC-TEN-12-04 | Given a call with no valid sign-in or key, when it lists, creates or revokes keys, then it is refused with the standard error; the answer is the same for an unknown, a revoked and a wrong key. | TC-TEN05-001-S02 (security) | BE-14 |
| TEN05-001-AC05 | AC-SEC-TEN-12-15 | Given a platform user (Platform Super Admin 10001 or Platform Support 10002), when they call a tenant's key list, create or revoke through the tenant routes, then it is refused (not stated, Appendix B). | TC-TEN05-001-S03 (security) | BE-14 |

Contract checks (C): the LLD test plan counts 1 for this story, named `TC-TEN05-001-C01` and on; they check the reply shape against the contract and are written in the test-pack card ST-TEN05-001-BE-15. LLD counts for this story: J 2, P 2, E 0, C 1, S 3.

## 3. What must exist first

This epic reserves no foundation sub-task (story number 000). What every slice stands on is the thin foundation of LLD section 6.0. Each item is built by another epic, so it is not a card here; until it exists the stand-in below is used in the tests.

| Item | Owner | Stand-in until it exists |
|---|---|---|
| `TenantScopeService` (tenant from session), `SessionAuthenticationService` | EPIC-SEC-01 (US-SEC01-001, 002), EPIC-LGN-01 | Fake session with a tenant and a role |
| `RolePermissionPolicy` (roles 10001, 10002, 20001, 20002) | EPIC-SEC-01 (US-SEC01-001, 003) | Permission table in the test fake |

## 4. Work order (test first)

Step 1 is the test-pack card ST-TEN05-001-BE-15: it writes every test case of section 2 as a failing test. Each later card starts from those tests and writes only what makes its own cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN05-001-BE-15 (test pack) | all cases of section 2 (J, P or E, S and C), as failing tests | none yet |
| 2 | ST-TEN05-001-BE-01 | supporting test beside the file | `backend/libs/api_keys/models/api_key_model.py`: ApiKeyModel |
| 3 | ST-TEN05-001-BE-02 | supporting test beside the file | `backend/migrations/versions/0009_api_keys.py`: Alembic revision for the table |
| 4 | ST-TEN05-001-BE-03 | supporting test beside the file | `backend/libs/api_keys/models/key_view_model.py`: KeyView, CreatedKey, VerifiedKey |
| 5 | ST-TEN05-001-BE-04 | supporting test beside the file | `backend/libs/api_keys/repositories/api_key/contract.py`: ApiKeyRepository |
| 6 | ST-TEN05-001-BE-05 | TC-TEN05-001-J02, TC-TEN05-001-P02, TC-TEN05-001-S01 | `backend/libs/api_keys/repositories/api_key/database.py`: DatabaseApiKeyRepository |
| 7 | ST-TEN05-001-BE-06 | supporting test beside the file | `backend/libs/api_keys/repositories/api_key/__init__.py`: package exports |
| 8 | ST-TEN05-001-BE-07 | supporting test beside the file | `backend/libs/api_keys/ports/tenant_limit_port.py`: TenantLimitPort |
| 9 | ST-TEN05-001-BE-08 | supporting test beside the file | `backend/libs/api_keys/services/default_tenant_limit_service.py`: DefaultTenantLimitService |
| 10 | ST-TEN05-001-BE-09 | supporting test beside the file | `backend/config/api_keys.py`: ApiKeySettings |
| 11 | ST-TEN05-001-BE-10 | supporting test beside the file | `source-code/.env.example`: settings names |
| 12 | ST-TEN05-001-BE-11 | TC-TEN05-001-J01, TC-TEN05-001-P01 | `backend/libs/api_keys/services/key_service.py`: KeyService |
| 13 | ST-TEN05-001-BE-12 | TC-TEN05-001-J01, TC-TEN05-001-P01 | `backend/apps/admin_api/schemas/workspace/key_list_response_schema.py`: KeyItemSchema, KeyListResponseSchema |
| 14 | ST-TEN05-001-BE-13 | TC-TEN05-001-J01, TC-TEN05-001-J02, TC-TEN05-001-P01, TC-TEN05-001-P02 | `backend/apps/admin_api/presenters/api_key_presenter.py`: ApiKeyPresenter |
| 15 | ST-TEN05-001-BE-14 | TC-TEN05-001-S01, TC-TEN05-001-S02, TC-TEN05-001-S03 | `backend/apps/admin_api/dependencies/key_access_dependency.py`: KeyAccessDependency |
| 16 | ST-TEN05-001-BE-15 | TC-TEN05-001-J01, TC-TEN05-001-P01 | `backend/apps/admin_api/routers/workspace/keys_router.py`: keys_router |
| 17 | ST-TEN05-001-BE-16 | supporting test beside the file | `backend/apps/admin_api/main.py`: create_app |
| 18 | ST-TEN05-001-BE-17 | supporting test beside the file | `backend/libs/api_keys/__init__.py`: public door |

## 5. The sub-tasks

### ST-TEN05-001-BE-01 ApiKeyModel

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/api_keys/models/api_key_model.py` (New) |
| Classes and methods | ApiKeyModel |
| What to do | Create the file named above. Table `api_keys` (HLD A.3): `key_id` (public part), `name`, `key_prefix`, `key_hash`, `scope`, `rate_limit_rpm`, `is_active`, `last_used_at`, `revoked_at`. {blue}Adds `tenant_id` (flat tenant model, FR-007.3), `created_at`, `created_by`; unique `key_hash` and `key_id`; unique `(tenant_id, lower(name))`; index `(tenant_id, is_active)` (Annex C).{/blue} Per DR-11 the table `api_keys` is made by revision 0009 of this epic only (not shared).<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-001-BE-15 |
| Test first | no case of its own (file `backend/libs/api_keys/models/test_api_key_model.py`); supporting tests without their own id carry story US-TEN05-001 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-001-BE-02 Alembic revision for the table

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/migrations/versions/0009_api_keys.py` (New) |
| Classes and methods | (Alembic revision): `upgrade`, `downgrade` |
| What to do | Create the file named above. Annex C.7 puts `sites`, `groups`, `site_policies` and `api_keys` in one revision 0003. The first of the three epics to build it creates the revision; the others add a later one (section 11, D3). Folder holds only `.gitkeep` today.<br>Write `upgrade` and `downgrade`; run both on an empty database; `downgrade` removes only what `upgrade` made. |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-001-BE-15 |
| Test first | no case of its own (file `backend/migrations/versions/test_0009_api_keys.py`); supporting tests without their own id carry story US-TEN05-001 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-001-BE-03 KeyView, CreatedKey, VerifiedKey

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/api_keys/models/key_view_model.py` (New) |
| Classes and methods | KeyView, CreatedKey, VerifiedKey: `from_row` |
| What to do | Create the file named above. Plain dataclasses, not a table; named `_model.py` for the suffix rule. They carry a key between the library and both apps, so the two routers show the same result (B-09). No hash field.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-001-BE-15 |
| Test first | no case of its own (file `backend/libs/api_keys/models/test_key_view_model.py`); supporting tests without their own id carry story US-TEN05-001 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-001-BE-04 ApiKeyRepository

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/api_keys/repositories/api_key/contract.py` (New) |
| Classes and methods | ApiKeyRepository (Protocol): `list_for_tenant`, `get_for_tenant`, `find_by_key_id`, `add`, `count_active`, `name_exists`, `mark_revoked`, `touch_last_used` |
| What to do | Create the file named above. The promise the services depend on (rule B5). Every method but `find_by_key_id` takes `tenant_id` from the verified caller. `find_by_key_id` is the sign-in lookup that finds the tenant from the key; it is used only by `KeyVerificationService`.<br>Write only the promise (methods and types), no logic (rule B5). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-001-BE-15 |
| Test first | no case of its own (file `backend/libs/api_keys/repositories/api_key/test_contract.py`); supporting tests without their own id carry story US-TEN05-001 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-001-BE-05 DatabaseApiKeyRepository

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/api_keys/repositories/api_key/database.py` (New) |
| Classes and methods | DatabaseApiKeyRepository: the same eight methods |
| What to do | Create the file named above. Parameterised SQLAlchemy only; tenant filter on every tenant query (platform repository rules, AC-SEC-PLT-02). Never selects `key_hash` into a `KeyView`; the hash is read only by `find_by_key_id` for `VerifiedKey` building.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-001-BE-15 |
| Test first | TC-TEN05-001-J02, TC-TEN05-001-P02, TC-TEN05-001-S01 (file `backend/libs/api_keys/repositories/api_key/test_database.py`); supporting tests without their own id carry story US-TEN05-001 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| OWASP | A01 · AC-SEC-TEN-12-02 · Every query of a key carries the tenant filter; revoke of a key of another tenant is NOT_FOUND |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-001-J02, TC-TEN05-001-P02, TC-TEN05-001-S01 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S01` of `AC-SEC-TEN-12-02` passes, and `@owasp A01 AC-SEC-TEN-12-02` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that. |

### ST-TEN05-001-BE-06 package exports

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/api_keys/repositories/api_key/__init__.py` (New) |
| Classes and methods | (exports) |
| What to do | Create the file named above. Folder per entity (rule B5).<br>Export only the names listed; nothing else leaves the folder (rule B17). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-001-BE-15 |
| Test first | no case of its own; supporting tests without their own id carry story US-TEN05-001 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-001-BE-07 TenantLimitPort

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/api_keys/ports/tenant_limit_port.py` (New) |
| Classes and methods | TenantLimitPort (Protocol): `get_max_rpm` |
| What to do | Create the file named above. The interface to EPIC-PLT-02 (the tenant's highest requests-per-minute limit). `api_keys` and `tenants` are domain peers, so the app wiring fills the port (rule B3).<br>Write only the promise (methods and types), no logic (rule B5). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-001-BE-15 |
| Test first | no case of its own (file `backend/libs/api_keys/ports/test_tenant_limit_port.py`); supporting tests without their own id carry story US-TEN05-001 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-001-BE-08 DefaultTenantLimitService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/api_keys/services/default_tenant_limit_service.py` (New) |
| Classes and methods | DefaultTenantLimitService: `get_max_rpm` |
| What to do | Create the file named above. Stand-in until PLT-02 has the limit: returns `ApiKeySettings.default_tenant_max_rpm` (HLD A.3 default 600).<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-001-BE-15 |
| Test first | no case of its own (file `backend/libs/api_keys/services/test_default_tenant_limit_service.py`); supporting tests without their own id carry story US-TEN05-001 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-001-BE-09 ApiKeySettings

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/config/api_keys.py` (New) |
| Classes and methods | ApiKeySettings: `load` |
| What to do | Create the file named above. Default tenant maximum, default key limit, maximum keys, cache seconds (60), last-used interval (60), refusal alert threshold and window, secret length. Read from the environment (rule B12). `config/` holds only `.gitkeep` today. Per DR-18 the refusal alert default is 20 refusals from one key in 5 minutes (a setting).<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-001-BE-15 |
| Test first | no case of its own (file `backend/config/test_api_keys.py`); supporting tests without their own id carry story US-TEN05-001 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-001-BE-10 settings names

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `source-code/.env.example` (Extend) |
| Classes and methods | (settings list): add `API_KEYS_*` names |
| What to do | Extend the file named above. File exists; names only, never values (rule G11).<br>Add names only, never values (rule G11). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-001-BE-15 |
| Test first | no case of its own; supporting tests without their own id carry story US-TEN05-001 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-001-BE-11 KeyService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/api_keys/services/key_service.py` (New) |
| Classes and methods | KeyService: `list` |
| What to do | Create the file named above. One class file for stories 001, 002, 003 and 006; split before 250 lines (section 6.6).<br>Method steps (from the LLD, plain words):<br>1. Take the tenant from the verified caller (never from the request); the guard has already refused a platform user<br>2. Read the tenant's keys, newest first, page by cursor (default 50, maximum 200); tenant filter inside the repository<br>3. Read the tenant's highest limit<br>4. Build `KeyView` rows without the hash and return them with `tenant_limit_rpm`<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | ST-TEN05-001-BE-14 (KeyAccessDependency.require_read); Reuse TenantScopeService.resolve_tenant (EPIC-SEC-01); ST-TEN05-001-BE-05 (DatabaseApiKeyRepository.list_for_tenant); ST-TEN05-001-BE-07 (TenantLimitPort.get_max_rpm); ST-TEN05-001-BE-03 (KeyView.from_row); ST-TEN05-001-BE-13 (ApiKeyPresenter.present_list); stand-in until it exists: Fake session with a tenant and a role |
| Test first | TC-TEN05-001-J01, TC-TEN05-001-P01 (file `backend/libs/api_keys/services/test_key_service.py`); supporting tests without their own id carry story US-TEN05-001 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, steps table `KeyService.list` |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-001-J01, TC-TEN05-001-P01 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-001-BE-12 KeyItemSchema, KeyListResponseSchema

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/workspace/key_list_response_schema.py` (New) |
| Classes and methods | KeyItemSchema, KeyListResponseSchema: `from_view` |
| What to do | Create the file named above. Reply shape (rule B8): `keys[]`, `tenant_limit_rpm`, `next_cursor`. `id` carries the public `key_id`; the internal row id never leaves the server (section 11, D2).<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-001-BE-15 |
| Test first | TC-TEN05-001-J01, TC-TEN05-001-P01 (file `backend/apps/admin_api/schemas/workspace/test_key_list_response_schema.py`); supporting tests without their own id carry story US-TEN05-001 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-001-J01, TC-TEN05-001-P01 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-001-BE-13 ApiKeyPresenter

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/presenters/api_key_presenter.py` (New) |
| Classes and methods | ApiKeyPresenter: `present_list` |
| What to do | Create the file named above. Shapes the reply; state `active` or `revoked` from `is_active`; leaves out the hash and `tenant_id`. Methods for create and revoke are added in slices B and C.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-001-BE-15 |
| Test first | TC-TEN05-001-J01, TC-TEN05-001-J02, TC-TEN05-001-P01, TC-TEN05-001-P02 (file `backend/apps/admin_api/presenters/test_api_key_presenter.py`); supporting tests without their own id carry story US-TEN05-001 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-001-J01, TC-TEN05-001-J02, TC-TEN05-001-P01, TC-TEN05-001-P02 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-001-BE-14 KeyAccessDependency

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/dependencies/key_access_dependency.py` (New) |
| Classes and methods | KeyAccessDependency: `require_read`; `build_key_service` |
| What to do | Create the file named above. Thin guard (rule B4): calls the session guard, `RolePermissionPolicy` and `TenantScopeService` of EPIC-SEC-01. Tenant Admin and Viewer may read; platform users 10001 and 10002 are refused. `build_key_service` wires the ports (stand-ins today). Per DR-15 the session is opaque and kept on the server; per DR-20 platform roles 10001 and 10002 are refused on tenant routes, and a Viewer may read.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | Reuse TenantScopeService (EPIC-SEC-01); Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse SessionAuthenticationService (EPIC-SEC-01); stand-in until it exists: Fake session with a tenant and a role |
| Test first | TC-TEN05-001-S01, TC-TEN05-001-S02, TC-TEN05-001-S03 (file `backend/apps/admin_api/dependencies/test_key_access_dependency.py`); supporting tests without their own id carry story US-TEN05-001 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| OWASP | A01 · AC-SEC-TEN-12-02 · Tenant taken from the session only; a key id or prefix of tenant B sent in a list or revoke call returns and changes nothing; A01 · AC-SEC-TEN-12-15 · Platform Super Admin and Platform Support are refused on the tenant key routes; A07 · AC-SEC-TEN-12-04 · Console session checked on every key route; no session is refused |
| Prevention checks | Branch table (answer class -> test id): another tenant's id: nothing returned -> TC-TEN05-001-S01; 401 UNAUTHORIZED -> TC-TEN05-001-S02; 403 FORBIDDEN -> TC-TEN05-001-S03; 503 SERVICE_UNAVAILABLE and late call: refused with the standard body -> supporting test. Other prevention rows: not applicable to this card. |
| Done when | tests TC-TEN05-001-S01, TC-TEN05-001-S02, TC-TEN05-001-S03 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S01` of `AC-SEC-TEN-12-02`, `S02` of `AC-SEC-TEN-12-04`, `S03` of `AC-SEC-TEN-12-15` passes, and `@owasp A01 AC-SEC-TEN-12-02`, `@owasp A01 AC-SEC-TEN-12-15`, `@owasp A07 AC-SEC-TEN-12-04` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that. |

### ST-TEN05-001-BE-15 keys_router

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/routers/workspace/keys_router.py` (Extend) |
| Classes and methods | keys_router: `list_keys` |
| What to do | Extend the file named above. Skeleton exists with `APIRouter(prefix="/keys")`. The epic's 9c calls the file `api_keys_router.py`; the skeleton name is kept and the prefix becomes `/api-keys` to give `/admin/v1/api-keys` (Annex D.4). Section 3 records the rename.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7).<br>This is the test-pack card of the story: it holds the failing tests of section 2 (J, P or E, S and C cases) and closes the story when they all pass. |
| Depends on | none |
| Test first | All cases: TC-TEN05-001-J01, TC-TEN05-001-P01, TC-TEN05-001-J02, TC-TEN05-001-P02, TC-TEN05-001-S01, TC-TEN05-001-S02, TC-TEN05-001-S03; contract checks TC-TEN05-001-C01. Unit cases (J) beside the code, API cases (P) in `backend/tests/api/`, end-to-end (E) in `backend/tests/e2e/`, security cases (S) in `backend/tests/security/` (results under `test-results/security/`); each written first as a failing test and made real as the control cards are built. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| Prevention checks | Identifiers in the path: none in the path (tenant from the session or the key); `limit` and `cursor` in the query are checked by the shared pipe; the shared pipe refuses a bad one with VALIDATION_ERROR (NOT_FOUND for an unknown or foreign id); the route is added to the hostile-input sweep and to the company-scope manifest. Other prevention rows: not applicable to this card. |
| Done when | every case of section 2 is written first and seen to fail, then passes as the other cards are built; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the results are saved under `test-results/`. |

### ST-TEN05-001-BE-16 create_app

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/main.py` (Extend) |
| Classes and methods | create_app: `include keys router` |
| What to do | Extend the file named above. Skeleton raises `NotImplementedError`. Only the one line that mounts the router is this epic's; the rest belongs to EPIC-SEC-01 and EPIC-LGN-01.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-001-BE-15 |
| Test first | no case of its own (file `backend/apps/admin_api/test_main.py`); supporting tests without their own id carry story US-TEN05-001 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-001-BE-17 public door

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/api_keys/__init__.py` (Extend) |
| Classes and methods | (public door): `__all__` |
| What to do | Extend the file named above. Skeleton has an empty `__all__`. Exports `KeyService`, `KeyVerificationService`, `KeyView`, `CreatedKey`, `VerifiedKey`, `TenantLimitPort`, `TenantStatePort`, `AlertPort`, `KeyRefusedException` (rule B17).<br>Export only the names listed; nothing else leaves the folder (rule B17). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-001-BE-15 |
| Test first | no case of its own; supporting tests without their own id carry story US-TEN05-001 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN05-001-BE-01 | - | - | `backend/libs/api_keys/models/api_key_model.py` | 6.1 Slice A |
| ST-TEN05-001-BE-02 | - | - | `backend/migrations/versions/0009_api_keys.py` | 6.1 Slice A |
| ST-TEN05-001-BE-03 | - | - | `backend/libs/api_keys/models/key_view_model.py` | 6.1 Slice A |
| ST-TEN05-001-BE-04 | - | - | `backend/libs/api_keys/repositories/api_key/contract.py` | 6.1 Slice A |
| ST-TEN05-001-BE-05 | TEN05-001-AC02, TEN05-001-AC03 | TC-TEN05-001-J02, TC-TEN05-001-P02, TC-TEN05-001-S01 | `backend/libs/api_keys/repositories/api_key/database.py` | 6.1 Slice A |
| ST-TEN05-001-BE-06 | - | - | `backend/libs/api_keys/repositories/api_key/__init__.py` | 6.1 Slice A |
| ST-TEN05-001-BE-07 | - | - | `backend/libs/api_keys/ports/tenant_limit_port.py` | 6.1 Slice A |
| ST-TEN05-001-BE-08 | - | - | `backend/libs/api_keys/services/default_tenant_limit_service.py` | 6.1 Slice A |
| ST-TEN05-001-BE-09 | - | - | `backend/config/api_keys.py` | 6.1 Slice A |
| ST-TEN05-001-BE-10 | - | - | `source-code/.env.example` | 6.1 Slice A |
| ST-TEN05-001-BE-11 | TEN05-001-AC01 | TC-TEN05-001-J01, TC-TEN05-001-P01 | `backend/libs/api_keys/services/key_service.py` | 6.1 Slice A |
| ST-TEN05-001-BE-12 | TEN05-001-AC01 | TC-TEN05-001-J01, TC-TEN05-001-P01 | `backend/apps/admin_api/schemas/workspace/key_list_response_schema.py` | 6.1 Slice A |
| ST-TEN05-001-BE-13 | TEN05-001-AC01, TEN05-001-AC02 | TC-TEN05-001-J01, TC-TEN05-001-J02, TC-TEN05-001-P01, TC-TEN05-001-P02 | `backend/apps/admin_api/presenters/api_key_presenter.py` | 6.1 Slice A |
| ST-TEN05-001-BE-14 | TEN05-001-AC03, TEN05-001-AC04, TEN05-001-AC05 | TC-TEN05-001-S01, TC-TEN05-001-S02, TC-TEN05-001-S03 | `backend/apps/admin_api/dependencies/key_access_dependency.py` | 6.1 Slice A |
| ST-TEN05-001-BE-15 | TEN05-001-AC01 | TC-TEN05-001-J01, TC-TEN05-001-P01 | `backend/apps/admin_api/routers/workspace/keys_router.py` | 6.1 Slice A |
| ST-TEN05-001-BE-16 | - | - | `backend/apps/admin_api/main.py` | 6.1 Slice A |
| ST-TEN05-001-BE-17 | - | - | `backend/libs/api_keys/__init__.py` | 6.1 Slice A |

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
| B-06 | Platform users on a tenant's keys | No access (tenant data stays with the tenant); one permission row if ABC decides otherwise | Open |
| B-08 | Revoked keys stay in the list | Keep for audit; add a filter later | Open |
| B-09 | Console and `/v1/api-keys` manage keys | Confirmed by design: one `KeyService`, one `KeyView` | Open |
| D2 | Which id does the reply show and the path take | The public `key_id` as `id` in both routes; the internal row id never leaves the server | Open |
| D3 | Migration 0003 is shared by sites, groups, policy and keys (Annex C.7) | First epic built creates `0003_workspace`; the others add a later revision; agree before sprint 1 | Decided: DR-11 (this epic has revision 0009 api_keys) |
| DR-11 | ST-TEN05-001-BE-02: the LLD says 0003_workspace_api_keys.py (shared revision with TEN-04 and TEN-06) | Written as the register says (DR-11): 0009 api_keys, a revision of this epic alone; it runs after 0000 tenants_base, 0003 audit_log (EPIC-SEC-01) and 0008 sites (EPIC-TEN-04). | Decided: the register applies (5 Dec 2026) |
| DR-18 | ST-TEN05-001-BE-09: the LLD says refusal alert threshold left open in the settings row | Written as the register says (DR-18): 20 refusals in 5 minutes, in settings. | Decided: the register applies (5 Dec 2026) |
| T-2 | Some security criteria of this story are built in cards of another story (for example the Viewer guard in ST-TEN05-002-BE-12) | The cards of this story that call the control carry an OWASP row marked 'wired here'; the control card keeps the main row. | Open |
| P-1 | Pseudo-code (pass 2 of the LLD) does not exist yet | Cards point to the LLD steps tables; add the pseudo-code file path to each card when pass 2 is accepted. | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of the story, written from the LLD v0.1 and the decision register. | Deepmindz |
