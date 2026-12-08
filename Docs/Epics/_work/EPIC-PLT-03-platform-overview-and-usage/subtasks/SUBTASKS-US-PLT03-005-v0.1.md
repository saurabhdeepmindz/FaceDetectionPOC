# Sub-tasks US-PLT03-005 Platform administrator: figures for the platform overview

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026

## 1. Purpose and status

This document turns story US-PLT03-005 into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD comes later), so each card points to the LLD steps table of its method.

| Item | Value |
|---|---|
| Story | US-PLT03-005 Platform administrator: figures for the platform overview (BE) |
| Epic | EPIC-PLT-03 Platform overview and usage |
| Goal | As a Platform Super Administrator or View-only Support user, I want the overview figures (tenants by status, checks this month, the busiest tenants and the tenants close to their allowance), so that I see at a glance how the platform stands. |
| Built from | `LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md` (sections 6, 7a, 8, 10); `stories.json` US-PLT03-005; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22); skeleton `source-code` (path check only) |
| Contracts | owns: C-PLT03-03; uses: none |
| Sub-tasks | 6 cards (005-BE-01, 005-BE-02, 005-BE-03, 005-BE-04, 005-BE-05, 005-BE-06) |
| Security criteria | 3 of 9 |
| Version | v0.1, 5 December 2026, draft for review. Blue text is Suggested - to confirm. |

## 2. Acceptance criteria and tests

The full test case id is `TC-PLT03-005-<letter><nn>`. J and P (or J and E, or P and E) count the non-security criteria in order; S counts the security criteria separately.

| Criterion | Epic criterion | Meaning | Unit test J (pytest) | API test P (pytest) | Security test S | Made to pass by |
|---|---|---|---|---|---|---|
| AC-US-PLT03-005-01 | AC-PLT-02-01 | Given a signed-in platform administrator, when the overview opens, then it shows the number of Active, Suspended and Offboarded tenants, and the total checks this month for all tenants. | `TC-PLT03-005-J01` | `TC-PLT03-005-P01` | - | `ST-PLT03-005-BE-04` |
| AC-US-PLT03-005-02 | AC-PLT-02-02 | Given tenants have made checks this month, when the overview opens, then it lists the busiest tenants with their checks and their share of the total, and a check of several photos is counted once. | `TC-PLT03-005-J02` | `TC-PLT03-005-P02` | - | `ST-PLT03-005-BE-04` |
| AC-US-PLT03-005-03 | AC-PLT-02-03 | Given a tenant that has used 80% or more of its monthly allowance, when the overview opens, then it appears under Close to their allowance with used and allowance, the percentage and the data for a Limits link. | `TC-PLT03-005-J03` | `TC-PLT03-005-P03` | - | `ST-PLT03-005-BE-04` |
| AC-US-PLT03-005-04 | AC-PLT-02-06 | Given no tenant exists, when the overview opens, then all counts are zero. | `TC-PLT03-005-J04` | `TC-PLT03-005-P04` | - | `ST-PLT03-005-BE-04` |
| AC-US-PLT03-005-05 | AC-PLT-02-08 | {blue}Given the overview, when the busiest-tenant block is read, then it shows the three busiest tenants; the number of tenants listed is not stated.{/blue} | `TC-PLT03-005-J05` | `TC-PLT03-005-P05` | - | `ST-PLT03-005-BE-04` |
| AC-US-PLT03-005-06 | AC-PLT-02-09 | {blue}Given a check that was just counted, when the overview is opened, then the figures include it within the refresh time. The refresh time is not stated.{/blue} | `TC-PLT03-005-J06` | `TC-PLT03-005-P06` | - | `ST-PLT03-005-BE-04` |
| AC-US-PLT03-005-07 | AC-SEC-PLT-02-01 | Given a tenant administrator, a tenant viewer, or a person with no session, when they call the overview or platform usage routes directly, then the server refuses with the standard error and writes an audit entry; no tenant's figures are returned to them. | - | - | `TC-PLT03-005-S01` | `ST-PLT03-005-BE-04`, `ST-PLT03-005-BE-05` |
| AC-US-PLT03-005-08 | AC-SEC-PLT-02-02 | Given the overview response, when it is read, then it holds tenant names, codes and counts only: no face template, no employee name or identifier, no key. | - | - | `TC-PLT03-005-S02` | `ST-PLT03-005-BE-04` |
| AC-US-PLT03-005-09 | AC-SEC-PLT-02-03 | Given a View-only Support user, when they call a Create tenant or Limits change from the overview directly, then the server refuses it (the hidden button is not the control). | - | - | `TC-PLT03-005-S03` | `ST-PLT03-005-BE-04` |

Where the tests live (file names marked Suggested are not in the LLD):

| Letter | File | Note |
|---|---|---|
| J | `backend/libs/usage/services/test_platform_overview_service.py` | |
| P | `backend/tests/api/test_platform_overview_005_api.py` | Suggested name (not in the LLD). |
| S | `backend/tests/security/test_platform_overview_005_security.py` | Suggested name (not in the LLD). |

## 3. What must exist first

Sub-tasks of other stories of this epic that these cards use (build them first, or use the stand-in named on the card):

| Sub-task | What | Needed by |
|---|---|---|
| `ST-PLT03-001-BE-08` | `backend/libs/usage/repositories/usage_monthly/contract.py` (UsageMonthlyRepository) | `ST-PLT03-005-BE-04` |
| `ST-PLT03-002-BE-02` | `backend/libs/usage/repositories/usage_rollup_state/contract.py` (UsageRollupStateRepository) | `ST-PLT03-005-BE-04` |
| `ST-PLT03-003-BE-09` | `backend/apps/admin_api/presenters/usage/usage_presenter.py` (UsagePresenter) | `ST-PLT03-005-BE-04` |
| `ST-PLT03-003-BE-12` | `backend/apps/admin_api/routers/usage/usage_router.py` (usage_router) | `ST-PLT03-005-BE-05` |

Platform and other-epic classes reused (not rebuilt here; each card names what it calls):

- Reuse AuditService (EPIC-SEC-01)
- Reuse PlatformRoleDependency (EPIC-SEC-01)
- Reuse RolePermissionPolicy (EPIC-SEC-01)

The test database, the fixed clock and the security test kit of EPIC-SEC-01 must be available before the first test is run.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 0 | `ST-PLT03-005-BE-05` | every test case of this story as a placeholder: J01, P01, J02, P02, J03, P03, J04, P04, J05, P05, J06, P06, S01, S02, S03 | tests only (`backend/apps/admin_api/routers/usage/overview_router.py` and the files of section 2) |
| 1 | `ST-PLT03-005-BE-01` | supporting test beside the file | tenant_directory_port.py: TenantDirectoryPort.count_by_status, TenantDirectoryPort.list_tenants, TenantDirectoryPort |
| 2 | `ST-PLT03-005-BE-02` | supporting test beside the file | allowance_rule_port.py: AllowanceRulePort.is_near_allowance |
| 3 | `ST-PLT03-005-BE-03` | supporting test beside the file | overview_response_schema.py: OverviewResponseSchema |
| 4 | `ST-PLT03-005-BE-04` | J01, P01, J02, P02, J03, P03, J04, P04, J05, P05, J06, P06, S01, S02, S03 | platform_overview_service.py: PlatformOverviewService.build_overview, ._busiest, ._near_allowance |
| 5 | `ST-PLT03-005-BE-06` | supporting test beside the file | main.py: create_app (include the two routers) |
| 6 | `ST-PLT03-005-BE-05` | all placeholders turn real and green | closes the story's tests |

## 5. The sub-tasks

The test-pack card of this story (the card that closes its tests) is `ST-PLT03-005-BE-05`. The card order below is the LLD order.

### ST-PLT03-005-BE-01 TenantDirectoryPort

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/libs/usage/ports/tenant_directory_port.py` - New (not in the skeleton) |
| Classes and methods | TenantDirectoryPort.count_by_status, TenantDirectoryPort.list_tenants, TenantDirectoryPort.allowances |
| What to do | 1. Write the Protocol `TenantDirectoryPort` in `tenant_directory_port.py` with the method signatures `count_by_status, list_tenants, allowances`: names, typed arguments, typed result, no body.<br>2. Note from the LLD: Port for EPIC-PLT-01 and EPIC-PLT-02 data (usage must not import tenants, rule B3).<br>3. Services depend on this port, never on the adapter (rule B3). Write the stand-in (fake) for tests so work does not wait for the other epic. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/libs/usage/ports/test_tenant_directory_port.py`; it carries story US-PLT03-005 and the criteria of the cards that use it. The card is covered by `ST-PLT03-005-BE-05`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT03-005-BE-01); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-005-BE-02 AllowanceRulePort

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/libs/usage/ports/allowance_rule_port.py` - New (not in the skeleton) |
| Classes and methods | AllowanceRulePort.is_near_allowance |
| What to do | 1. Write the Protocol `AllowanceRulePort` in `allowance_rule_port.py` with the method signatures `is_near_allowance`: names, typed arguments, typed result, no body.<br>2. Note from the LLD: Port for the 80% rule owned by EPIC-PLT-02.<br>3. Services depend on this port, never on the adapter (rule B3). Write the stand-in (fake) for tests so work does not wait for the other epic. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/libs/usage/ports/test_allowance_rule_port.py`; it carries story US-PLT03-005 and the criteria of the cards that use it. The card is covered by `ST-PLT03-005-BE-05`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT03-005-BE-02); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-005-BE-03 OverviewResponseSchema

| Row | Detail |
|---|---|
| Relative size | Small (one short file) |
| Files | `backend/apps/admin_api/schemas/usage/overview_response_schema.py` - New (not in the skeleton) |
| Classes and methods | OverviewResponseSchema |
| What to do | 1. Write `OverviewResponseSchema` in `overview_response_schema.py`. <br>2. Use the shared validation of EPIC-SEC-01 (strict model: unknown fields refused). Type, length and format limits as in the story's field table.<br>3. A refusal names the field; it never echoes the bad value into a log. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/apps/admin_api/schemas/usage/test_overview_response_schema.py`; it carries story US-PLT03-005 and the criteria of the cards that use it. The card is covered by `ST-PLT03-005-BE-05`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 file table (row ST-PLT03-005-BE-03); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-005-BE-04 PlatformOverviewService

| Row | Detail |
|---|---|
| Relative size | Large (7 steps, 3 method(s)) |
| Files | `backend/libs/usage/services/platform_overview_service.py` - New (not in the skeleton). Test beside: `test_platform_overview_service.py` |
| Classes and methods | PlatformOverviewService.build_overview, ._busiest, ._near_allowance |
| What to do | 1. Write `PlatformOverviewService` in `platform_overview_service.py` with `build_overview, _busiest, _near_allowance`. test_platform_overview_service.py beside.<br>2. Keep the class under 250 lines and every method under 30 lines (split into private helpers as the steps show).<br>3. Follow the LLD 6.5 steps of `PlatformOverviewService.build_overview` in this order:<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 1: Guard: platform role, reads only. Calls: Reuse PlatformRoleDependency (EPIC-SEC-01). Control: AC-SEC-PLT-02-01, 03.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 2: Count tenants by status (rule of EPIC-PLT-01). Calls: TenantDirectoryPort.count_by_status.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 3: This IST month: totals per tenant from the monthly rows. Calls: UsageMonthlyRepository.read_range. Control: Same totals as the report.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 4: Busiest tenants (3 now, 5 suggested) with share of all checks. Calls: PlatformOverviewService._busiest. Control: Tenants with no checks left out.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 5: Tenants at 80% or more of the allowance, highest first; tenants with no allowance left out. Calls: PlatformOverviewService._near_allowance, AllowanceRulePort.is_near_allowance. Control: Rule of EPIC-PLT-02.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 6: Read complete_up_to as data_to. Calls: UsageRollupStateRepository.read.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 7: Shape the reply: names, codes, counts only. Calls: UsagePresenter.present_overview. Control: AC-SEC-PLT-02-02. |
| Depends on | `ST-PLT03-005-BE-01`; `ST-PLT03-005-BE-02`; `ST-PLT03-001-BE-08`; `ST-PLT03-002-BE-02`; `ST-PLT03-003-BE-09`; Reuse PlatformRoleDependency (EPIC-SEC-01); Port `TenantDirectoryPort` - stand-in: tenant_directory_fakes.py in tests; the adapter reads libs/tenants once it exports a reader; Port `AllowanceRulePort` - stand-in: tenant_directory_fakes.py in tests; the adapter reads libs/tenants once it exports a reader |
| Test first | `TC-PLT03-005-J01`, `TC-PLT03-005-P01`, `TC-PLT03-005-J02`, `TC-PLT03-005-P02`, `TC-PLT03-005-J03`, `TC-PLT03-005-P03`, `TC-PLT03-005-J04`, `TC-PLT03-005-P04`, `TC-PLT03-005-J05`, `TC-PLT03-005-P05`, `TC-PLT03-005-J06`, `TC-PLT03-005-P06`, `TC-PLT03-005-S01`, `TC-PLT03-005-S02`, `TC-PLT03-005-S03` (write first from the pack; they fail before the code). Test file: `backend/libs/usage/services/test_platform_overview_service.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 steps of `PlatformOverviewService.build_overview` |
| Done when | the tests J01, P01, J02, P02, J03, P03, J04, P04, J05, P05 ... pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30. |
| Prevention checks | Date rule: uses the shared day helper ClockService (back end), no hand-made date; a test with the clock at 23:00 local time (18:30 UTC) and one across midnight IST; Not applicable here: branch table, rollback, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-005-BE-05 overview_router

| Row | Detail |
|---|---|
| Relative size | Medium (thin handlers) |
| Files | `backend/apps/admin_api/routers/usage/overview_router.py` - New (not in the skeleton) |
| Classes and methods | overview_router.get_overview |
| What to do | 1. Add the handler(s) `get_overview` to `overview_router.py`. Prefix /overview. 9c names usage_router; split because the path differs (open point 7).<br>2. Keep each handler thin: platform guard, schema check, one service call, presenter, return. No rule, no query.<br>3. Contract: C-PLT03-03: GET `/admin/v1/overview` (answers 401 UNAUTHORIZED, 403 FORBIDDEN, 400 VALIDATION_FAILED, 429 RATE_LIMITED).<br>4. Add no handler for a method the contract does not list (a write verb on a read route is refused by the framework). |
| Depends on | `ST-PLT03-003-BE-12`; `ST-PLT03-005-BE-03`; `ST-PLT03-005-BE-04`; Reuse PlatformRoleDependency (EPIC-SEC-01); Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse AuditService (EPIC-SEC-01) |
| Test first | This card closes the story's tests. Written first, as placeholders from the Given/When/Then of each criterion: J: `TC-PLT03-005-J01`, `TC-PLT03-005-J02`, `TC-PLT03-005-J03`, `TC-PLT03-005-J04`, `TC-PLT03-005-J05`, `TC-PLT03-005-J06` in `backend/libs/usage/services/test_platform_overview_service.py`; P: `TC-PLT03-005-P01`, `TC-PLT03-005-P02`, `TC-PLT03-005-P03`, `TC-PLT03-005-P04`, `TC-PLT03-005-P05`, `TC-PLT03-005-P06` in `backend/tests/api/test_platform_overview_005_api.py`; S: `TC-PLT03-005-S01`, `TC-PLT03-005-S02`, `TC-PLT03-005-S03` in `backend/tests/security/test_platform_overview_005_security.py` (security suite, saves under `test-results/security/`) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 file table (row ST-PLT03-005-BE-05); no separate steps table |
| OWASP | A01 · AC-SEC-PLT-02-01 · Platform routes refuse tenant roles, tenant viewers and no session; tenant never taken from the request; A09 · AC-SEC-PLT-02-01 · Refused calls to the overview and usage routes write an audit entry (who, when, route); A02 · AC-SEC-PLT-02-02 · tested here (built in ST-PLT03-003-BE-09): Overview reply holds tenant names, codes and counts only (presenter whitelist); A01 · AC-SEC-PLT-02-03 · tested here (built in ST-PLT03-014-IN-01): View-only Support cannot call Create tenant or Limits change; the hidden button is not the control |
| Done when | the tests J01, P01, J02, P02, J03, P03, J04, P04, J05, P05 ... pass; the security test `TC-PLT03-005-S01` of `AC-SEC-PLT-02-01` passes, and `@owasp A01 AC-SEC-PLT-02-01`, `@owasp A09 AC-SEC-PLT-02-01` are in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT03-005-S02` of `AC-SEC-PLT-02-02` passes, and `@owasp A02 AC-SEC-PLT-02-02` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT03-005-S03` of `AC-SEC-PLT-02-03` passes, and `@owasp A01 AC-SEC-PLT-02-03` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30. |
| Prevention checks | Branch table: 400 (field named), 401 (no or ended session), 403 (wrong role, audited), 409/429 where the contract lists them, 500 (standard body, no internal text): one test per answer class, ids `TC-PLT03-005-J03`, `TC-PLT03-005-P03`, `TC-PLT03-005-S01`, `TC-PLT03-005-S02`, `TC-PLT03-005-S03`; Identifiers in the path: none (query values only, each checked by the shared validation); route still added to the hostile-input sweep; Not applicable here: rollback, date rule, credential question, late call (no such call or shape in this file) |

### ST-PLT03-005-BE-06 create_app

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/apps/admin_api/main.py` - Extend (exists in the skeleton) |
| Classes and methods | create_app (include the two routers) |
| What to do | 1. Add only the line that includes the router in `main.py`. Foundation owns create_app; one include line each.<br>2. Test: the application starts and the route (or job) is listed. |
| Depends on | `ST-PLT03-005-BE-05` |
| Test first | Supporting test with no TC id of its own: `backend/apps/admin_api/test_main.py`; it carries story US-PLT03-005 and the criteria of the cards that use it. The card is covered by `ST-PLT03-005-BE-05`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 file table (row ST-PLT03-005-BE-06); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-PLT03-005-BE-01` | - | supporting | `backend/libs/usage/ports/tenant_directory_port.py` | 6.0 Foundation (shared, thin) |
| `ST-PLT03-005-BE-02` | - | supporting | `backend/libs/usage/ports/allowance_rule_port.py` | 6.0 Foundation (shared, thin) |
| `ST-PLT03-005-BE-03` | - | supporting | `backend/apps/admin_api/schemas/usage/overview_response_schema.py` | 6.5 Slice E - Overview API (US-PLT03-005, back end) |
| `ST-PLT03-005-BE-04` | AC-US-PLT03-005-01, AC-US-PLT03-005-02, AC-US-PLT03-005-03, AC-US-PLT03-005-04, AC-US-PLT03-005-05, AC-US-PLT03-005-06, AC-US-PLT03-005-07, AC-US-PLT03-005-08 ... | J01, P01, J02, P02, J03, P03, J04, P04, J05, P05, J06, P06, S01, S02, S03 | `backend/libs/usage/services/platform_overview_service.py` | 6.5 Slice E - Overview API (US-PLT03-005, back end) |
| `ST-PLT03-005-BE-05` | AC-US-PLT03-005-01, AC-US-PLT03-005-02, AC-US-PLT03-005-03, AC-US-PLT03-005-04, AC-US-PLT03-005-05, AC-US-PLT03-005-06, AC-US-PLT03-005-07, AC-US-PLT03-005-08 ... | J01, P01, J02, P02, J03, P03, J04, P04, J05, P05, J06, P06, S01, S02, S03 | `backend/apps/admin_api/routers/usage/overview_router.py` | 6.5 Slice E - Overview API (US-PLT03-005, back end) |
| `ST-PLT03-005-BE-06` | - | supporting | `backend/apps/admin_api/main.py` | 6.5 Slice E - Overview API (US-PLT03-005, back end) |

## 7. Rules for the developer

- Start each card from the copied pseudo-code once pass 2 exists; until then build from the LLD steps table named on the card.
- Test first: write the card's tests from the test pack, see them fail, then write the code.
- Update the LLD with the code: a changed file, class or method is written back to `LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md` (next version) in the same change.
- Status values of the pseudo-code header: pseudo, elaborated, built. A security card is not built until its `S` test passes and `@owasp` is in the class block.
- No secret, password, link, personal value or full e-mail address in a log, a test name or a failure body (mask e-mail addresses).
- Classes stay under 250 lines and methods under 30; only repositories touch the database; read settings only through `config/`.
- One owner per class and per route (DR-01): where a card says Reuse, call the owner's class; never copy it.

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | TBD-PLT03-04: Overview route, refresh time and the contents of PLT-02 (from Decision P-D1 and Annex D). | {blue}Stand-in until it exists: One minute refresh, top 3 tenants (5 suggested){/blue} | - |
| 2 | Test file names for P, E and UX cases are not in the LLD. | {blue}As in section 2; rename at sprint planning if the project test folders differ.{/blue} | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft of the sub-tasks from the LLD v0.1 (pass 1) and decision register v0.1 |
