# Sub-tasks US-PLT04-004 Super Administrator: unlock a locked platform account

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026

## 1. Purpose and status

This document turns story US-PLT04-004 into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD comes later), so each card points to the LLD steps table of its method.

| Item | Value |
|---|---|
| Story | US-PLT04-004 Super Administrator: unlock a locked platform account (BE) |
| Epic | EPIC-PLT-04 Platform administrators |
| Goal | As a Platform Super Administrator, I want to unlock a colleague who made five wrong sign-in attempts, so that they can sign in again with the same password and second factor. |
| Built from | `LLD-EPIC-PLT-04-platform-administrators-v0.1.md` (sections 6, 7a, 8, 10); `stories.json` US-PLT04-004; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22); skeleton `source-code` (path check only) |
| Contracts | owns: C-PLT04-04; uses: none |
| Sub-tasks | 3 cards (004-BE-01, 004-BE-02, 004-BE-03) |
| Security criteria | 3 of 5 |
| Version | v0.1, 5 December 2026, draft for review. Blue text is Suggested - to confirm. |

## 2. Acceptance criteria and tests

The full test case id is `TC-PLT04-004-<letter><nn>`. J and P (or J and E, or P and E) count the non-security criteria in order; S counts the security criteria separately.

| Criterion | Epic criterion | Meaning | Unit test J (pytest) | API test P (pytest) | Security test S | Made to pass by |
|---|---|---|---|---|---|---|
| AC-US-PLT04-004-01 | AC-PLT-08-07 | Given an account that was locked by five wrong sign-in attempts, when the list is read, then the state is Locked and Unlock is allowed for it. | `TC-PLT04-004-J01` | `TC-PLT04-004-P01` | - | `ST-PLT04-004-BE-02` |
| AC-US-PLT04-004-02 | AC-PLT-08-08 | Given a Locked account, when the Super Administrator confirms Unlock, then the state becomes Active, the person can sign in with the same password and code, and the count of wrong attempts starts again at zero. | `TC-PLT04-004-J02` | `TC-PLT04-004-P02` | - | `ST-PLT04-004-BE-02` |
| AC-US-PLT04-004-03 | AC-SEC-PLT-08-01 | Given a user who is not a Platform Super Administrator, when they call unlock directly on the API, then the server refuses with the standard error and writes an audit entry. | - | - | `TC-PLT04-004-S01` | `ST-PLT04-004-BE-02` |
| AC-US-PLT04-004-04 | AC-SEC-PLT-08-08 | Given an unlock, when it is done, then the password and the second-factor secret are unchanged, the failed-attempt count is zero, an unlock of an account that is not locked has no effect, and the unlock is logged with who and when. | - | - | `TC-PLT04-004-S02` | `ST-PLT04-004-BE-02` |
| AC-US-PLT04-004-05 | AC-SEC-PLT-08-10 | Given an unlock, or a refused attempt at it, when it happens, then an entry with user, time, action, target and result is written, and the entry cannot be changed unseen. | - | - | `TC-PLT04-004-S03` | `ST-PLT04-004-BE-02` |

Where the tests live (file names marked Suggested are not in the LLD):

| Letter | File | Note |
|---|---|---|
| J | `backend/libs/accounts/services/test_platform_user_lock_service.py` | |
| P | `backend/tests/api/test_platform_user_lock_004_api.py` | Suggested name (not in the LLD). |
| S | `backend/tests/security/test_platform_user_lock_004_security.py` | Suggested name (not in the LLD). |

## 3. What must exist first

Sub-tasks of other stories of this epic that these cards use (build them first, or use the stand-in named on the card):

| Sub-task | What | Needed by |
|---|---|---|
| `ST-PLT04-001-BE-05` | `backend/libs/accounts/repositories/user/database.py` (DatabaseUserRepository) | `ST-PLT04-004-BE-02` |
| `ST-PLT04-001-BE-11` | `backend/apps/admin_api/routers/accounts/platform_users_router.py` (platform_users_router) | `ST-PLT04-004-BE-03` |
| `ST-PLT04-007-BE-02` | `backend/libs/audit/services/platform_audit_recorder.py` (PlatformAuditRecorder) | `ST-PLT04-004-BE-02` |

Platform and other-epic classes reused (not rebuilt here; each card names what it calls):

- Reuse AccountLockPolicy (EPIC-LGN-01)
- Reuse AccountLockPolicy (EPIC-SEC-01, DR-05; LLD says EPIC-LGN-01)
- Reuse AuditService (EPIC-SEC-01)
- Reuse PlatformRoleDependency (EPIC-SEC-01)
- Reuse UserRepository (EPIC-LGN-01, DR-05)

The test database, the fixed clock and the security test kit of EPIC-SEC-01 must be available before the first test is run.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 0 | `ST-PLT04-004-BE-03` | every test case of this story as a placeholder: J01, P01, J02, P02, S01, S02, S03 | tests only (`backend/apps/admin_api/routers/accounts/platform_users_router.py` and the files of section 2) |
| 1 | `ST-PLT04-004-BE-01` | supporting test beside the file | self_change_exception.py: SelfChangeException |
| 2 | `ST-PLT04-004-BE-02` | J01, P01, J02, P02, S01, S02, S03 | platform_user_lock_service.py: PlatformUserLockService.unlock |
| 3 | `ST-PLT04-004-BE-03` | all placeholders turn real and green | closes the story's tests |

## 5. The sub-tasks

The test-pack card of this story (the card that closes its tests) is `ST-PLT04-004-BE-03`. The card order below is the LLD order.

### ST-PLT04-004-BE-01 SelfChangeException

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/libs/accounts/errors/self_change_exception.py` - New (not in the skeleton) |
| Classes and methods | SelfChangeException |
| What to do | 1. Create `SelfChangeException` in `self_change_exception.py` as a subclass of the shared base exception (EPIC-SEC-01). It carries the status and reason code: 409 SELF_CHANGE.<br>2. Services raise it; the shared handler turns it into the standard failure body. Write no body, stack or query text here.<br>3. Add one unit test that the status and reason code are the ones named above. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/libs/accounts/errors/test_self_change_exception.py`; it carries story US-PLT04-004 and the criteria of the cards that use it. The card is covered by `ST-PLT04-004-BE-03`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT04-004-BE-01); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-004-BE-02 PlatformUserLockService

| Row | Detail |
|---|---|
| Relative size | Medium (4 steps) |
| Files | `backend/libs/accounts/services/platform_user_lock_service.py` - New (not in the skeleton). LLD says `AccountLockPolicy` is built by EPIC-LGN-01 (libs/accounts/policies); the register wins (DR-05, DR-15). Test beside: `test_platform_user_lock_service.py` |
| Classes and methods | PlatformUserLockService.unlock |
| What to do | 1. Write `PlatformUserLockService.unlock(actor, user_id)` in `platform_user_lock_service.py`; the lock rule itself is not written here: call `AccountLockPolicy` (EPIC-SEC-01, DR-05).<br>2. Refuse unlocking yourself (409 SELF_CHANGE). Read the target; if it is not locked answer 200 with no change and no audit entry.<br>3. One unit of work: release the lock (state Active, failed count zero); the password and the second factor stay untouched. Write the audit entry (who, when) with `PlatformAuditRecorder` in the same unit.<br>4. The only Super Administrator cannot be unlocked by this route (nobody else can call it); recovery is the host-run `UnlockAccountCommand` of DR-15 (EPIC-LGN-01), not code in this card. |
| Depends on | `ST-PLT04-001-BE-05`; `ST-PLT04-007-BE-02`; `ST-PLT04-004-BE-01`; Reuse PlatformRoleDependency (EPIC-SEC-01); Reuse AccountLockPolicy (EPIC-LGN-01); Reuse AuditService (EPIC-SEC-01); Reuse AccountLockPolicy (EPIC-SEC-01, DR-05; LLD says EPIC-LGN-01); Reuse UserRepository (EPIC-LGN-01, DR-05) |
| Test first | `TC-PLT04-004-J01`, `TC-PLT04-004-P01`, `TC-PLT04-004-J02`, `TC-PLT04-004-P02`, `TC-PLT04-004-S01`, `TC-PLT04-004-S02`, `TC-PLT04-004-S03` (write first from the pack; they fail before the code). Test file: `backend/libs/accounts/services/test_platform_user_lock_service.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 steps of `PlatformUserLockService.unlock` |
| OWASP | A07 · AC-SEC-PLT-08-08 · Unlock leaves password and second factor unchanged, resets the failed count; unlocking a non-locked account has no effect; A09 · AC-SEC-PLT-08-08 · The unlock is logged with who and when |
| Done when | the tests J01, P01, J02, P02, S01, S02, S03 pass; the security test `TC-PLT04-004-S02` of `AC-SEC-PLT-08-08` passes, and `@owasp A07 AC-SEC-PLT-08-08`, `@owasp A09 AC-SEC-PLT-08-08` are in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30. |
| Prevention checks | Rollback test: a test makes the second write fail and shows the first is undone (`test_unlock_failure_undoes_all`); Not applicable here: branch table, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-004-BE-03 platform_users_router

| Row | Detail |
|---|---|
| Relative size | Medium (thin handlers) |
| Files | `backend/apps/admin_api/routers/accounts/platform_users_router.py` - Same file as ST-PLT04-001-BE-11: this card adds its own method(s) |
| Classes and methods | platform_users_router.unlock_user (method row) |
| What to do | 1. Add the handler(s) `unlock_user` to `platform_users_router.py`. No body; user_id UUID.<br>2. Keep each handler thin: platform guard, schema check, one service call, presenter, return. No rule, no query.<br>3. Contract: C-PLT04-04: POST `/admin/v1/platform-users/{user_id}/unlock` (answers 401 UNAUTHORIZED, 403 FORBIDDEN, 400 VALIDATION_FAILED, 429 RATE_LIMITED, 404 NOT_FOUND, 409 SELF_CHANGE).<br>4. Add no handler for a method the contract does not list (a write verb on a read route is refused by the framework). |
| Depends on | `ST-PLT04-001-BE-11`; `ST-PLT04-004-BE-01`; `ST-PLT04-004-BE-02` |
| Test first | This card closes the story's tests. Written first, as placeholders from the Given/When/Then of each criterion: J: `TC-PLT04-004-J01`, `TC-PLT04-004-J02` in `backend/libs/accounts/services/test_platform_user_lock_service.py`; P: `TC-PLT04-004-P01`, `TC-PLT04-004-P02` in `backend/tests/api/test_platform_user_lock_004_api.py`; S: `TC-PLT04-004-S01`, `TC-PLT04-004-S02`, `TC-PLT04-004-S03` in `backend/tests/security/test_platform_user_lock_004_security.py` (security suite, saves under `test-results/security/`) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table (row ST-PLT04-004-BE-03); no separate steps table |
| OWASP | A01, A09 · AC-SEC-PLT-08-01 · tested here (built in ST-PLT04-001-BE-11): Only a Super Administrator may add, resend, unlock, change role or remove; Support, tenant roles and no session are refused; tenant credentials never reach the platform routes; A09 · AC-SEC-PLT-08-10 · tested here (built in ST-PLT04-007-BE-02): Every add, resend, role change, removal, unlock and every refused attempt writes user, time, action, target, result; entries cannot be changed unseen |
| Done when | the tests J01, P01, J02, P02, S01, S02, S03 pass; the security test `TC-PLT04-004-S01` of `AC-SEC-PLT-08-01` passes, and `@owasp A01 AC-SEC-PLT-08-01`, `@owasp A09 AC-SEC-PLT-08-01` are in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT04-004-S03` of `AC-SEC-PLT-08-10` passes, and `@owasp A09 AC-SEC-PLT-08-10` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30. |
| Prevention checks | Branch table: 400 (field named), 401 (no or ended session), 403 (wrong role, audited), 409/429 where the contract lists them, 500 (standard body, no internal text): one test per answer class, ids `TC-PLT04-004-J01`, `TC-PLT04-004-P01`, `TC-PLT04-004-J02`, `TC-PLT04-004-P02`, `TC-PLT04-004-S01`, `TC-PLT04-004-S02`, `TC-PLT04-004-S03`; Identifiers in the path: `user_id` is a UUID; the shared identifier pipe refuses a bad one before any lookup; route added to the hostile-input sweep and to the company-scope manifest; Not applicable here: rollback, date rule, credential question, late call (no such call or shape in this file) |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-PLT04-004-BE-01` | - | supporting | `backend/libs/accounts/errors/self_change_exception.py` | 6.0 Foundation (shared, thin) |
| `ST-PLT04-004-BE-02` | AC-US-PLT04-004-01, AC-US-PLT04-004-02, AC-US-PLT04-004-03, AC-US-PLT04-004-04, AC-US-PLT04-004-05 | J01, P01, J02, P02, S01, S02, S03 | `backend/libs/accounts/services/platform_user_lock_service.py` | 6.4 Slice D - Unlock (US-PLT04-004, back end) |
| `ST-PLT04-004-BE-03` | AC-US-PLT04-004-01, AC-US-PLT04-004-02, AC-US-PLT04-004-03, AC-US-PLT04-004-04, AC-US-PLT04-004-05 | J01, P01, J02, P02, S01, S02, S03 | `backend/apps/admin_api/routers/accounts/platform_users_router.py` | 6.4 Slice D - Unlock (US-PLT04-004, back end) |

## 7. Rules for the developer

- Start each card from the copied pseudo-code once pass 2 exists; until then build from the LLD steps table named on the card.
- Test first: write the card's tests from the test pack, see them fail, then write the code.
- Update the LLD with the code: a changed file, class or method is written back to `LLD-EPIC-PLT-04-platform-administrators-v0.1.md` (next version) in the same change.
- Status values of the pseudo-code header: pseudo, elaborated, built. A security card is not built until its `S` test passes and `@owasp` is in the class block.
- No secret, password, link, personal value or full e-mail address in a log, a test name or a failure body (mask e-mail addresses).
- Classes stay under 250 lines and methods under 30; only repositories touch the database; read settings only through `config/`.
- One owner per class and per route (DR-01): where a card says Reuse, call the owner's class; never copy it.

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | `ST-PLT04-004-BE-02`: LLD says `AccountLockPolicy` is built by EPIC-LGN-01 (libs/accounts/policies); the register (DR-05, DR-15) says EPIC-SEC-01 owns the rules (`AccountLockPolicy`); the only Super Administrator is unlocked by the host-run `UnlockAccountCommand`. | {blue}Follow the register; the LLD v0.2 folds it in.{/blue} | - |
| 2 | DR-07: reset requests are approved by another administrator (`approve`), never by the person asking. This unlock story and the reset approval share the Locked state. | {blue}Keep unlock here; the approve control needs its own sub-task (see story 001 point).{/blue} | - |
| 3 | TBD-PLT04-09: Annex D has no unlock, resend, reset-second-factor route for platform users (from Annex D.4). | {blue}Stand-in until it exists: Suggested paths in this LLD{/blue} | - |
| 4 | Test file names for P, E and UX cases are not in the LLD. | {blue}As in section 2; rename at sprint planning if the project test folders differ.{/blue} | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft of the sub-tasks from the LLD v0.1 (pass 1) and decision register v0.1 |
