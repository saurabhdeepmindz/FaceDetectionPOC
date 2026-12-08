# Sub-tasks US-PLT02-006 A tenant that has used its whole monthly allowance is refused (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed. Sub-task IDs are fixed by the LLD; this document adds the detail and never changes an ID.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives one card per sub-task id that the LLD reserved for story US-PLT02-006. Pseudo-code does not exist yet (pass 2 of the LLD): each card says where its method steps are and gains the pseudo-code path later.

| Item | Value |
|---|---|
| Story | US-PLT02-006 - A tenant that has used its whole monthly allowance is refused (BE) |
| Epic | EPIC-PLT-02 Tenant limits and features |
| Built from | LLD `LLD-EPIC-PLT-02-limits-and-features-v0.1.md` (pass 1, 5 Dec 2026); `stories.json`; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22, the register wins where the LLD differs); skill create-subtasks v1.3 |
| Sub-tasks (cards) | 4: 006-BE-01 to 006-BE-04 |
| Acceptance criteria | 1 (0 security) |
| Contracts used | none |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-PLT02-006-<letter><nn>`. J: unit test beside the code (pytest); P: pytest API or chain test in `backend/tests/api`; S: security test in `backend/tests/security` (back end) or the Playwright security case of the story (front end); results are saved under `test-results/security/`. Security criteria are counted separately; the J/P/E numbers count only the other criteria.

| Criterion | Epic criterion | What it means | Unit test (J) | API test (P) | Sub-task that makes it pass |
|---|---|---|---|---|---|
| AC-US-PLT02-006-01 | AC-PLT-06-09 | {blue}Given a tenant that has used its whole monthly allowance, when another check arrives, then the check is refused with the 429 reply of FR-003.2. Whether checks stop at the allowance or only warn, and the reply code (Annex D lists ALLOWANCE_EXCEEDED), are open.{/blue} | TC-PLT02-006-J01 | TC-PLT02-006-P01 | ST-PLT02-006-BE-01, ST-PLT02-006-BE-02, ST-PLT02-006-BE-03; tests in ST-PLT02-006-BE-04 |

## 3. What must exist first

Foundation and stand-ins from LLD section 6.0 that this story's tests depend on. This epic reserves no foundation sub-task (no `ST-PLT02-000-..` ids); each item is built by the owner shown or replaced by the stand-in.

| Foundation item | Owner | Stand-in until it exists |
|---|---|---|
| Standard failure body and exception handler; UnitOfWork; AuditService | EPIC-SEC-01 | In-memory fakes in `tests/` only |

## 4. Work order (test first)

The test-pack card goes first; every other card starts by turning its own cases from that card into real tests, then writes the code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-PLT02-006-BE-04 | all cases of the story (section 2), as failing placeholders | the test files named in the card |
| 2 | ST-PLT02-006-BE-02 | TC-PLT02-006-J01, TC-PLT02-006-P01 | LimitsSettings.allowance_enforcement, LimitsSettings.default_rate_limit_rpm |
| 3 | ST-PLT02-006-BE-01 | TC-PLT02-006-J01, TC-PLT02-006-P01 | AllowanceService.is_exhausted, AllowanceService.decide |
| 4 | ST-PLT02-006-BE-03 | TC-PLT02-006-J01, TC-PLT02-006-P01 | UsageCounterService.month_total |

## 5. The sub-tasks

Sizes are relative (Small, Medium, Large); hours are shared out at sprint planning, never here.

### ST-PLT02-006-BE-01 AllowanceService: is_exhausted, decide

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/tenants/services/allowance_service.py` - New [not on disk yet] |
| Classes and methods | AllowanceService: is_exhausted, decide |
| What to do | 1. Create `backend/libs/tenants/services/allowance_service.py` with AllowanceService.is_exhausted, AllowanceService.decide. Keep the class under 250 lines and each method under 30; call the repositories, ports and platform classes named in the steps below.<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S3, steps of AllowanceService.decide and FeatureCheckService.require_enabled, step 1: The pipeline asks with the tenant, the used count of this month and the capability it is about to run.<br>- LLD S3, steps of AllowanceService.decide and FeatureCheckService.require_enabled, step 2: Allowance: compare used with monthly_allowance; at or above gives the refusal when allowance_enforcement is stop, only a flag when it is warn.<br>- LLD S3, steps of AllowanceService.decide and FeatureCheckService.require_enabled, step 3: Switch: read the tenant's row for the capability; no row means the default (off, Suggested); off raises FeatureNotEnabledException (control step for AC-SEC-PLT-06-05).<br>- LLD S3, steps of AllowanceService.decide and FeatureCheckService.require_enabled, step 4: A capability flag in the request body is never read; only the server row decides. |
| Depends on | ST-PLT02-006-BE-02 (LimitsSettings); ST-PLT02-007-BE-01 (FeatureCheckService); ST-PLT02-001-BE-06 (TenantFeaturesRepository) |
| Test first | Write first, in the closing card's file: TC-PLT02-006-J01, TC-PLT02-006-P01. Closing card: ST-PLT02-006-BE-04. Own unit test beside the code: `backend/libs/tenants/services/test_allowance_service.py` (no TC id of its own; it carries story US-PLT02-006 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3, table 'Steps: AllowanceService.decide and FeatureCheckService.require_enabled (US-PLT02-006, 007)'. When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: the month of the used count is the shared month helper; test with the clock at 23:00 local time on the last day of the month (the new month starts at its own boundary). Others: not applicable. |

### ST-PLT02-006-BE-02 LimitsSettings: allowance_enforcement, default_rate_limit_rpm

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/config/limits.py` - New (structure 2.3 names limits) [not on disk yet] |
| Classes and methods | LimitsSettings: allowance_enforcement, default_rate_limit_rpm (allowance_enforcement is stop or warn; default per Appendix B point 3) |
| What to do | 1. Create `backend/config/limits.py` with LimitsSettings.allowance_enforcement, LimitsSettings.default_rate_limit_rpm. Values come from the environment; the defaults named in the LLD are Suggested.<br>2. LLD note: allowance_enforcement is stop or warn; default per Appendix B point 3.<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S3, steps of EffectiveLimitService.rate_limit_for, step 2: Read the tenant's requests_per_minute (default 600 when absent, Annex D.1).<br>- LLD S3, steps of AllowanceService.decide and FeatureCheckService.require_enabled, step 2: Allowance: compare used with monthly_allowance; at or above gives the refusal when allowance_enforcement is stop, only a flag when it is warn. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT02-006-J01, TC-PLT02-006-P01. Closing card: ST-PLT02-006-BE-04. No unit test of its own (declarations only); covered by the cases above. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3, table 'Steps: EffectiveLimitService.rate_limit_for (US-PLT02-005)' (steps that call this class); LLD S3, table 'Steps: AllowanceService.decide and FeatureCheckService.require_enabled (US-PLT02-006, 007)' (steps that call this class). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-006-BE-03 UsageCounterService: month_total

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/usage/services/usage_counter_service.py` - Reuse (EPIC-PLT-03, EPIC-API-02) |
| Classes and methods | UsageCounterService: month_total (read only; stand-in rows in test data until the owner exists) |
| What to do | 1. Do not rebuild UsageCounterService: it is made by EPIC-PLT-03. This card uses UsageCounterService.month_total in AllowanceWarningService.evaluate_all and tests only the behaviour this story needs (the call, its result, its failure).<br>2. If EPIC-PLT-03 has not built it yet, use the in-memory fake of `tests/` named in LLD section 6.0; no product stand-in.<br>3. LLD note: read only; stand-in rows in test data until the owner exists.<br>4. The monthly row is written by the check transaction and recomputed by the roll-up job (DR-13); this card only reads it. The usage migration is 0015 usage_rollups (EPIC-PLT-03, DR-11).<br>5. Steps from the LLD for these methods (plain words):<br>- LLD S4, steps of AllowanceWarningService.evaluate_all, step 1: Once a day read each active tenant's limits and its used count of this month. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT02-006-J01, TC-PLT02-006-P01. Closing card: ST-PLT02-006-BE-04. Behaviour test of the call only (no TC id of its own). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, table 'Steps: AllowanceWarningService.evaluate_all (US-PLT02-008)' (steps that call this class). When pass 2 exists this row gains the file path. |
| Done when | the behaviour test passes through the real class (or the named fake) and nothing is rebuilt here; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-006-BE-04 test_allowance_api.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_allowance_api.py` - New [not on disk yet] |
| Classes and methods | test_refused_when_used_up_in_stop_mode, test_warn_mode_lets_check_pass, test_lowered_allowance_refuses_next |
| What to do | 1. Create `backend/tests/api/test_allowance_api.py` with the tests: test_refused_when_used_up_in_stop_mode, test_warn_mode_lets_check_pass, test_lowered_allowance_refuses_next. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | This card closes the story's tests. It holds test_refused_when_used_up_in_stop_mode, test_warn_mode_lets_check_pass, test_lowered_allowance_refuses_next. Test cases of the story: TC-PLT02-006-J01, TC-PLT02-006-P01. Each is written first as a placeholder from the Given / When / Then of section 2; this story has no security case of its own. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-PLT02-006-BE-01 | AC-US-PLT02-006-01 | TC-PLT02-006-J01, TC-PLT02-006-P01 | `backend/libs/tenants/services/allowance_service.py` | LLD S3 |
| ST-PLT02-006-BE-02 | AC-US-PLT02-006-01 | TC-PLT02-006-J01, TC-PLT02-006-P01 | `backend/config/limits.py` | LLD S3 |
| ST-PLT02-006-BE-03 | AC-US-PLT02-006-01 | TC-PLT02-006-J01, TC-PLT02-006-P01 | `backend/libs/usage/services/usage_counter_service.py` | LLD S3 |
| ST-PLT02-006-BE-04 | - | - | `backend/tests/api/test_allowance_api.py` | LLD S3 |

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
| 1 | TBD-PLT02-03: Stop at 100% or warn only | {blue}`allowance_enforcement` setting; story 006 is built behind it{/blue} |  |
| 2 | TBD-PLT02-04: What counts toward the allowance | {blue}`AllowanceService` takes the count from the usage owner; one check counts once (P-D6){/blue} |  |
| 3 | The register names the usage migration 0015 usage_rollups; the LLD reads `usage_monthly`. | {blue}Read through `UsageCounterService.month_total` only; the table name is the PLT-03 owner's.{/blue} |  |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-tasks, from LLD pass 1 (no pseudo-code yet) | Deepmindz |
