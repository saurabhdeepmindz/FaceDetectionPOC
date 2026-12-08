# Sub-tasks US-LGN01-006 Sign-in, lock, reset and registration events are recorded and failed sign-ins raise an alert (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed.

## 1. Purpose and status

One card per sub-task id that the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids are fixed by the LLD and are not changed here. Hours are shared out at sprint planning, never here.

| Item | Value |
|---|---|
| Story | US-LGN01-006 Sign-in, lock, reset and registration events are recorded and failed sign-ins raise an alert (BE) |
| Epic | EPIC-LGN-01 Administrator sign-in and recovery |
| Built from | Story set v0.1 (`stories.json`), LLD EPIC-LGN-01 v0.1 (slice S6), decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where it differs from the LLD) |
| Sub-task count | 7 |
| Criteria | 2 (2 security) |
| Story size (from the story) | Medium |
| Pseudo-code | Not yet written (pass 2). Each card names the LLD table its steps come from. |
| Version | v0.1, 5 December 2026 |
| Status | Draft for review |

## 2. Acceptance criteria and tests

Test case ids use the form `TC-LGN01-006-<letter><nn>`. Letters for this story: J = Unit test (pytest, beside the code); P = API test (pytest, httpx); S = security test (one per security criterion, in the security suite). Security criteria are counted separately.

| Criterion | Epic criterion | What it says | Test case(s) | Test name or file | Sub-tasks that make it pass |
|---|---|---|---|---|---|
| AC-US-LGN01-006-01 | AC-SEC-LGN-01-16 | Given a sign-in success or failure, a lock, an unlock, a reset request, an approval, a password set or a second-factor registration, when it happens, then an entry with who, what, when and result is written; the entry never holds a password or code; a past entry cannot be changed unseen. | TC-LGN01-006-S01 (S) | `test_ac_sec_lgn_01_16` in `backend/tests/security/test_auth_audit.py` | `ST-LGN01-006-BE-01`, `ST-LGN01-006-BE-02`, `ST-LGN01-006-BE-03`, `ST-LGN01-006-BE-04`, `ST-LGN01-006-BE-07` (test pack) |
| {blue}AC-US-LGN01-006-02{/blue} | AC-SEC-LGN-01-17 | {blue}Given failed sign-ins above a threshold in a short time, when it is passed, then an alert goes to the named operations owner. The threshold is a suggestion.{/blue} | TC-LGN01-006-S02 (S) | `test_ac_sec_lgn_01_17` in `backend/tests/security/test_auth_audit.py` | `ST-LGN01-006-BE-02`, `ST-LGN01-006-BE-05`, `ST-LGN01-006-BE-06`, `ST-LGN01-006-BE-07` (test pack) |

This story has no non-security criterion, so there are no J, P or E cases; the S case of each criterion is the test.

The test-pack card of this story is `ST-LGN01-006-BE-07`. It is not done last: every other card starts by writing its own tests from it.

## 3. What must exist first

No foundation sub-tasks `ST-LGN01-000-..` are reserved in the LLD (section 6.0 lists no ids). What the cards of this story need that is not built by this story:

| Needs | Owner | Stand-in until it exists |
|---|---|---|
| `AuditService` (called, not rebuilt) | EPIC-SEC-01 | Plain fake in `tests/` with the same method names (LLD 6.0) |
| `MetricsService` (called, not rebuilt) | EPIC-SEC-01 | Plain fake in `tests/` with the same method names (LLD 6.0) |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 0 | `ST-LGN01-006-BE-07` | All cases of section 2, as failing tests (S cases as placeholders) | Closes last; written first |
| 1 | `ST-LGN01-006-BE-02` | Unit test of the card; TC-LGN01-006-S01, TC-LGN01-006-S02 | AuthEvent.SIGN_IN_OK ... |
| 2 | `ST-LGN01-006-BE-03` | Unit test of the card; TC-LGN01-006-S01 | AuditFieldFilter.strip_secrets |
| 3 | `ST-LGN01-006-BE-01` | Unit test of the card; TC-LGN01-006-S01 | AuthAuditService.record_sign_in ... |
| 4 | `ST-LGN01-006-BE-04` | Unit test of the card; TC-LGN01-006-S01 | AuditService.record_event |
| 5 | `ST-LGN01-006-BE-05` | Unit test of the card; TC-LGN01-006-S02 | MetricsService.increment |
| 6 | `ST-LGN01-006-BE-06` | Unit test of the card; TC-LGN01-006-S02 | FailedSignInAlertRule.threshold ... |

## 5. The sub-tasks

Each card has the rows: Relative size, Files, Classes and methods, What to do, Depends on, Test first, Pseudo-code, OWASP (only where the LLD control table gives the card a control), Done when, Prevention checks. Cards follow the LLD order.

### ST-LGN01-006-BE-01 AuthAuditService.record_sign_in ...

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/accounts/services/auth_audit_service.py` : New |
| Classes and methods | AuthAuditService: record_sign_in, record_lock, record_unlock, record_reset_request, record_approval, record_password_set, record_registration, count_failed_sign_ins (one door for the event names; a failed write refuses the request (Suggested, point D11)) |
| What to do | Write the service method(s) named, following the steps below. Call the repositories, policies and platform classes listed under 'Depends on'; keep each method under 30 lines and the class under 250.<br>Steps (LLD S6, 'Steps: AuthAuditService and the alert (US-LGN01-006)'), all of them:<br>1. Each sign-in, lock, unlock, reset request, approval, password set and registration calls one method with who, what, when and result.<br>2. Strip every secret field before the write (control step for AC-SEC-LGN-01-16).<br>3. Count each failed sign-in; the alert rule fires over the threshold in the window and goes to the operations list (control step for AC-SEC-LGN-01-17).<br>Rules from the LLD: one door for the event names; a failed write refuses the request (Suggested, point D11). |
| Depends on | ST-LGN01-006-BE-03 (AuditFieldFilter); ST-LGN01-006-BE-04 (Reuse AuditService (EPIC-SEC-01)); ST-LGN01-006-BE-05 (Reuse MetricsService (EPIC-SEC-01)); ST-LGN01-006-BE-06 (FailedSignInAlertRule); ST-LGN01-006-BE-02 (AuthEvent) |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/services/test_auth_audit_service.py` (G7); test cases it helps pass: TC-LGN01-006-S01; the API or journey cases are in the test-pack card ST-LGN01-006-BE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6, table 'Steps: AuthAuditService and the alert (US-LGN01-006)' |
| OWASP | A09 · AC-SEC-LGN-01-16 · Every sign-in, lock, unlock, reset request, approval, password set and registration is written with who, what, when and result, never a password or code |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-006-S01 of `AC-SEC-LGN-01-16` passes, and `@owasp A09 AC-SEC-LGN-01-16` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-006-BE-02 AuthEvent.SIGN_IN_OK ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/enums/auth_event_enum.py` : New |
| Classes and methods | AuthEvent: SIGN_IN_OK, SIGN_IN_FAILED, LOCKED, UNLOCKED, RESET_REQUESTED, RESET_APPROVED, PASSWORD_SET, FACTOR_REGISTERED, SIGNED_OUT |
| What to do | Write the enum class(es) named, with the members listed. Plain constants; no logic. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/enums/test_auth_event_enum.py` (G7); test cases it helps pass: TC-LGN01-006-S01, TC-LGN01-006-S02; the API or journey cases are in the test-pack card ST-LGN01-006-BE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6, file table row ST-LGN01-006-BE-02 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-006-BE-03 AuditFieldFilter.strip_secrets

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/utils/audit_field_filter_util.py` : New |
| Classes and methods | AuditFieldFilter: strip_secrets (password, code, link value and secret never reach an entry) |
| What to do | Write the helper method(s) named as small pure functions.<br>Your part of the steps (LLD S6, 'Steps: AuthAuditService and the alert (US-LGN01-006)'):<br>2. Strip every secret field before the write (control step for AC-SEC-LGN-01-16).<br>Rules from the LLD: password, code, link value and secret never reach an entry. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/utils/test_audit_field_filter_util.py` (G7); test cases it helps pass: TC-LGN01-006-S01; the API or journey cases are in the test-pack card ST-LGN01-006-BE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6, table 'Steps: AuthAuditService and the alert (US-LGN01-006)' |
| OWASP | A09 · AC-SEC-LGN-01-16 · Secret fields are stripped before an entry is written |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-006-S01 of `AC-SEC-LGN-01-16` passes, and `@owasp A09 AC-SEC-LGN-01-16` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-006-BE-04 AuditService.record_event

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/audit/services/audit_service.py` : Reuse (EPIC-SEC-01) - call and test<br>**Register DR-18:** Audit tamper rule is a row MAC plus a daily sealed digest, no hash chain. LLD says hash-chained. |
| Classes and methods | AuditService: record_event (append-only, hash-chained) |
| What to do | Do not rebuild `AuditService`. Call the EPIC-SEC-01 class from the flow and write the test that proves the behaviour this story needs from it. Until it exists, use the plain fake in `tests/` with the same method names (LLD 6.0); the flow code does not change when the real class arrives.<br>Your part of the steps (LLD S6, 'Steps: AuthAuditService and the alert (US-LGN01-006)'):<br>2. Strip every secret field before the write (control step for AC-SEC-LGN-01-16).<br>Rules from the LLD: append-only, hash-chained. |
| Depends on | ST-LGN01-006-BE-02 (AuthEvent); Reuse AuditService (EPIC-SEC-01), or its fake in tests/ until it exists |
| Test first | Write first: the call test in `backend/libs/audit/services/test_audit_service.py` (a test of the behaviour this story needs from the platform class); test cases it helps pass: TC-LGN01-006-S01; the API or journey cases are in the test-pack card ST-LGN01-006-BE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6, table 'Steps: AuthAuditService and the alert (US-LGN01-006)' |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-006-BE-05 MetricsService.increment

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/observability/services/metrics_service.py` : Reuse (EPIC-SEC-01) - call and test |
| Classes and methods | MetricsService: increment (counter `failed_sign_ins_total`) |
| What to do | Do not rebuild `MetricsService`. Call the EPIC-SEC-01 class from the flow and write the test that proves the behaviour this story needs from it. Until it exists, use the plain fake in `tests/` with the same method names (LLD 6.0); the flow code does not change when the real class arrives.<br>Your part of the steps (LLD S6, 'Steps: AuthAuditService and the alert (US-LGN01-006)'):<br>3. Count each failed sign-in; the alert rule fires over the threshold in the window and goes to the operations list (control step for AC-SEC-LGN-01-17).<br>Rules from the LLD: counter `failed_sign_ins_total`. |
| Depends on | ST-LGN01-006-BE-02 (AuthEvent); Reuse MetricsService (EPIC-SEC-01), or its fake in tests/ until it exists |
| Test first | Write first: the call test in `backend/libs/observability/services/test_metrics_service.py` (a test of the behaviour this story needs from the platform class); test cases it helps pass: TC-LGN01-006-S02; the API or journey cases are in the test-pack card ST-LGN01-006-BE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6, table 'Steps: AuthAuditService and the alert (US-LGN01-006)' |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-006-BE-06 FailedSignInAlertRule.threshold ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `deploy/monitoring/failed_sign_in_alert.rules.yml` : New (location Suggested; SEC-01 owns the monitoring tree)<br>**Register DR-21:** Monitoring rules live in the new top-level folder deploy/monitoring/. LLD says infra/monitoring/. |
| Classes and methods | FailedSignInAlertRule: threshold, window, receiver ({blue}threshold is a suggestion (baseline AC-SEC-PLT-49){/blue}) |
| What to do | Write the alert rule file: a threshold, a window and a receiver, all taken from settings values (the threshold is a suggestion).<br>Your part of the steps (LLD S6, 'Steps: AuthAuditService and the alert (US-LGN01-006)'):<br>3. Count each failed sign-in; the alert rule fires over the threshold in the window and goes to the operations list (control step for AC-SEC-LGN-01-17).<br>Rules from the LLD: {blue}threshold is a suggestion (baseline AC-SEC-PLT-49){/blue}. |
| Depends on | No other card of this epic; platform: Reuse MetricsService (EPIC-SEC-01); the threshold is Suggested |
| Test first | Write first: `test_alert_fires_over_threshold` in `backend/tests/security/test_auth_audit.py` (and a rule test with promtool beside the rule file, Suggested); test cases it helps pass: TC-LGN01-006-S02; the cases are in the test-pack card ST-LGN01-006-BE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6, table 'Steps: AuthAuditService and the alert (US-LGN01-006)' |
| OWASP | A09 · AC-SEC-LGN-01-17 · Failed sign-ins above a threshold in a short time raise an alert to the named operations owner |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-006-S02 of `AC-SEC-LGN-01-17` passes, and `@owasp A09 AC-SEC-LGN-01-17` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-006-BE-07 test_auth_audit.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_auth_audit.py` : New |
| Classes and methods | test_each_event_has_who_what_when_result, test_no_secret_in_entry, test_past_entry_cannot_change, test_audit_failure_refuses, test_alert_fires_over_threshold |
| What to do | This is the test-pack card of the story (it closes the story's tests). Write every case below first, each from the Given / When / Then of its criterion (section 2), as a failing test; the case turns green as the other cards of the story are built.<br>Cases named in the LLD: `test_each_event_has_who_what_when_result`; `test_no_secret_in_entry`; `test_past_entry_cannot_change`; `test_audit_failure_refuses`; `test_alert_fires_over_threshold`.<br>Security tests: S01 (`test_ac_sec_lgn_01_16`), S02 (`test_ac_sec_lgn_01_17`). Each is written first as a placeholder from the criterion's Given / When / Then, runs in the security suite and saves under `.../test-results/security/`. |
| Depends on | No other card of this epic |
| Test first | All cases of the story, in file `backend/tests/security/test_auth_audit.py`: TC-LGN01-006-S01, TC-LGN01-006-S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6, file table row ST-LGN01-006-BE-07 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-LGN01-006-BE-01` | AC-SEC-LGN-01-16 | TC-LGN01-006-S01 | `backend/libs/accounts/services/auth_audit_service.py` | LLD S6 |
| `ST-LGN01-006-BE-02` | AC-SEC-LGN-01-16, AC-SEC-LGN-01-17 | TC-LGN01-006-S01, TC-LGN01-006-S02 | `backend/libs/accounts/enums/auth_event_enum.py` | LLD S6 |
| `ST-LGN01-006-BE-03` | AC-SEC-LGN-01-16 | TC-LGN01-006-S01 | `backend/libs/accounts/utils/audit_field_filter_util.py` | LLD S6 |
| `ST-LGN01-006-BE-04` | AC-SEC-LGN-01-16 | TC-LGN01-006-S01 | `backend/libs/audit/services/audit_service.py` | LLD S6 |
| `ST-LGN01-006-BE-05` | AC-SEC-LGN-01-17 | TC-LGN01-006-S02 | `backend/libs/observability/services/metrics_service.py` | LLD S6 |
| `ST-LGN01-006-BE-06` | AC-SEC-LGN-01-17 | TC-LGN01-006-S02 | `deploy/monitoring/failed_sign_in_alert.rules.yml` | LLD S6 |
| `ST-LGN01-006-BE-07` | all | all | `backend/tests/security/test_auth_audit.py` | LLD S6 |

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
| 1 | TBD-LGN01-21: Retention of sign-in audit | {blue}Not set here; follows the audit setting of EPIC-SEC-01{/blue} | Open |
| 2 | DR-18: audit tamper rule is a row MAC plus a daily sealed digest, no hash chain; the alert threshold of 20 refusals in 5 minutes is for the device API, not for sign-in. | {blue}Keep the sign-in alert threshold a suggestion (settings){/blue} | Open |
| 3 | DR-21: the rule file goes to deploy/monitoring/. | {blue}As the register states{/blue} | Open |
| 4 | LLD now names the table audit_log as the register (0003) does. Cards write only through AuditService. | {blue}Use the register name{/blue} | Decided (DR-16 pass) |
| 5 | `ST-LGN01-006-BE-04`: register DR-18 applied; says hash-chained. | {blue}Card follows the register{/blue} | Decided by register |
| 6 | `ST-LGN01-006-BE-06`: register DR-21 applied; says infra/monitoring/. | {blue}Card follows the register{/blue} | Decided by register |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-task cards (pass 1; pseudo-code not yet written) | Deepmindz |
