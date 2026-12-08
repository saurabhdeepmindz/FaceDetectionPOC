# Sub-tasks US-TEN05-004 Check a presented key: hash, scope, cache, last used, refusals

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Text in {blue}blue{/blue} is Suggested by Deepmindz for ABC to confirm; black is stated in the FRD, HLD or a workflow, or agreed.

## 1. Purpose and status

As the server, decide on every device call whether the key may be used, without ever holding the secret. This document breaks the story into small sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The IDs come from the LLD and are not changed.

| Item | Value |
|---|---|
| Story | US-TEN05-004 Check a presented key: hash, scope, cache, last used, refusals |
| Epic | EPIC-TEN-05 API keys |
| Story type and size | BE (back end), size High |
| Actor and trigger | Terminal operator (holds the key in the terminal settings). A terminal or application sends a call with the key in the request header. |
| Built from | `stories.json` (US-TEN05-004); LLD `LLD-EPIC-TEN-05-api-keys-v0.1.md` (6.4 Slice D); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Contracts | owns C-TEN05-07 |
| FRD | FR-008.2, FR-008.3 |
| Sub-tasks | 10 (BE-01 to BE-10) |
| Acceptance criteria | 8 (3 functional, 5 security) |
| Version | v0.1, 5 December 2026, draft |

Pseudo-code does not exist yet (pass 2 of the LLD comes later). Each card points to the LLD steps table of its method; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Test case ids follow `TC-TEN05-004-<letter><nn>`. J = unit test (pytest), P = API test (pytest); S = security test (one per security criterion, counted separately, run in the security suite, results under `test-results/security/`). The numbers J, P and E count only the functional criteria, the same as the story page.

| Story criterion | Epic criterion | Meaning (Given / When / Then) | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN05-004-AC01 | AC-TEN-12-09 | Given a revoked key, when the next device call arrives with it, then it is refused at once, even if it was in the cache a moment before. | TC-TEN05-004-J01, TC-TEN05-004-P01 | BE-07 |
| TEN05-004-AC02 | AC-TEN-12-10 | Given a terminal uses a key, when it makes an accepted call, then the key's last-used time is updated (at most once a minute, suggested) and the list shows it. | TC-TEN05-004-J02, TC-TEN05-004-P02 | BE-07, BE-08, BE-09 |
| TEN05-004-AC03 | AC-TEN-12-12 | Given a key that is not an administrator-scope key, when it calls a key-management call, or an administrator-scope key calls a recognition call, then it is refused. | TC-TEN05-004-J03, TC-TEN05-004-P03 | BE-07 |
| TEN05-004-AC04 | AC-SEC-TEN-12-04 | Given a call with no valid key, when it arrives on any key-based route, then it is refused with the standard error; the answer is the same for an unknown, a revoked and a wrong key. | TC-TEN05-004-S01 (security) | BE-06, BE-07 |
| TEN05-004-AC05 | AC-SEC-TEN-12-08 | Given a revoked key held in the key cache, when the next call arrives, then it is refused at once because the cache entry was removed on revoke. | TC-TEN05-004-S02 (security) | BE-07 |
| TEN05-004-AC06 | AC-SEC-TEN-12-11 | Given a key with a limit of 120 per minute, when the 121st call arrives in the same minute, then it is refused with RATE_LIMITED and the key is not revoked. | TC-TEN05-004-S03 (security) | BE-07 |
| TEN05-004-AC07 | AC-SEC-TEN-12-13 | Given repeated calls with a revoked or unknown key above the stated threshold, when the threshold is passed, then an alert goes to the named owner. | TC-TEN05-004-S04 (security) | BE-10 |
| TEN05-004-AC08 | AC-SEC-TEN-12-14 | Given a device call, when the key is sent, then it is accepted only in the request header, never in the address or query text, and is not written to any access log. | TC-TEN05-004-S05 (security) | BE-01 |

Contract checks (C): the LLD test plan counts 1 for this story, named `TC-TEN05-004-C01` and on; they check the reply shape against the contract and are written in the test-pack card ST-TEN05-004-BE-07. LLD counts for this story: J 3, P 3, E 0, C 1, S 5.

## 3. What must exist first

This epic reserves no foundation sub-task (story number 000). What every slice stands on is the thin foundation of LLD section 6.0. Each item is built by another epic, so it is not a card here; until it exists the stand-in below is used in the tests.

| Item | Owner | Stand-in until it exists |
|---|---|---|
| `ApiKeyAuthenticationService`, `api_key_dependency`, `rate_limit_dependency`, `RateLimitService` | EPIC-SEC-01 (US-SEC01-001, 011) | Fake caller and in-memory counter |

Cards of other stories of this epic that these cards build on:

| Sub-task | What it is |
|---|---|
| ST-TEN05-002-BE-02 | KeySecretService (file `backend/libs/api_keys/services/key_secret_service.py`) |

## 4. Work order (test first)

Step 1 is the test-pack card ST-TEN05-004-BE-07: it writes every test case of section 2 as a failing test. Each later card starts from those tests and writes only what makes its own cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN05-004-BE-07 (test pack) | all cases of section 2 (J, P or E, S and C), as failing tests | none yet |
| 2 | ST-TEN05-004-BE-01 | TC-TEN05-004-S05 | `backend/libs/api_keys/services/presented_key_service.py`: PresentedKeyService |
| 3 | ST-TEN05-004-BE-02 | supporting test beside the file | `backend/libs/api_keys/ports/tenant_state_port.py`: TenantStatePort |
| 4 | ST-TEN05-004-BE-03 | supporting test beside the file | `backend/libs/api_keys/services/default_tenant_state_service.py`: DefaultTenantStateService |
| 5 | ST-TEN05-004-BE-04 | supporting test beside the file | `backend/libs/api_keys/ports/alert_port.py`: AlertPort |
| 6 | ST-TEN05-004-BE-05 | supporting test beside the file | `backend/libs/api_keys/services/log_alert_service.py`: LogAlertService |
| 7 | ST-TEN05-004-BE-06 | TC-TEN05-004-S01 | `backend/libs/api_keys/errors/key_refused_exception.py`: KeyRefusedException |
| 8 | ST-TEN05-004-BE-07 | TC-TEN05-004-J01, TC-TEN05-004-J02, TC-TEN05-004-J03, TC-TEN05-004-P01, TC-TEN05-004-P02, TC-TEN05-004-P03, TC-TEN05-004-S01, TC-TEN05-004-S02, TC-TEN05-004-S03 | `backend/libs/api_keys/services/key_verification_service.py`: KeyVerificationService |
| 9 | ST-TEN05-004-BE-08 | TC-TEN05-004-J02, TC-TEN05-004-P02 | `backend/libs/api_keys/policies/last_used_policy.py`: LastUsedPolicy |
| 10 | ST-TEN05-004-BE-09 | TC-TEN05-004-J02, TC-TEN05-004-P02 | `backend/libs/api_keys/services/last_used_service.py`: LastUsedService |
| 11 | ST-TEN05-004-BE-10 | TC-TEN05-004-S04 | `backend/libs/api_keys/services/key_refusal_monitor_service.py`: KeyRefusalMonitorService |

## 5. The sub-tasks

### ST-TEN05-004-BE-01 PresentedKeyService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/api_keys/services/presented_key_service.py` (New) |
| Classes and methods | PresentedKeyService: `parse` |
| What to do | Create the file named above. Takes the key from the request header only; a key found in the address or query text is refused and never logged (AC-SEC-TEN-12-14).<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | Reuse logging filter (EPIC-SEC-01) |
| Test first | TC-TEN05-004-S05 (file `backend/libs/api_keys/services/test_presented_key_service.py`); supporting tests without their own id carry story US-TEN05-004 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 Slice D, file table row (no steps table for this method) |
| OWASP | A02 · AC-SEC-TEN-12-14 · A key is accepted only in the request header, never in the address or query text, and is not written to any access log |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-004-S05 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S05` of `AC-SEC-TEN-12-14` passes, and `@owasp A02 AC-SEC-TEN-12-14` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that. |

### ST-TEN05-004-BE-02 TenantStatePort

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/api_keys/ports/tenant_state_port.py` (New) |
| Classes and methods | TenantStatePort (Protocol): `is_active` |
| What to do | Create the file named above. The interface to EPIC-PLT-01 (a suspended tenant stops device calls, P-D4).<br>Write only the promise (methods and types), no logic (rule B5). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-004-BE-07 |
| Test first | no case of its own (file `backend/libs/api_keys/ports/test_tenant_state_port.py`); supporting tests without their own id carry story US-TEN05-004 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 Slice D, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-004-BE-03 DefaultTenantStateService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/api_keys/services/default_tenant_state_service.py` (New) |
| Classes and methods | DefaultTenantStateService: `is_active` |
| What to do | Create the file named above. Stand-in: every tenant is active until PLT-01 fills the port.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-004-BE-07 |
| Test first | no case of its own (file `backend/libs/api_keys/services/test_default_tenant_state_service.py`); supporting tests without their own id carry story US-TEN05-004 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 Slice D, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-004-BE-04 AlertPort

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/api_keys/ports/alert_port.py` (New) |
| Classes and methods | AlertPort (Protocol): `raise_alert` |
| What to do | Create the file named above. The shared alert hook of EPIC-SEC-01 (AC-SEC-PLT-49), reached through a port because the alert owner is open.<br>Write only the promise (methods and types), no logic (rule B5). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-004-BE-07 |
| Test first | no case of its own (file `backend/libs/api_keys/ports/test_alert_port.py`); supporting tests without their own id carry story US-TEN05-004 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 Slice D, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-004-BE-05 LogAlertService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/api_keys/services/log_alert_service.py` (New) |
| Classes and methods | LogAlertService: `raise_alert` |
| What to do | Create the file named above. Stand-in: one masked structured log line at warning level.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-004-BE-07 |
| Test first | no case of its own (file `backend/libs/api_keys/services/test_log_alert_service.py`); supporting tests without their own id carry story US-TEN05-004 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 Slice D, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-004-BE-06 KeyRefusedException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/api_keys/errors/key_refused_exception.py` (New) |
| Classes and methods | KeyRefusedException |
| What to do | Create the file named above. One refusal result for an unknown, a revoked, a wrong and a suspended-tenant key (UNAUTHORIZED, HTTP 401).<br>Extend `BaseApiException` (Reuse BaseApiException, EPIC-SEC-01); the body names the field or code and never internal detail. |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-004-BE-07 |
| Test first | TC-TEN05-004-S01 (file `backend/libs/api_keys/errors/test_key_refused_exception.py`); supporting tests without their own id carry story US-TEN05-004 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 Slice D, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-004-S01 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-004-BE-07 KeyVerificationService

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/api_keys/services/key_verification_service.py` (New) |
| Classes and methods | KeyVerificationService: `verify`, `_from_cache`, `_from_database`, `_refuse` |
| What to do | Create the file named above. The interface of C-TEN05-07: `verify(presented_key, required_scope)` returns `VerifiedKey` (tenant, scope, limit) or raises `KeyRefusedException`. Constant-time compare; cache first, table on a miss. Per DR-05 this epic owns `KeyVerificationService`; EPIC-SEC-01 calls it, it does not build it.<br>Method steps (from the LLD, plain words):<br>1. Take the presented key from the header; a key found in the address or query text is refused<br>2. Split into key id and secret; hash the presented key<br>3. Look in the cache by key id; on a miss read the table by key id and fill the cache (60 seconds)<br>4. Compare the hashes in constant time; refuse if they differ, the key is Revoked, the key is unknown or the tenant is suspended, always with the same result<br>5. Check the scope against the route group the caller names (`device` or `admin`)<br>6. Update last used at most once a minute; the call is not delayed by it<br>7. On any refusal count it toward the alert; return `VerifiedKey` (tenant, scope, limit) on success<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7).<br>This is the test-pack card of the story: it holds the failing tests of section 2 (J, P or E, S and C cases) and closes the story when they all pass. |
| Depends on | ST-TEN05-004-BE-01 (PresentedKeyService.parse); ST-TEN05-002-BE-01 (KeyFormatPolicy.split); ST-TEN05-002-BE-02 (KeySecretService.hash_secret, KeySecretService.matches); ST-TEN05-003-BE-03 (KeyCacheService.get, KeyCacheService.put); ST-TEN05-001-BE-05 (DatabaseApiKeyRepository.find_by_key_id); ST-TEN05-004-BE-02 (TenantStatePort.is_active); ST-TEN05-004-BE-06 (KeyRefusedException); ST-TEN05-004-BE-09 (LastUsedService.touch); ST-TEN05-004-BE-10 (KeyRefusalMonitorService.count_refusal); Reuse ApiKeyAuthenticationService (EPIC-SEC-01); Reuse RateLimitService (EPIC-SEC-01); stand-in until it exists: Fake caller and in-memory counter |
| Test first | All cases: TC-TEN05-004-J01, TC-TEN05-004-P01, TC-TEN05-004-J02, TC-TEN05-004-P02, TC-TEN05-004-J03, TC-TEN05-004-P03, TC-TEN05-004-S01, TC-TEN05-004-S02, TC-TEN05-004-S03, TC-TEN05-004-S04, TC-TEN05-004-S05; contract checks TC-TEN05-004-C01. Unit cases (J) beside the code, API cases (P) in `backend/tests/api/`, end-to-end (E) in `backend/tests/e2e/`, security cases (S) in `backend/tests/security/` (results under `test-results/security/`); each written first as a failing test and made real as the control cards are built. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 Slice D, steps table `KeyVerificationService.verify` |
| OWASP | A01 · AC-SEC-TEN-12-04 · No valid session or key: refused with the standard error; the same answer for an unknown, a revoked and a wrong key; A04 · AC-SEC-TEN-12-11 · The 121st call in a minute for a key of 120 gets RATE_LIMITED and the key is not revoked; A04 · AC-SEC-TEN-12-08 · the check reads the cache first and the table on a miss; the entry was removed on revoke, so a revoked key is refused on the next call; A07 · AC-SEC-TEN-12-04 · one refusal result for unknown, revoked, wrong and suspended-tenant keys; the hash compare is constant-time (KeySecretService.matches, ST-TEN05-002-BE-02) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | every case of section 2 is written first and seen to fail, then passes as the other cards are built; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S01` of `AC-SEC-TEN-12-04`, `S02` of `AC-SEC-TEN-12-08`, `S03` of `AC-SEC-TEN-12-11` passes, and `@owasp A01 AC-SEC-TEN-12-04`, `@owasp A04 AC-SEC-TEN-12-11`, `@owasp A04 AC-SEC-TEN-12-08`, `@owasp A07 AC-SEC-TEN-12-04` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that; the results are saved under `test-results/`. |

### ST-TEN05-004-BE-08 LastUsedPolicy

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/api_keys/policies/last_used_policy.py` (New) |
| Classes and methods | LastUsedPolicy: `is_due` |
| What to do | Create the file named above. Write last used at most once a minute per key (value from settings).<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-004-BE-07 |
| Test first | TC-TEN05-004-J02, TC-TEN05-004-P02 (file `backend/libs/api_keys/policies/test_last_used_policy.py`); supporting tests without their own id carry story US-TEN05-004 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 Slice D, file table row (no steps table for this method) |
| Prevention checks | Date rule: the 'at most once a minute' comparison uses the shared clock and day helper in UTC; test with the clock at 23:00 local time. Other prevention rows: not applicable to this card. |
| Done when | tests TC-TEN05-004-J02, TC-TEN05-004-P02 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-004-BE-09 LastUsedService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/api_keys/services/last_used_service.py` (New) |
| Classes and methods | LastUsedService: `touch` |
| What to do | Create the file named above. Skips the write when the policy says not due; never blocks the call.<br>Method steps (from the LLD, plain words):<br>1. Ask `LastUsedPolicy.is_due(last_used_at, now)`; if not due, return<br>2. Write `last_used_at` through the repository and refresh the cache entry<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-004-BE-07 |
| Test first | TC-TEN05-004-J02, TC-TEN05-004-P02 (file `backend/libs/api_keys/services/test_last_used_service.py`); supporting tests without their own id carry story US-TEN05-004 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 Slice D, steps table `LastUsedService.touch` |
| Prevention checks | Date rule: time comes from the shared clock in UTC; test with the clock at 23:00 local time. Other prevention rows: not applicable to this card. |
| Done when | tests TC-TEN05-004-J02, TC-TEN05-004-P02 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-004-BE-10 KeyRefusalMonitorService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/api_keys/services/key_refusal_monitor_service.py` (New) |
| Classes and methods | KeyRefusalMonitorService: `count_refusal` |
| What to do | Create the file named above. Counts refusals per key id and per source address in Redis; above the threshold it calls `AlertPort.raise_alert` once per window. Per DR-18 the default threshold is 20 refusals from one key in 5 minutes (the story text says 10 in a minute); both numbers come from `ApiKeySettings`.<br>Method steps (from the LLD, plain words):<br>1. Add 1 to the Redis counter of the key id and of the source address for the window<br>2. If the count passes the threshold and no alert was raised in this window, call `AlertPort.raise_alert` with key id and count (never the presented secret)<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | Reuse alert hook (EPIC-SEC-01) |
| Test first | TC-TEN05-004-S04 (file `backend/libs/api_keys/services/test_key_refusal_monitor_service.py`); supporting tests without their own id carry story US-TEN05-004 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 Slice D, steps table `KeyRefusalMonitorService.count_refusal` |
| OWASP | A09 · AC-SEC-TEN-12-13 · Repeated calls with a revoked or unknown key above the threshold raise an alert to the named owner |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-004-S04 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S04` of `AC-SEC-TEN-12-13` passes, and `@owasp A09 AC-SEC-TEN-12-13` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN05-004-BE-01 | TEN05-004-AC08 | TC-TEN05-004-S05 | `backend/libs/api_keys/services/presented_key_service.py` | 6.4 Slice D |
| ST-TEN05-004-BE-02 | - | - | `backend/libs/api_keys/ports/tenant_state_port.py` | 6.4 Slice D |
| ST-TEN05-004-BE-03 | - | - | `backend/libs/api_keys/services/default_tenant_state_service.py` | 6.4 Slice D |
| ST-TEN05-004-BE-04 | - | - | `backend/libs/api_keys/ports/alert_port.py` | 6.4 Slice D |
| ST-TEN05-004-BE-05 | - | - | `backend/libs/api_keys/services/log_alert_service.py` | 6.4 Slice D |
| ST-TEN05-004-BE-06 | TEN05-004-AC04 | TC-TEN05-004-S01 | `backend/libs/api_keys/errors/key_refused_exception.py` | 6.4 Slice D |
| ST-TEN05-004-BE-07 | TEN05-004-AC01, TEN05-004-AC02, TEN05-004-AC03, TEN05-004-AC04, TEN05-004-AC05, TEN05-004-AC06 | TC-TEN05-004-J01, TC-TEN05-004-J02, TC-TEN05-004-J03, TC-TEN05-004-P01, TC-TEN05-004-P02, TC-TEN05-004-P03, TC-TEN05-004-S01, TC-TEN05-004-S02, TC-TEN05-004-S03 | `backend/libs/api_keys/services/key_verification_service.py` | 6.4 Slice D |
| ST-TEN05-004-BE-08 | TEN05-004-AC02 | TC-TEN05-004-J02, TC-TEN05-004-P02 | `backend/libs/api_keys/policies/last_used_policy.py` | 6.4 Slice D |
| ST-TEN05-004-BE-09 | TEN05-004-AC02 | TC-TEN05-004-J02, TC-TEN05-004-P02 | `backend/libs/api_keys/services/last_used_service.py` | 6.4 Slice D |
| ST-TEN05-004-BE-10 | TEN05-004-AC07 | TC-TEN05-004-S04 | `backend/libs/api_keys/services/key_refusal_monitor_service.py` | 6.4 Slice D |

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
