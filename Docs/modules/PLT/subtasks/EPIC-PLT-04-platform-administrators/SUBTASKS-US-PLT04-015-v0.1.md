# Sub-tasks US-PLT04-015 Invited and unlocked administrators complete sign-in through EPIC-LGN-01

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026

## 1. Purpose and status

This document turns story US-PLT04-015 into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD comes later), so each card points to the LLD steps table of its method.

| Item | Value |
|---|---|
| Story | US-PLT04-015 Invited and unlocked administrators complete sign-in through EPIC-LGN-01 (INT) |
| Epic | EPIC-PLT-04 Platform administrators |
| Goal | As a Platform Super Administrator, I want an invited person to be able to set a password and register the second factor, and an unlocked person to sign in with the old password, so that adding and unlocking really work end to end. |
| Built from | `LLD-EPIC-PLT-04-platform-administrators-v0.1.md` (sections 6, 7a, 8, 10); `stories.json` US-PLT04-015; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22); skeleton `source-code` (path check only) |
| Contracts | owns: none; uses: none |
| Sub-tasks | 2 cards (015-IN-01, 015-IN-02) |
| Security criteria | 2 of 4 |
| Version | v0.1, 5 December 2026, draft for review. Blue text is Suggested - to confirm. |

## 2. Acceptance criteria and tests

The full test case id is `TC-PLT04-015-<letter><nn>`. J and P (or J and E, or P and E) count the non-security criteria in order; S counts the security criteria separately.

| Criterion | Epic criterion | Meaning | API test P (pytest) | End-to-end E | Security test S | Made to pass by |
|---|---|---|---|---|---|---|
| AC-US-PLT04-015-01 | AC-PLT-08-06 | Given the invited person completes the invitation (EPIC-LGN-01), when they have set the password and registered the second factor, then the row shows Registered and Active. | `TC-PLT04-015-P01` | `TC-PLT04-015-E01` | - | `ST-PLT04-015-IN-01`, `ST-PLT04-015-IN-02` |
| AC-US-PLT04-015-02 | AC-PLT-08-08 | Given a Locked account that is unlocked, when the person signs in, then they can sign in with the same password and code and the count of wrong attempts starts again at zero. | `TC-PLT04-015-P02` | `TC-PLT04-015-E02` | - | `ST-PLT04-015-IN-01`, `ST-PLT04-015-IN-02` |
| AC-US-PLT04-015-03 | AC-SEC-PLT-08-07 | Given an invitation link, when it is used, then it works once, only for the invited account, and an earlier link stops working after Send again. | - | - | `TC-PLT04-015-S01` | `ST-PLT04-015-IN-01`, `ST-PLT04-015-IN-02` |
| AC-US-PLT04-015-04 | AC-SEC-PLT-08-08 | Given an unlock, when it is done, then the password and the second-factor secret are unchanged. | - | - | `TC-PLT04-015-S02` | `ST-PLT04-015-IN-01`, `ST-PLT04-015-IN-02` |

Where the tests live (file names marked Suggested are not in the LLD):

| Letter | File | Note |
|---|---|---|
| P | `backend/tests/e2e/test_platform_invitation_flow.py` | |
| E | `frontend/tests/e2e/platform-users.spec.ts` | |
| S | `backend/tests/e2e/test_platform_invitation_flow.py` | |

## 3. What must exist first

Sub-tasks of other stories of this epic that these cards use (build them first, or use the stand-in named on the card):

| Sub-task | What | Needed by |
|---|---|---|
| `ST-PLT04-001-BE-11` | `backend/apps/admin_api/routers/accounts/platform_users_router.py` (platform_users_router) | `ST-PLT04-015-IN-01` |
| `ST-PLT04-002-BE-07` | `backend/libs/accounts/services/platform_user_invitation_service.py` (PlatformUserInvitationService) | `ST-PLT04-015-IN-01` |
| `ST-PLT04-004-BE-02` | `backend/libs/accounts/services/platform_user_lock_service.py` (PlatformUserLockService) | `ST-PLT04-015-IN-01` |
| `ST-PLT04-008-FE-07` | `frontend/src/features/users/components/PlatformUsersPage/PlatformUsersPage.tsx` (PlatformUsersPage) | `ST-PLT04-015-IN-02` |
| `ST-PLT04-009-FE-02` | `frontend/src/features/users/components/InviteUserDialog/InviteUserDialog.tsx` (InviteUserDialog) | `ST-PLT04-015-IN-02` |
| `ST-PLT04-010-FE-01` | `frontend/src/features/users/components/InvitePendingBox/InvitePendingBox.tsx` (InvitePendingBox) | `ST-PLT04-015-IN-02` |
| `ST-PLT04-011-FE-01` | `frontend/src/features/users/components/UnlockDialog/UnlockDialog.tsx` (UnlockDialog) | `ST-PLT04-015-IN-02` |
| `ST-PLT04-012-FE-01` | `frontend/src/features/users/components/ConfirmChangeDialog/ConfirmChangeDialog.tsx` (ConfirmChangeDialog) | `ST-PLT04-015-IN-02` |

Platform and other-epic classes reused (not rebuilt here; each card names what it calls):

- Invitation and set-password of EPIC-LGN-01 (stand-in: invitation_fakes.py)

The test database, the fixed clock and the security test kit of EPIC-SEC-01 must be available before the first test is run.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 0 | `ST-PLT04-015-IN-01` | every test case of this story as a placeholder: P01, E01, P02, E02, S01, S02 | tests only (`backend/tests/e2e/test_platform_invitation_flow.py` and the files of section 2) |
| 1 | `ST-PLT04-015-IN-02` | P01, E01, P02, E02, S01, S02 | platform-users.spec.ts: invite, unlock, role change, remove journeys |
| 2 | `ST-PLT04-015-IN-01` | all placeholders turn real and green | closes the story's tests |

## 5. The sub-tasks

The test-pack card of this story (the card that closes its tests) is `ST-PLT04-015-IN-01`. The card order below is the LLD order.

### ST-PLT04-015-IN-01 TestPlatformInvitationFlow

| Row | Detail |
|---|---|
| Relative size | Large (many cases for one story) |
| Files | `backend/tests/e2e/test_platform_invitation_flow.py` - New (not in the skeleton) |
| Classes and methods | TestPlatformInvitationFlow.test_invite_complete_active, .test_unlock_same_password, .test_old_link_fails, .test_link_other_account_fails |
| What to do | 1. Write `test_platform_invitation_flow.py` with the test methods `test_invite_complete_active, test_unlock_same_password, test_old_link_fails, test_link_other_account_fails`. Test mailbox stand-in; fixed clock.<br>2. Each method starts as a placeholder from the Given/When/Then of its criterion and turns real as the other cards of story US-PLT04-015 are built.<br>3. Use the shared test kit (fixed clock, test database, role matrix); write nothing to a shared fixture. |
| Depends on | `ST-PLT04-001-BE-11`; `ST-PLT04-002-BE-07`; `ST-PLT04-004-BE-02`; Invitation and set-password of EPIC-LGN-01 (stand-in: invitation_fakes.py) |
| Test first | This card closes the story's tests. Written first, as placeholders from the Given/When/Then of each criterion: P: `TC-PLT04-015-P01`, `TC-PLT04-015-P02` in `backend/tests/e2e/test_platform_invitation_flow.py`; E: `TC-PLT04-015-E01`, `TC-PLT04-015-E02` in `frontend/tests/e2e/platform-users.spec.ts`; S: `TC-PLT04-015-S01`, `TC-PLT04-015-S02` in `backend/tests/e2e/test_platform_invitation_flow.py` (security suite, saves under `test-results/security/`) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 file table (row ST-PLT04-015-IN-01); no separate steps table |
| OWASP | A07, A02 · AC-SEC-PLT-08-07 · tested here (built in ST-PLT04-001-BE-08, ST-PLT04-002-BE-01): Invitation is one-time, unguessable, expires, works only for the invited account (hash stored); A07, A09 · AC-SEC-PLT-08-08 · tested here (built in ST-PLT04-004-BE-02): Unlock leaves password and second factor unchanged, resets the failed count; unlocking a non-locked account has no effect |
| Done when | the tests P01, E01, P02, E02, S01, S02 pass; the security test `TC-PLT04-015-S01` of `AC-SEC-PLT-08-07` passes, and `@owasp A07 AC-SEC-PLT-08-07`, `@owasp A02 AC-SEC-PLT-08-07` are in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT04-015-S02` of `AC-SEC-PLT-08-08` passes, and `@owasp A07 AC-SEC-PLT-08-08`, `@owasp A09 AC-SEC-PLT-08-08` are in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-015-IN-02 invite

| Row | Detail |
|---|---|
| Relative size | Medium (a short list of cases) |
| Files | `frontend/tests/e2e/platform-users.spec.ts` - New (not in the skeleton) |
| Classes and methods | invite, unlock, role change, remove journeys |
| What to do | 1. Write `platform-users.spec.ts`: Playwright.<br>2. Playwright against the running console with the API stand-in; one step per criterion. |
| Depends on | `ST-PLT04-008-FE-07`; `ST-PLT04-009-FE-02`; `ST-PLT04-010-FE-01`; `ST-PLT04-011-FE-01`; `ST-PLT04-012-FE-01`; `ST-PLT04-015-IN-01` |
| Test first | `TC-PLT04-015-P01`, `TC-PLT04-015-E01`, `TC-PLT04-015-P02`, `TC-PLT04-015-E02`, `TC-PLT04-015-S01`, `TC-PLT04-015-S02` (write first from the pack; they fail before the code). Test file: `frontend/tests/e2e/platform-users.spec.test.tsx` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 file table (row ST-PLT04-015-IN-02); no separate steps table |
| Done when | the tests P01, E01, P02, E02, S01, S02 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-PLT04-015-IN-01` | AC-US-PLT04-015-01, AC-US-PLT04-015-02, AC-US-PLT04-015-03, AC-US-PLT04-015-04 | P01, E01, P02, E02, S01, S02 | `backend/tests/e2e/test_platform_invitation_flow.py` | 6.9 Slice I - Test packs (US-PLT04-015, 016, integration) |
| `ST-PLT04-015-IN-02` | AC-US-PLT04-015-01, AC-US-PLT04-015-02, AC-US-PLT04-015-03, AC-US-PLT04-015-04 | P01, E01, P02, E02, S01, S02 | `frontend/tests/e2e/platform-users.spec.ts` | 6.9 Slice I - Test packs (US-PLT04-015, 016, integration) |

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
| 1 | TBD-PLT04-07: Invitation validity 7 days and send-again-cancels (not confirmed for platform users) (from T-D8 assumption). | {blue}Stand-in until it exists: 7 days; fake issuer in tests{/blue} | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft of the sub-tasks from the LLD v0.1 (pass 1) and decision register v0.1 |
