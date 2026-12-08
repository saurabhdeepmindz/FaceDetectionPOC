# Sub-tasks US-PLT02-004 A saved change applies from the next request and is recorded (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed. Sub-task IDs are fixed by the LLD; this document adds the detail and never changes an ID.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives one card per sub-task id that the LLD reserved for story US-PLT02-004. Pseudo-code does not exist yet (pass 2 of the LLD): each card says where its method steps are and gains the pseudo-code path later.

| Item | Value |
|---|---|
| Story | US-PLT02-004 - A saved change applies from the next request and is recorded (BE) |
| Epic | EPIC-PLT-02 Tenant limits and features |
| Built from | LLD `LLD-EPIC-PLT-02-limits-and-features-v0.1.md` (pass 1, 5 Dec 2026); `stories.json`; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22, the register wins where the LLD differs); skill create-subtasks v1.3 |
| Sub-tasks (cards) | 5: 004-BE-01 to 004-BE-05 |
| Acceptance criteria | 1 (1 security) |
| Contracts used | none |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-PLT02-004-<letter><nn>`. J: unit test beside the code (pytest); P: pytest API or chain test in `backend/tests/api`; S: security test in `backend/tests/security` (back end) or the Playwright security case of the story (front end); results are saved under `test-results/security/`. Security criteria are counted separately; the J/P/E numbers count only the other criteria.

| Criterion | Epic criterion | What it means | Unit test (J) | API test (P) | Sub-task that makes it pass |
|---|---|---|---|---|---|
| AC-US-PLT02-004-01 | AC-SEC-PLT-06-06 | Given a role or permission change or a limit change, when the next request arrives, then the new value is in force, and an entry with who, what, when, the tenant, the old and new values and the result is written; the entry cannot be changed unseen. | TC-PLT02-004-S01 (security suite) | - | ST-PLT02-004-BE-01; tests in ST-PLT02-004-BE-05 |

## 3. What must exist first

Foundation and stand-ins from LLD section 6.0 that this story's tests depend on. This epic reserves no foundation sub-task (no `ST-PLT02-000-..` ids); each item is built by the owner shown or replaced by the stand-in.

| Foundation item | Owner | Stand-in until it exists |
|---|---|---|
| Standard failure body and exception handler; UnitOfWork; AuditService | EPIC-SEC-01 | In-memory fakes in `tests/` only |

## 4. Work order (test first)

The test-pack card goes first; every other card starts by turning its own cases from that card into real tests, then writes the code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-PLT02-004-BE-05 | all cases of the story (section 2), as failing placeholders | the test files named in the card |
| 2 | ST-PLT02-004-BE-02 | unit test beside the code | LimitsCachePort.invalidate |
| 3 | ST-PLT02-004-BE-01 | TC-PLT02-004-S01 | LimitsChangeService.record_change, LimitsChangeService.refresh_after_commit |
| 4 | ST-PLT02-004-BE-03 | unit test beside the code | limits_wiring_dependency.build_limits_service, limits_wiring_dependency.LimitsCacheAdapter.invalidate |
| 5 | ST-PLT02-004-BE-04 | unit test beside the code | AuditService.record_event |

## 5. The sub-tasks

Sizes are relative (Small, Medium, Large); hours are shared out at sprint planning, never here.

### ST-PLT02-004-BE-01 LimitsChangeService: record_change, refresh_after_commit

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/tenants/services/limits_change_service.py` - New [not on disk yet] |
| Classes and methods | LimitsChangeService: record_change, refresh_after_commit |
| What to do | 1. Create `backend/libs/tenants/services/limits_change_service.py` with LimitsChangeService.record_change, LimitsChangeService.refresh_after_commit. Keep the class under 250 lines and each method under 30; call the repositories, ports and platform classes named in the steps below.<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S2, steps of LimitsService.save_limits_and_features, step 5: In the same unit of work replace the switches and write the audit entry with old and new values; a failure anywhere undoes both parts (control step for AC-SEC-PLT-06-08).<br>- LLD S2, steps of LimitsService.save_limits_and_features, step 6: After the commit ask for the cache refresh (slice S3) and answer with the saved values, the new version and applied_from. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT02-004-S01. Closing card: ST-PLT02-004-BE-05. Own unit test beside the code: `backend/libs/tenants/services/test_limits_change_service.py` (no TC id of its own; it carries story US-PLT02-004 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, table 'Steps: LimitsService.save_limits_and_features (US-PLT02-003)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A09 · AC-SEC-PLT-06-06 · Each change of limits or switches is recorded with who, what, when, tenant, old and new values and result; the entry cannot be changed unseen<br>A09 · AC-SEC-PLT-06-06 · The new value is in force from the next request, and the first request after a save is tested to see it |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT02-004-S01` of `AC-SEC-PLT-06-06` passes, and `@owasp A09 AC-SEC-PLT-06-06` is in the class block of the pseudo-code. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-004-BE-02 LimitsCachePort: invalidate

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/tenants/ports/limits_cache_port.py` - New [not on disk yet] |
| Classes and methods | LimitsCachePort: invalidate (Protocol; adapter in the app wiring) |
| What to do | 1. Create `backend/libs/tenants/ports/limits_cache_port.py` with LimitsCachePort.invalidate as a Protocol. The library calls the port; the adapter in the app wires the other library (layer rule B3).<br>2. LLD note: Protocol; adapter in the app wiring. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: no TC id of its own (supporting card). Closing card: ST-PLT02-004-BE-05. Own unit test beside the code: `backend/libs/tenants/ports/test_limits_cache_port.py` (no TC id of its own; it carries story US-PLT02-004 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-004-BE-03 limits_wiring_dependency: build_limits_service, LimitsCacheAdapter.invalidate

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/dependencies/limits_wiring_dependency.py` - New (per DR-05; LLD says adapter calls KeyCacheService owned by EPIC-SEC-01 and EPIC-API-05) [not on disk yet] |
| Classes and methods | limits_wiring_dependency: build_limits_service, LimitsCacheAdapter.invalidate (adapter calls KeyCacheService of libs/cache) |
| What to do | 1. Create `backend/apps/admin_api/dependencies/limits_wiring_dependency.py` with limits_wiring_dependency.build_limits_service, limits_wiring_dependency.LimitsCacheAdapter.invalidate. A thin function: call the platform class, return or refuse; no business rule.<br>2. LLD note: adapter calls KeyCacheService of libs/cache.<br>3. Per DR-05: LimitsCacheAdapter.invalidate calls KeyCacheService, which EPIC-TEN-05 owns (DR-05). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: no TC id of its own (supporting card). Closing card: ST-PLT02-004-BE-05. Own unit test beside the code: `backend/apps/admin_api/dependencies/test_limits_wiring_dependency.py` (no TC id of its own; it carries story US-PLT02-004 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-004-BE-04 AuditService: record_event

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/audit/services/audit_service.py` - Reuse (EPIC-SEC-01) - call and test |
| Classes and methods | AuditService: record_event (no new code; behaviour test: entry with who, what, when, tenant, old and new values, result) |
| What to do | 1. Do not rebuild AuditService: it is made by EPIC-SEC-01. This card uses AuditService.record_event in LimitsService.save_limits_and_features, AllowanceWarningService.evaluate_all and tests only the behaviour this story needs (the call, its result, its failure).<br>2. If EPIC-SEC-01 has not built it yet, use the in-memory fake of `tests/` named in LLD section 6.0; no product stand-in.<br>3. LLD note: no new code; behaviour test: entry with who, what, when, tenant, old and new values, result.<br>4. Steps from the LLD for these methods (plain words):<br>- LLD S2, steps of LimitsService.save_limits_and_features, step 1: Guard: only a Platform Super Administrator passes; any other caller is refused and an audit entry is written (control step for AC-SEC-PLT-06-01).<br>- LLD S4, steps of AllowanceWarningService.evaluate_all, step 5: Write the audit entry; when the month changes the new month has no flag, so a new warning can come. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: no TC id of its own (supporting card). Closing card: ST-PLT02-004-BE-05. Behaviour test of the call only (no TC id of its own). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, table 'Steps: LimitsService.save_limits_and_features (US-PLT02-003)' (steps that call this class); LLD S4, table 'Steps: AllowanceWarningService.evaluate_all (US-PLT02-008)' (steps that call this class). When pass 2 exists this row gains the file path. |
| Done when | the behaviour test passes through the real class (or the named fake) and nothing is rebuilt here; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-004-BE-05 test_limits_apply_api.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_limits_apply_api.py` - New [not on disk yet] |
| Classes and methods | test_first_request_after_save_sees_new_value, test_audit_entry_has_old_and_new |
| What to do | 1. Create `backend/tests/api/test_limits_apply_api.py` with the tests: test_first_request_after_save_sees_new_value, test_audit_entry_has_old_and_new. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | This card closes the story's tests. It holds test_first_request_after_save_sees_new_value, test_audit_entry_has_old_and_new. Test cases of the story: TC-PLT02-004-S01. Each is written first as a placeholder from the Given / When / Then of section 2; the S cases run in the security suite and save under `test-results/security/`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-PLT02-004-BE-01 | AC-US-PLT02-004-01 | TC-PLT02-004-S01 | `backend/libs/tenants/services/limits_change_service.py` | LLD S3 |
| ST-PLT02-004-BE-02 | - | - | `backend/libs/tenants/ports/limits_cache_port.py` | LLD S3 |
| ST-PLT02-004-BE-03 | - | - | `backend/apps/admin_api/dependencies/limits_wiring_dependency.py` | LLD S3 |
| ST-PLT02-004-BE-04 | - | - | `backend/libs/audit/services/audit_service.py` | LLD S3 |
| ST-PLT02-004-BE-05 | - | - | `backend/tests/api/test_limits_apply_api.py` | LLD S3 |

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
| 1 | TBD-PLT02-15: Time limit of 'applied at once' | {blue}Apply from the next request; counters restart at the next minute{/blue} |  |
| 2 | ST-PLT02-004-BE-03: register DR-05 differs from the LLD. LLD says adapter calls KeyCacheService owned by EPIC-SEC-01 and EPIC-API-05 | The register wins: LimitsCacheAdapter.invalidate calls KeyCacheService, which EPIC-TEN-05 owns (DR-05). |  |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-tasks, from LLD pass 1 (no pseudo-code yet) | Deepmindz |
