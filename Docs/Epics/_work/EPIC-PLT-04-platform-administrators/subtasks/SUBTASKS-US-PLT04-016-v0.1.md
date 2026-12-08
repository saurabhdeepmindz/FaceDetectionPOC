# Sub-tasks US-PLT04-016 Test pack: platform user routes, last Super Administrator and ended sessions

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026

## 1. Purpose and status

This document turns story US-PLT04-016 into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD comes later), so each card points to the LLD steps table of its method.

| Item | Value |
|---|---|
| Story | US-PLT04-016 Test pack: platform user routes, last Super Administrator and ended sessions (INT) |
| Epic | EPIC-PLT-04 Platform administrators |
| Goal | As a Security reviewer, I want a repeatable test set for the platform user routes, so that role rules, the last-Super-Administrator rule and session ending are proven. |
| Built from | `LLD-EPIC-PLT-04-platform-administrators-v0.1.md` (sections 6, 7a, 8, 10); `stories.json` US-PLT04-016; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22); skeleton `source-code` (path check only) |
| Contracts | owns: none; uses: none |
| Sub-tasks | 1 cards (016-IN-01) |
| Security criteria | 5 of 6 |
| Version | v0.1, 5 December 2026, draft for review. Blue text is Suggested - to confirm. |

## 2. Acceptance criteria and tests

The full test case id is `TC-PLT04-016-<letter><nn>`. J and P (or J and E, or P and E) count the non-security criteria in order; S counts the security criteria separately.

| Criterion | Epic criterion | Meaning | API test P (pytest) | End-to-end E | Security test S | Made to pass by |
|---|---|---|---|---|---|---|
| AC-US-PLT04-016-01 | AC-PLT-08-09 | Given the last active Super Administrator, when someone tries to remove them or change their role to View-only Support, then the change is refused and the role goes back. | `TC-PLT04-016-P01` | `TC-PLT04-016-E01` | - | `ST-PLT04-016-IN-01` |
| AC-US-PLT04-016-02 | AC-SEC-PLT-08-01 | Given a user who is not a Platform Super Administrator (View-only Support, tenant administrator, tenant viewer, or no session), when they call add, send again, unlock, change role or remove directly on the API, then the server refuses with the standard error and writes an audit entry. | - | - | `TC-PLT04-016-S01` | `ST-PLT04-016-IN-01` |
| AC-US-PLT04-016-03 | AC-SEC-PLT-08-02 | Given a role change or a removal, when it is saved, then the user's very next request gets the new rights and a removed user's sessions and refresh values stop working at once. | - | - | `TC-PLT04-016-S02` | `ST-PLT04-016-IN-01` |
| AC-US-PLT04-016-04 | AC-SEC-PLT-08-03 | Given two Super Administrators who each demote or remove the other at the same moment, when both requests arrive, then at least one active Super Administrator remains and the other request is refused. | - | - | `TC-PLT04-016-S03` | `ST-PLT04-016-IN-01` |
| AC-US-PLT04-016-05 | AC-SEC-PLT-08-04 | Given a request that sets a role other than the two listed, or a role for a different user than the one named, when it is sent, then it is refused; a user cannot raise their own role. | - | - | `TC-PLT04-016-S04` | `ST-PLT04-016-IN-01` |
| AC-US-PLT04-016-06 | AC-SEC-PLT-08-12 | Given an error inside the role or last-Super-Administrator check, when a change is requested, then it is refused with the standard error, never allowed. | - | - | `TC-PLT04-016-S05` | `ST-PLT04-016-IN-01` |

Where the tests live (file names marked Suggested are not in the LLD):

| Letter | File | Note |
|---|---|---|
| P | `backend/tests/security/test_platform_user_routes.py` | |
| E | `backend/tests/e2e/test_platform_user_routes_journey.py` | Suggested name (not in the LLD). |
| S | `backend/tests/security/test_platform_user_routes.py` | |

## 3. What must exist first

Sub-tasks of other stories of this epic that these cards use (build them first, or use the stand-in named on the card):

| Sub-task | What | Needed by |
|---|---|---|
| `ST-PLT04-001-BE-11` | `backend/apps/admin_api/routers/accounts/platform_users_router.py` (platform_users_router) | `ST-PLT04-016-IN-01` |
| `ST-PLT04-005-BE-04` | `backend/libs/accounts/services/platform_user_role_service.py` (PlatformUserRoleService) | `ST-PLT04-016-IN-01` |
| `ST-PLT04-007-BE-02` | `backend/libs/audit/services/platform_audit_recorder.py` (PlatformAuditRecorder) | `ST-PLT04-016-IN-01` |

The test database, the fixed clock and the security test kit of EPIC-SEC-01 must be available before the first test is run.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 0 | `ST-PLT04-016-IN-01` | every test case of this story as a placeholder: P01, E01, S01, S02, S03, S04, S05 | tests only (`backend/tests/security/test_platform_user_routes.py` and the files of section 2) |
| 1 | `ST-PLT04-016-IN-01` | all placeholders turn real and green | closes the story's tests |

## 5. The sub-tasks

The test-pack card of this story (the card that closes its tests) is `ST-PLT04-016-IN-01`. The card order below is the LLD order.

### ST-PLT04-016-IN-01 TestPlatformUserRoutes

| Row | Detail |
|---|---|
| Relative size | Large (many cases for one story) |
| Files | `backend/tests/security/test_platform_user_routes.py` - New (not in the skeleton) |
| Classes and methods | TestPlatformUserRoutes.test_non_super_admin_refused_and_audited, .test_concurrent_demotion_keeps_one, .test_rule_error_refuses, .test_removed_session_refused, .test_role_input_refused |
| What to do | 1. Write `test_platform_user_routes.py` with the test methods `test_non_super_admin_refused_and_audited, test_concurrent_demotion_keeps_one, test_rule_error_refuses, test_removed_session_refused, test_role_input_refused`. Role matrix of callers.<br>2. Each method starts as a placeholder from the Given/When/Then of its criterion and turns real as the other cards of story US-PLT04-016 are built.<br>3. Use the shared test kit (fixed clock, test database, role matrix); write nothing to a shared fixture. |
| Depends on | `ST-PLT04-001-BE-11`; `ST-PLT04-005-BE-04`; `ST-PLT04-007-BE-02` |
| Test first | This card closes the story's tests. Written first, as placeholders from the Given/When/Then of each criterion: P: `TC-PLT04-016-P01` in `backend/tests/security/test_platform_user_routes.py`; E: `TC-PLT04-016-E01` in `backend/tests/e2e/test_platform_user_routes_journey.py`; S: `TC-PLT04-016-S01`, `TC-PLT04-016-S02`, `TC-PLT04-016-S03`, `TC-PLT04-016-S04`, `TC-PLT04-016-S05` in `backend/tests/security/test_platform_user_routes.py` (security suite, saves under `test-results/security/`) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 file table (row ST-PLT04-016-IN-01); no separate steps table |
| OWASP | A01, A09 · AC-SEC-PLT-08-01 · tested here (built in ST-PLT04-001-BE-11): Only a Super Administrator may add, resend, unlock, change role or remove; Support, tenant roles and no session are refused; tenant credentials never reach the platform routes; A01, A07, A09 · AC-SEC-PLT-08-02 · tested here (built in ST-PLT04-005-BE-04, ST-PLT04-007-BE-02): A role change applies from the very next request; the role is read from the store every time; A04, A01 · AC-SEC-PLT-08-03 · tested here (built in ST-PLT04-005-BE-02, ST-PLT04-005-BE-04): Two Super Administrators demoting or removing each other at once: rows locked, one active always remains; A01 · AC-SEC-PLT-08-04 · tested here (built in ST-PLT04-005-BE-03): Role limited to the two values; the role body is for the user named in the path; nobody raises their own role; A04 · AC-SEC-PLT-08-12 · tested here (built in ST-PLT04-005-BE-02): An error inside the role or last-Super-Administrator check refuses the change (never allows) |
| Done when | the tests P01, E01, S01, S02, S03, S04, S05 pass; the security test `TC-PLT04-016-S01` of `AC-SEC-PLT-08-01` passes, and `@owasp A01 AC-SEC-PLT-08-01`, `@owasp A09 AC-SEC-PLT-08-01` are in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT04-016-S02` of `AC-SEC-PLT-08-02` passes, and `@owasp A01 AC-SEC-PLT-08-02`, `@owasp A07 AC-SEC-PLT-08-02`, `@owasp A09 AC-SEC-PLT-08-02` are in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT04-016-S03` of `AC-SEC-PLT-08-03` passes, and `@owasp A04 AC-SEC-PLT-08-03`, `@owasp A01 AC-SEC-PLT-08-03` are in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT04-016-S04` of `AC-SEC-PLT-08-04` passes, and `@owasp A01 AC-SEC-PLT-08-04` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT04-016-S05` of `AC-SEC-PLT-08-12` passes, and `@owasp A04 AC-SEC-PLT-08-12` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-PLT04-016-IN-01` | AC-US-PLT04-016-01, AC-US-PLT04-016-02, AC-US-PLT04-016-03, AC-US-PLT04-016-04, AC-US-PLT04-016-05, AC-US-PLT04-016-06 | P01, E01, S01, S02, S03, S04, S05 | `backend/tests/security/test_platform_user_routes.py` | 6.9 Slice I - Test packs (US-PLT04-015, 016, integration) |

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
| 1 | The decision register DR-19 asks API-only epics for pytest journeys with httpx; this pack mixes API and security cases. | {blue}Keep all in `backend/tests/security`; the P case runs there too.{/blue} | - |
| 2 | The LLD names no file for the E cases of this story; they are written as a pytest journey with httpx (DR-19). | {blue}`backend/tests/e2e/test_platform_user_routes_journey.py`{/blue} | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft of the sub-tasks from the LLD v0.1 (pass 1) and decision register v0.1 |
