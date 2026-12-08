# Sub-tasks US-TEN05-003 Revoke an API key at once (server)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Text in {blue}blue{/blue} is Suggested by Deepmindz for ABC to confirm; black is stated in the FRD, HLD or a workflow, or agreed.

## 1. Purpose and status

As the server, stop a key for good the moment the admin confirms, including its cache entry. This document breaks the story into small sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The IDs come from the LLD and are not changed.

| Item | Value |
|---|---|
| Story | US-TEN05-003 Revoke an API key at once (server) |
| Epic | EPIC-TEN-05 API keys |
| Story type and size | BE (back end), size Medium |
| Actor and trigger | Tenant Admin (through the console). The admin confirms Revoke key. |
| Built from | `stories.json` (US-TEN05-003); LLD `LLD-EPIC-TEN-05-api-keys-v0.1.md` (6.3 Slice C); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Contracts | owns C-TEN05-03 |
| FRD | FR-008.2 |
| Sub-tasks | 7 (BE-01 to BE-07) |
| Acceptance criteria | 6 (1 functional, 5 security) |
| Version | v0.1, 5 December 2026, draft |

Pseudo-code does not exist yet (pass 2 of the LLD comes later). Each card points to the LLD steps table of its method; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Test case ids follow `TC-TEN05-003-<letter><nn>`. J = unit test (pytest), P = API test (pytest); S = security test (one per security criterion, counted separately, run in the security suite, results under `test-results/security/`). The numbers J, P and E count only the functional criteria, the same as the story page.

| Story criterion | Epic criterion | Meaning (Given / When / Then) | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN05-003-AC01 | AC-TEN-12-09 | Given the admin confirms a revoke, when the next call with that key arrives, then it is refused at once; the key stays in the list as Revoked. | TC-TEN05-003-J01, TC-TEN05-003-P01 | BE-03, BE-05, BE-07 |
| TEN05-003-AC02 | AC-SEC-TEN-12-01 | Given a Viewer (20002), when they call revoke directly on the API, then the server refuses with the standard error, no key is revoked, and a security-log entry is written. | TC-TEN05-003-S01 (security) | BE-07 |
| TEN05-003-AC03 | AC-SEC-TEN-12-02 | Given a signed-in user of tenant A, when they send the identifier of a key of tenant B in a revoke call, then nothing of tenant B is changed and the answer is the same as for an unknown key. | TC-TEN05-003-S02 (security) | BE-05 |
| TEN05-003-AC04 | AC-SEC-TEN-12-08 | Given a revoked key held in the key cache, when the next call arrives, then it is refused at once (the cache entry is removed on revoke), and the change from Active to Revoked cannot be undone. | TC-TEN05-003-S03 (security) | BE-01, BE-03, BE-05 |
| TEN05-003-AC05 | AC-SEC-TEN-12-09 | Given Revoke is sent twice for the same key, when the second arrives, then it has no further effect. | TC-TEN05-003-S04 (security) | BE-01 |
| TEN05-003-AC06 | AC-SEC-TEN-12-12 | Given a key is revoked, when it happens, then an audit entry with who, what (name and prefix), when and result is written; a refused revoke is written too. | TC-TEN05-003-S05 (security) | BE-05 |

Contract checks (C): the LLD test plan counts 1 for this story, named `TC-TEN05-003-C01` and on; they check the reply shape against the contract and are written in the test-pack card ST-TEN05-003-BE-07. LLD counts for this story: J 1, P 1, E 0, C 1, S 5.

## 3. What must exist first

This epic reserves no foundation sub-task (story number 000). What every slice stands on is the thin foundation of LLD section 6.0. Each item is built by another epic, so it is not a card here; until it exists the stand-in below is used in the tests.

| Item | Owner | Stand-in until it exists |
|---|---|---|
| `AuditService.record`, audit log model and repository | EPIC-SEC-01 (US-SEC01-018) | `FakeAuditService` in the tests |

Cards of other stories of this epic that these cards build on:

| Sub-task | What it is |
|---|---|
| ST-TEN05-001-BE-05 | DatabaseApiKeyRepository (file `backend/libs/api_keys/repositories/api_key/database.py`) |
| ST-TEN05-002-BE-07 | KeyAuditService (file `backend/libs/api_keys/services/key_audit_service.py`) |
| ST-TEN05-002-BE-12 | KeyAccessDependency (file `backend/apps/admin_api/dependencies/key_access_dependency.py`) |

## 4. Work order (test first)

Step 1 is the test-pack card ST-TEN05-003-BE-07: it writes every test case of section 2 as a failing test. Each later card starts from those tests and writes only what makes its own cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN05-003-BE-07 (test pack) | all cases of section 2 (J, P or E, S and C), as failing tests | none yet |
| 2 | ST-TEN05-003-BE-01 | TC-TEN05-003-S03, TC-TEN05-003-S04 | `backend/libs/api_keys/policies/key_state_policy.py`: KeyStatePolicy |
| 3 | ST-TEN05-003-BE-02 | supporting test beside the file | `backend/libs/api_keys/errors/key_not_found_exception.py`: KeyNotFoundException |
| 4 | ST-TEN05-003-BE-03 | TC-TEN05-003-J01, TC-TEN05-003-P01, TC-TEN05-003-S03 | `backend/libs/cache/services/key_cache_service.py`: KeyCacheService |
| 5 | ST-TEN05-003-BE-04 | supporting test beside the file | `backend/libs/cache/__init__.py`: public door |
| 6 | ST-TEN05-003-BE-05 | TC-TEN05-003-J01, TC-TEN05-003-P01, TC-TEN05-003-S02, TC-TEN05-003-S03, TC-TEN05-003-S05 | `backend/libs/api_keys/services/key_service.py`: KeyService |
| 7 | ST-TEN05-003-BE-06 | supporting test beside the file | `backend/apps/admin_api/presenters/api_key_presenter.py`: ApiKeyPresenter |
| 8 | ST-TEN05-003-BE-07 | TC-TEN05-003-J01, TC-TEN05-003-P01, TC-TEN05-003-S01 | `backend/apps/admin_api/routers/workspace/keys_router.py`: keys_router |

## 5. The sub-tasks

### ST-TEN05-003-BE-01 KeyStatePolicy

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/api_keys/policies/key_state_policy.py` (New) |
| Classes and methods | KeyStatePolicy: `can_revoke` |
| What to do | Create the file named above. Transition table: Active to Revoked only; Revoked to Active is never allowed (reuses the status-table helper of EPIC-SEC-01, US-SEC01-009).<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | Reuse status-table helper (EPIC-SEC-01) |
| Test first | TC-TEN05-003-S03, TC-TEN05-003-S04 (file `backend/libs/api_keys/policies/test_key_state_policy.py`); supporting tests without their own id carry story US-TEN05-003 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 Slice C, file table row (no steps table for this method) |
| OWASP | A04 · AC-SEC-TEN-12-08 · Only the allowed state change exists: Active to Revoked; A04 · AC-SEC-TEN-12-09 · Revoke sent twice: the second has no further effect |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-003-S03, TC-TEN05-003-S04 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S03` of `AC-SEC-TEN-12-08`, `S04` of `AC-SEC-TEN-12-09` passes, and `@owasp A04 AC-SEC-TEN-12-08`, `@owasp A04 AC-SEC-TEN-12-09` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that. |

### ST-TEN05-003-BE-02 KeyNotFoundException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/api_keys/errors/key_not_found_exception.py` (New) |
| Classes and methods | KeyNotFoundException |
| What to do | Create the file named above. NOT_FOUND (HTTP 404); the same answer for an unknown id and a key of another tenant.<br>Extend `BaseApiException` (Reuse BaseApiException, EPIC-SEC-01); the body names the field or code and never internal detail. |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-003-BE-07 |
| Test first | no case of its own (file `backend/libs/api_keys/errors/test_key_not_found_exception.py`); supporting tests without their own id carry story US-TEN05-003 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 Slice C, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-003-BE-03 KeyCacheService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/cache/services/key_cache_service.py` (New) (add to platform) |
| Classes and methods | KeyCacheService: `get`, `put`, `delete`, `delete_for_tenant` |
| What to do | Create the file named above. Redis, 60 seconds, holds hash, tenant, scope, limit, state; never the secret. Listed in the structure doc, not in the EPIC-SEC-01 9c list (section 11, D4). Per DR-05 this epic owns `KeyCacheService` (LLD decision D4 agrees); nobody else builds a copy.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-003-BE-07 |
| Test first | TC-TEN05-003-J01, TC-TEN05-003-P01, TC-TEN05-003-S03 (file `backend/libs/cache/services/test_key_cache_service.py`); supporting tests without their own id carry story US-TEN05-003 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 Slice C, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-003-J01, TC-TEN05-003-P01, TC-TEN05-003-S03 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-003-BE-04 public door

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/cache/__init__.py` (Extend) |
| Classes and methods | (public door): export `KeyCacheService` |
| What to do | Extend the file named above. Skeleton has an empty `__all__`.<br>Export only the names listed; nothing else leaves the folder (rule B17). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-003-BE-07 |
| Test first | no case of its own; supporting tests without their own id carry story US-TEN05-003 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 Slice C, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-003-BE-05 KeyService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/api_keys/services/key_service.py` (Extend) (new in slice A) |
| Classes and methods | KeyService: `revoke` |
| What to do | Extend the file named above. Same file. State, `revoked_at`, audit row in one transaction; cache entry deleted after commit.<br>Method steps (from the LLD, plain words):<br>1. Guard: session, Tenant Admin role, tenant of the key; a key of another tenant is NOT_FOUND<br>2. If the key is already revoked, return the same reply and change nothing<br>3. In one transaction set `is_active` false and `revoked_at`, and write the audit entry<br>4. After the commit delete the cache entry of the key, so the next call is refused at once<br>5. Return the revoked key<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | ST-TEN05-001-BE-11 (same file, created first); ST-TEN05-001-BE-14 (KeyAccessDependency.require_write); ST-TEN05-001-BE-04 (ApiKeyRepository.get_for_tenant, ApiKeyRepository.mark_revoked); ST-TEN05-003-BE-01 (KeyStatePolicy.can_revoke); ST-TEN05-002-BE-07 (KeyAuditService.record_revoked); ST-TEN05-003-BE-03 (KeyCacheService.delete); ST-TEN05-001-BE-13 (ApiKeyPresenter.present_revoked); ST-TEN05-001-BE-05 |
| Test first | TC-TEN05-003-J01, TC-TEN05-003-P01, TC-TEN05-003-S02, TC-TEN05-003-S03, TC-TEN05-003-S05 (file `backend/libs/api_keys/services/test_key_service.py`); supporting tests without their own id carry story US-TEN05-003 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 Slice C, steps table `KeyService.revoke` |
| OWASP | A04 · AC-SEC-TEN-12-08 · Revoke removes the cache entry so a revoked key is refused at once; Active to Revoked cannot be undone; A01 · AC-SEC-TEN-12-02 · the key is read with get_for_tenant (ST-TEN05-001-BE-05) first, so another tenant's key id gives NOT_FOUND, the same as an unknown id; A09 · AC-SEC-TEN-12-12 · KeyAuditService.record_revoked (ST-TEN05-002-BE-07) is called in the same transaction as the state change |
| Prevention checks | Rollback test: `test_revoke_rolled_back_when_audit_fails` makes the second write fail and shows the first is undone (state change and audit row); supporting test carrying story US-TEN05-003, case S05. Other prevention rows: not applicable to this card. |
| Done when | tests TC-TEN05-003-J01, TC-TEN05-003-P01, TC-TEN05-003-S02, TC-TEN05-003-S03, TC-TEN05-003-S05 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S02` of `AC-SEC-TEN-12-02`, `S03` of `AC-SEC-TEN-12-08`, `S05` of `AC-SEC-TEN-12-12` passes, and `@owasp A04 AC-SEC-TEN-12-08`, `@owasp A01 AC-SEC-TEN-12-02`, `@owasp A09 AC-SEC-TEN-12-12` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that. |

### ST-TEN05-003-BE-06 ApiKeyPresenter

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/presenters/api_key_presenter.py` (Extend) (new in slice A) |
| Classes and methods | ApiKeyPresenter: `present_revoked` |
| What to do | Extend the file named above. Same reply shape as list; state `revoked`.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | ST-TEN05-001-BE-13 (same file, created first) |
| Test first | no case of its own (file `backend/apps/admin_api/presenters/test_api_key_presenter.py`); supporting tests without their own id carry story US-TEN05-003 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 Slice C, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-003-BE-07 keys_router

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/routers/workspace/keys_router.py` (Extend) |
| Classes and methods | keys_router: `revoke_key` |
| What to do | Extend the file named above. `DELETE /admin/v1/api-keys/{id}`; one service call; second revoke gives the same reply.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7).<br>This is the test-pack card of the story: it holds the failing tests of section 2 (J, P or E, S and C cases) and closes the story when they all pass. |
| Depends on | ST-TEN05-001-BE-15 (same file, created first); ST-TEN05-002-BE-12 |
| Test first | All cases: TC-TEN05-003-J01, TC-TEN05-003-P01, TC-TEN05-003-S01, TC-TEN05-003-S02, TC-TEN05-003-S03, TC-TEN05-003-S04, TC-TEN05-003-S05; contract checks TC-TEN05-003-C01. Unit cases (J) beside the code, API cases (P) in `backend/tests/api/`, end-to-end (E) in `backend/tests/e2e/`, security cases (S) in `backend/tests/security/` (results under `test-results/security/`); each written first as a failing test and made real as the control cards are built. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 Slice C, file table row (no steps table for this method) |
| OWASP | A01 · AC-SEC-TEN-12-01 · the revoke route calls KeyAccessDependency.require_write (built in ST-TEN05-002-BE-12): a Viewer is refused, nothing is revoked, the refusal is audited |
| Prevention checks | Identifiers in the path: the key `id` (the public `key_id`, format set in KeyFormatPolicy) in the path of revoke; the shared pipe refuses a bad one with VALIDATION_ERROR (NOT_FOUND for an unknown or foreign id); the route is added to the hostile-input sweep and to the company-scope manifest. Other prevention rows: not applicable to this card. |
| Done when | every case of section 2 is written first and seen to fail, then passes as the other cards are built; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S01` of `AC-SEC-TEN-12-01` passes, and `@owasp A01 AC-SEC-TEN-12-01` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that; the results are saved under `test-results/`. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN05-003-BE-01 | TEN05-003-AC04, TEN05-003-AC05 | TC-TEN05-003-S03, TC-TEN05-003-S04 | `backend/libs/api_keys/policies/key_state_policy.py` | 6.3 Slice C |
| ST-TEN05-003-BE-02 | - | - | `backend/libs/api_keys/errors/key_not_found_exception.py` | 6.3 Slice C |
| ST-TEN05-003-BE-03 | TEN05-003-AC01, TEN05-003-AC04 | TC-TEN05-003-J01, TC-TEN05-003-P01, TC-TEN05-003-S03 | `backend/libs/cache/services/key_cache_service.py` | 6.3 Slice C |
| ST-TEN05-003-BE-04 | - | - | `backend/libs/cache/__init__.py` | 6.3 Slice C |
| ST-TEN05-003-BE-05 | TEN05-003-AC01, TEN05-003-AC03, TEN05-003-AC04, TEN05-003-AC06 | TC-TEN05-003-J01, TC-TEN05-003-P01, TC-TEN05-003-S02, TC-TEN05-003-S03, TC-TEN05-003-S05 | `backend/libs/api_keys/services/key_service.py` | 6.3 Slice C |
| ST-TEN05-003-BE-06 | - | - | `backend/apps/admin_api/presenters/api_key_presenter.py` | 6.3 Slice C |
| ST-TEN05-003-BE-07 | TEN05-003-AC01, TEN05-003-AC02 | TC-TEN05-003-J01, TC-TEN05-003-P01, TC-TEN05-003-S01 | `backend/apps/admin_api/routers/workspace/keys_router.py` | 6.3 Slice C |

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
| D4 | `KeyCacheService` is not in the EPIC-SEC-01 9c list | Add it to the platform list; this epic builds it in `libs/cache` | Decided: DR-05 (this epic owns KeyCacheService) |
| T-2 | Some security criteria of this story are built in cards of another story (for example the Viewer guard in ST-TEN05-002-BE-12) | The cards of this story that call the control carry an OWASP row marked 'wired here'; the control card keeps the main row. | Open |
| P-1 | Pseudo-code (pass 2 of the LLD) does not exist yet | Cards point to the LLD steps tables; add the pseudo-code file path to each card when pass 2 is accepted. | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of the story, written from the LLD v0.1 and the decision register. | Deepmindz |
