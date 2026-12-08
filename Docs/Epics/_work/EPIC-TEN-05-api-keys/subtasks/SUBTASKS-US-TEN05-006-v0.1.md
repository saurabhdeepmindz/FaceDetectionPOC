# Sub-tasks US-TEN05-006 Revoke a key with an administrator-scope key; a key cannot revoke itself

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Text in {blue}blue{/blue} is Suggested by Deepmindz for ABC to confirm; black is stated in the FRD, HLD or a workflow, or agreed.

## 1. Purpose and status

As an integrator, revoke another key by API, never the key in use. This document breaks the story into small sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The IDs come from the LLD and are not changed.

| Item | Value |
|---|---|
| Story | US-TEN05-006 Revoke a key with an administrator-scope key; a key cannot revoke itself |
| Epic | EPIC-TEN-05 API keys |
| Story type and size | BE (back end), size Medium |
| Actor and trigger | Integrator developer. A script calls `DELETE /v1/api-keys/{key_id}` with an administrator-scope key. |
| Built from | `stories.json` (US-TEN05-006); LLD `LLD-EPIC-TEN-05-api-keys-v0.1.md` (6.5 Slice E); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Contracts | owns C-TEN05-06 |
| FRD | FR-008.3, FR-008.4, FR-008.2 |
| Sub-tasks | 4 (BE-01 to BE-04) |
| Acceptance criteria | 6 (3 functional, 3 security) |
| Version | v0.1, 5 December 2026, draft |

Pseudo-code does not exist yet (pass 2 of the LLD comes later). Each card points to the LLD steps table of its method; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Test case ids follow `TC-TEN05-006-<letter><nn>`. J = unit test (pytest), P = API test (pytest); S = security test (one per security criterion, counted separately, run in the security suite, results under `test-results/security/`). The numbers J, P and E count only the functional criteria, the same as the story page.

| Story criterion | Epic criterion | Meaning (Given / When / Then) | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN05-006-AC01 | AC-TEN-12-11 | Given a call made with key K asks to revoke key K, when it arrives, then it is refused and K stays active. | TC-TEN05-006-J01, TC-TEN05-006-P01 | BE-01, BE-02, BE-03 |
| TEN05-006-AC02 | AC-TEN-12-12 | Given a device-scope key calls revoke, when it arrives, then it is refused. | TC-TEN05-006-J02, TC-TEN05-006-P02 | BE-04 |
| TEN05-006-AC03 | AC-TEN-12-13 | Given a key is revoked through `DELETE /v1/api-keys/{key_id}`, when the admin opens the console, then the key shows Revoked there, and the same rules apply as in the console. | TC-TEN05-006-J03, TC-TEN05-006-P03 | BE-03, BE-04 |
| TEN05-006-AC04 | AC-SEC-TEN-12-03 | Given an administrator-scope key, when it asks to revoke itself, then it is refused and stays active; a device-scope key calling revoke is refused. | TC-TEN05-006-S01 (security) | BE-01, BE-04 |
| TEN05-006-AC05 | AC-SEC-TEN-12-02 | Given a key of tenant A, when it sends the key_id of a key of tenant B, then nothing of tenant B is changed and the answer is the same as for an unknown key. | TC-TEN05-006-S02 (security) | BE-03 |
| TEN05-006-AC06 | AC-SEC-TEN-12-12 | Given a revoke or a refused attempt (self-revoke, wrong scope) through this call, when it happens, then an audit entry with who, what (name and prefix), when and result is written. | TC-TEN05-006-S03 (security) | BE-03 |

Contract checks (C): the LLD test plan counts 1 for this story, named `TC-TEN05-006-C01` and on; they check the reply shape against the contract and are written in the test-pack card ST-TEN05-006-BE-04. LLD counts for this story: J 3, P 3, E 0, C 1, S 3.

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
| ST-TEN05-005-BE-01 | AdminScopeDependency (file `backend/apps/recognition_api/dependencies/admin_scope_dependency.py`) |

## 4. Work order (test first)

Step 1 is the test-pack card ST-TEN05-006-BE-04: it writes every test case of section 2 as a failing test. Each later card starts from those tests and writes only what makes its own cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN05-006-BE-04 (test pack) | all cases of section 2 (J, P or E, S and C), as failing tests | none yet |
| 2 | ST-TEN05-006-BE-01 | TC-TEN05-006-J01, TC-TEN05-006-P01, TC-TEN05-006-S01 | `backend/libs/api_keys/policies/revoke_guard_policy.py`: RevokeGuardPolicy |
| 3 | ST-TEN05-006-BE-02 | TC-TEN05-006-J01, TC-TEN05-006-P01 | `backend/libs/api_keys/errors/self_revoke_exception.py`: SelfRevokeException |
| 4 | ST-TEN05-006-BE-03 | TC-TEN05-006-J01, TC-TEN05-006-J03, TC-TEN05-006-P01, TC-TEN05-006-P03, TC-TEN05-006-S02, TC-TEN05-006-S03 | `backend/libs/api_keys/services/key_service.py`: KeyService |
| 5 | ST-TEN05-006-BE-04 | TC-TEN05-006-J02, TC-TEN05-006-J03, TC-TEN05-006-P02, TC-TEN05-006-P03, TC-TEN05-006-S01 | `backend/apps/recognition_api/routers/keys/keys_router.py`: keys_router |

## 5. The sub-tasks

### ST-TEN05-006-BE-01 RevokeGuardPolicy

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/api_keys/policies/revoke_guard_policy.py` (New) |
| Classes and methods | RevokeGuardPolicy: `check_not_self` |
| What to do | Create the file named above. Refuses when the key to revoke is the key that signed the call.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-006-BE-04 |
| Test first | TC-TEN05-006-J01, TC-TEN05-006-P01, TC-TEN05-006-S01 (file `backend/libs/api_keys/policies/test_revoke_guard_policy.py`); supporting tests without their own id carry story US-TEN05-006 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 Slice E, file table row (no steps table for this method) |
| OWASP | A01 · AC-SEC-TEN-12-03 · An administrator-scope key cannot revoke itself |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-006-J01, TC-TEN05-006-P01, TC-TEN05-006-S01 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S01` of `AC-SEC-TEN-12-03` passes, and `@owasp A01 AC-SEC-TEN-12-03` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that. |

### ST-TEN05-006-BE-02 SelfRevokeException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/api_keys/errors/self_revoke_exception.py` (New) |
| Classes and methods | SelfRevokeException |
| What to do | Create the file named above. FORBIDDEN (HTTP 403); {blue}the code name `KEY_SELF_REVOKE` is suggested and not yet in the contract.{/blue}<br>Extend `BaseApiException` (Reuse BaseApiException, EPIC-SEC-01); the body names the field or code and never internal detail. |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-006-BE-04 |
| Test first | TC-TEN05-006-J01, TC-TEN05-006-P01 (file `backend/libs/api_keys/errors/test_self_revoke_exception.py`); supporting tests without their own id carry story US-TEN05-006 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 Slice E, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-006-J01, TC-TEN05-006-P01 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-006-BE-03 KeyService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/api_keys/services/key_service.py` (Extend) (new in slice A) |
| Classes and methods | KeyService: `revoke` (parameter `presented_key_id`) |
| What to do | Extend the file named above. Same method as ST-TEN05-003; when the caller is a key, `RevokeGuardPolicy.check_not_self` runs first and the refusal is audited.<br>Method steps (from the LLD, plain words):<br>1. Guard as above; scope `admin`<br>2. If the key to revoke equals the presented key, refuse with FORBIDDEN and write the audit entry<br>3. Otherwise call the same revoke steps as the console<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | ST-TEN05-001-BE-11 (same file, created first); ST-TEN05-005-BE-01 (AdminScopeDependency.require_admin_scope); ST-TEN05-006-BE-01 (RevokeGuardPolicy.check_not_self); ST-TEN05-002-BE-07 (KeyAuditService.record_refused); ST-TEN05-001-BE-11 (KeyService.revoke); ST-TEN05-001-BE-05 |
| Test first | TC-TEN05-006-J01, TC-TEN05-006-J03, TC-TEN05-006-P01, TC-TEN05-006-P03, TC-TEN05-006-S02, TC-TEN05-006-S03 (file `backend/libs/api_keys/services/test_key_service.py`); supporting tests without their own id carry story US-TEN05-006 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 Slice E, steps table `KeyService.revoke` |
| OWASP | A01 · AC-SEC-TEN-12-02 · revoke reads the key with get_for_tenant (ST-TEN05-001-BE-05): a key id of tenant B gives NOT_FOUND and changes nothing; A09 · AC-SEC-TEN-12-12 · a revoke or a refused self-revoke is audited through KeyAuditService (ST-TEN05-002-BE-07) |
| Prevention checks | Rollback test: `test_api_revoke_rolled_back_when_audit_fails` makes the second write fail and shows the first is undone (state change and audit row); supporting test carrying story US-TEN05-006, case S03. Other prevention rows: not applicable to this card. |
| Done when | tests TC-TEN05-006-J01, TC-TEN05-006-J03, TC-TEN05-006-P01, TC-TEN05-006-P03, TC-TEN05-006-S02, TC-TEN05-006-S03 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S02` of `AC-SEC-TEN-12-02`, `S03` of `AC-SEC-TEN-12-12` passes, and `@owasp A01 AC-SEC-TEN-12-02`, `@owasp A09 AC-SEC-TEN-12-12` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that. |

### ST-TEN05-006-BE-04 keys_router

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/routers/keys/keys_router.py` (Extend) |
| Classes and methods | keys_router: `revoke_key` |
| What to do | Extend the file named above. `DELETE /v1/api-keys/{key_id}` with an administrator-scope key.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7).<br>This is the test-pack card of the story: it holds the failing tests of section 2 (J, P or E, S and C cases) and closes the story when they all pass. |
| Depends on | ST-TEN05-005-BE-05 (same file, created first); ST-TEN05-005-BE-01 |
| Test first | All cases: TC-TEN05-006-J01, TC-TEN05-006-P01, TC-TEN05-006-J02, TC-TEN05-006-P02, TC-TEN05-006-J03, TC-TEN05-006-P03, TC-TEN05-006-S01, TC-TEN05-006-S02, TC-TEN05-006-S03; contract checks TC-TEN05-006-C01. Unit cases (J) beside the code, API cases (P) in `backend/tests/api/`, end-to-end (E) in `backend/tests/e2e/`, security cases (S) in `backend/tests/security/` (results under `test-results/security/`); each written first as a failing test and made real as the control cards are built. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 Slice E, file table row (no steps table for this method) |
| OWASP | A01 · AC-SEC-TEN-12-03 · the route depends on AdminScopeDependency (ST-TEN05-005-BE-01): a device-scope key is refused |
| Prevention checks | Identifiers in the path: the key `id` (the public `key_id`, format set in KeyFormatPolicy) in the path of revoke; the shared pipe refuses a bad one with VALIDATION_ERROR (NOT_FOUND for an unknown or foreign id); the route is added to the hostile-input sweep and to the company-scope manifest. Other prevention rows: not applicable to this card. |
| Done when | every case of section 2 is written first and seen to fail, then passes as the other cards are built; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S01` of `AC-SEC-TEN-12-03` passes, and `@owasp A01 AC-SEC-TEN-12-03` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that; the results are saved under `test-results/`. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN05-006-BE-01 | TEN05-006-AC01, TEN05-006-AC04 | TC-TEN05-006-J01, TC-TEN05-006-P01, TC-TEN05-006-S01 | `backend/libs/api_keys/policies/revoke_guard_policy.py` | 6.5 Slice E |
| ST-TEN05-006-BE-02 | TEN05-006-AC01 | TC-TEN05-006-J01, TC-TEN05-006-P01 | `backend/libs/api_keys/errors/self_revoke_exception.py` | 6.5 Slice E |
| ST-TEN05-006-BE-03 | TEN05-006-AC01, TEN05-006-AC03, TEN05-006-AC05, TEN05-006-AC06 | TC-TEN05-006-J01, TC-TEN05-006-J03, TC-TEN05-006-P01, TC-TEN05-006-P03, TC-TEN05-006-S02, TC-TEN05-006-S03 | `backend/libs/api_keys/services/key_service.py` | 6.5 Slice E |
| ST-TEN05-006-BE-04 | TEN05-006-AC02, TEN05-006-AC03, TEN05-006-AC04 | TC-TEN05-006-J02, TC-TEN05-006-J03, TC-TEN05-006-P02, TC-TEN05-006-P03, TC-TEN05-006-S01 | `backend/apps/recognition_api/routers/keys/keys_router.py` | 6.5 Slice E |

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
| T-2 | Some security criteria of this story are built in cards of another story (for example the Viewer guard in ST-TEN05-002-BE-12) | The cards of this story that call the control carry an OWASP row marked 'wired here'; the control card keeps the main row. | Open |
| P-1 | Pseudo-code (pass 2 of the LLD) does not exist yet | Cards point to the LLD steps tables; add the pseudo-code file path to each card when pass 2 is accepted. | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of the story, written from the LLD v0.1 and the decision register. | Deepmindz |
