# Sub-tasks US-PLT03-003 Platform administrator: usage per tenant for a period, by outcome

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026

## 1. Purpose and status

This document turns story US-PLT03-003 into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD comes later), so each card points to the LLD steps table of its method.

| Item | Value |
|---|---|
| Story | US-PLT03-003 Platform administrator: usage per tenant for a period, by outcome (BE) |
| Epic | EPIC-PLT-03 Platform overview and usage |
| Goal | As a Platform Super Administrator or View-only Support user, I want the usage of every tenant (or one) for a period, split into matched, not matched, refused and spoof, with the photos received, so that I can review usage at month end. |
| Built from | `LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md` (sections 6, 7a, 8, 10); `stories.json` US-PLT03-003; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22); skeleton `source-code` (path check only) |
| Contracts | owns: C-PLT03-01; uses: none |
| Sub-tasks | 12 cards (003-BE-01, 003-BE-02, 003-BE-03, 003-BE-04, 003-BE-05, 003-BE-06, 003-BE-07, 003-BE-08, 003-BE-09, 003-BE-10, 003-BE-11, 003-BE-12) |
| Security criteria | 5 of 12 |
| Version | v0.1, 5 December 2026, draft for review. Blue text is Suggested - to confirm. |

## 2. Acceptance criteria and tests

The full test case id is `TC-PLT03-003-<letter><nn>`. J and P (or J and E, or P and E) count the non-security criteria in order; S counts the security criteria separately.

| Criterion | Epic criterion | Meaning | Unit test J (pytest) | API test P (pytest) | Security test S | Made to pass by |
|---|---|---|---|---|---|---|
| AC-US-PLT03-003-01 | AC-PLT-07-01 | Given the report, when it opens, then it shows this month's figures for all tenants, and offers the period (this month, earlier months, chosen dates) and the tenant (all, or one). | `TC-PLT03-003-J01` | `TC-PLT03-003-P01` | - | `ST-PLT03-003-BE-08` |
| AC-US-PLT03-003-02 | AC-PLT-07-02 | Given a period and a tenant, when they are chosen, then the table shows, for each tenant, the checks made in that period and a total row for all tenants. | `TC-PLT03-003-J02` | `TC-PLT03-003-P02` | - | `ST-PLT03-003-BE-08` |
| AC-US-PLT03-003-03 | AC-PLT-07-03 | {blue}Given the table, when it is read, then each tenant shows separately the checks that matched, did not match, were refused by the quality or presence checks, and were stopped as spoof attempts, and for each tenant the four figures add up to its checks.{/blue} | `TC-PLT03-003-J03` | `TC-PLT03-003-P03` | - | `ST-PLT03-003-BE-08` |
| AC-US-PLT03-003-04 | AC-PLT-07-04 | {blue}Given a check of several photos, when it is counted, then it counts as one check and the number of photos received is also recorded and shown in the last column.{/blue} | `TC-PLT03-003-J04` | `TC-PLT03-003-P04` | - | `ST-PLT03-003-BE-08` |
| AC-US-PLT03-003-05 | AC-PLT-07-09 | {blue}Given a Suspended tenant with no checks, when the report is read, then it is listed with zeros; an Offboarded tenant is listed for the periods in which it made checks while its usage record is kept.{/blue} | `TC-PLT03-003-J05` | `TC-PLT03-003-P05` | - | `ST-PLT03-003-BE-08` |
| AC-US-PLT03-003-06 | AC-PLT-07-10 | {blue}Given a View-only Support user, when they call the report, then they can read it (decision P-D7); whether they may export is not stated.{/blue} | `TC-PLT03-003-J06` | `TC-PLT03-003-P06` | - | `ST-PLT03-003-BE-08` |
| AC-US-PLT03-003-07 | AC-PLT-07-11 | Given the report reply, when it is read, then it offers no invoice, price or payment field. | `TC-PLT03-003-J07` | `TC-PLT03-003-P07` | - | `ST-PLT03-003-BE-08` |
| AC-US-PLT03-003-08 | AC-SEC-PLT-07-01 | Given a tenant administrator or tenant viewer who calls the platform usage route, when it is sent, then nothing is returned on the platform route and the refusal is logged; the tenant comes from the credential, never from the request. | - | - | `TC-PLT03-003-S01` | `ST-PLT03-003-BE-08`, `ST-PLT03-003-BE-12` |
| AC-US-PLT03-003-09 | AC-SEC-PLT-07-02 | Given a period or tenant filter with a wrong value (a date that is not a date, a start after the end, a tenant that is not on the list, text with quote characters), when it is sent, then the server refuses it with the standard error naming the field and no query is altered. | - | - | `TC-PLT03-003-S02` | `ST-PLT03-003-BE-06`, `ST-PLT03-003-BE-08` |
| AC-US-PLT03-003-10 | AC-SEC-PLT-07-05 | Given a very long period, when the size limit is passed, then the request is refused with the standard error. | - | - | `TC-PLT03-003-S03` | `ST-PLT03-003-BE-05`, `ST-PLT03-003-BE-08` |
| AC-US-PLT03-003-11 | AC-SEC-PLT-07-07 | Given the usage figures, when a View-only Support user tries to change any count or setting through the usage routes, then the routes accept reads only. | - | - | `TC-PLT03-003-S04` | `ST-PLT03-003-BE-12` |
| AC-US-PLT03-003-12 | AC-SEC-PLT-07-08 | Given any failure of the report, when the server answers, then the body is the standard failure body without stack, query or path. | - | - | `TC-PLT03-003-S05` | `ST-PLT03-003-BE-12` |

Where the tests live (file names marked Suggested are not in the LLD):

| Letter | File | Note |
|---|---|---|
| J | `backend/libs/usage/services/test_usage_report_service.py` | |
| P | `backend/tests/api/test_usage_report_003_api.py` | Suggested name (not in the LLD). |
| S | `backend/tests/security/test_usage_report_003_security.py` | Suggested name (not in the LLD). |

## 3. What must exist first

Sub-tasks of other stories of this epic that these cards use (build them first, or use the stand-in named on the card):

| Sub-task | What | Needed by |
|---|---|---|
| `ST-PLT03-001-BE-06` | `backend/libs/usage/repositories/usage_daily/contract.py` (UsageDailyRepository) | `ST-PLT03-003-BE-08` |
| `ST-PLT03-001-BE-08` | `backend/libs/usage/repositories/usage_monthly/contract.py` (UsageMonthlyRepository) | `ST-PLT03-003-BE-08` |
| `ST-PLT03-005-BE-01` | `backend/libs/usage/ports/tenant_directory_port.py` (TenantDirectoryPort) | `ST-PLT03-003-BE-08` |

Platform and other-epic classes reused (not rebuilt here; each card names what it calls):

- Reuse AuditService (EPIC-SEC-01)
- Reuse PlatformRoleDependency (EPIC-SEC-01)
- Reuse RateLimitService (EPIC-SEC-01)
- Reuse RolePermissionPolicy (EPIC-SEC-01)
- Reuse base exception handler (EPIC-SEC-01)
- Reuse presenter rule (EPIC-SEC-01)
- Reuse shared validation (EPIC-SEC-01)
- Tenant-scope handler of EPIC-TEN-08 (C-TEN08-01) for the tenant roles; refuse with the standard body until it is built

The test database, the fixed clock and the security test kit of EPIC-SEC-01 must be available before the first test is run.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 0 | `ST-PLT03-003-BE-12` | every test case of this story as a placeholder: J01, P01, J02, P02, J03, P03, J04, P04, J05, P05, J06, P06, J07, P07, S01, S02, S03, S04, S05 | tests only (`backend/apps/admin_api/routers/usage/usage_router.py` and the files of section 2) |
| 1 | `ST-PLT03-003-BE-01` | supporting test beside the file | limits.py: UsageLimitsSettings (max_period_months, export_per_minute, overview_refresh_seconds) |
| 2 | `ST-PLT03-003-BE-02` | supporting test beside the file | invalid_period_exception.py: InvalidPeriodException |
| 3 | `ST-PLT03-003-BE-03` | supporting test beside the file | period_too_long_exception.py: PeriodTooLongException |
| 4 | `ST-PLT03-003-BE-04` | supporting test beside the file | unknown_tenant_filter_exception.py: UnknownTenantFilterException |
| 5 | `ST-PLT03-003-BE-05` | S03 | usage_period_policy.py: UsagePeriodPolicy.check |
| 6 | `ST-PLT03-003-BE-06` | S02 | usage_query_schema.py: UsageQuerySchema.validate_filters |
| 7 | `ST-PLT03-003-BE-07` | supporting test beside the file | usage_report_schema.py: UsageReportSchema, UsageRowSchema |
| 8 | `ST-PLT03-003-BE-08` | J01, P01, J02, P02, J03, P03, J04, P04, J05, P05, J06, P06, J07, P07, S01, S02, S03 | usage_report_service.py: UsageReportService.build_report, UsageReportService._check_sums |
| 9 | `ST-PLT03-003-BE-09` | supporting test beside the file | usage_presenter.py: UsagePresenter.present_report, .present_overview, .csv_headers |
| 10 | `ST-PLT03-003-BE-10` | supporting test beside the file | usage_dependency.py: get_usage_report_service, get_overview_service, get_export_service |
| 11 | `ST-PLT03-003-BE-11` | supporting test beside the file | tenant_directory_dependency.py: TenantDirectoryAdapter.count_by_status, .list_tenants, .allowances, .is_near_allowance |
| 12 | `ST-PLT03-003-BE-12` | all placeholders turn real and green | closes the story's tests |

## 5. The sub-tasks

The test-pack card of this story (the card that closes its tests) is `ST-PLT03-003-BE-12`. The card order below is the LLD order.

### ST-PLT03-003-BE-01 UsageLimitsSettings

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/config/limits.py` - New (not in the skeleton) |
| Classes and methods | UsageLimitsSettings (max_period_months, export_per_minute, overview_refresh_seconds) |
| What to do | 1. Write `UsageLimitsSettings` in `limits.py`: typed settings with the suggested defaults. B12: settings only through config/. Values are suggested.<br>2. Settings are read only through `config/` (rule B12); no value is written inside a service.<br>3. Test: each default and the refusal of a bad value. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/config/test_limits.py`; it carries story US-PLT03-003 and the criteria of the cards that use it. The card is covered by `ST-PLT03-003-BE-12`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT03-003-BE-01); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-003-BE-02 InvalidPeriodException

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/libs/usage/errors/invalid_period_exception.py` - New (not in the skeleton) |
| Classes and methods | InvalidPeriodException |
| What to do | 1. Create `InvalidPeriodException` in `invalid_period_exception.py` as a subclass of the shared base exception (EPIC-SEC-01). It carries the status and reason code: 400 VALIDATION_FAILED naming from or to.<br>2. Services raise it; the shared handler turns it into the standard failure body. Write no body, stack or query text here.<br>3. Add one unit test that the status and reason code are the ones named above. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/libs/usage/errors/test_invalid_period_exception.py`; it carries story US-PLT03-003 and the criteria of the cards that use it. The card is covered by `ST-PLT03-003-BE-12`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT03-003-BE-02); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-003-BE-03 PeriodTooLongException

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/libs/usage/errors/period_too_long_exception.py` - New (not in the skeleton) |
| Classes and methods | PeriodTooLongException |
| What to do | 1. Create `PeriodTooLongException` in `period_too_long_exception.py` as a subclass of the shared base exception (EPIC-SEC-01). It carries the status and reason code: 400 VALIDATION_FAILED; period over 24 months.<br>2. Services raise it; the shared handler turns it into the standard failure body. Write no body, stack or query text here.<br>3. Add one unit test that the status and reason code are the ones named above. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/libs/usage/errors/test_period_too_long_exception.py`; it carries story US-PLT03-003 and the criteria of the cards that use it. The card is covered by `ST-PLT03-003-BE-12`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT03-003-BE-03); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-003-BE-04 UnknownTenantFilterException

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/libs/usage/errors/unknown_tenant_filter_exception.py` - New (not in the skeleton) |
| Classes and methods | UnknownTenantFilterException |
| What to do | 1. Create `UnknownTenantFilterException` in `unknown_tenant_filter_exception.py` as a subclass of the shared base exception (EPIC-SEC-01). It carries the status and reason code: 400 VALIDATION_FAILED naming tenant.<br>2. Services raise it; the shared handler turns it into the standard failure body. Write no body, stack or query text here.<br>3. Add one unit test that the status and reason code are the ones named above. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/libs/usage/errors/test_unknown_tenant_filter_exception.py`; it carries story US-PLT03-003 and the criteria of the cards that use it. The card is covered by `ST-PLT03-003-BE-12`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT03-003-BE-04); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-003-BE-05 UsagePeriodPolicy

| Row | Detail |
|---|---|
| Relative size | Small (one short rule file) |
| Files | `backend/libs/usage/policies/usage_period_policy.py` - New (not in the skeleton) |
| Classes and methods | UsagePeriodPolicy.check |
| What to do | 1. Write `UsagePeriodPolicy.check` as a pure rule: input in, decision out, no database and no clock call inside (the clock is passed in).<br>2. Note from the LLD: Dates real, from <= to, not in the future, at most 24 months.<br>3. Table-driven unit test: one row per accepted case and per refused case, each refusal naming the reason. |
| Depends on | Reuse RateLimitService (EPIC-SEC-01) |
| Test first | `TC-PLT03-003-S03` (write first from the pack; they fail before the code). Test file: `backend/libs/usage/policies/test_usage_period_policy.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table (row ST-PLT03-003-BE-05); no separate steps table |
| OWASP | A04 · AC-SEC-PLT-07-05 · Period over 24 months refused; repeated exports limited with 429 and Retry-After |
| Done when | the tests S03 pass; the security test `TC-PLT03-003-S03` of `AC-SEC-PLT-07-05` passes, and `@owasp A04 AC-SEC-PLT-07-05` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: uses the shared day helper ClockService (back end), no hand-made date; a test with the clock at 23:00 local time (18:30 UTC) and one across midnight IST; Not applicable here: branch table, rollback, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-003-BE-06 UsageQuerySchema

| Row | Detail |
|---|---|
| Relative size | Small (one short file) |
| Files | `backend/apps/admin_api/schemas/usage/usage_query_schema.py` - New (not in the skeleton) |
| Classes and methods | UsageQuerySchema.validate_filters |
| What to do | 1. Write `UsageQuerySchema.validate_filters` in `usage_query_schema.py`. Fields from, to, tenant, format. Also used by C-PLT03-02.<br>2. Use the shared validation of EPIC-SEC-01 (strict model: unknown fields refused). Type, length and format limits as in the story's field table.<br>3. A refusal names the field; it never echoes the bad value into a log. |
| Depends on | Reuse shared validation (EPIC-SEC-01) |
| Test first | `TC-PLT03-003-S02` (write first from the pack; they fail before the code). Test file: `backend/apps/admin_api/schemas/usage/test_usage_query_schema.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table (row ST-PLT03-003-BE-06); no separate steps table |
| OWASP | A03 · AC-SEC-PLT-07-02 · Wrong date, start after end, tenant not on the list, quote characters: refused naming the field; no query altered |
| Done when | the tests S02 pass; the security test `TC-PLT03-003-S02` of `AC-SEC-PLT-07-02` passes, and `@owasp A03 AC-SEC-PLT-07-02` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-003-BE-07 UsageReportSchema

| Row | Detail |
|---|---|
| Relative size | Small (one short file) |
| Files | `backend/apps/admin_api/schemas/usage/usage_report_schema.py` - New (not in the skeleton) |
| Classes and methods | UsageReportSchema, UsageRowSchema |
| What to do | 1. Write `UsageReportSchema, UsageRowSchema` in `usage_report_schema.py`. Reply shape; no price or invoice field.<br>2. Use the shared validation of EPIC-SEC-01 (strict model: unknown fields refused). Type, length and format limits as in the story's field table.<br>3. A refusal names the field; it never echoes the bad value into a log. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/apps/admin_api/schemas/usage/test_usage_report_schema.py`; it carries story US-PLT03-003 and the criteria of the cards that use it. The card is covered by `ST-PLT03-003-BE-12`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table (row ST-PLT03-003-BE-07); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-003-BE-08 UsageReportService

| Row | Detail |
|---|---|
| Relative size | Large (8 steps, 2 method(s)) |
| Files | `backend/libs/usage/services/usage_report_service.py` - New (not in the skeleton). Test beside: `test_usage_report_service.py` |
| Classes and methods | UsageReportService.build_report, UsageReportService._check_sums |
| What to do | 1. Write `UsageReportService` in `usage_report_service.py` with `build_report, _check_sums`. test_usage_report_service.py beside. Under 250 lines.<br>2. Keep the class under 250 lines and every method under 30 lines (split into private helpers as the steps show).<br>3. Follow the LLD 6.3 steps of `UsageReportService.build_report` in this order:<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 1: Guard: platform role only; tenant credentials refused and the refusal audited. Calls: Reuse PlatformRoleDependency, RolePermissionPolicy, AuditService (EPIC-SEC-01). Control: AC-SEC-PLT-07-01.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 2: Validate from, to, tenant, format with the shared validation. Calls: UsageQuerySchema.validate_filters. Control: AC-SEC-PLT-07-02.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 3: Check dates and the 24 month limit. Calls: UsagePeriodPolicy.check. Control: AC-SEC-PLT-07-05.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 4: Check the tenant code is on the platform list (never put into a query as text). Calls: TenantDirectoryPort.list_tenants. Control: AC-SEC-PLT-07-02.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 5: Read monthly rows for whole months and daily rows for the edges of the period. Calls: UsageMonthlyRepository.read_range, UsageDailyRepository.sum_range. Control: Counters, not the 3 month log.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 6: Add zero rows for tenants with no checks; add the total row. Calls: UsageReportService.build_report.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 7: Check that the four outcomes add up to checks for each row. Calls: UsageReportService._check_sums. Control: AC-PLT-07-03.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 8: Shape: names, codes, counts, the how-counted text; no price or invoice field. Calls: UsagePresenter.present_report. Control: AC-SEC-PLT-07-04. |
| Depends on | `ST-PLT03-005-BE-01`; `ST-PLT03-001-BE-06`; `ST-PLT03-001-BE-08`; `ST-PLT03-003-BE-05`; `ST-PLT03-003-BE-06`; `ST-PLT03-003-BE-09`; `ST-PLT03-003-BE-02`; `ST-PLT03-003-BE-03`; `ST-PLT03-003-BE-04`; Reuse PlatformRoleDependency (EPIC-SEC-01); Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse AuditService (EPIC-SEC-01); Port `TenantDirectoryPort` - stand-in: tenant_directory_fakes.py in tests; the adapter reads libs/tenants once it exports a reader |
| Test first | `TC-PLT03-003-J01`, `TC-PLT03-003-P01`, `TC-PLT03-003-J02`, `TC-PLT03-003-P02`, `TC-PLT03-003-J03`, `TC-PLT03-003-P03`, `TC-PLT03-003-J04`, `TC-PLT03-003-P04`, `TC-PLT03-003-J05`, `TC-PLT03-003-P05`, `TC-PLT03-003-J06`, `TC-PLT03-003-P06`, `TC-PLT03-003-J07`, `TC-PLT03-003-P07`, `TC-PLT03-003-S01`, `TC-PLT03-003-S02`, `TC-PLT03-003-S03` (write first from the pack; they fail before the code). Test file: `backend/libs/usage/services/test_usage_report_service.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 steps of `UsageReportService.build_report` |
| Done when | the tests J01, P01, J02, P02, J03, P03, J04, P04, J05, P05 ... pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30. |
| Prevention checks | Rollback test: a test makes the second write fail and shows the first is undone (LLD names `test_rollback_undoes_count` for the counter); Date rule: uses the shared day helper ClockService (back end), no hand-made date; a test with the clock at 23:00 local time (18:30 UTC) and one across midnight IST; Not applicable here: branch table, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-003-BE-09 UsagePresenter

| Row | Detail |
|---|---|
| Relative size | Small (one short file) |
| Files | `backend/apps/admin_api/presenters/usage/usage_presenter.py` - New (not in the skeleton) |
| Classes and methods | UsagePresenter.present_report, .present_overview, .csv_headers |
| What to do | 1. Write `UsagePresenter.present_report, UsagePresenter.present_overview, UsagePresenter.csv_headers` in `usage_presenter.py`. Whitelist: names, codes, counts only.<br>2. Whitelist the output fields; every other attribute of the source object is dropped (never a hash, secret, link or session value).<br>3. Test: an object with an extra private field comes out without it. |
| Depends on | Reuse presenter rule (EPIC-SEC-01) |
| Test first | Supporting test with no TC id of its own: `backend/apps/admin_api/presenters/usage/test_usage_presenter.py`; it carries story US-PLT03-003 and the criteria of the cards that use it. The card is covered by `ST-PLT03-003-BE-12`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table (row ST-PLT03-003-BE-09); no separate steps table |
| OWASP | A02 · AC-SEC-PLT-02-02 · Overview reply holds tenant names, codes and counts only (presenter whitelist) |
| Done when | its supporting test passes; the security test `TC-PLT03-005-S02` of `AC-SEC-PLT-02-02` passes, and `@owasp A02 AC-SEC-PLT-02-02` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-003-BE-10 get_usage_report_service

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/apps/admin_api/dependencies/usage_dependency.py` - New (not in the skeleton) |
| Classes and methods | get_usage_report_service, get_overview_service, get_export_service |
| What to do | 1. Write the wiring functions `get_usage_report_service, get_overview_service, get_export_service` in `usage_dependency.py`. Wiring only. Uses the platform guard and rate-limit dependency of EPIC-SEC-01.<br>2. Wiring only: build the service with its repository and ports and hand it to the router. No rule and no query here.<br>3. Use the platform guard, rate limit and repeat protection dependencies from EPIC-SEC-01; do not rebuild them. |
| Depends on | `ST-PLT03-003-BE-08` |
| Test first | Supporting test with no TC id of its own: `backend/apps/admin_api/dependencies/test_usage_dependency.py`; it carries story US-PLT03-003 and the criteria of the cards that use it. The card is covered by `ST-PLT03-003-BE-12`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table (row ST-PLT03-003-BE-10); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: wiring only; the answer classes are proved on the router card (same story); Not applicable here: rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-003-BE-11 TenantDirectoryAdapter

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/apps/admin_api/dependencies/tenant_directory_dependency.py` - New (not in the skeleton) |
| Classes and methods | TenantDirectoryAdapter.count_by_status, .list_tenants, .allowances, .is_near_allowance |
| What to do | 1. Write the wiring functions `count_by_status, list_tenants, allowances, is_near_allowance` in `tenant_directory_dependency.py`. Fills both ports from libs/tenants through its public door; stand-in until PLT-01 and PLT-02 exist.<br>2. Wiring only: build the service with its repository and ports and hand it to the router. No rule and no query here.<br>3. Use the platform guard, rate limit and repeat protection dependencies from EPIC-SEC-01; do not rebuild them. |
| Depends on | `ST-PLT03-003-BE-08` |
| Test first | Supporting test with no TC id of its own: `backend/apps/admin_api/dependencies/test_tenant_directory_dependency.py`; it carries story US-PLT03-003 and the criteria of the cards that use it. The card is covered by `ST-PLT03-003-BE-12`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table (row ST-PLT03-003-BE-11); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: wiring only; the answer classes are proved on the router card (same story); Not applicable here: rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-003-BE-12 usage_router

| Row | Detail |
|---|---|
| Relative size | Medium (thin handlers) |
| Files | `backend/apps/admin_api/routers/usage/usage_router.py` - Extend (exists in the skeleton). LLD says `usage_router.get_usage` serves the platform scope only (EPIC-TEN-08 adds its own handler); the register wins (DR-02) |
| Classes and methods | usage_router.get_usage (JSON or CSV by format) |
| What to do | 1. Add `get_usage` to `usage_router.py` (prefix `/usage` is kept). It is one function for the route: it reads the session role and dispatches (DR-02).<br>2. Platform roles (Super Administrator, View-only Support): call `UsageReportService.build_report` and return JSON, or the CSV when `format=csv` (story 004 service). Thin: guard, schema, one service call, presenter.<br>3. Tenant roles: hand over to the tenant-scope handler of EPIC-TEN-08 (C-TEN08-01). A platform session is refused on the tenant scope and a tenant session on the platform scope, both audited (DR-02, DR-20).<br>4. Only a GET handler exists; there is no write handler (AC-SEC-PLT-07-07). Every failure uses the standard failure body (AC-SEC-PLT-07-08). |
| Depends on | `ST-PLT03-003-BE-02`; `ST-PLT03-003-BE-03`; `ST-PLT03-003-BE-04`; `ST-PLT03-003-BE-05`; `ST-PLT03-003-BE-06`; `ST-PLT03-003-BE-07`; `ST-PLT03-003-BE-08`; `ST-PLT03-003-BE-09`; `ST-PLT03-003-BE-10`; `ST-PLT03-003-BE-11`; Reuse PlatformRoleDependency (EPIC-SEC-01); Reuse base exception handler (EPIC-SEC-01); Tenant-scope handler of EPIC-TEN-08 (C-TEN08-01) for the tenant roles; refuse with the standard body until it is built |
| Test first | This card closes the story's tests. Written first, as placeholders from the Given/When/Then of each criterion: J: `TC-PLT03-003-J01`, `TC-PLT03-003-J02`, `TC-PLT03-003-J03`, `TC-PLT03-003-J04`, `TC-PLT03-003-J05`, `TC-PLT03-003-J06`, `TC-PLT03-003-J07` in `backend/libs/usage/services/test_usage_report_service.py`; P: `TC-PLT03-003-P01`, `TC-PLT03-003-P02`, `TC-PLT03-003-P03`, `TC-PLT03-003-P04`, `TC-PLT03-003-P05`, `TC-PLT03-003-P06`, `TC-PLT03-003-P07` in `backend/tests/api/test_usage_report_003_api.py`; S: `TC-PLT03-003-S01`, `TC-PLT03-003-S02`, `TC-PLT03-003-S03`, `TC-PLT03-003-S04`, `TC-PLT03-003-S05` in `backend/tests/security/test_usage_report_003_security.py` (security suite, saves under `test-results/security/`) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table (row ST-PLT03-003-BE-12); no separate steps table |
| OWASP | A01 · AC-SEC-PLT-07-01 · Same refusal on the platform usage route and the CSV; tenant credentials get nothing; A01 · AC-SEC-PLT-07-07 · Usage routes accept reads only; no write handler exists; A05 · AC-SEC-PLT-07-08 · Any failure answers with the standard failure body: no stack, query or path |
| Done when | the tests J01, P01, J02, P02, J03, P03, J04, P04, J05, P05 ... pass; the security test `TC-PLT03-003-S01` of `AC-SEC-PLT-07-01` passes, and `@owasp A01 AC-SEC-PLT-07-01` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT03-003-S04` of `AC-SEC-PLT-07-07` passes, and `@owasp A01 AC-SEC-PLT-07-07` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT03-003-S05` of `AC-SEC-PLT-07-08` passes, and `@owasp A05 AC-SEC-PLT-07-08` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30. |
| Prevention checks | Branch table: 400 (field named), 401 (no or ended session), 403 (wrong role, audited), 409/429 where the contract lists them, 500 (standard body, no internal text): one test per answer class, ids `TC-PLT03-003-J03`, `TC-PLT03-003-P03`, `TC-PLT03-003-J06`, `TC-PLT03-003-P06`, `TC-PLT03-003-S01`, `TC-PLT03-003-S02`, `TC-PLT03-003-S03`, `TC-PLT03-003-S04`; Identifiers in the path: none (query values only, each checked by the shared validation); route still added to the hostile-input sweep; Not applicable here: rollback, date rule, credential question, late call (no such call or shape in this file) |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-PLT03-003-BE-01` | - | supporting | `backend/config/limits.py` | 6.0 Foundation (shared, thin) |
| `ST-PLT03-003-BE-02` | - | supporting | `backend/libs/usage/errors/invalid_period_exception.py` | 6.0 Foundation (shared, thin) |
| `ST-PLT03-003-BE-03` | - | supporting | `backend/libs/usage/errors/period_too_long_exception.py` | 6.0 Foundation (shared, thin) |
| `ST-PLT03-003-BE-04` | - | supporting | `backend/libs/usage/errors/unknown_tenant_filter_exception.py` | 6.0 Foundation (shared, thin) |
| `ST-PLT03-003-BE-05` | AC-US-PLT03-003-10 | S03 | `backend/libs/usage/policies/usage_period_policy.py` | 6.3 Slice C - Usage report API (US-PLT03-003, back end) |
| `ST-PLT03-003-BE-06` | AC-US-PLT03-003-09 | S02 | `backend/apps/admin_api/schemas/usage/usage_query_schema.py` | 6.3 Slice C - Usage report API (US-PLT03-003, back end) |
| `ST-PLT03-003-BE-07` | - | supporting | `backend/apps/admin_api/schemas/usage/usage_report_schema.py` | 6.3 Slice C - Usage report API (US-PLT03-003, back end) |
| `ST-PLT03-003-BE-08` | AC-US-PLT03-003-01, AC-US-PLT03-003-02, AC-US-PLT03-003-03, AC-US-PLT03-003-04, AC-US-PLT03-003-05, AC-US-PLT03-003-06, AC-US-PLT03-003-07, AC-US-PLT03-003-08 ... | J01, P01, J02, P02, J03, P03, J04, P04, J05, P05, J06, P06, J07, P07, S01, S02, S03 | `backend/libs/usage/services/usage_report_service.py` | 6.3 Slice C - Usage report API (US-PLT03-003, back end) |
| `ST-PLT03-003-BE-09` | - | supporting | `backend/apps/admin_api/presenters/usage/usage_presenter.py` | 6.3 Slice C - Usage report API (US-PLT03-003, back end) |
| `ST-PLT03-003-BE-10` | - | supporting | `backend/apps/admin_api/dependencies/usage_dependency.py` | 6.3 Slice C - Usage report API (US-PLT03-003, back end) |
| `ST-PLT03-003-BE-11` | - | supporting | `backend/apps/admin_api/dependencies/tenant_directory_dependency.py` | 6.3 Slice C - Usage report API (US-PLT03-003, back end) |
| `ST-PLT03-003-BE-12` | AC-US-PLT03-003-01, AC-US-PLT03-003-02, AC-US-PLT03-003-03, AC-US-PLT03-003-04, AC-US-PLT03-003-05, AC-US-PLT03-003-06, AC-US-PLT03-003-07, AC-US-PLT03-003-08 ... | J01, P01, J02, P02, J03, P03, J04, P04, J05, P05, J06, P06, J07, P07, S01, S02, S03, S04, S05 | `backend/apps/admin_api/routers/usage/usage_router.py` | 6.3 Slice C - Usage report API (US-PLT03-003, back end) |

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
| 1 | `ST-PLT03-003-BE-12`: LLD says `usage_router.get_usage` serves the platform scope only (EPIC-TEN-08 adds its own handler); the register (DR-02) says `GET /admin/v1/usage` is one route and one router function that dispatches on the session role (platform roles here, tenant roles EPIC-TEN-08). | {blue}Follow the register; the LLD v0.2 folds it in.{/blue} | - |
| 2 | EPIC-TEN-08 also writes `UsageQuerySchema` in the same path `schemas/usage/usage_query_schema.py` and a `read_usage` handler in `usage_router.py`. DR-01 and DR-02 allow one class and one dispatching function. | {blue}This epic writes the file and the dispatching `get_usage`; EPIC-TEN-08 adds its tenant fields and hands in its handler. Agree with the TEN-08 writers before the sprint.{/blue} | - |
| 3 | TBD-PLT03-01: Outcome names and one call per processed check, inside the check transaction (from EPIC-API-02, 03, 04). | {blue}Stand-in until it exists: Stand-in recorder in tests; provisional mapping table; counts start when the pipeline calls the port{/blue} | - |
| 4 | TBD-PLT03-05: Longest period, future dates, day boundary (from Annex D.1). | {blue}Stand-in until it exists: 24 months, IST day{/blue} | - |
| 5 | LLD open point 7: Overview route file: 9c puts it in usage_router.py, but the path /admin/v1/overview needs its own router. | overview_router.py in routers/usage. | - |
| 6 | Test file names for P, E and UX cases are not in the LLD. | {blue}As in section 2; rename at sprint planning if the project test folders differ.{/blue} | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft of the sub-tasks from the LLD v0.1 (pass 1) and decision register v0.1 |
