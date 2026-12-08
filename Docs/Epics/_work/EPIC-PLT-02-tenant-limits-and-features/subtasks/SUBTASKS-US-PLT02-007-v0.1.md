# Sub-tasks US-PLT02-007 A capability switched off for a tenant is refused on every route (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed. Sub-task IDs are fixed by the LLD; this document adds the detail and never changes an ID.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives one card per sub-task id that the LLD reserved for story US-PLT02-007. Pseudo-code does not exist yet (pass 2 of the LLD): each card says where its method steps are and gains the pseudo-code path later.

| Item | Value |
|---|---|
| Story | US-PLT02-007 - A capability switched off for a tenant is refused on every route (BE) |
| Epic | EPIC-PLT-02 Tenant limits and features |
| Built from | LLD `LLD-EPIC-PLT-02-limits-and-features-v0.1.md` (pass 1, 5 Dec 2026); `stories.json`; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22, the register wins where the LLD differs); skill create-subtasks v1.3 |
| Sub-tasks (cards) | 4: 007-BE-01 to 007-BE-04 |
| Acceptance criteria | 3 (1 security) |
| Contracts used | none |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-PLT02-007-<letter><nn>`. J: unit test beside the code (pytest); P: pytest API or chain test in `backend/tests/api`; S: security test in `backend/tests/security` (back end) or the Playwright security case of the story (front end); results are saved under `test-results/security/`. Security criteria are counted separately; the J/P/E numbers count only the other criteria.

| Criterion | Epic criterion | What it means | Unit test (J) | API test (P) | Sub-task that makes it pass |
|---|---|---|---|---|---|
| AC-US-PLT02-007-01 | AC-PLT-06-10 | Given the optional capabilities (infrared check, standalone live-person check), when a switch is turned on or off and saved, then the capability is available or not for that tenant from the next request. | TC-PLT02-007-J01 | TC-PLT02-007-P01 | ST-PLT02-007-BE-01, ST-PLT02-007-BE-02; tests in ST-PLT02-007-BE-04 |
| AC-US-PLT02-007-02 | AC-PLT-06-11 | {blue}Given a capability that is switched off for a tenant, when a call asks for it, then the call is refused with a clear reply that says the capability is not enabled; the reply code is not defined in Annex D.{/blue} | TC-PLT02-007-J02 | TC-PLT02-007-P02 | ST-PLT02-007-BE-01, ST-PLT02-007-BE-03; tests in ST-PLT02-007-BE-04 |
| AC-US-PLT02-007-03 | AC-SEC-PLT-06-05 | Given a capability switched off for a tenant, when a caller sends the capability flag in the request body or asks for it by another route, then the call is still refused on the server; a tenant cannot switch a capability on for itself. | TC-PLT02-007-S01 (security suite) | - | ST-PLT02-007-BE-01; tests in ST-PLT02-007-BE-04 |

## 3. What must exist first

Foundation and stand-ins from LLD section 6.0 that this story's tests depend on. This epic reserves no foundation sub-task (no `ST-PLT02-000-..` ids); each item is built by the owner shown or replaced by the stand-in.

| Foundation item | Owner | Stand-in until it exists |
|---|---|---|
| Standard failure body and exception handler; UnitOfWork; AuditService | EPIC-SEC-01 | In-memory fakes in `tests/` only |

## 4. Work order (test first)

The test-pack card goes first; every other card starts by turning its own cases from that card into real tests, then writes the code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-PLT02-007-BE-04 | all cases of the story (section 2), as failing placeholders | the test files named in the card |
| 2 | ST-PLT02-007-BE-03 | TC-PLT02-007-J02, TC-PLT02-007-P02 | FeatureNotEnabledException |
| 3 | ST-PLT02-007-BE-02 | TC-PLT02-007-J01, TC-PLT02-007-P01 | FeatureGatePort.is_enabled, FeatureGatePort.require_enabled |
| 4 | ST-PLT02-007-BE-01 | TC-PLT02-007-J01, TC-PLT02-007-P01, TC-PLT02-007-J02, TC-PLT02-007-P02, TC-PLT02-007-S01 | FeatureCheckService.is_enabled, FeatureCheckService.require_enabled |

## 5. The sub-tasks

Sizes are relative (Small, Medium, Large); hours are shared out at sprint planning, never here.

### ST-PLT02-007-BE-01 FeatureCheckService: is_enabled, require_enabled

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/tenants/services/feature_check_service.py` - New [not on disk yet] |
| Classes and methods | FeatureCheckService: is_enabled, require_enabled |
| What to do | 1. Create `backend/libs/tenants/services/feature_check_service.py` with FeatureCheckService.is_enabled, FeatureCheckService.require_enabled. Keep the class under 250 lines and each method under 30; call the repositories, ports and platform classes named in the steps below.<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S3, steps of AllowanceService.decide and FeatureCheckService.require_enabled, step 1: The pipeline asks with the tenant, the used count of this month and the capability it is about to run.<br>- LLD S3, steps of AllowanceService.decide and FeatureCheckService.require_enabled, step 2: Allowance: compare used with monthly_allowance; at or above gives the refusal when allowance_enforcement is stop, only a flag when it is warn.<br>- LLD S3, steps of AllowanceService.decide and FeatureCheckService.require_enabled, step 3: Switch: read the tenant's row for the capability; no row means the default (off, Suggested); off raises FeatureNotEnabledException (control step for AC-SEC-PLT-06-05).<br>- LLD S3, steps of AllowanceService.decide and FeatureCheckService.require_enabled, step 4: A capability flag in the request body is never read; only the server row decides. |
| Depends on | ST-PLT02-006-BE-01 (AllowanceService); ST-PLT02-006-BE-02 (LimitsSettings); ST-PLT02-001-BE-06 (TenantFeaturesRepository) |
| Test first | Write first, in the closing card's file: TC-PLT02-007-J01, TC-PLT02-007-P01, TC-PLT02-007-J02, TC-PLT02-007-P02, TC-PLT02-007-S01. Closing card: ST-PLT02-007-BE-04. Own unit test beside the code: `backend/libs/tenants/services/test_feature_check_service.py` (no TC id of its own; it carries story US-PLT02-007 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3, table 'Steps: AllowanceService.decide and FeatureCheckService.require_enabled (US-PLT02-006, 007)'. When pass 2 exists this row gains the file path. |
| OWASP | A01 · AC-SEC-PLT-06-05 · A capability switched off is refused on the server whatever the body or route says; a tenant cannot switch a capability on for itself |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT02-007-S01` of `AC-SEC-PLT-06-05` passes, and `@owasp A01 AC-SEC-PLT-06-05` is in the class block of the pseudo-code. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-007-BE-02 FeatureGatePort: is_enabled, require_enabled

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/tenants/ports/feature_gate_port.py` - New [not on disk yet] |
| Classes and methods | FeatureGatePort: is_enabled, require_enabled (Protocol for EPIC-API-03) |
| What to do | 1. Create `backend/libs/tenants/ports/feature_gate_port.py` with FeatureGatePort.is_enabled, FeatureGatePort.require_enabled as a Protocol. The library calls the port; the adapter in the app wires the other library (layer rule B3).<br>2. LLD note: Protocol for EPIC-API-03. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT02-007-J01, TC-PLT02-007-P01. Closing card: ST-PLT02-007-BE-04. Own unit test beside the code: `backend/libs/tenants/ports/test_feature_gate_port.py` (no TC id of its own; it carries story US-PLT02-007 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-007-BE-03 FeatureNotEnabledException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/tenants/errors/feature_not_enabled_exception.py` - New [not on disk yet] |
| Classes and methods | FeatureNotEnabledException (code FEATURE_NOT_ENABLED is suggested (TBD-PLT02-07)) |
| What to do | 1. Create `backend/libs/tenants/errors/feature_not_enabled_exception.py` with FeatureNotEnabledException. It carries the code the standard failure body shows; no internal detail in the message.<br>2. LLD note: code FEATURE_NOT_ENABLED is suggested (TBD-PLT02-07). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT02-007-J02, TC-PLT02-007-P02. Closing card: ST-PLT02-007-BE-04. Own unit test beside the code: `backend/libs/tenants/errors/test_feature_not_enabled_exception.py` (no TC id of its own; it carries story US-PLT02-007 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-007-BE-04 test_feature_check_api.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_feature_check_api.py` - New [not on disk yet] |
| Classes and methods | test_switch_off_refuses, test_body_flag_ignored, test_switch_on_after_save |
| What to do | 1. Create `backend/tests/api/test_feature_check_api.py` with the tests: test_switch_off_refuses, test_body_flag_ignored, test_switch_on_after_save. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | This card closes the story's tests. It holds test_switch_off_refuses, test_body_flag_ignored, test_switch_on_after_save. Test cases of the story: TC-PLT02-007-S01, TC-PLT02-007-J01, TC-PLT02-007-P01, TC-PLT02-007-J02, TC-PLT02-007-P02. Each is written first as a placeholder from the Given / When / Then of section 2; the S cases run in the security suite and save under `test-results/security/`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-PLT02-007-BE-01 | AC-US-PLT02-007-01, AC-US-PLT02-007-02, AC-US-PLT02-007-03 | TC-PLT02-007-J01, TC-PLT02-007-P01, TC-PLT02-007-J02, TC-PLT02-007-P02, TC-PLT02-007-S01 | `backend/libs/tenants/services/feature_check_service.py` | LLD S3 |
| ST-PLT02-007-BE-02 | AC-US-PLT02-007-01 | TC-PLT02-007-J01, TC-PLT02-007-P01 | `backend/libs/tenants/ports/feature_gate_port.py` | LLD S3 |
| ST-PLT02-007-BE-03 | AC-US-PLT02-007-02 | TC-PLT02-007-J02, TC-PLT02-007-P02 | `backend/libs/tenants/errors/feature_not_enabled_exception.py` | LLD S3 |
| ST-PLT02-007-BE-04 | - | - | `backend/tests/api/test_feature_check_api.py` | LLD S3 |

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
| 1 | TBD-PLT02-06: List of optional capabilities and defaults | {blue}`Feature` enum has two members; absent row means off{/blue} |  |
| 2 | TBD-PLT02-07: Reply for a switched-off capability | {blue}`FEATURE_NOT_ENABLED` in `LimitReplyCode`{/blue} |  |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-tasks, from LLD pass 1 (no pseudo-code yet) | Deepmindz |
