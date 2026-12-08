# Sub-tasks US-PLT02-005 Calls over the tenant's limit are refused with 429 and the quota headers (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed. Sub-task IDs are fixed by the LLD; this document adds the detail and never changes an ID.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives one card per sub-task id that the LLD reserved for story US-PLT02-005. Pseudo-code does not exist yet (pass 2 of the LLD): each card says where its method steps are and gains the pseudo-code path later.

| Item | Value |
|---|---|
| Story | US-PLT02-005 - Calls over the tenant's limit are refused with 429 and the quota headers (BE) |
| Epic | EPIC-PLT-02 Tenant limits and features |
| Built from | LLD `LLD-EPIC-PLT-02-limits-and-features-v0.1.md` (pass 1, 5 Dec 2026); `stories.json`; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22, the register wins where the LLD differs); skill create-subtasks v1.3 |
| Sub-tasks (cards) | 8: 005-BE-01 to 005-BE-08 |
| Acceptance criteria | 5 (2 security) |
| Contracts used | none |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-PLT02-005-<letter><nn>`. J: unit test beside the code (pytest); P: pytest API or chain test in `backend/tests/api`; S: security test in `backend/tests/security` (back end) or the Playwright security case of the story (front end); results are saved under `test-results/security/`. Security criteria are counted separately; the J/P/E numbers count only the other criteria.

| Criterion | Epic criterion | What it means | Unit test (J) | API test (P) | Sub-task that makes it pass |
|---|---|---|---|---|---|
| AC-US-PLT02-005-01 | AC-PLT-06-06 | Given a tenant with a limit of N requests per minute per API key, when a key makes the (N plus 1)th call in that minute, then the call is refused with HTTP 429 and the reply RATE_LIMIT_EXCEEDED. | TC-PLT02-005-J01 | TC-PLT02-005-P01 | ST-PLT02-005-BE-01, ST-PLT02-005-BE-03, ST-PLT02-005-BE-06, ST-PLT02-005-BE-07; tests in ST-PLT02-005-BE-08 |
| AC-US-PLT02-005-02 | AC-PLT-06-07 | Given any reply of the device API for a key with a limit, when it is read, then it carries headers showing the limit and the remaining quota; on the refusal it also says when to retry. | TC-PLT02-005-J02 | TC-PLT02-005-P02 | ST-PLT02-005-BE-06; tests in ST-PLT02-005-BE-08 |
| AC-US-PLT02-005-03 | AC-PLT-06-08 | Given tenant A is over its limit, when tenant B makes calls, then B's calls are not slowed or refused because of A. | TC-PLT02-005-J03 | TC-PLT02-005-P03 | ST-PLT02-005-BE-01, ST-PLT02-005-BE-07; tests in ST-PLT02-005-BE-08 |
| AC-US-PLT02-005-04 | AC-SEC-PLT-06-04 | Given a limit of N per minute per key, when a caller sends more than N calls in a minute with one key, then the extra calls are refused and the reply carries only the limit, the remaining quota and the retry hint, no other tenant's figures and no internal detail. | TC-PLT02-005-S01 (security suite) | - | ST-PLT02-005-BE-06, ST-PLT02-005-BE-07; tests in ST-PLT02-005-BE-08 |
| AC-US-PLT02-005-05 | AC-SEC-PLT-06-09 | Given an error inside the limit or permission check (for example the counter store is down), when a call arrives, then it is refused with the standard error, never allowed without a limit. | TC-PLT02-005-S02 (security suite) | - | ST-PLT02-005-BE-05; tests in ST-PLT02-005-BE-08 |

## 3. What must exist first

Foundation and stand-ins from LLD section 6.0 that this story's tests depend on. This epic reserves no foundation sub-task (no `ST-PLT02-000-..` ids); each item is built by the owner shown or replaced by the stand-in.

| Foundation item | Owner | Stand-in until it exists |
|---|---|---|
| Standard failure body and exception handler; UnitOfWork; AuditService | EPIC-SEC-01 | In-memory fakes in `tests/` only |

## 4. Work order (test first)

The test-pack card goes first; every other card starts by turning its own cases from that card into real tests, then writes the code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-PLT02-005-BE-08 | all cases of the story (section 2), as failing placeholders | the test files named in the card |
| 2 | ST-PLT02-005-BE-03 | TC-PLT02-005-J01, TC-PLT02-005-P01 | LimitReplyCode.RATE_LIMIT_EXCEEDED, LimitReplyCode.ALLOWANCE_EXCEEDED, LimitReplyCode.FEATURE_NOT_ENABLED |
| 3 | ST-PLT02-005-BE-04 | unit test beside the code | LimitCheckFailedException |
| 4 | ST-PLT02-005-BE-02 | unit test beside the code | LimitsReaderPort.rate_limit_for, LimitsReaderPort.allowance_for |
| 5 | ST-PLT02-005-BE-01 | TC-PLT02-005-J01, TC-PLT02-005-P01, TC-PLT02-005-J03, TC-PLT02-005-P03 | EffectiveLimitService.rate_limit_for, EffectiveLimitService.allowance_for |
| 6 | ST-PLT02-005-BE-05 | TC-PLT02-005-S02 | limits_reader_dependency.read_effective_limit |
| 7 | ST-PLT02-005-BE-06 | TC-PLT02-005-J01, TC-PLT02-005-P01, TC-PLT02-005-J02, TC-PLT02-005-P02, TC-PLT02-005-S01 | rate_limit_dependency.apply_limit, rate_limit_dependency.set_limit_headers |
| 8 | ST-PLT02-005-BE-07 | TC-PLT02-005-J01, TC-PLT02-005-P01, TC-PLT02-005-J03, TC-PLT02-005-P03, TC-PLT02-005-S01 | RateLimitService.check |

## 5. The sub-tasks

Sizes are relative (Small, Medium, Large); hours are shared out at sprint planning, never here.

### ST-PLT02-005-BE-01 EffectiveLimitService: rate_limit_for, allowance_for

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/tenants/services/effective_limit_service.py` - New [not on disk yet] |
| Classes and methods | EffectiveLimitService: rate_limit_for, allowance_for |
| What to do | 1. Create `backend/libs/tenants/services/effective_limit_service.py` with EffectiveLimitService.rate_limit_for, EffectiveLimitService.allowance_for. Keep the class under 250 lines and each method under 30; call the repositories, ports and platform classes named in the steps below.<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S3, steps of EffectiveLimitService.rate_limit_for, step 1: The tenant comes from the verified key, never from the body.<br>- LLD S3, steps of EffectiveLimitService.rate_limit_for, step 2: Read the tenant's requests_per_minute (default 600 when absent, Annex D.1).<br>- LLD S3, steps of EffectiveLimitService.rate_limit_for, step 3: If the key carries its own lower value, use the lower; the tenant value is the ceiling (assumed, TBD-PLT02-08).<br>- LLD S3, steps of EffectiveLimitService.rate_limit_for, step 4: Any error in the lookup raises LimitCheckFailedException; the dependency refuses with the standard error (control step for AC-SEC-PLT-06-09).<br>- LLD S3, steps of EffectiveLimitService.rate_limit_for, step 5: RateLimitService counts the call for this key and this minute; over the limit gives 429 with the code from LimitReplyCode (control step for AC-SEC-PLT-06-04). |
| Depends on | Reuse TenantScopeService (EPIC-SEC-01); ST-PLT01-002-BE-05 (TenantLimitsRepository, EPIC-PLT-01); ST-PLT02-006-BE-02 (LimitsSettings); ST-PLT02-005-BE-05 (limits_reader_dependency); ST-PLT02-005-BE-07 (Reuse RateLimitService (EPIC-SEC-01)); ST-PLT02-005-BE-06 (Reuse rate_limit_dependency (EPIC-SEC-01)) |
| Test first | Write first, in the closing card's file: TC-PLT02-005-J01, TC-PLT02-005-P01, TC-PLT02-005-J03, TC-PLT02-005-P03. Closing card: ST-PLT02-005-BE-08. Own unit test beside the code: `backend/libs/tenants/services/test_effective_limit_service.py` (no TC id of its own; it carries story US-PLT02-005 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3, table 'Steps: EffectiveLimitService.rate_limit_for (US-PLT02-005)'. When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-005-BE-02 LimitsReaderPort: rate_limit_for, allowance_for

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/tenants/ports/limits_reader_port.py` - New [not on disk yet] |
| Classes and methods | LimitsReaderPort: rate_limit_for, allowance_for (Protocol for EPIC-API-05) |
| What to do | 1. Create `backend/libs/tenants/ports/limits_reader_port.py` with LimitsReaderPort.rate_limit_for, LimitsReaderPort.allowance_for as a Protocol. The library calls the port; the adapter in the app wires the other library (layer rule B3).<br>2. LLD note: Protocol for EPIC-API-05. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: no TC id of its own (supporting card). Closing card: ST-PLT02-005-BE-08. Own unit test beside the code: `backend/libs/tenants/ports/test_limits_reader_port.py` (no TC id of its own; it carries story US-PLT02-005 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-005-BE-03 LimitReplyCode: RATE_LIMIT_EXCEEDED, ALLOWANCE_EXCEEDED, FEATURE_NOT_ENABLED

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/tenants/enums/limit_reply_code_enum.py` - New [not on disk yet] |
| Classes and methods | LimitReplyCode: RATE_LIMIT_EXCEEDED, ALLOWANCE_EXCEEDED, FEATURE_NOT_ENABLED (the one place the codes are read (TBD-PLT02-01)) |
| What to do | 1. Create `backend/libs/tenants/enums/limit_reply_code_enum.py` with LimitReplyCode.RATE_LIMIT_EXCEEDED, LimitReplyCode.ALLOWANCE_EXCEEDED, LimitReplyCode.FEATURE_NOT_ENABLED. Values only; no logic.<br>2. LLD note: the one place the codes are read (TBD-PLT02-01). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT02-005-J01, TC-PLT02-005-P01. Closing card: ST-PLT02-005-BE-08. No unit test of its own (declarations only); covered by the cases above. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-005-BE-04 LimitCheckFailedException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/tenants/errors/limit_check_failed_exception.py` - New [not on disk yet] |
| Classes and methods | LimitCheckFailedException |
| What to do | 1. Create `backend/libs/tenants/errors/limit_check_failed_exception.py` with LimitCheckFailedException. It carries the code the standard failure body shows; no internal detail in the message. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: no TC id of its own (supporting card). Closing card: ST-PLT02-005-BE-08. Own unit test beside the code: `backend/libs/tenants/errors/test_limit_check_failed_exception.py` (no TC id of its own; it carries story US-PLT02-005 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-005-BE-05 limits_reader_dependency: read_effective_limit

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/dependencies/limits_reader_dependency.py` - New [not on disk yet] |
| Classes and methods | limits_reader_dependency: read_effective_limit (fails closed) |
| What to do | 1. Create `backend/apps/recognition_api/dependencies/limits_reader_dependency.py` with limits_reader_dependency.read_effective_limit. A thin function: call the platform class, return or refuse; no business rule.<br>2. LLD note: fails closed.<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S3, steps of EffectiveLimitService.rate_limit_for, step 4: Any error in the lookup raises LimitCheckFailedException; the dependency refuses with the standard error (control step for AC-SEC-PLT-06-09). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT02-005-S02. Closing card: ST-PLT02-005-BE-08. Own unit test beside the code: `backend/apps/recognition_api/dependencies/test_limits_reader_dependency.py` (no TC id of its own; it carries story US-PLT02-005 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3, table 'Steps: EffectiveLimitService.rate_limit_for (US-PLT02-005)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A04 · AC-SEC-PLT-06-09 · A failed limit lookup or counter store refuses the call and never allows it without a limit |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT02-005-S02` of `AC-SEC-PLT-06-09` passes, and `@owasp A04 AC-SEC-PLT-06-09` is in the class block of the pseudo-code. |
| Prevention checks | Branch table: lookup ok -> limit; lookup error or store down -> standard refusal, never allowed (TC-PLT02-005-S02, `test_counter_store_down_refuses`); limit exceeded -> 429 (TC-PLT02-005-S01). Late call: a call that arrives after a limit change reads the new value (S of AC-SEC-PLT-06-06). Others: not applicable. |

### ST-PLT02-005-BE-06 rate_limit_dependency: apply_limit, set_limit_headers

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/dependencies/rate_limit_dependency.py` - Reuse (EPIC-SEC-01, EPIC-API-05) - wire and test |
| Classes and methods | rate_limit_dependency: apply_limit, set_limit_headers (headers carry only this key's limit, remaining, retry hint) |
| What to do | 1. Do not rebuild rate_limit_dependency: it is made by EPIC-SEC-01. This card uses rate_limit_dependency.apply_limit, rate_limit_dependency.set_limit_headers in EffectiveLimitService.rate_limit_for and tests only the behaviour this story needs (the call, its result, its failure).<br>2. If EPIC-SEC-01 has not built it yet, use the in-memory fake of `tests/` named in LLD section 6.0; no product stand-in.<br>3. LLD note: headers carry only this key's limit, remaining, retry hint.<br>4. Steps from the LLD for these methods (plain words):<br>- LLD S3, steps of EffectiveLimitService.rate_limit_for, step 5: RateLimitService counts the call for this key and this minute; over the limit gives 429 with the code from LimitReplyCode (control step for AC-SEC-PLT-06-04). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT02-005-J01, TC-PLT02-005-P01, TC-PLT02-005-J02, TC-PLT02-005-P02, TC-PLT02-005-S01. Closing card: ST-PLT02-005-BE-08. Behaviour test of the call only (no TC id of its own). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3, table 'Steps: EffectiveLimitService.rate_limit_for (US-PLT02-005)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A05 · AC-SEC-PLT-06-04 · Over-limit reply headers hold only limit, remaining and retry hint; no internal detail or other tenant's figure |
| Done when | the behaviour test passes through the real class (or the named fake) and nothing is rebuilt here; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT02-005-S01` of `AC-SEC-PLT-06-04` passes, and `@owasp A05 AC-SEC-PLT-06-04` is in the class block of the pseudo-code. |
| Prevention checks | Branch table: within limit -> headers added; over limit -> 429 with limit, remaining and retry hint only (TC-PLT02-005-S01); lookup error -> standard refusal (TC-PLT02-005-S02). Others: not applicable. |

### ST-PLT02-005-BE-07 RateLimitService: check

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/cache/services/rate_limit_service.py` - Reuse (EPIC-SEC-01) |
| Classes and methods | RateLimitService: check (count per key per minute; fail closed) |
| What to do | 1. Do not rebuild RateLimitService: it is made by EPIC-SEC-01. This card uses RateLimitService.check in EffectiveLimitService.rate_limit_for and tests only the behaviour this story needs (the call, its result, its failure).<br>2. If EPIC-SEC-01 has not built it yet, use the in-memory fake of `tests/` named in LLD section 6.0; no product stand-in.<br>3. LLD note: count per key per minute; fail closed.<br>4. Steps from the LLD for these methods (plain words):<br>- LLD S3, steps of EffectiveLimitService.rate_limit_for, step 5: RateLimitService counts the call for this key and this minute; over the limit gives 429 with the code from LimitReplyCode (control step for AC-SEC-PLT-06-04). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT02-005-J01, TC-PLT02-005-P01, TC-PLT02-005-J03, TC-PLT02-005-P03, TC-PLT02-005-S01. Closing card: ST-PLT02-005-BE-08. Behaviour test of the call only (no TC id of its own). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3, table 'Steps: EffectiveLimitService.rate_limit_for (US-PLT02-005)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A04 · AC-SEC-PLT-06-04 · A call over the limit is refused with 429; the reply carries only this key's limit, remaining quota and retry hint |
| Done when | the behaviour test passes through the real class (or the named fake) and nothing is rebuilt here; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT02-005-S01` of `AC-SEC-PLT-06-04` passes, and `@owasp A04 AC-SEC-PLT-06-04` is in the class block of the pseudo-code. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-005-BE-08 test_rate_limit_api.py

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/api/test_rate_limit_api.py` - New [not on disk yet] |
| Classes and methods | test_n_plus_one_is_429, test_headers_on_every_reply, test_tenant_b_not_slowed, test_counter_store_down_refuses |
| What to do | 1. Create `backend/tests/api/test_rate_limit_api.py` with the tests: test_n_plus_one_is_429, test_headers_on_every_reply, test_tenant_b_not_slowed, test_counter_store_down_refuses. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | This card closes the story's tests. It holds test_n_plus_one_is_429, test_headers_on_every_reply, test_tenant_b_not_slowed, test_counter_store_down_refuses. Test cases of the story: TC-PLT02-005-S01, TC-PLT02-005-S02, TC-PLT02-005-J01, TC-PLT02-005-P01, TC-PLT02-005-J02, TC-PLT02-005-P02, TC-PLT02-005-J03, TC-PLT02-005-P03. Each is written first as a placeholder from the Given / When / Then of section 2; the S cases run in the security suite and save under `test-results/security/`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-PLT02-005-BE-01 | AC-US-PLT02-005-01, AC-US-PLT02-005-03 | TC-PLT02-005-J01, TC-PLT02-005-P01, TC-PLT02-005-J03, TC-PLT02-005-P03 | `backend/libs/tenants/services/effective_limit_service.py` | LLD S3 |
| ST-PLT02-005-BE-02 | - | - | `backend/libs/tenants/ports/limits_reader_port.py` | LLD S3 |
| ST-PLT02-005-BE-03 | AC-US-PLT02-005-01 | TC-PLT02-005-J01, TC-PLT02-005-P01 | `backend/libs/tenants/enums/limit_reply_code_enum.py` | LLD S3 |
| ST-PLT02-005-BE-04 | - | - | `backend/libs/tenants/errors/limit_check_failed_exception.py` | LLD S3 |
| ST-PLT02-005-BE-05 | AC-US-PLT02-005-05 | TC-PLT02-005-S02 | `backend/apps/recognition_api/dependencies/limits_reader_dependency.py` | LLD S3 |
| ST-PLT02-005-BE-06 | AC-US-PLT02-005-01, AC-US-PLT02-005-02, AC-US-PLT02-005-04 | TC-PLT02-005-J01, TC-PLT02-005-P01, TC-PLT02-005-J02, TC-PLT02-005-P02, TC-PLT02-005-S01 | `backend/apps/recognition_api/dependencies/rate_limit_dependency.py` | LLD S3 |
| ST-PLT02-005-BE-07 | AC-US-PLT02-005-01, AC-US-PLT02-005-03, AC-US-PLT02-005-04 | TC-PLT02-005-J01, TC-PLT02-005-P01, TC-PLT02-005-J03, TC-PLT02-005-P03, TC-PLT02-005-S01 | `backend/libs/cache/services/rate_limit_service.py` | LLD S3 |
| ST-PLT02-005-BE-08 | - | - | `backend/tests/api/test_rate_limit_api.py` | LLD S3 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists the card names the file. Until then the card's steps are the plan.
- Test first: write the cases of the card's Test first row before the code. The test-pack card closes the story's tests.
- Update the LLD with the code; `@status` moves pseudo -> elaborated -> built, and a class with an OWASP row is not marked built before its security test passes and `@owasp` is in the class block.
- Reuse the platform classes named on the cards (`Reuse <class> (EPIC-...)`); never build a copy (DR-01).
- Files stay under 250 lines a class and 30 lines a method. No secrets, passwords, links or e-mail addresses in logs.
- Wording: secure coding baseline; the OWASP codes are an internal tag, not a compliance claim.

## 8. Open points

| # | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | TBD-PLT02-01: Reply code RATE_LIMIT_EXCEEDED or RATE_LIMITED | {blue}One enum `LimitReplyCode`; default RATE_LIMIT_EXCEEDED{/blue} |  |
| 2 | TBD-PLT02-02: Defaults and allowed range of the limits | {blue}Range checks read from `LimitsSettings`; default 600; range {blue}1 to 100000 per minute (Suggested){/blue}{/blue} |  |
| 3 | TBD-PLT02-08: Tenant limit or key limit | {blue}Tenant limit is the ceiling; the lower value wins{/blue} |  |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-tasks, from LLD pass 1 (no pseudo-code yet) | Deepmindz |
