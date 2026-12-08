# Sub-tasks US-LGN01-003 Account is locked after five wrong attempts and unlocked only by an administrator (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed.

## 1. Purpose and status

One card per sub-task id that the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids are fixed by the LLD and are not changed here. Hours are shared out at sprint planning, never here.

| Item | Value |
|---|---|
| Story | US-LGN01-003 Account is locked after five wrong attempts and unlocked only by an administrator (BE) |
| Epic | EPIC-LGN-01 Administrator sign-in and recovery |
| Built from | Story set v0.1 (`stories.json`), LLD EPIC-LGN-01 v0.1 (slice S2), decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where it differs from the LLD) |
| Sub-task count | 10 |
| Criteria | 4 (1 security) |
| Story size (from the story) | High |
| Pseudo-code | Not yet written (pass 2). Each card names the LLD table its steps come from. |
| Version | v0.1, 5 December 2026 |
| Status | Draft for review |

## 2. Acceptance criteria and tests

Test case ids use the form `TC-LGN01-003-<letter><nn>`. Letters for this story: J = Unit test (pytest, beside the code); P = API test (pytest, httpx); S = security test (one per security criterion, in the security suite). Security criteria are counted separately.

| Criterion | Epic criterion | What it says | Test case(s) | Test name or file | Sub-tasks that make it pass |
|---|---|---|---|---|---|
| AC-US-LGN01-003-01 | AC-LGN-01-06 | Given an account with four wrong attempts, when the fifth wrong attempt is made, the account is locked and the reply is the same generic 'The username or password is not right' reply as for a wrong password (status 401, no sign that the account is locked); the account stays locked until an administrator unlocks it (no waiting time), and the owner is told by a mailed recovery notice. | TC-LGN01-003-J01 (J); TC-LGN01-003-P01 (P) | J: unit tests of `FailedAttemptService`, `AccountLockPolicy`; P: `test_fifth_wrong_attempt_locks`, `test_passwords_and_codes_count_together` in `backend/tests/api/test_lock_unlock_api.py` | `ST-LGN01-003-BE-01`, `ST-LGN01-003-BE-02`, `ST-LGN01-003-BE-10` (test pack) |
| AC-US-LGN01-003-02 | AC-LGN-01-07 | Given a locked account, when the owner sends the right password and the right code, sign-in is refused with the same generic 'The username or password is not right' reply as for a wrong password (status 401) and no session is issued. | TC-LGN01-003-J02 (J); TC-LGN01-003-P02 (P) | J: unit tests of `FailedAttemptService`, `AccountLockPolicy`; P: `test_right_pair_refused_while_locked` in `backend/tests/api/test_lock_unlock_api.py` | `ST-LGN01-003-BE-01`, `ST-LGN01-003-BE-02`, `ST-LGN01-003-BE-10` (test pack) |
| AC-US-LGN01-003-03 | AC-LGN-01-08 | Given a locked account, when the named administrator unlocks it through C-LGN01-03, then the owner signs in again with the same password and second factor, and the count of wrong attempts starts again at zero. | TC-LGN01-003-J03 (J); TC-LGN01-003-P03 (P) | J: unit tests of `accounts_router`, `UnlockRequestSchema`, `AccountPresenter`, `UnlockService`; P: `test_unlock_by_named_approver`, `test_second_unlock_no_change`, `test_success_resets_counter` in `backend/tests/api/test_lock_unlock_api.py` | `ST-LGN01-003-BE-04`, `ST-LGN01-003-BE-05`, `ST-LGN01-003-BE-06`, `ST-LGN01-003-BE-07`, `ST-LGN01-003-BE-08`, `ST-LGN01-003-BE-10` (test pack) |
| AC-US-LGN01-003-04 | AC-SEC-LGN-01-01 | Given a user with four wrong attempts (passwords and codes count together), when a fifth is tried, then the account is locked until an administrator unlocks it, a correct password and code are refused while it is locked, and the lock is written to the audit log. | TC-LGN01-003-S01 (S) | `test_ac_sec_lgn_01_01` in `backend/tests/security/test_sign_in_controls.py`; also: `test_passwords_and_codes_count_together` | `ST-LGN01-003-BE-01`, `ST-LGN01-003-BE-02`, `ST-LGN01-003-BE-10` (test pack) |

The test-pack card of this story is `ST-LGN01-003-BE-10`. It is not done last: every other card starts by writing its own tests from it.

## 3. What must exist first

No foundation sub-tasks `ST-LGN01-000-..` are reserved in the LLD (section 6.0 lists no ids). What the cards of this story need that is not built by this story:

| Needs | Owner | Stand-in until it exists |
|---|---|---|
| `AccountLockPolicy` (called, not rebuilt) | EPIC-SEC-01 | Plain fake in `tests/` with the same method names (LLD 6.0) |
| `TenantScopeService` (called, not rebuilt) | EPIC-SEC-01 | Plain fake in `tests/` with the same method names (LLD 6.0) |
| Cards of story US-LGN01-001: `ST-LGN01-001-BE-08` | This epic | Build that story's cards first, or fake the class in tests |
| Cards of story US-LGN01-005: `ST-LGN01-005-BE-02` | This epic | Build that story's cards first, or fake the class in tests |
| Cards of story US-LGN01-006: `ST-LGN01-006-BE-01` | This epic | Build that story's cards first, or fake the class in tests |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 0 | `ST-LGN01-003-BE-10` | All cases of section 2, as failing tests (S cases as placeholders) | Closes last; written first |
| 1 | `ST-LGN01-003-BE-08` | Unit test of the card; TC-LGN01-003-J03 | forbidden_unlock_exception.py |
| 2 | `ST-LGN01-003-BE-02` | Unit test of the card; TC-LGN01-003-J01, TC-LGN01-003-J02, TC-LGN01-003-S01 | AccountLockPolicy.limit_reached ... |
| 3 | `ST-LGN01-003-BE-03` | Unit test of the card (supporting, no case id) | ApproverRulePolicy.may_manage ... |
| 4 | `ST-LGN01-003-BE-05` | Unit test of the card; TC-LGN01-003-J03 | UnlockRequestSchema.validate_user_id ... |
| 5 | `ST-LGN01-003-BE-01` | Unit test of the card; TC-LGN01-003-J01, TC-LGN01-003-J02, TC-LGN01-003-S01 | FailedAttemptService.register_failure ... |
| 6 | `ST-LGN01-003-BE-07` | Unit test of the card; TC-LGN01-003-J03 | UnlockService.unlock ... |
| 7 | `ST-LGN01-003-BE-09` | Unit test of the card (supporting, no case id) | TenantScopeService.resolve_tenant |
| 8 | `ST-LGN01-003-BE-06` | Unit test of the card; TC-LGN01-003-J03 | AccountPresenter.present_state |
| 9 | `ST-LGN01-003-BE-04` | Unit test of the card; TC-LGN01-003-J03 | accounts_router.unlock_account |

## 5. The sub-tasks

Each card has the rows: Relative size, Files, Classes and methods, What to do, Depends on, Test first, Pseudo-code, OWASP (only where the LLD control table gives the card a control), Done when, Prevention checks. Cards follow the LLD order.

### ST-LGN01-003-BE-01 FailedAttemptService.register_failure ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/failed_attempt_service.py` : New |
| Classes and methods | FailedAttemptService: register_failure, register_success (counter and lock in one write; returns attempts left) |
| What to do | Write the service method(s) named, following the steps below. Call the repositories, policies and platform classes listed under 'Depends on'; keep each method under 30 lines and the class under 250.<br>Steps (LLD S2, 'Steps: FailedAttemptService.register_failure and UnlockService.unlock (US-LGN01-003)'), all of them:<br>1. On a wrong password or a wrong code add one to the counter in the same write that records the attempt (control step for AC-SEC-LGN-01-01).<br>2. If the count reaches the limit read from settings, set the state locked and write the audit entry.<br>3. On every sign-in and code call check the state first; a locked account gets the same generic invalid-credentials reply as a wrong password (same body, status and timing path), even with the right values; the lock is audited, an alert is raised and a recovery notice is mailed to the registered address.<br>7. A successful sign-in sets the counter to zero.<br>Rules from the LLD: counter and lock in one write; returns attempts left. |
| Depends on | ST-LGN01-001-BE-08 (AdminUserRepository); ST-LGN01-005-BE-02 (AuthSettingsService); ST-LGN01-003-BE-02 (Reuse AccountLockPolicy (EPIC-SEC-01)); ST-LGN01-006-BE-01 (AuthAuditService); ST-LGN01-003-BE-08 (forbidden_unlock_exception.py); platform: Reuse AccountLockPolicy (EPIC-SEC-01) |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/services/test_failed_attempt_service.py` (G7); test cases it helps pass: TC-LGN01-003-J01, TC-LGN01-003-P01, TC-LGN01-003-J02, TC-LGN01-003-P02, TC-LGN01-003-S01; the API or journey cases are in the test-pack card ST-LGN01-003-BE-10. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, table 'Steps: FailedAttemptService.register_failure and UnlockService.unlock (US-LGN01-003)' |
| OWASP | A07 · AC-SEC-LGN-01-01 · The fifth wrong attempt locks the account until an administrator unlocks it; passwords and codes count together; the right values are refused while locked; the lock is audited |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-003-S01 of `AC-SEC-LGN-01-01` passes, and `@owasp A07 AC-SEC-LGN-01-01` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: counter and locked state are one write; test_rollback_counter_and_state makes the second write fail and shows the counter is undone (TC-LGN01-003-J01 and P01). Not applicable: date rule, path identifier, form. |

### ST-LGN01-003-BE-02 AccountLockPolicy.limit_reached ...

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/policies/account_lock_policy.py` : Reuse (EPIC-SEC-01) - call and test |
| Classes and methods | AccountLockPolicy: limit_reached, is_locked (limit read from AuthSettingsService; no timed release) |
| What to do | Do not rebuild `AccountLockPolicy`. Call the EPIC-SEC-01 class from the flow and write the test that proves the behaviour this story needs from it. Until it exists, use the plain fake in `tests/` with the same method names (LLD 6.0); the flow code does not change when the real class arrives.<br>Your part of the steps (LLD S2, 'Steps: FailedAttemptService.register_failure and UnlockService.unlock (US-LGN01-003)'):<br>2. If the count reaches the limit read from settings, set the state locked and write the audit entry.<br>3. On every sign-in and code call check the state first; a locked account gets the same generic invalid-credentials reply as a wrong password (same body, status and timing path), even with the right values; the lock is audited, an alert is raised and a recovery notice is mailed to the registered address.<br>Rules from the LLD: limit read from AuthSettingsService; no timed release. |
| Depends on | No other card of this epic; Reuse AccountLockPolicy (EPIC-SEC-01), or its fake in tests/ until it exists |
| Test first | Write first: the call test in `backend/libs/accounts/policies/test_account_lock_policy.py` (a test of the behaviour this story needs from the platform class); test cases it helps pass: TC-LGN01-003-J01, TC-LGN01-003-P01, TC-LGN01-003-J02, TC-LGN01-003-P02, TC-LGN01-003-S01; the API or journey cases are in the test-pack card ST-LGN01-003-BE-10. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, table 'Steps: FailedAttemptService.register_failure and UnlockService.unlock (US-LGN01-003)' |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-003-BE-03 ApproverRulePolicy.may_manage ...

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/policies/approver_rule_policy.py` : New |
| Classes and methods | ApproverRulePolicy: may_manage, approver_kind_for (rule L-D3 as data: same-tenant Administrator for tenant users, Super Administrator for tenant Administrators, another Super Administrator for platform users) |
| What to do | Write the policy method(s) named as small pure functions over the inputs given; no database call.<br>Your part of the steps (LLD S2, 'Steps: FailedAttemptService.register_failure and UnlockService.unlock (US-LGN01-003)'):<br>5. Check the caller against rule L-D3; refuse and log otherwise (control step for AC-SEC-LGN-01-10).<br>Rules from the LLD: rule L-D3 as data: same-tenant Administrator for tenant users, Super Administrator for tenant Administrators, another Super Administrator for platform users. |
| Depends on | No other card of this epic; platform: Reuse RolePermissionPolicy (EPIC-SEC-01) |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/policies/test_approver_rule_policy.py` (G7). Supporting test, no case id of its own: it carries the story and the first criterion (AC-US-LGN01-003-01). The full cases are in the test-pack card ST-LGN01-003-BE-10. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, table 'Steps: FailedAttemptService.register_failure and UnlockService.unlock (US-LGN01-003)' |
| OWASP | A01 · AC-SEC-LGN-01-10 · The same rule decides who may unlock an account; a caller of another tenant, View-only Support and a Tenant Viewer get 403 and an audit entry |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test of `AC-SEC-LGN-01-10` (test_ac_sec_lgn_01_10) passes, and `@owasp A01 AC-SEC-LGN-01-10` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-003-BE-04 accounts_router.unlock_account

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/routers/accounts/accounts_router.py` : Extend (skeleton exists, no route yet) |
| Classes and methods | accounts_router: unlock_account (`router = APIRouter(prefix="/accounts")` is already there) |
| What to do | Add the route function(s) named in 'Classes and methods'. Keep each one thin: the guard or rate limit, the request schema, one service call, the presenter. No business rule, no repository call and no database tool in the router.<br>Rules from the LLD: `router = APIRouter(prefix="/accounts")` is already there. |
| Depends on | ST-LGN01-003-BE-01 (FailedAttemptService); ST-LGN01-003-BE-05 (UnlockRequestSchema); ST-LGN01-003-BE-06 (AccountPresenter); ST-LGN01-003-BE-07 (UnlockService); ST-LGN01-003-BE-09 (Reuse TenantScopeService (EPIC-SEC-01)) |
| Test first | Write first: unit test beside the code: `backend/apps/admin_api/routers/accounts/test_accounts_router.py` (G7); test cases it helps pass: TC-LGN01-003-J03, TC-LGN01-003-P03; the API or journey cases are in the test-pack card ST-LGN01-003-BE-10. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, file table row ST-LGN01-003-BE-04 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Identifiers in the path: user_id is a UUID, refused by the shared identifier pipe when malformed; the route is added to the hostile-input sweep and to the company-scope manifest (test_unlock_by_other_tenant_403). Not applicable: rollback, date rule, form. |

### ST-LGN01-003-BE-05 UnlockRequestSchema.validate_user_id ...

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/accounts/unlock_request_schema.py` : New |
| Classes and methods | UnlockRequestSchema: validate_user_id, validate_reason (reason 5 to 500, optional (Suggested)) |
| What to do | Write the request schema with the validators named. Check type, length and format; the refusal names the field and uses the standard error. Markup and quote characters stay plain text. One schema per file.<br>Rules from the LLD: reason 5 to 500, optional (Suggested). |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/apps/admin_api/schemas/accounts/test_unlock_request_schema.py` (G7); test cases it helps pass: TC-LGN01-003-J03, TC-LGN01-003-P03; the API or journey cases are in the test-pack card ST-LGN01-003-BE-10. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, file table row ST-LGN01-003-BE-05 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Identifiers in the path: validate_user_id uses the shared identifier pipe (EPIC-SEC-01), UUID format only. Not applicable: rollback, date rule, form. |

### ST-LGN01-003-BE-06 AccountPresenter.present_state

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/presenters/accounts/account_presenter.py` : New |
| Classes and methods | AccountPresenter: present_state |
| What to do | Write the presenter method(s) named. They shape the answer only; no rule and no database call. Never put a password, a code, a link value or a secret in a body. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/apps/admin_api/presenters/accounts/test_account_presenter.py` (G7); test cases it helps pass: TC-LGN01-003-J03, TC-LGN01-003-P03; the API or journey cases are in the test-pack card ST-LGN01-003-BE-10. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, file table row ST-LGN01-003-BE-06 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-003-BE-07 UnlockService.unlock ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/unlock_service.py` : New |
| Classes and methods | UnlockService: unlock, load_target (a repeat call changes nothing) |
| What to do | Write the service method(s) named, following the steps below. Call the repositories, policies and platform classes listed under 'Depends on'; keep each method under 30 lines and the class under 250.<br>Steps (LLD S2, 'Steps: FailedAttemptService.register_failure and UnlockService.unlock (US-LGN01-003)'), all of them:<br>4. Unlock: load the target inside the caller's tenant scope; unknown or other-tenant is 404.<br>5. Check the caller against rule L-D3; refuse and log otherwise (control step for AC-SEC-LGN-01-10).<br>6. Set the state active and the counter to zero in one write; write the audit entry; a repeat call changes nothing.<br>Rules from the LLD: a repeat call changes nothing. |
| Depends on | ST-LGN01-003-BE-09 (Reuse TenantScopeService (EPIC-SEC-01)); ST-LGN01-003-BE-03 (ApproverRulePolicy); ST-LGN01-001-BE-08 (AdminUserRepository); ST-LGN01-006-BE-01 (AuthAuditService); ST-LGN01-003-BE-08 (forbidden_unlock_exception.py) |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/services/test_unlock_service.py` (G7); test cases it helps pass: TC-LGN01-003-J03, TC-LGN01-003-P03; the API or journey cases are in the test-pack card ST-LGN01-003-BE-10. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, table 'Steps: FailedAttemptService.register_failure and UnlockService.unlock (US-LGN01-003)' |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: state and counter reset in one write; test_rollback_counter_and_state. Identifiers in the path: user_id is a UUID, checked by the shared identifier pipe; the route is added to the hostile-input sweep and to the company-scope manifest. Not applicable: date rule, form. |

### ST-LGN01-003-BE-08 forbidden_unlock_exception.py

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/errors/forbidden_unlock_exception.py` : New |
| Classes and methods | ForbiddenUnlockException (403; refusal is audited) |
| What to do | Write the exception class named, carrying its HTTP status and reason code. It holds one plain message and no internal detail.<br>Rules from the LLD: 403; refusal is audited. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/errors/test_forbidden_unlock_exception.py` (G7); test cases it helps pass: TC-LGN01-003-J03, TC-LGN01-003-P03; the API or journey cases are in the test-pack card ST-LGN01-003-BE-10. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, file table row ST-LGN01-003-BE-08 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-003-BE-09 TenantScopeService.resolve_tenant

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/access/services/tenant_scope_service.py` : Reuse (EPIC-SEC-01) - call and test |
| Classes and methods | TenantScopeService: resolve_tenant (tenant of the caller from the session only) |
| What to do | Do not rebuild `TenantScopeService`. Call the EPIC-SEC-01 class from the flow and write the test that proves the behaviour this story needs from it. Until it exists, use the plain fake in `tests/` with the same method names (LLD 6.0); the flow code does not change when the real class arrives.<br>Your part of the steps (LLD S2, 'Steps: FailedAttemptService.register_failure and UnlockService.unlock (US-LGN01-003)'):<br>4. Unlock: load the target inside the caller's tenant scope; unknown or other-tenant is 404.<br>Rules from the LLD: tenant of the caller from the session only. |
| Depends on | ST-LGN01-003-BE-08 (forbidden_unlock_exception.py); Reuse TenantScopeService (EPIC-SEC-01), or its fake in tests/ until it exists; platform: Reuse TenantScopeService (EPIC-SEC-01) |
| Test first | Write first: the call test in `backend/libs/access/services/test_tenant_scope_service.py` (a test of the behaviour this story needs from the platform class). Supporting test, no case id of its own: it carries the story and the first criterion (AC-US-LGN01-003-01). The full cases are in the test-pack card ST-LGN01-003-BE-10. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, table 'Steps: FailedAttemptService.register_failure and UnlockService.unlock (US-LGN01-003)' |
| OWASP | A01 · AC-SEC-LGN-01-10 · The tenant of an account or request comes from the session of the caller, not from the path or body; another tenant's id gives 404 |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test of `AC-SEC-LGN-01-10` (test_ac_sec_lgn_01_10) passes, and `@owasp A01 AC-SEC-LGN-01-10` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-003-BE-10 test_lock_unlock_api.py

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/api/test_lock_unlock_api.py` : New |
| Classes and methods | test_fifth_wrong_attempt_locks, test_passwords_and_codes_count_together, test_right_pair_refused_while_locked, test_unlock_by_named_approver, test_unlock_by_other_tenant_403, test_support_and_viewer_403, test_second_unlock_no_change, test_success_resets_counter, test_rollback_counter_and_state |
| What to do | This is the test-pack card of the story (it closes the story's tests). Write every case below first, each from the Given / When / Then of its criterion (section 2), as a failing test; the case turns green as the other cards of the story are built.<br>Cases named in the LLD: `test_fifth_wrong_attempt_locks`; `test_passwords_and_codes_count_together`; `test_right_pair_refused_while_locked` (a locked-account attempt gives exactly the wrong-password response: same body, status and timing path); `test_unlock_by_named_approver`; `test_unlock_by_other_tenant_403`; `test_support_and_viewer_403`; `test_second_unlock_no_change`; `test_success_resets_counter`; `test_rollback_counter_and_state`.<br>Security tests: S01 (`test_ac_sec_lgn_01_01`). Each is written first as a placeholder from the criterion's Given / When / Then, runs in the security suite and saves under `.../test-results/security/`. |
| Depends on | No other card of this epic |
| Test first | All cases of the story, in file `backend/tests/api/test_lock_unlock_api.py`: TC-LGN01-003-J01, TC-LGN01-003-P01, TC-LGN01-003-J02, TC-LGN01-003-P02, TC-LGN01-003-J03, TC-LGN01-003-P03, TC-LGN01-003-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, file table row ST-LGN01-003-BE-10 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-LGN01-003-BE-01` | AC-LGN-01-06, AC-LGN-01-07, AC-SEC-LGN-01-01 | TC-LGN01-003-J01, TC-LGN01-003-J02, TC-LGN01-003-S01 | `backend/libs/accounts/services/failed_attempt_service.py` | LLD S2 |
| `ST-LGN01-003-BE-02` | AC-LGN-01-06, AC-LGN-01-07, AC-SEC-LGN-01-01 | TC-LGN01-003-J01, TC-LGN01-003-J02, TC-LGN01-003-S01 | `backend/libs/accounts/policies/account_lock_policy.py` | LLD S2 |
| `ST-LGN01-003-BE-03` | supports AC-LGN-01-06 | supporting | `backend/libs/accounts/policies/approver_rule_policy.py` | LLD S2 |
| `ST-LGN01-003-BE-04` | AC-LGN-01-08 | TC-LGN01-003-J03 | `backend/apps/admin_api/routers/accounts/accounts_router.py` | LLD S2 |
| `ST-LGN01-003-BE-05` | AC-LGN-01-08 | TC-LGN01-003-J03 | `backend/apps/admin_api/schemas/accounts/unlock_request_schema.py` | LLD S2 |
| `ST-LGN01-003-BE-06` | AC-LGN-01-08 | TC-LGN01-003-J03 | `backend/apps/admin_api/presenters/accounts/account_presenter.py` | LLD S2 |
| `ST-LGN01-003-BE-07` | AC-LGN-01-08 | TC-LGN01-003-J03 | `backend/libs/accounts/services/unlock_service.py` | LLD S2 |
| `ST-LGN01-003-BE-08` | AC-LGN-01-08 | TC-LGN01-003-J03 | `backend/libs/accounts/errors/forbidden_unlock_exception.py` | LLD S2 |
| `ST-LGN01-003-BE-09` | supports AC-LGN-01-06 | supporting | `backend/libs/access/services/tenant_scope_service.py` | LLD S2 |
| `ST-LGN01-003-BE-10` | all | all | `backend/tests/api/test_lock_unlock_api.py` | LLD S2 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2). Until it exists, build from the 'What to do' steps of the card.
- Test first: write the tests of the card before the code; the test-pack card holds the cases of the story.
- Update the LLD with the code: if the build differs, change the LLD file table and tell the owner.
- Status values in the class block: pseudo, then elaborated, then built. A card with an OWASP row is not marked built until its security test passes and `@owasp` is in the class block.
- No secrets in logs: a password, a code, a link value or a secret never reaches a log line, an address, a body or an audit entry.
- Reuse the EPIC-SEC-01 classes; do not copy them. Where the decision register (DR-nn) and the LLD differ, the register applies.
- Limits: no file over 250 lines, no method over 30 lines.

## 8. Open points

| # | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | TBD-LGN01-08: Recovery when the only Super Administrator is locked | {blue}`UnlockSuperAdminCommand` Suggested; who may run it open{/blue} | Open |
| 2 | DR-15: the only Platform Super Administrator is unlocked by the host-run UnlockAccountCommand (ST-LGN01-014-BE-03). | {blue}Chain test 022 covers it only when that card is built{/blue} | Open |
| 3 | DR-15 same-message rule against the Locked page (see story 001). | {blue}Decided 5 Dec 2026: DR-15 stands (same message). Stories 003 and 017, AC-LGN-01-06/07/09, the LLD and the HF page (state account-locked, now the recovery notice) are amended; the cards follow DR-15.{/blue} | Decided 5 Dec 2026 |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-task cards (pass 1; pseudo-code not yet written) | Deepmindz |
