# Sub-tasks US-SEC01-004 Access control: a role change applies at once and is audited - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-SEC01-004 Access control: a role change applies at once and is audited (BE) |
| Epic | EPIC-SEC-01 Security baseline |
| Built from | `LLD-EPIC-SEC-01-security-baseline-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 2 (004-BE-01, 004-BE-02) |
| Cards changed by the register | 1 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a Platform Super Admin I want a role or permission change to apply to the user's next request and to appear in the audit log so that rights are never stale.

## 2. Acceptance criteria and tests

Test case ids: `TC-SEC01-004-<letter><nn>`. S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-SEC01-004-01 | AC-SEC-PLT-04 (security) | Given a role or permission change, when the user makes their next request, then the new rights apply, and the change is in the audit log with who, what and when. | TC-SEC01-004-S01 | `TC-SEC01-004-S01`: `backend/tests/security/test_role_change.py` (ST-SEC01-004-BE-02): `test_new_rights_apply_on_next_request`, `test_role_change_is_in_audit_log` | ST-SEC01-004-BE-01, ST-SEC01-004-BE-02 (also ST-SEC01-018-BE-03) |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| ST-SEC01-003-BE-01 | US-SEC01-003 - RoleCode, PermissionCode | ST-SEC01-004-BE-01 |
| ST-SEC01-003-BE-02 | US-SEC01-003 - RolePermissionPolicy | ST-SEC01-004-BE-01 |
| ST-SEC01-010-BE-03 | US-SEC01-010 - UnitOfWorkService, FailAtStepFake | ST-SEC01-004-BE-01 |
| ST-SEC01-014-BE-02 | US-SEC01-014 - AdminUserModel, UserRepository | ST-SEC01-004-BE-01 |
| ST-SEC01-018-BE-03 | US-SEC01-018 - AuditService | ST-SEC01-004-BE-01 |
| ST-SEC01-028-IN-01 | US-SEC01-028 - SecurityTestKit | ST-SEC01-004-BE-02 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-SEC01-004-BE-02: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-SEC01-004-BE-02 | TC-SEC01-004-S01 (all cases of the story, as placeholders) | `backend/tests/security/test_role_change.py` |
| 2 | ST-SEC01-004-BE-01 | TC-SEC01-004-S01; unit file `test_user_service.py` | UserService |

## 5. The sub-tasks

### ST-SEC01-004-BE-01 - UserService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/user_service.py` - New (class owned by EPIC-LGN-01, DR-05)<br>`backend/libs/accounts/services/test_user_service.py` - New (unit test beside the class) |
| Classes and methods | **UserService**: `change_role(actor, user_id, new_role)`, `unlock_account(actor, user_id)`, `create_user(actor, data)` |
| What to do | 1. Write the unit test file `backend/libs/accounts/services/test_user_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/accounts/services/user_service.py`.<br>3. Build what the LLD names: UserService: `change_role(actor, user_id, new_role)`, `unlock_account(actor, user_id)`, `create_user(actor, data)`.<br>4. Steps of `UserService.change_role` (LLD 6.1): 1. Check the target role is a `RoleCode` and the actor may set it (a tenant admin cannot set a platform role) 2. Save the role in one unit of work 3. **Write the audit entry with old role, new role, who, when**; the next request reads the new role<br>5. **Register DR-05:** Per DR-05 the flow class and its repository are owned by EPIC-LGN-01. This card builds the security rule methods and the tests named here in the file EPIC-LGN-01 creates; it does not build a second class (DR-01).<br>6. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-003-BE-01 (RoleCode) - story 003<br>ST-SEC01-003-BE-02 (RolePermissionPolicy) - story 003<br>ST-SEC01-010-BE-03 (UnitOfWorkService) - story 010<br>ST-SEC01-014-BE-02 (UserRepository) - story 014<br>ST-SEC01-018-BE-03 (AuditService) - story 018 |
| Test first | Unit test beside the class: `backend/libs/accounts/services/test_user_service.py` (supporting, no TC id; carries US-SEC01-004 and the criterion).<br>`TC-SEC01-004-S01` (AC-SEC-PLT-04) in `backend/tests/security/test_role_change.py` (card ST-SEC01-004-BE-02) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table (`UserService.change_role`) |
| OWASP | A01 · AC-SEC-PLT-04 · Role change applies on the next request (role read every request) (UserService.change_role) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-04` passes, and `@owasp A01 AC-SEC-PLT-04` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Rollback test: {blue}a case that makes the second write fail and shows the first is undone{/blue} (supporting; runs in `TestRollback` where the story has one) |


### ST-SEC01-004-BE-02 - TestRoleChange

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_role_change.py` - New |
| Classes and methods | **TestRoleChange**: `test_new_rights_apply_on_next_request`, `test_role_change_is_in_audit_log` |
| What to do | 1. Create `backend/tests/security/test_role_change.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | ST-SEC01-028-IN-01 (SecurityTestKit) - story 028 |
| Test first | This card holds the tests; write them first.<br>`TC-SEC01-004-S01` (AC-SEC-PLT-04): `test_new_rights_apply_on_next_request`, `test_role_change_is_in_audit_log`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-004-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-SEC01-004-BE-01 | AC-SEC01-004-01 | TC-SEC01-004-S01 | `backend/libs/accounts/services/user_service.py` | EPIC-SEC-01 LLD 6.1 |
| ST-SEC01-004-BE-02 | AC-SEC01-004-01 | TC-SEC01-004-S01 | `backend/tests/security/test_role_change.py` | EPIC-SEC-01 LLD 6.1 |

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
| 1 | ST-SEC01-004-BE-01: register DR-05 applied. LLD says: UserService is built by EPIC-SEC-01. | {blue}Written as the register says: Per DR-05 the flow class and its repository are owned by EPIC-LGN-01. This card builds the security rule methods and the tests named here in the file EPIC-LGN-01 creates; it does not build a second class (DR-01).{/blue} | Register DR-05 (decided) |
| 2 | LLD point 6: Role read or cached per request | {blue}Read from the database on every request, no cache{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
