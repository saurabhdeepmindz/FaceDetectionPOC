# Sub-tasks US-LGN01-007 Invitation and reset links are created, checked and used once (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed.

## 1. Purpose and status

One card per sub-task id that the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids are fixed by the LLD and are not changed here. Hours are shared out at sprint planning, never here.

| Item | Value |
|---|---|
| Story | US-LGN01-007 Invitation and reset links are created, checked and used once (BE) |
| Epic | EPIC-LGN-01 Administrator sign-in and recovery |
| Built from | Story set v0.1 (`stories.json`), LLD EPIC-LGN-01 v0.1 (slice S4), decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where it differs from the LLD) |
| Sub-task count | 11 |
| Criteria | 3 (1 security) |
| Story size (from the story) | High |
| Pseudo-code | Not yet written (pass 2). Each card names the LLD table its steps come from. |
| Version | v0.1, 5 December 2026 |
| Status | Draft for review |

## 2. Acceptance criteria and tests

Test case ids use the form `TC-LGN01-007-<letter><nn>`. Letters for this story: J = Unit test (pytest, beside the code); P = API test (pytest, httpx); S = security test (one per security criterion, in the security suite). Security criteria are counted separately.

| Criterion | Epic criterion | What it says | Test case(s) | Test name or file | Sub-tasks that make it pass |
|---|---|---|---|---|---|
| {blue}AC-US-LGN01-007-01{/blue} | AC-LGN-01-14 | {blue}Given an invitation link that is used, expired or replaced by a newer one, when it is opened, then a plain message says the link is no longer valid and to ask an administrator to send it again; nothing is changed. The wording is not drawn yet.{/blue} | TC-LGN01-007-J01 (J); TC-LGN01-007-P01 (P) | J: unit tests of `credential_links_router`, `LinkCheckRequestSchema`, `FlowValueService`, `AuthLinkRepository`, `AuthLinkPurpose`; P: `test_used_expired_cancelled_same_answer`, `test_bad_token_400` in `backend/tests/api/test_link_check_api.py` | `ST-LGN01-007-BE-01`, `ST-LGN01-007-BE-02`, `ST-LGN01-007-BE-05`, `ST-LGN01-007-BE-07`, `ST-LGN01-007-BE-08`, `ST-LGN01-007-BE-09`, `ST-LGN01-007-BE-10`, `ST-LGN01-007-BE-11` (test pack) |
| {blue}AC-US-LGN01-007-02{/blue} | AC-LGN-01-19 | {blue}Given the approved reset link, when it is used once or after its validity (suggested 7 days, same as the invitation), then it no longer works.{/blue} | TC-LGN01-007-J02 (J); TC-LGN01-007-P02 (P) | J: unit tests of `CredentialLinkService`, `LinkCheckService`, `AuthLinkPurpose`; P: `test_open_link_gives_purpose`, `test_used_expired_cancelled_same_answer` in `backend/tests/api/test_link_check_api.py` | `ST-LGN01-007-BE-03`, `ST-LGN01-007-BE-04`, `ST-LGN01-007-BE-09`, `ST-LGN01-007-BE-11` (test pack) |
| AC-US-LGN01-007-03 | AC-SEC-LGN-01-07 | Given an invitation or reset link, when it is created, then it is one-time, cannot be guessed, expires after its validity, and a newer link cancels the earlier one; a used, expired or cancelled link changes nothing. | TC-LGN01-007-S01 (S) | `test_ac_sec_lgn_01_07` in `backend/tests/security/test_sign_in_controls.py`; also: `test_newer_link_cancels_older`, `test_value_stored_as_hash`, `test_guessing_rate_limited` | `ST-LGN01-007-BE-03`, `ST-LGN01-007-BE-04`, `ST-LGN01-007-BE-05`, `ST-LGN01-007-BE-06`, `ST-LGN01-007-BE-07`, `ST-LGN01-007-BE-08`, `ST-LGN01-007-BE-11` (test pack) |

The test-pack card of this story is `ST-LGN01-007-BE-11`. It is not done last: every other card starts by writing its own tests from it.

## 3. What must exist first

No foundation sub-tasks `ST-LGN01-000-..` are reserved in the LLD (section 6.0 lists no ids). What the cards of this story need that is not built by this story:

| Needs | Owner | Stand-in until it exists |
|---|---|---|
| `RateLimitService` (called, not rebuilt) | EPIC-SEC-01 | Plain fake in `tests/` with the same method names (LLD 6.0) |
| `SecureTokenService` (called, not rebuilt) | EPIC-SEC-01 | Plain fake in `tests/` with the same method names (LLD 6.0) |
| Cards of story US-LGN01-001: `ST-LGN01-001-BE-08`, `ST-LGN01-001-BE-12` | This epic | Build that story's cards first, or fake the class in tests |
| E-mail service INT-04 behind `MailSenderPort` (DR-04) | Host e-mail service via EPIC-SEC-01 outside-call client | Local file adapter in tests and development, refused in the production profile |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 0 | `ST-LGN01-007-BE-11` | All cases of section 2, as failing tests (S cases as placeholders) | Closes last; written first |
| 1 | `ST-LGN01-007-BE-09` | Unit test of the card; TC-LGN01-007-J01, TC-LGN01-007-J02 | AuthLinkPurpose.INVITATION ... |
| 2 | `ST-LGN01-007-BE-08` | Unit test of the card; TC-LGN01-007-J01, TC-LGN01-007-S01 | auth_link_model.py |
| 3 | `ST-LGN01-007-BE-10` | Unit test of the card; TC-LGN01-007-J01 | link_invalid_exception.py |
| 4 | `ST-LGN01-007-BE-07` | Unit test of the card; TC-LGN01-007-J01, TC-LGN01-007-S01 | AuthLinkRepository.insert ... |
| 5 | `ST-LGN01-007-BE-02` | Unit test of the card; TC-LGN01-007-J01 | LinkCheckRequestSchema.validate_token |
| 6 | `ST-LGN01-007-BE-03` | Unit test of the card; TC-LGN01-007-J02, TC-LGN01-007-S01 | CredentialLinkService.create_invitation ... |
| 7 | `ST-LGN01-007-BE-04` | Unit test of the card; TC-LGN01-007-J02, TC-LGN01-007-S01 | LinkCheckService.check_link ... |
| 8 | `ST-LGN01-007-BE-05` | Unit test of the card; TC-LGN01-007-J01, TC-LGN01-007-S01 | FlowValueService.issue ... |
| 9 | `ST-LGN01-007-BE-06` | Unit test of the card; TC-LGN01-007-S01 | SecureTokenService.new_token ... |
| 10 | `ST-LGN01-007-BE-01` | Unit test of the card; TC-LGN01-007-J01 | credential_links_router.check_link |

## 5. The sub-tasks

Each card has the rows: Relative size, Files, Classes and methods, What to do, Depends on, Test first, Pseudo-code, OWASP (only where the LLD control table gives the card a control), Done when, Prevention checks. Cards follow the LLD order.

### ST-LGN01-007-BE-01 credential_links_router.check_link

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/routers/auth/credential_links_router.py` : New |
| Classes and methods | credential_links_router: check_link |
| What to do | Add the route function(s) named in 'Classes and methods'. Keep each one thin: the guard or rate limit, the request schema, one service call, the presenter. No business rule, no repository call and no database tool in the router. |
| Depends on | ST-LGN01-007-BE-02 (LinkCheckRequestSchema); ST-LGN01-007-BE-03 (CredentialLinkService); ST-LGN01-007-BE-04 (LinkCheckService); ST-LGN01-007-BE-05 (FlowValueService); ST-LGN01-007-BE-06 (Reuse SecureTokenService (EPIC-SEC-01)) |
| Test first | Write first: unit test beside the code: `backend/apps/admin_api/routers/auth/test_credential_links_router.py` (G7); test cases it helps pass: TC-LGN01-007-J01, TC-LGN01-007-P01; the API or journey cases are in the test-pack card ST-LGN01-007-BE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, file table row ST-LGN01-007-BE-01 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-007-BE-02 LinkCheckRequestSchema.validate_token

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/auth/link_check_request_schema.py` : New |
| Classes and methods | LinkCheckRequestSchema: validate_token |
| What to do | Write the request schema with the validators named. Check type, length and format; the refusal names the field and uses the standard error. Markup and quote characters stay plain text. One schema per file.<br>Your part of the steps (LLD S4, 'Steps: LinkCheckService.check_link (US-LGN01-007)'):<br>1. Limit the call by source; check the token type and length. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/apps/admin_api/schemas/auth/test_link_check_request_schema.py` (G7); test cases it helps pass: TC-LGN01-007-J01, TC-LGN01-007-P01; the API or journey cases are in the test-pack card ST-LGN01-007-BE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, table 'Steps: LinkCheckService.check_link (US-LGN01-007)' |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-007-BE-03 CredentialLinkService.create_invitation ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/credential_link_service.py` : New |
| Classes and methods | CredentialLinkService: create_invitation, create_reset_link, cancel_open_links, mark_used (names create_invitation and the e-mail call are the ones EPIC-PLT-01 uses; link value only as a hash) |
| What to do | Write the service method(s) named, following the steps below. Call the repositories, policies and platform classes listed under 'Depends on'; keep each method under 30 lines and the class under 250.<br>Rules from the LLD: names create_invitation and the e-mail call are the ones EPIC-PLT-01 uses; link value only as a hash. |
| Depends on | ST-LGN01-007-BE-07 (AuthLinkRepository); ST-LGN01-007-BE-08 (auth_link_model.py); ST-LGN01-007-BE-09 (AuthLinkPurpose); ST-LGN01-007-BE-10 (link_invalid_exception.py); platform: Reuse SecureTokenService (EPIC-SEC-01) |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/services/test_credential_link_service.py` (G7); test cases it helps pass: TC-LGN01-007-J02, TC-LGN01-007-P02, TC-LGN01-007-S01; the API or journey cases are in the test-pack card ST-LGN01-007-BE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, file table row ST-LGN01-007-BE-03 (no steps table for this item; the 'Classes and methods' text is the brief) |
| OWASP | A02 · AC-SEC-LGN-01-07 · A link is stored as a hash only and the value is drawn from the secure random source; the Super Administrator never sees it |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-007-S01 of `AC-SEC-LGN-01-07` passes, and `@owasp A02 AC-SEC-LGN-01-07` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: expiry (link_days, 7) is set from the shared clock helper; test with the clock at 23:00 local time. Not applicable: rollback, path identifier (token travels in the POST body), form. |

### ST-LGN01-007-BE-04 LinkCheckService.check_link ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/link_check_service.py` : New |
| Classes and methods | LinkCheckService: check_link, next_step_for |
| What to do | Write the service method(s) named, following the steps below. Call the repositories, policies and platform classes listed under 'Depends on'; keep each method under 30 lines and the class under 250.<br>Steps (LLD S4, 'Steps: LinkCheckService.check_link (US-LGN01-007)'), all of them:<br>1. Limit the call by source; check the token type and length.<br>2. Hash the posted value and find the link; unknown, used, cancelled or past expiry is the one LINK_INVALID answer (control step for AC-SEC-LGN-01-07).<br>3. Check the person is still there and the tenant is not offboarded.<br>4. Set the short flow value and answer with the purpose and next step; change nothing else. |
| Depends on | ST-LGN01-001-BE-12 (Reuse RateLimitService (EPIC-SEC-01)); ST-LGN01-007-BE-02 (LinkCheckRequestSchema); ST-LGN01-007-BE-06 (Reuse SecureTokenService (EPIC-SEC-01)); ST-LGN01-007-BE-07 (AuthLinkRepository); ST-LGN01-001-BE-08 (AdminUserRepository); ST-LGN01-007-BE-05 (FlowValueService); ST-LGN01-007-BE-08 (auth_link_model.py); ST-LGN01-007-BE-09 (AuthLinkPurpose); ST-LGN01-007-BE-10 (link_invalid_exception.py) |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/services/test_link_check_service.py` (G7); test cases it helps pass: TC-LGN01-007-J02, TC-LGN01-007-P02, TC-LGN01-007-S01; the API or journey cases are in the test-pack card ST-LGN01-007-BE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, table 'Steps: LinkCheckService.check_link (US-LGN01-007)' |
| OWASP | A07 · AC-SEC-LGN-01-07 · A link is one-time, cannot be guessed, expires, and a newer link cancels the earlier one; a used, expired or cancelled link changes nothing |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-007-S01 of `AC-SEC-LGN-01-07` passes, and `@owasp A07 AC-SEC-LGN-01-07` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: expiry compared with the shared clock helper; test with the clock at 23:00 local time and a link that ends at midnight (test_used_expired_cancelled_same_answer). Not applicable: rollback, path identifier (token in body), form. |

### ST-LGN01-007-BE-05 FlowValueService.issue ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/flow_value_service.py` : New |
| Classes and methods | FlowValueService: issue, read, end, hold_pending_secret (random id in an HTTP-only cookie; state in the cache; 15 minutes (Suggested)) |
| What to do | Write the service method(s) named, following the steps below. Call the repositories, policies and platform classes listed under 'Depends on'; keep each method under 30 lines and the class under 250.<br>Your part of the steps (LLD S4, 'Steps: LinkCheckService.check_link (US-LGN01-007)'):<br>4. Set the short flow value and answer with the purpose and next step; change nothing else.<br>Rules from the LLD: random id in an HTTP-only cookie; state in the cache; 15 minutes (Suggested). |
| Depends on | ST-LGN01-007-BE-07 (AuthLinkRepository); ST-LGN01-007-BE-08 (auth_link_model.py); ST-LGN01-007-BE-09 (AuthLinkPurpose); ST-LGN01-007-BE-10 (link_invalid_exception.py) |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/services/test_flow_value_service.py` (G7); test cases it helps pass: TC-LGN01-007-J01, TC-LGN01-007-P01, TC-LGN01-007-S01; the API or journey cases are in the test-pack card ST-LGN01-007-BE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, table 'Steps: LinkCheckService.check_link (US-LGN01-007)' |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-007-BE-06 SecureTokenService.new_token ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/common/services/secure_token_service.py` : Reuse (EPIC-SEC-01) - call and test |
| Classes and methods | SecureTokenService: new_token, hash_token (the one helper over the secure random source; name Suggested) |
| What to do | Do not rebuild `SecureTokenService`. Call the EPIC-SEC-01 class from the flow and write the test that proves the behaviour this story needs from it. Until it exists, use the plain fake in `tests/` with the same method names (LLD 6.0); the flow code does not change when the real class arrives.<br>Your part of the steps (LLD S4, 'Steps: LinkCheckService.check_link (US-LGN01-007)'):<br>2. Hash the posted value and find the link; unknown, used, cancelled or past expiry is the one LINK_INVALID answer (control step for AC-SEC-LGN-01-07).<br>Rules from the LLD: the one helper over the secure random source; name Suggested. |
| Depends on | ST-LGN01-007-BE-07 (AuthLinkRepository); ST-LGN01-007-BE-08 (auth_link_model.py); ST-LGN01-007-BE-09 (AuthLinkPurpose); ST-LGN01-007-BE-10 (link_invalid_exception.py); Reuse SecureTokenService (EPIC-SEC-01), or its fake in tests/ until it exists |
| Test first | Write first: the call test in `backend/libs/common/services/test_secure_token_service.py` (a test of the behaviour this story needs from the platform class); test cases it helps pass: TC-LGN01-007-S01; the API or journey cases are in the test-pack card ST-LGN01-007-BE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, table 'Steps: LinkCheckService.check_link (US-LGN01-007)' |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-007-BE-07 AuthLinkRepository.insert ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/repositories/auth_link/` : New (folder with contract.py, database.py, __init__.py) |
| Classes and methods | AuthLinkRepository: insert, find_by_hash, cancel_open_for_user, mark_used (contract.py, database.py, __init__.py) |
| What to do | Write the repository folder (contract.py, database.py, __init__.py) with the methods named. Bound parameters only; no string-built queries. The contract file holds the interface, database.py the SQL.<br>Your part of the steps (LLD S4, 'Steps: LinkCheckService.check_link (US-LGN01-007)'):<br>2. Hash the posted value and find the link; unknown, used, cancelled or past expiry is the one LINK_INVALID answer (control step for AC-SEC-LGN-01-07).<br>Rules from the LLD: contract.py, database.py, __init__.py. |
| Depends on | ST-LGN01-007-BE-08 (auth_link_model.py) |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/repositories/auth_link/test_auth_link.py` (G7); test cases it helps pass: TC-LGN01-007-J01, TC-LGN01-007-P01, TC-LGN01-007-S01; the API or journey cases are in the test-pack card ST-LGN01-007-BE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, table 'Steps: LinkCheckService.check_link (US-LGN01-007)' |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-007-BE-08 auth_link_model.py

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/models/auth_link_model.py` : New (table name Suggested)<br>**Register DR-04:** One link table auth_links (column purpose: invitation, password reset, second-factor re-register), made by migration 0005 auth_links_and_reset_requests (DR-11); this card writes the auth_links part. LLD says revision lgn01_auth_tables. |
| Classes and methods | AuthLinkModel |
| What to do | Write the model class for the table named. Map every column the LLD notes; a secret or hash column holds only the hashed or encrypted value. |
| Depends on | ST-LGN01-007-BE-09 (AuthLinkPurpose) |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/models/test_auth_link_model.py` (G7); test cases it helps pass: TC-LGN01-007-J01, TC-LGN01-007-P01, TC-LGN01-007-S01; the API or journey cases are in the test-pack card ST-LGN01-007-BE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, file table row ST-LGN01-007-BE-08 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-007-BE-09 AuthLinkPurpose.INVITATION ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/enums/auth_link_enum.py` : New |
| Classes and methods | AuthLinkPurpose: INVITATION, PASSWORD_RESET, SECOND_FACTOR_RESET, BOTH; AuthLinkState: OPEN, USED, CANCELLED, EXPIRED |
| What to do | Write the enum class(es) named, with the members listed. Plain constants; no logic. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/enums/test_auth_link_enum.py` (G7); test cases it helps pass: TC-LGN01-007-J01, TC-LGN01-007-P01, TC-LGN01-007-J02, TC-LGN01-007-P02; the API or journey cases are in the test-pack card ST-LGN01-007-BE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, file table row ST-LGN01-007-BE-09 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-007-BE-10 link_invalid_exception.py

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/errors/link_invalid_exception.py` : New |
| Classes and methods | LinkInvalidException (410 LINK_INVALID; one plain message) |
| What to do | Write the exception class named, carrying its HTTP status and reason code. It holds one plain message and no internal detail.<br>Rules from the LLD: 410 LINK_INVALID; one plain message. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/errors/test_link_invalid_exception.py` (G7); test cases it helps pass: TC-LGN01-007-J01, TC-LGN01-007-P01; the API or journey cases are in the test-pack card ST-LGN01-007-BE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, file table row ST-LGN01-007-BE-10 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-007-BE-11 test_link_check_api.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_link_check_api.py` : New |
| Classes and methods | test_open_link_gives_purpose, test_used_expired_cancelled_same_answer, test_newer_link_cancels_older, test_value_stored_as_hash, test_guessing_rate_limited, test_removed_user_refused, test_bad_token_400 |
| What to do | This is the test-pack card of the story (it closes the story's tests). Write every case below first, each from the Given / When / Then of its criterion (section 2), as a failing test; the case turns green as the other cards of the story are built.<br>Cases named in the LLD: `test_open_link_gives_purpose`; `test_used_expired_cancelled_same_answer`; `test_newer_link_cancels_older`; `test_value_stored_as_hash`; `test_guessing_rate_limited`; `test_removed_user_refused`; `test_bad_token_400`.<br>Security tests: S01 (`test_ac_sec_lgn_01_07`). Each is written first as a placeholder from the criterion's Given / When / Then, runs in the security suite and saves under `.../test-results/security/`. |
| Depends on | No other card of this epic |
| Test first | All cases of the story, in file `backend/tests/api/test_link_check_api.py`: TC-LGN01-007-J01, TC-LGN01-007-P01, TC-LGN01-007-J02, TC-LGN01-007-P02, TC-LGN01-007-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, file table row ST-LGN01-007-BE-11 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-LGN01-007-BE-01` | AC-LGN-01-14 | TC-LGN01-007-J01 | `backend/apps/admin_api/routers/auth/credential_links_router.py` | LLD S4 |
| `ST-LGN01-007-BE-02` | AC-LGN-01-14 | TC-LGN01-007-J01 | `backend/apps/admin_api/schemas/auth/link_check_request_schema.py` | LLD S4 |
| `ST-LGN01-007-BE-03` | AC-LGN-01-19, AC-SEC-LGN-01-07 | TC-LGN01-007-J02, TC-LGN01-007-S01 | `backend/libs/accounts/services/credential_link_service.py` | LLD S4 |
| `ST-LGN01-007-BE-04` | AC-LGN-01-19, AC-SEC-LGN-01-07 | TC-LGN01-007-J02, TC-LGN01-007-S01 | `backend/libs/accounts/services/link_check_service.py` | LLD S4 |
| `ST-LGN01-007-BE-05` | AC-LGN-01-14, AC-SEC-LGN-01-07 | TC-LGN01-007-J01, TC-LGN01-007-S01 | `backend/libs/accounts/services/flow_value_service.py` | LLD S4 |
| `ST-LGN01-007-BE-06` | AC-SEC-LGN-01-07 | TC-LGN01-007-S01 | `backend/libs/common/services/secure_token_service.py` | LLD S4 |
| `ST-LGN01-007-BE-07` | AC-LGN-01-14, AC-SEC-LGN-01-07 | TC-LGN01-007-J01, TC-LGN01-007-S01 | `backend/libs/accounts/repositories/auth_link/` | LLD S4 |
| `ST-LGN01-007-BE-08` | AC-LGN-01-14, AC-SEC-LGN-01-07 | TC-LGN01-007-J01, TC-LGN01-007-S01 | `backend/libs/accounts/models/auth_link_model.py` | LLD S4 |
| `ST-LGN01-007-BE-09` | AC-LGN-01-14, AC-LGN-01-19 | TC-LGN01-007-J01, TC-LGN01-007-J02 | `backend/libs/accounts/enums/auth_link_enum.py` | LLD S4 |
| `ST-LGN01-007-BE-10` | AC-LGN-01-14 | TC-LGN01-007-J01 | `backend/libs/accounts/errors/link_invalid_exception.py` | LLD S4 |
| `ST-LGN01-007-BE-11` | all | all | `backend/tests/api/test_link_check_api.py` | LLD S4 |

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
| 1 | TBD-LGN01-07: Validity of the reset link | {blue}7 days like the invitation (`link_days`){/blue} | Open |
| 2 | DR-04: one table auth_links with column purpose; migration 0005 auth_links_and_reset_requests. | {blue}As the register states; LLD revision name lgn01_auth_tables is dropped{/blue} | Open |
| 3 | `ST-LGN01-007-BE-08`: register DR-04 applied; says revision lgn01_auth_tables. | {blue}Card follows the register{/blue} | Decided by register |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-task cards (pass 1; pseudo-code not yet written) | Deepmindz |
