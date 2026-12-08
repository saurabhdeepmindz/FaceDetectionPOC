# Sub-tasks US-LGN01-010 Person asks for an administrator-approved reset of the password or the app (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed.

## 1. Purpose and status

One card per sub-task id that the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids are fixed by the LLD and are not changed here. Hours are shared out at sprint planning, never here.

| Item | Value |
|---|---|
| Story | US-LGN01-010 Person asks for an administrator-approved reset of the password or the app (BE) |
| Epic | EPIC-LGN-01 Administrator sign-in and recovery |
| Built from | Story set v0.1 (`stories.json`), LLD EPIC-LGN-01 v0.1 (slice S5), decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where it differs from the LLD) |
| Sub-task count | 7 |
| Criteria | 4 (2 security) |
| Story size (from the story) | Medium |
| Pseudo-code | Not yet written (pass 2). Each card names the LLD table its steps come from. |
| Version | v0.1, 5 December 2026 |
| Status | Draft for review |

## 2. Acceptance criteria and tests

Test case ids use the form `TC-LGN01-010-<letter><nn>`. Letters for this story: J = Unit test (pytest, beside the code); P = API test (pytest, httpx); S = security test (one per security criterion, in the security suite). Security criteria are counted separately.

| Criterion | Epic criterion | What it says | Test case(s) | Test name or file | Sub-tasks that make it pass |
|---|---|---|---|---|---|
| AC-US-LGN01-010-01 | AC-LGN-01-16 | Given a reset request, when the person sends a username, then a request goes to the approver named by rule L-D3 and the answer says that the approver was asked; the person receives a link only once the request is approved. | TC-LGN01-010-J01 (J); TC-LGN01-010-P01 (P) | J: unit tests of `reset_requests_router`, `ResetRequestService`, `ResetRequestRepository`, `ResetKind`; P: `test_known_and_unknown_same_202`, `test_newer_request_replaces_older`, `test_locked_person_may_ask`, `test_no_mail_to_typed_address` in `backend/tests/api/test_reset_request_api.py` | `ST-LGN01-010-BE-01`, `ST-LGN01-010-BE-03`, `ST-LGN01-010-BE-04`, `ST-LGN01-010-BE-05`, `ST-LGN01-010-BE-06`, `ST-LGN01-010-BE-07` (test pack) |
| AC-US-LGN01-010-02 | AC-LGN-01-17 | Given the person cannot use their app, when they ask for the second factor to be registered again, then the request reaches the same administrator-approved route; no text message or recovery code is offered. The wording of that request is not drawn yet. | TC-LGN01-010-J02 (J); TC-LGN01-010-P02 (P) | J: unit tests of `ResetRequestSchema`, `ResetRequestService`, `ResetKind`; P: `test_kind_recorded` in `backend/tests/api/test_reset_request_api.py` | `ST-LGN01-010-BE-02`, `ST-LGN01-010-BE-03`, `ST-LGN01-010-BE-06`, `ST-LGN01-010-BE-07` (test pack) |
| AC-US-LGN01-010-03 | AC-SEC-LGN-01-03 | Given repeated reset requests from one source, when the limit is passed, then further requests are limited with the standard error, and the answer does not say whether the account exists. | TC-LGN01-010-S01 (S) | `test_ac_sec_lgn_01_03` in `backend/tests/security/test_sign_in_controls.py`; also: `test_rate_limit_429` | `ST-LGN01-010-BE-01`, `ST-LGN01-010-BE-03`, `ST-LGN01-010-BE-07` (test pack) |
| AC-US-LGN01-010-04 | AC-SEC-LGN-01-13 | Given a username-for-reset value with a wrong type, length or format, when it is sent, then the server refuses it with the standard error naming the field and nothing is saved. | TC-LGN01-010-S02 (S) | `test_ac_sec_lgn_01_13` in `backend/tests/security/test_sign_in_controls.py`; also: `test_bad_username_400` | `ST-LGN01-010-BE-01`, `ST-LGN01-010-BE-02`, `ST-LGN01-010-BE-07` (test pack) |

The test-pack card of this story is `ST-LGN01-010-BE-07`. It is not done last: every other card starts by writing its own tests from it.

## 3. What must exist first

No foundation sub-tasks `ST-LGN01-000-..` are reserved in the LLD (section 6.0 lists no ids). What the cards of this story need that is not built by this story:

| Needs | Owner | Stand-in until it exists |
|---|---|---|
| `RateLimitService` (called, not rebuilt) | EPIC-SEC-01 | Plain fake in `tests/` with the same method names (LLD 6.0) |
| Cards of story US-LGN01-001: `ST-LGN01-001-BE-08`, `ST-LGN01-001-BE-12` | This epic | Build that story's cards first, or fake the class in tests |
| Cards of story US-LGN01-006: `ST-LGN01-006-BE-01` | This epic | Build that story's cards first, or fake the class in tests |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 0 | `ST-LGN01-010-BE-07` | All cases of section 2, as failing tests (S cases as placeholders) | Closes last; written first |
| 1 | `ST-LGN01-010-BE-06` | Unit test of the card; TC-LGN01-010-J01, TC-LGN01-010-J02 | ResetKind.PASSWORD ... |
| 2 | `ST-LGN01-010-BE-05` | Unit test of the card; TC-LGN01-010-J01 | reset_request_model.py |
| 3 | `ST-LGN01-010-BE-04` | Unit test of the card; TC-LGN01-010-J01 | ResetRequestRepository.insert ... |
| 4 | `ST-LGN01-010-BE-02` | Unit test of the card; TC-LGN01-010-J02, TC-LGN01-010-S02 | ResetRequestSchema.validate_username ... |
| 5 | `ST-LGN01-010-BE-03` | Unit test of the card; TC-LGN01-010-J01, TC-LGN01-010-J02, TC-LGN01-010-S01 | ResetRequestService.request_reset |
| 6 | `ST-LGN01-010-BE-01` | Unit test of the card; TC-LGN01-010-J01, TC-LGN01-010-S01, TC-LGN01-010-S02 | reset_requests_router.request_reset |

## 5. The sub-tasks

Each card has the rows: Relative size, Files, Classes and methods, What to do, Depends on, Test first, Pseudo-code, OWASP (only where the LLD control table gives the card a control), Done when, Prevention checks. Cards follow the LLD order.

### ST-LGN01-010-BE-01 reset_requests_router.request_reset

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/routers/auth/reset_requests_router.py` : New |
| Classes and methods | reset_requests_router: request_reset |
| What to do | Add the route function(s) named in 'Classes and methods'. Keep each one thin: the guard or rate limit, the request schema, one service call, the presenter. No business rule, no repository call and no database tool in the router. |
| Depends on | ST-LGN01-010-BE-02 (ResetRequestSchema); ST-LGN01-010-BE-03 (ResetRequestService) |
| Test first | Write first: unit test beside the code: `backend/apps/admin_api/routers/auth/test_reset_requests_router.py` (G7); test cases it helps pass: TC-LGN01-010-J01, TC-LGN01-010-P01, TC-LGN01-010-S01, TC-LGN01-010-S02; the API or journey cases are in the test-pack card ST-LGN01-010-BE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5, file table row ST-LGN01-010-BE-01 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-010-BE-02 ResetRequestSchema.validate_username ...

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/auth/reset_request_schema.py` : New |
| Classes and methods | ResetRequestSchema: validate_username, validate_kind (kind password, second_factor or both; default password) |
| What to do | Write the request schema with the validators named. Check type, length and format; the refusal names the field and uses the standard error. Markup and quote characters stay plain text. One schema per file.<br>Your part of the steps (LLD S5, 'Steps: ResetRequestService.request_reset (US-LGN01-010)'):<br>1. Limit by source and username; check username and kind (control step for AC-SEC-LGN-01-03 and 13).<br>Rules from the LLD: kind password, second_factor or both; default password. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/apps/admin_api/schemas/auth/test_reset_request_schema.py` (G7); test cases it helps pass: TC-LGN01-010-J02, TC-LGN01-010-P02, TC-LGN01-010-S02; the API or journey cases are in the test-pack card ST-LGN01-010-BE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5, table 'Steps: ResetRequestService.request_reset (US-LGN01-010)' |
| OWASP | A03 · AC-SEC-LGN-01-13 · The reset username and kind are checked; a wrong type, length or format names the field |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-010-S02 of `AC-SEC-LGN-01-13` passes, and `@owasp A03 AC-SEC-LGN-01-13` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-010-BE-03 ResetRequestService.request_reset

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/reset_request_service.py` : New |
| Classes and methods | ResetRequestService: request_reset (same 202 answer for known and unknown username) |
| What to do | Write the service method(s) named, following the steps below. Call the repositories, policies and platform classes listed under 'Depends on'; keep each method under 30 lines and the class under 250.<br>Steps (LLD S5, 'Steps: ResetRequestService.request_reset (US-LGN01-010)'), all of them:<br>1. Limit by source and username; check username and kind (control step for AC-SEC-LGN-01-03 and 13).<br>2. Find the account; if found cancel earlier open requests and record the new one with its kind.<br>3. Answer 202 with the same text whether or not an account was found; audit only when found.<br>Rules from the LLD: same 202 answer for known and unknown username. |
| Depends on | ST-LGN01-001-BE-12 (Reuse RateLimitService (EPIC-SEC-01)); ST-LGN01-010-BE-02 (ResetRequestSchema); ST-LGN01-001-BE-08 (AdminUserRepository); ST-LGN01-010-BE-04 (ResetRequestRepository); ST-LGN01-006-BE-01 (AuthAuditService); ST-LGN01-010-BE-05 (reset_request_model.py); ST-LGN01-010-BE-06 (ResetKind); platform: Reuse RateLimitService (EPIC-SEC-01) |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/services/test_reset_request_service.py` (G7); test cases it helps pass: TC-LGN01-010-J01, TC-LGN01-010-P01, TC-LGN01-010-J02, TC-LGN01-010-P02, TC-LGN01-010-S01; the API or journey cases are in the test-pack card ST-LGN01-010-BE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5, table 'Steps: ResetRequestService.request_reset (US-LGN01-010)' |
| OWASP | A07 · AC-SEC-LGN-01-03 · Repeated reset requests from one source are limited; the answer is the same for every username |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-010-S01 of `AC-SEC-LGN-01-03` passes, and `@owasp A07 AC-SEC-LGN-01-03` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-010-BE-04 ResetRequestRepository.insert ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/repositories/reset_request/` : New (folder with contract.py, database.py, __init__.py) |
| Classes and methods | ResetRequestRepository: insert, cancel_open_for_user, get_in_scope, mark_approved, list_open_for_approver (contract.py, database.py, __init__.py; list_open_for_approver is read by EPIC-PLT-04 and EPIC-TEN-09) |
| What to do | Write the repository folder (contract.py, database.py, __init__.py) with the methods named. Bound parameters only; no string-built queries. The contract file holds the interface, database.py the SQL.<br>Your part of the steps (LLD S5, 'Steps: ResetRequestService.request_reset (US-LGN01-010)'):<br>2. Find the account; if found cancel earlier open requests and record the new one with its kind.<br>Rules from the LLD: contract.py, database.py, __init__.py; list_open_for_approver is read by EPIC-PLT-04 and EPIC-TEN-09. |
| Depends on | ST-LGN01-010-BE-05 (reset_request_model.py) |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/repositories/reset_request/test_reset_request.py` (G7); test cases it helps pass: TC-LGN01-010-J01, TC-LGN01-010-P01; the API or journey cases are in the test-pack card ST-LGN01-010-BE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5, table 'Steps: ResetRequestService.request_reset (US-LGN01-010)' |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-010-BE-05 reset_request_model.py

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/models/reset_request_model.py` : New (table name Suggested)<br>**Register DR-11:** Table reset_requests is made by migration 0005 auth_links_and_reset_requests; this card adds its part to the same file. LLD says revision lgn01_auth_tables. |
| Classes and methods | ResetRequestModel |
| What to do | Write the model class for the table named. Map every column the LLD notes; a secret or hash column holds only the hashed or encrypted value. |
| Depends on | ST-LGN01-010-BE-06 (ResetKind) |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/models/test_reset_request_model.py` (G7); test cases it helps pass: TC-LGN01-010-J01, TC-LGN01-010-P01; the API or journey cases are in the test-pack card ST-LGN01-010-BE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5, file table row ST-LGN01-010-BE-05 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-010-BE-06 ResetKind.PASSWORD ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/enums/reset_request_enum.py` : New |
| Classes and methods | ResetKind: PASSWORD, SECOND_FACTOR, BOTH; ResetState: PENDING, APPROVED, REPLACED, EXPIRED |
| What to do | Write the enum class(es) named, with the members listed. Plain constants; no logic. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/enums/test_reset_request_enum.py` (G7); test cases it helps pass: TC-LGN01-010-J01, TC-LGN01-010-P01, TC-LGN01-010-J02, TC-LGN01-010-P02; the API or journey cases are in the test-pack card ST-LGN01-010-BE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5, file table row ST-LGN01-010-BE-06 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-010-BE-07 test_reset_request_api.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_reset_request_api.py` : New |
| Classes and methods | test_known_and_unknown_same_202, test_newer_request_replaces_older, test_locked_person_may_ask, test_rate_limit_429, test_bad_username_400, test_kind_recorded, test_no_mail_to_typed_address |
| What to do | This is the test-pack card of the story (it closes the story's tests). Write every case below first, each from the Given / When / Then of its criterion (section 2), as a failing test; the case turns green as the other cards of the story are built.<br>Cases named in the LLD: `test_known_and_unknown_same_202`; `test_newer_request_replaces_older`; `test_locked_person_may_ask`; `test_rate_limit_429`; `test_bad_username_400`; `test_kind_recorded`; `test_no_mail_to_typed_address`.<br>Security tests: S01 (`test_ac_sec_lgn_01_03`), S02 (`test_ac_sec_lgn_01_13`). Each is written first as a placeholder from the criterion's Given / When / Then, runs in the security suite and saves under `.../test-results/security/`. |
| Depends on | No other card of this epic |
| Test first | All cases of the story, in file `backend/tests/api/test_reset_request_api.py`: TC-LGN01-010-J01, TC-LGN01-010-P01, TC-LGN01-010-J02, TC-LGN01-010-P02, TC-LGN01-010-S01, TC-LGN01-010-S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5, file table row ST-LGN01-010-BE-07 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-LGN01-010-BE-01` | AC-LGN-01-16, AC-SEC-LGN-01-03, AC-SEC-LGN-01-13 | TC-LGN01-010-J01, TC-LGN01-010-S01, TC-LGN01-010-S02 | `backend/apps/admin_api/routers/auth/reset_requests_router.py` | LLD S5 |
| `ST-LGN01-010-BE-02` | AC-LGN-01-17, AC-SEC-LGN-01-13 | TC-LGN01-010-J02, TC-LGN01-010-S02 | `backend/apps/admin_api/schemas/auth/reset_request_schema.py` | LLD S5 |
| `ST-LGN01-010-BE-03` | AC-LGN-01-16, AC-LGN-01-17, AC-SEC-LGN-01-03 | TC-LGN01-010-J01, TC-LGN01-010-J02, TC-LGN01-010-S01 | `backend/libs/accounts/services/reset_request_service.py` | LLD S5 |
| `ST-LGN01-010-BE-04` | AC-LGN-01-16 | TC-LGN01-010-J01 | `backend/libs/accounts/repositories/reset_request/` | LLD S5 |
| `ST-LGN01-010-BE-05` | AC-LGN-01-16 | TC-LGN01-010-J01 | `backend/libs/accounts/models/reset_request_model.py` | LLD S5 |
| `ST-LGN01-010-BE-06` | AC-LGN-01-16, AC-LGN-01-17 | TC-LGN01-010-J01, TC-LGN01-010-J02 | `backend/libs/accounts/enums/reset_request_enum.py` | LLD S5 |
| `ST-LGN01-010-BE-07` | all | all | `backend/tests/api/test_reset_request_api.py` | LLD S5 |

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
| 1 | TBD-LGN01-05: Reset of password, app or both | {blue}`kind` accepted and recorded; page shows password wording{/blue} | Open |
| 2 | TBD-LGN01-06: Where the Approve action lives | {blue}C-LGN01-11 and the list reader built here; chain tests call it directly{/blue} | Open |
| 3 | TBD-LGN01-08: Recovery when the only Super Administrator is locked | {blue}`UnlockSuperAdminCommand` Suggested; who may run it open{/blue} | Open |
| 4 | DR-07: this epic owns the reset-request table and the open-request read. | {blue}As the register states{/blue} | Open |
| 5 | `ST-LGN01-010-BE-05`: register DR-11 applied; says revision lgn01_auth_tables. | {blue}Card follows the register{/blue} | Decided by register |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-task cards (pass 1; pseudo-code not yet written) | Deepmindz |
