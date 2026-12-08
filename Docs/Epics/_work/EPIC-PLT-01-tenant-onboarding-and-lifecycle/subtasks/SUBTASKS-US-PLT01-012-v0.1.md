# Sub-tasks US-PLT01-012 A suspended or offboarded tenant's device calls are refused at once (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed. Sub-task IDs are fixed by the LLD; this document adds the detail and never changes an ID.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives one card per sub-task id that the LLD reserved for story US-PLT01-012. Pseudo-code does not exist yet (pass 2 of the LLD): each card says where its method steps are and gains the pseudo-code path later.

| Item | Value |
|---|---|
| Story | US-PLT01-012 - A suspended or offboarded tenant's device calls are refused at once (INT) |
| Epic | EPIC-PLT-01 Tenant onboarding and lifecycle |
| Built from | LLD `LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md` (pass 1, 5 Dec 2026); `stories.json`; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22, the register wins where the LLD differs); skill create-subtasks v1.3 |
| Sub-tasks (cards) | 2: 012-IN-01 to 012-IN-02 |
| Acceptance criteria | 5 (2 security) |
| Contracts used | none |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-PLT01-012-<letter><nn>`. J: unit test beside the code (Vitest); P: pytest API or chain test in `backend/tests/api`; E: journey (Playwright or the chain test of the same card); S: security test in `backend/tests/security` (back end) or the Playwright security case of the story (front end); results are saved under `test-results/security/`. Security criteria are counted separately; the J/P/E numbers count only the other criteria.

| Criterion | Epic criterion | What it means | Chain test (P) | Journey test (E) | Sub-task that makes it pass |
|---|---|---|---|---|---|
| AC-US-PLT01-012-01 | AC-PLT-04-03 | Given an Active tenant, when the Super Administrator suspends it, then an API call with a key of that tenant is refused at once with TENANT_SUSPENDED and no data is deleted. | TC-PLT01-012-P01 | TC-PLT01-012-E01 | ST-PLT01-012-IN-02; tests in ST-PLT01-012-IN-02 |
| AC-US-PLT01-012-02 | AC-PLT-04-05 | Given a Suspended tenant, when it is reactivated, then API calls are allowed again and all employees and data are as they were. | TC-PLT01-012-P02 | TC-PLT01-012-E02 | ST-PLT01-012-IN-02; tests in ST-PLT01-012-IN-02 |
| AC-US-PLT01-012-03 | AC-PLT-04-08 | Given a completed offboarding, when a call arrives with a key of the tenant, then it is refused and the tenant's face templates and API keys no longer exist. | TC-PLT01-012-P03 | TC-PLT01-012-E03 | ST-PLT01-012-IN-02; tests in ST-PLT01-012-IN-02 |
| AC-US-PLT01-012-04 | AC-SEC-PLT-04-06 | Given a tenant that was suspended or offboarded, when a call arrives with any of its keys, including a key held in the cache, then it is refused with the suspended reply from the next request on, for every key of the tenant. | TC-PLT01-012-S01 (security suite) | - | ST-PLT01-012-IN-02; tests in ST-PLT01-012-IN-02 |
| AC-US-PLT01-012-05 | AC-SEC-PLT-04-07 | Given an offboarded tenant, when any role calls any route for its templates or keys, then nothing is returned; the face templates and keys no longer exist. | TC-PLT01-012-S02 (security suite) | - | ST-PLT01-012-IN-02; tests in ST-PLT01-012-IN-02 |

## 3. What must exist first

Foundation and stand-ins from LLD section 6.0 that this story's tests depend on. This epic reserves no foundation sub-task (no `ST-PLT01-000-..` ids); each item is built by the owner shown or replaced by the stand-in.

An end-to-end story also needs the build of the other stories of the epic (LLD section 9, steps 1 to 7) or the stand-ins of LLD section 8.1; it adds no product code.

| Foundation item | Owner | Stand-in until it exists |
|---|---|---|
| Standard failure body, exception handler, AuditService, IdempotencyGuard, UnitOfWork, KeyCacheService, TenantScopeService | EPIC-SEC-01 | In-memory fakes in `tests/` only |

## 4. Work order (test first)

The test-pack card goes first; every other card starts by turning its own cases from that card into real tests, then writes the code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-PLT01-012-IN-02 | all cases of the story (section 2), as failing placeholders | the test files named in the card |
| 2 | ST-PLT01-012-IN-01 | unit test beside the code | FakeKeyCheck, FakeTemplateStore, FakeKeyStore |

## 5. The sub-tasks

Sizes are relative (Small, Medium, Large); hours are shared out at sprint planning, never here.

### ST-PLT01-012-IN-01 tenant_chain_fakes.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/tenant_chain_fakes.py` - New [not on disk yet] |
| Classes and methods | FakeKeyCheck, FakeTemplateStore, FakeKeyStore (stand-ins; TENANT_SUSPENDED read from one place) |
| What to do | 1. Create `backend/tests/api/tenant_chain_fakes.py` with the tests: FakeKeyCheck, FakeTemplateStore, FakeKeyStore. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built.<br>2. LLD note: stand-ins; TENANT_SUSPENDED read from one place. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Supporting test card of the story (the closing card is ST-PLT01-012-IN-02). Cases it holds: FakeKeyCheck, FakeTemplateStore, FakeKeyStore (stand-ins; TENANT_SUSPENDED read from one place). Criteria it proves: see section 2. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

### ST-PLT01-012-IN-02 test_suspended_calls_api.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_suspended_calls_api.py` - New [not on disk yet] |
| Classes and methods | test_suspend_refuses_every_key_incl_cached, test_reactivate_allows, test_offboard_refuses_and_removes, test_cache_not_cleared_fails |
| What to do | 1. Create `backend/tests/api/test_suspended_calls_api.py` with the tests: test_suspend_refuses_every_key_incl_cached, test_reactivate_allows, test_offboard_refuses_and_removes, test_cache_not_cleared_fails. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | This card closes the story's tests. It holds test_suspend_refuses_every_key_incl_cached, test_reactivate_allows, test_offboard_refuses_and_removes, test_cache_not_cleared_fails. Test cases of the story: TC-PLT01-012-S01, TC-PLT01-012-S02, TC-PLT01-012-P01, TC-PLT01-012-E01, TC-PLT01-012-P02, TC-PLT01-012-E02, TC-PLT01-012-P03, TC-PLT01-012-E03. Each is written first as a placeholder from the Given / When / Then of section 2; the S cases run in the security suite and save under `test-results/security/`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| OWASP | A01 · AC-SEC-PLT-04-06 · test_suspend_refuses_every_key_incl_cached and test_cache_not_cleared_fails prove a cached key is refused<br>A02 · AC-SEC-PLT-04-07 · test_offboard_refuses_and_removes proves templates and keys no longer exist for any role |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-012-S01` of `AC-SEC-PLT-04-06` passes, and `@owasp A01 AC-SEC-PLT-04-06` is in the class block of the pseudo-code; the security test `TC-PLT01-012-S02` of `AC-SEC-PLT-04-07` passes, and `@owasp A02 AC-SEC-PLT-04-07` is in the class block of the pseudo-code. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-PLT01-012-IN-01 | - | - | `backend/tests/api/tenant_chain_fakes.py` | LLD S9 |
| ST-PLT01-012-IN-02 | AC-US-PLT01-012-01, AC-US-PLT01-012-02, AC-US-PLT01-012-03, AC-US-PLT01-012-04, AC-US-PLT01-012-05 | TC-PLT01-012-P01, TC-PLT01-012-E01, TC-PLT01-012-P02, TC-PLT01-012-E02, TC-PLT01-012-P03, TC-PLT01-012-E03, TC-PLT01-012-S01, TC-PLT01-012-S02 | `backend/tests/api/test_suspended_calls_api.py` | LLD S9 |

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
| 1 | TBD-PLT01-01: Retention and what is deleted at offboarding; delete-all call of other epics | {blue}`TenantDataRemovalPort`; `usage_retention_months` = 12 setting{/blue} |  |
| 2 | TBD-PLT01-08: 'At once' and the device reply | {blue}Cache cleared on every change; TENANT_SUSPENDED through `TenantStatusPort`{/blue} |  |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-tasks, from LLD pass 1 (no pseudo-code yet) | Deepmindz |
