# Sub-tasks US-TEN08-001 Read the tenant's usage: meter figures and checks per day

{blue}Text in blue is Suggested by Deepmindz for ABC to confirm; black text is stated in the story, the LLD, the decision register or agreed.{/blue}

## 1. Purpose and status

This document gives the developer one card for every sub-task the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test to write first and when it is done. IDs are fixed by the LLD and are not changed here.

| Item | Value |
|---|---|
| Story | US-TEN08-001 Read the tenant's usage: meter figures and checks per day (back end) |
| Epic | EPIC-TEN-08 Tenant usage (screen TEN-15, module M002) |
| Built from | `LLD-EPIC-TEN-08-tenant-usage-v0.1.md` (slices 6.1); `stories.json` of the epic; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Sub-tasks | 27 (`ST-TEN08-001-BE-01` to `ST-TEN08-001-BE-27`) |
| Acceptance criteria | 14 (7 security) |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD table its method steps come from |
| Closing card (test pack) | `ST-TEN08-001-BE-27` |
| Version | v0.1 draft, 5 December 2026 |

## 2. Acceptance criteria and tests

Test letters: J = pytest unit test; P = pytest API test; S = security test (one per security criterion); C = contract test (one per story, listed on the closing card). Test-case id form `TC-TEN08-001-<letter><nn>`.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN08-001.1 | AC-TEN-15-01 | Given a tenant with an allowance of 300,000 and 186,400 checks this month, when the Tenant Administrator calls `GET /admin/v1/usage`, then `data.month` gives `checks_used` 186,400, `share_percent` 62 and the allowance 300,000. | TC-TEN08-001-J01, TC-TEN08-001-P01 | `ST-TEN08-001-BE-01`, `ST-TEN08-001-BE-05`, `ST-TEN08-001-BE-06`, `ST-TEN08-001-BE-08`, `ST-TEN08-001-BE-23`, `ST-TEN08-001-BE-26` |
| TEN08-001.2 | AC-TEN-15-02 | Given checks on several days, when the call is made, then `days` lists each day newest first with `checks` (billable) and `photos`. | TC-TEN08-001-J02, TC-TEN08-001-P02 | `ST-TEN08-001-BE-08`, `ST-TEN08-001-BE-14`, `ST-TEN08-001-BE-23`, `ST-TEN08-001-BE-26` |
| TEN08-001.3 | AC-TEN-15-03 | {blue}Given a check made of three photos, when the day is counted, then the day shows one more check and three more photos (P-D6); the counting itself is `usage_counter_service.py` of EPIC-API-02, this story only reads it. | TC-TEN08-001-J03, TC-TEN08-001-P03 | `ST-TEN08-001-BE-08`, `ST-TEN08-001-BE-14`, `ST-TEN08-001-BE-26` |
| TEN08-001.4 | AC-TEN-15-04 | {blue}Given a month (or a range) is sent, when the figures are returned, then `data` gives the total of that month and each day in it. | TC-TEN08-001-J04, TC-TEN08-001-P04 | `ST-TEN08-001-BE-04`, `ST-TEN08-001-BE-07`, `ST-TEN08-001-BE-08`, `ST-TEN08-001-BE-22`, `ST-TEN08-001-BE-26` |
| TEN08-001.5 | AC-TEN-15-05 | Given the Platform Super Admin changed the allowance in `tenant_limits`, when the call is next made, then `allowance` and `share_percent` use the new value. | TC-TEN08-001-J05, TC-TEN08-001-P05 | `ST-TEN08-001-BE-08`, `ST-TEN08-001-BE-09`, `ST-TEN08-001-BE-10`, `ST-TEN08-001-BE-23` |
| TEN08-001.6 | AC-TEN-15-06 | Given no check has been made in the month, when the call is made, then `empty` is true, `days` is empty and the allowance is still returned. | TC-TEN08-001-J06, TC-TEN08-001-P06 | `ST-TEN08-001-BE-08`, `ST-TEN08-001-BE-23`, `ST-TEN08-001-BE-26` |
| TEN08-001.7 | AC-TEN-15-07 | {blue}Given the used checks reach or pass the allowance, when the call is made, then `limit_reached` is true and `share_percent` is shown as 100; what happens to further checks is open (Appendix B point 7). | TC-TEN08-001-J07, TC-TEN08-001-P07 | `ST-TEN08-001-BE-08`, `ST-TEN08-001-BE-23` |
| TEN08-001.8 | AC-SEC-TEN-15-01 | Given a signed-in user of tenant A, when they change a tenant identifier or a period parameter to reach tenant B's usage, then nothing of tenant B is returned, the standard error is returned and the attempt is recorded; the tenant always comes from the session. Uses `tenant_scope_service.py`. | TC-TEN08-001-S01 | `ST-TEN08-001-BE-02` |
| TEN08-001.9 | AC-SEC-TEN-15-02 | Given a request without a valid session or after the 15-minute idle limit, when it calls the usage route, then it is refused (UNAUTHORIZED) and nothing is returned. Uses the session guard. | TC-TEN08-001-S02 | `ST-TEN08-001-BE-02` |
| TEN08-001.10 | AC-SEC-TEN-15-03 | {blue}Given a Viewer, when they call any write method (POST, PUT, PATCH, DELETE) on the usage route, then the server refuses it; reading is allowed. | TC-TEN08-001-S03 | `ST-TEN08-001-BE-01` |
| TEN08-001.11 | AC-SEC-TEN-15-04 | {blue}Given a Platform Super Admin or Platform Support user, when they call the tenant usage route, then it is refused (FORBIDDEN); they use the platform usage route for all tenants. | TC-TEN08-001-S04 | `ST-TEN08-001-BE-02` |
| TEN08-001.12 | AC-SEC-TEN-15-05 | Given a period with a start after the end, a non-date, an impossible date or a span longer than the data kept, when it is sent, then the server refuses it with the standard error naming the field and nothing is returned. | TC-TEN08-001-S05 | `ST-TEN08-001-BE-04` |
| TEN08-001.13 | AC-SEC-TEN-15-06 | Given hostile strings in the period parameters, when they are sent, then they are treated as plain text, the request is refused as invalid and no query is altered. | TC-TEN08-001-S06 | `ST-TEN08-001-BE-14` |
| TEN08-001.14 | AC-SEC-TEN-15-10 | Given any failure of the usage route, when the server answers, then the body is the standard failure body without stack, query or path. | TC-TEN08-001-S07 | `ST-TEN08-001-BE-01` |

Each security test (S) is written first from the criterion's Given / When / Then as a placeholder that becomes real as the control cards are built. It runs in the security suite and saves under `.../test-results/security/`.

## 3. What must exist first

**Sub-tasks of other stories this story builds on**

None. This story starts from its own cards and the platform pieces below.

**Platform and other-epic pieces (reuse, never rebuilt here)**

| Piece | Owner | Used by | If not built yet |
|---|---|---|---|
| `AuditService` | EPIC-SEC-01 | `BE-01`, `BE-02`, `BE-21` | Stand-in of LLD section 8 (fake in `tests/`) |
| `RolePermissionPolicy` | EPIC-SEC-01 | `BE-01`, `BE-02`, `BE-21` | Stand-in of LLD section 8 (fake in `tests/`) |
| `SessionAuthenticationService` | EPIC-SEC-01 | `BE-01`, `BE-02`, `BE-21` | Stand-in of LLD section 8 (fake in `tests/`) |
| `TenantScopeService` | EPIC-SEC-01 | `BE-01`, `BE-02`, `BE-21` | Stand-in of LLD section 8 (fake in `tests/`) |

This epic reserves no foundation sub-task (`ST-TEN08-000-..` does not exist in the LLD); the thin foundation of LLD 6.0 is reuse of platform and shared pieces.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-TEN08-001-BE-27` | all: J01, J02, J03, J04, J05, J06, J07, P01, P02, P03, P04, P05, P06, P07, S01, S02, S03, S04, S05, S06, S07 (red) | `TestUsageReadSecurity` (S: tenant swap, no session, Viewer write, platform user, hostile ... |
| 2 | `ST-TEN08-001-BE-01` | J01, P01, S03, S07 | `usage_router`: `read_usage` (GET, JSON), `refuse_write` (POST, PUT, PATCH, DELETE answer ... |
| 3 | `ST-TEN08-001-BE-02` | S01, S02, S04 | `tenant_usage_scope_dependency`: `require_tenant_scope` [security] |
| 4 | `ST-TEN08-001-BE-03` | supporting test only | `usage_query_dependency`: `parse_usage_query` [security] |
| 5 | `ST-TEN08-001-BE-04` | J04, P04, S05 | `UsageQuerySchema`: `check_month`, `check_range`, `drop_unknown` [security] |
| 6 | `ST-TEN08-001-BE-05` | J01, P01 | `UsageReplySchema`, `UsageMonthItem`, `UsageDayItem` |
| 7 | `ST-TEN08-001-BE-06` | J01, P01 | `TenantUsagePresenter`: `present` (dates and counts only) [security] |
| 8 | `ST-TEN08-001-BE-07` | J04, P04 | `UsagePeriodService`: `resolve`, `oldest_day` |
| 9 | `ST-TEN08-001-BE-08` | J01, J02, J03, J04, J05, J06, J07, P01, P02, P03, P04, P05, P06, P07 | `UsageQueryService`: `read_usage`, `list_days`, `_fill_gaps` |
| 10 | `ST-TEN08-001-BE-09` | J05, P05 | `AllowanceReaderPort`: `allowance_for(tenant_id)` |
| 11 | `ST-TEN08-001-BE-10` | J05, P05 | `TenantLimitsAllowanceService`: `allowance_for` (reads `tenant_limits` through ... |
| 12 | `ST-TEN08-001-BE-11` | supporting test only | `AllowanceWarningPort`: `is_warning(used, allowance)` (TBD-Future EPIC-PLT-02) |
| 13 | `ST-TEN08-001-BE-12` | supporting test only | `NullAllowanceWarningService`: `is_warning` returns `None` until PLT-02 exists |
| 14 | `ST-TEN08-001-BE-13` | supporting test only | `UsageDailyRepository` (Protocol): `list_days` |
| 15 | `ST-TEN08-001-BE-14` | J02, J03, P02, P03, S06 | `DatabaseUsageDailyRepository`: `list_days` (parameterised, tenant filter) |
| 16 | `ST-TEN08-001-BE-15` | supporting test only | `UsageMonthlyRepository` (Protocol): `get_month` |
| 17 | `ST-TEN08-001-BE-16` | supporting test only | `DatabaseUsageMonthlyRepository`: `get_month` |
| 18 | `ST-TEN08-001-BE-17` | supporting test only | `InvalidPeriodException` (field, reason, oldest day) |
| 19 | `ST-TEN08-001-BE-18` | supporting test only | `IstDayService`: `today`, `day_of`, `first_day_of_month` |
| 20 | `ST-TEN08-001-BE-19` | supporting test only | `UsageSettings`: `day_retention_months`, `export_per_minute`, `max_export_days` |
| 21 | `ST-TEN08-001-BE-20` | supporting test only | export `UsageQueryService`, `UsageExportService`, `UsagePeriodService`, ports (public ... |
| 22 | `ST-TEN08-001-BE-21` | supporting test only | `create_app`: include `usage_router` (one line) |
| 23 | `ST-TEN08-001-BE-22` | J04, P04 | `TestUsagePeriodService` (clock at the IST day edge, retention edge, bad ranges) |
| 24 | `ST-TEN08-001-BE-23` | J01, J02, J05, J06, J07, P01, P02, P05, P06, P07 | `TestUsageQueryService` (62 percent, empty, limit reached, allowance changed, gaps) |
| 25 | `ST-TEN08-001-BE-24` | supporting test only | `TestUsageQuerySchema` (formats, hostile strings, unknown names) |
| 26 | `ST-TEN08-001-BE-25` | supporting test only | `FakeUsageDailyRepository`, `FakeUsageMonthlyRepository`, `FixedAllowanceReader`, ... |
| 27 | `ST-TEN08-001-BE-26` | J01, J02, J03, J04, J06, P01, P02, P03, P04, P06 | `TestTenantUsageApi` (P: figures, days, month, range, empty, errors) |

## 5. The sub-tasks

### ST-TEN08-001-BE-01 usage_router

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/usage/usage_router.py` - Extend (exists, skeleton). Skeleton has `router = APIRouter(prefix="/usage")` only; keep the prefix |
| Classes and methods | `usage_router`: `read_usage` (GET, JSON), `refuse_write` (POST, PUT, PATCH, DELETE answer the guard then 405) |
| What to do | 1. Guards run before the handler: valid session, role allowed to read tenant usage, tenant taken from the session; a platform user, a missing or ended session is refused here and the refusal is audited (control A01).<br>2. The query is parsed and checked: `month`, `from`, `to`, `format`; any other name is dropped and logged, never used; hostile text is only text (control A03).<br>3. One service call with the tenant id and the period (JSON branch).<br>4. The reply is shaped by the presenter: dates and counts only, standard shape `request_id`, `outcome`, `data`, `error`.<br>5. Any failure goes to the platform handler: standard failure body, no stack, query or path (control A05).<br>6. `refuse_write`: POST, PUT, PATCH and DELETE answer the guard first (a Viewer or a platform user is refused and recorded), then 405 through the standard body. |
| Depends on | `ST-TEN08-001-BE-04`; `ST-TEN08-001-BE-06`; `ST-TEN08-001-BE-08`; Reuse SessionAuthenticationService (EPIC-SEC-01); Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse TenantScopeService (EPIC-SEC-01); Reuse AuditService (EPIC-SEC-01) |
| Test first | Write first: J01 in backend/libs/usage/services/test_usage_period_service.py, backend/libs/usage/services/test_usage_query_service.py and backend/apps/admin_api/schemas/usage/test_usage_query_schema.py; P01 in `backend/tests/api/usage/test_tenant_usage_api.py`; S03, S07 in `backend/tests/security/usage/test_usage_read_security.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (S1 Read the tenant usage), steps table `usage_router.read_usage` |
| OWASP | A01 · AC-SEC-TEN-15-03 · A Viewer may read and export; every write method is refused by the server and recorded / A05 · AC-SEC-TEN-15-10 · Any failure answers with the standard failure body, no stack, query or path |
| Decision register | DR-02: `GET /admin/v1/usage` is one route with two scopes; one router function dispatches on the session role (platform roles go to the EPIC-PLT-03 scope, tenant roles to this one). LLD says only a small dispatch to settle later (open point D-1). |
| Done when | the tests J01, P01, S03, S07 of story 001 pass; the security test S03 of AC-SEC-TEN-15-03 and S07 of AC-SEC-TEN-15-10 passes, and `@owasp A01 AC-SEC-TEN-15-03 @owasp A05 AC-SEC-TEN-15-10` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Branch table: each answer class (400, 401, 403, 405, 429, 500, network) has one test, ids TC-TEN08-001-S01 to S07 and the P/E cases of section 2; Identifiers in the path: no path identifier on this route (query values only, each checked by the schema); the route is added to the hostile-input sweep and to the company-scope manifest (EPIC-SEC-01). Rollback test, credential question and late call: not applicable unless named above |

### ST-TEN08-001-BE-02 tenant_usage_scope_dependency

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/dependencies/tenant_usage_scope_dependency.py` - New. folder has only .gitkeep (delete it) |
| Classes and methods | `tenant_usage_scope_dependency`: `require_tenant_scope` [security] |
| What to do | 1. Authenticate the request; if the check itself fails, refuse (never allow).<br>2. Ask whether the role may read the tenant usage; platform roles (10001, 10002) get FORBIDDEN, Viewer and Administrator get through for GET.<br>3. Take the tenant from the session; a tenant id found in the path, query or body is ignored and the attempt is recorded.<br>4. Return the tenant context to the router. |
| Depends on | Reuse SessionAuthenticationService (EPIC-SEC-01); Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse TenantScopeService (EPIC-SEC-01); Reuse AuditService (EPIC-SEC-01) |
| Test first | Write first: S01, S02, S04 in `backend/tests/security/usage/test_usage_read_security.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (S1 Read the tenant usage), steps table `require_tenant_scope [security]` |
| OWASP | A01 · AC-SEC-TEN-15-01 · A user of tenant A cannot reach tenant B: the tenant comes from the session, request identifiers are ignored and recorded / A01 · AC-SEC-TEN-15-02 · No valid session or after the 15-minute idle limit: refused, nothing returned / A01 · AC-SEC-TEN-15-04 · Platform Super Admin and Platform Support are refused on the tenant usage handler; they use the platform report |
| Decision register | DR-02: the tenant guard always refuses a platform session on the tenant scope (as LLD); the dispatch itself is in `read_usage` (LLD says to settle the dispatch file later). |
| Done when | the tests S01, S02, S04 of story 001 pass; the security test S01 of AC-SEC-TEN-15-01 and S02 of AC-SEC-TEN-15-02 and S04 of AC-SEC-TEN-15-04 passes, and `@owasp A01 AC-SEC-TEN-15-01 @owasp A01 AC-SEC-TEN-15-02 @owasp A01 AC-SEC-TEN-15-04` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Branch table: each answer class (400, 401, 403, 405, 429, 500, network) has one test, ids TC-TEN08-001-S01 to S07 and the P/E cases of section 2. Rollback test, credential question and late call: not applicable unless named above |

### ST-TEN08-001-BE-03 usage_query_dependency

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/dependencies/usage_query_dependency.py` - New |
| Classes and methods | `usage_query_dependency`: `parse_usage_query` [security] |
| What to do | 1. Parse and check the query: `month`, `from`, `to`, `format`.<br>2. Any other name is dropped and logged, never used; hostile text is only text (control A03).<br>3. Hand the checked values to `UsageQuerySchema`. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN08-001 and the card it supports. Closing card of the story: `ST-TEN08-001-BE-27` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (S1 Read the tenant usage), file table row of `ST-TEN08-001-BE-03` (steps written for this card from the LLD text below the tables) |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Branch table: each answer class (400, 401, 403, 405, 429, 500, network) has one test, ids TC-TEN08-001-S01 to S07 and the P/E cases of section 2. Rollback test, credential question and late call: not applicable unless named above |

### ST-TEN08-001-BE-04 UsageQuerySchema

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/usage/usage_query_schema.py` - New. folder `schemas/` has only .gitkeep |
| Classes and methods | `UsageQuerySchema`: `check_month`, `check_range`, `drop_unknown` [security] |
| What to do | 1. `check_month`: `month` is a real month, not in the future and not older than the day-level data kept (3 months, Annex C.5).<br>2. `check_range`: `month` and a range are not sent together; a range needs both `from` and `to`; `from` is not after `to`; the span is not longer than the data kept.<br>3. `drop_unknown`: any other name is dropped and logged.<br>4. A refusal is INVALID_REQUEST naming the field, with the oldest day available. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: J04 in backend/libs/usage/services/test_usage_period_service.py, backend/libs/usage/services/test_usage_query_service.py and backend/apps/admin_api/schemas/usage/test_usage_query_schema.py; P04 in `backend/tests/api/usage/test_tenant_usage_api.py`; S05 in `backend/tests/security/usage/test_usage_read_security.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (S1 Read the tenant usage), file table row of `ST-TEN08-001-BE-04` (steps written for this card from the LLD text below the tables) |
| OWASP | A03 · AC-SEC-TEN-15-05 · Period is checked for type, real date, order and span; the error names the field |
| Done when | the tests J04, P04, S05 of story 001 pass; the security test S05 of AC-SEC-TEN-15-05 passes, and `@owasp A03 AC-SEC-TEN-15-05` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Date rule: uses the shared day helper (`IstDayService` (libs/common) on the server, `lib/time.ts` in the browser); a test with the clock at 23:00 local time and one at the 00:00 IST edge. Rollback test, credential question and late call: not applicable unless named above |

### ST-TEN08-001-BE-05 UsageReplySchema

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/usage/usage_reply_schema.py` - New |
| Classes and methods | `UsageReplySchema`, `UsageMonthItem`, `UsageDayItem` |
| What to do | 1. Write the schema classes named in the class row with types, lengths and allowed characters from the story's field tables.<br>2. Refuse unknown names; the error names the field. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: J01 in backend/libs/usage/services/test_usage_period_service.py, backend/libs/usage/services/test_usage_query_service.py and backend/apps/admin_api/schemas/usage/test_usage_query_schema.py; P01 in `backend/tests/api/usage/test_tenant_usage_api.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (S1 Read the tenant usage), file table row of `ST-TEN08-001-BE-05` |
| Done when | the tests J01, P01 of story 001 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-001-BE-06 TenantUsagePresenter

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/presenters/tenant_usage_presenter.py` - New |
| Classes and methods | `TenantUsagePresenter`: `present` (dates and counts only) [security] |
| What to do | 1. Shape the reply from the service view with the allowed fields only.<br>2. Drop anything not on the list; no secret, no image, no stack text. |
| Depends on | `ST-TEN08-001-BE-04`; `ST-TEN08-001-BE-05` |
| Test first | Write first: J01 in backend/libs/usage/services/test_usage_period_service.py, backend/libs/usage/services/test_usage_query_service.py and backend/apps/admin_api/schemas/usage/test_usage_query_schema.py; P01 in `backend/tests/api/usage/test_tenant_usage_api.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (S1 Read the tenant usage), file table row of `ST-TEN08-001-BE-06` |
| Done when | the tests J01, P01 of story 001 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-001-BE-07 UsagePeriodService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/usage/services/usage_period_service.py` - New |
| Classes and methods | `UsagePeriodService`: `resolve`, `oldest_day` |
| What to do | 1. `month` and a range (`from`, `to`) are not sent together; a range needs both; `from` is not after `to`.<br>2. The month is real, not in the future and not older than the day-level data kept (3 months, Annex C.5).<br>3. The span is not longer than the data kept; otherwise INVALID_REQUEST naming the field, with the oldest day available.<br>4. Default: the month of today by the one IST day rule. |
| Depends on | `ST-TEN08-001-BE-04`; `ST-TEN08-001-BE-17`; `ST-TEN08-001-BE-18` |
| Test first | Write first: J04 in backend/libs/usage/services/test_usage_period_service.py, backend/libs/usage/services/test_usage_query_service.py and backend/apps/admin_api/schemas/usage/test_usage_query_schema.py; P04 in `backend/tests/api/usage/test_tenant_usage_api.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (S1 Read the tenant usage), steps table `UsagePeriodService.resolve` |
| Done when | the tests J04, P04 of story 001 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Date rule: uses the shared day helper (`IstDayService` (libs/common) on the server, `lib/time.ts` in the browser); a test with the clock at 23:00 local time and one at the 00:00 IST edge. Rollback test, credential question and late call: not applicable unless named above |

### ST-TEN08-001-BE-08 UsageQueryService

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/usage/services/usage_query_service.py` - New. Shares the counting with `UsageCounterService` (EPIC-API-02, EPIC-PLT-03; not in the repo yet) |
| Classes and methods | `UsageQueryService`: `read_usage`, `list_days`, `_fill_gaps` |
| What to do | 1. Resolve the period (default: the current IST month); refuse a bad period with the field name.<br>2. Read the allowance of the tenant (a change by the platform administrator shows at the next call).<br>3. Read the month row and the day rows of the tenant only (row-level security is the second lock).<br>4. {blue}Fill days with no check with zeros so the table has no gaps (Suggested; epic 9d to be decided).{/blue}<br>5. Compute `share_percent` (whole percent, 62 for 186,400 of 300,000), `limit_reached` (true at or above the allowance, share shown as 100) and `empty` (no row at all).<br>6. Ask the warning port; the stand-in answers none until EPIC-PLT-02 exists.<br>7. Return the view (dates and counts only). |
| Depends on | `ST-TEN08-001-BE-07`; `ST-TEN08-001-BE-09`; `ST-TEN08-001-BE-11`; `ST-TEN08-001-BE-13`; `ST-TEN08-001-BE-15`; `ST-TEN08-001-BE-18` |
| Test first | Write first: J01, J02, J03, J04, J05, J06, J07 in backend/libs/usage/services/test_usage_period_service.py, backend/libs/usage/services/test_usage_query_service.py and backend/apps/admin_api/schemas/usage/test_usage_query_schema.py; P01, P02, P03, P04, P05, P06, P07 in `backend/tests/api/usage/test_tenant_usage_api.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (S1 Read the tenant usage), steps table `UsageQueryService.read_usage` |
| Done when | the tests J01, J02, J03, J04, J05, J06, J07, P01, P02, P03, P04, P05, P06, P07 of story 001 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Date rule: uses the shared day helper (`IstDayService` (libs/common) on the server, `lib/time.ts` in the browser); a test with the clock at 23:00 local time and one at the 00:00 IST edge. Rollback test, credential question and late call: not applicable unless named above |

### ST-TEN08-001-BE-09 AllowanceReaderPort

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/usage/ports/allowance_reader_port.py` - New. Port for the allowance of EPIC-PLT-02 |
| Classes and methods | `AllowanceReaderPort`: `allowance_for(tenant_id)` |
| What to do | 1. Write the `AllowanceReaderPort` Protocol: `allowance_for(tenant_id)` returns the allowance as a whole number.<br>2. Stand-in for tests: `FixedAllowanceReader` (300,000). |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: J05 in backend/libs/usage/services/test_usage_period_service.py, backend/libs/usage/services/test_usage_query_service.py and backend/apps/admin_api/schemas/usage/test_usage_query_schema.py; P05 in `backend/tests/api/usage/test_tenant_usage_api.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (S1 Read the tenant usage), file table row of `ST-TEN08-001-BE-09` (steps written for this card from the LLD text below the tables) |
| Done when | the tests J05, P05 of story 001 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-001-BE-10 TenantLimitsAllowanceService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/usage/services/tenant_limits_allowance_service.py` - New |
| Classes and methods | `TenantLimitsAllowanceService`: `allowance_for` (reads `tenant_limits` through `libs.tenants`) |
| What to do | 1. `allowance_for` reads `tenant_limits` through `libs.tenants` (never by importing its tables).<br>2. A change by the platform administrator shows at the next call; no cache longer than the request. |
| Depends on | `ST-TEN08-001-BE-09` |
| Test first | Write first: J05 in backend/libs/usage/services/test_usage_period_service.py, backend/libs/usage/services/test_usage_query_service.py and backend/apps/admin_api/schemas/usage/test_usage_query_schema.py; P05 in `backend/tests/api/usage/test_tenant_usage_api.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (S1 Read the tenant usage), file table row of `ST-TEN08-001-BE-10` (steps written for this card from the LLD text below the tables) |
| Decision register | DR-11: `tenant_limits` comes from migration 0007 tenant_limits_and_features (EPIC-PLT-02); LLD says migrations 0001 and 0005. |
| Done when | the tests J05, P05 of story 001 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-001-BE-11 AllowanceWarningPort

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/usage/ports/allowance_warning_port.py` - New |
| Classes and methods | `AllowanceWarningPort`: `is_warning(used, allowance)` (TBD-Future EPIC-PLT-02) |
| What to do | 1. Write the `AllowanceWarningPort` Protocol: `is_warning(used, allowance)` returns true, false or none.<br>2. Until EPIC-PLT-02 exists the stand-in answers none (TBD-Future). |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN08-001 and the card it supports. Closing card of the story: `ST-TEN08-001-BE-27` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (S1 Read the tenant usage), file table row of `ST-TEN08-001-BE-11` (steps written for this card from the LLD text below the tables) |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-001-BE-12 NullAllowanceWarningService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/usage/services/null_allowance_warning_service.py` - New |
| Classes and methods | `NullAllowanceWarningService`: `is_warning` returns `None` until PLT-02 exists |
| What to do | 1. `is_warning` returns `None` always, so the reply carries no `warning_80` field. |
| Depends on | `ST-TEN08-001-BE-09`; `ST-TEN08-001-BE-11` |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN08-001 and the card it supports. Closing card of the story: `ST-TEN08-001-BE-27` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (S1 Read the tenant usage), file table row of `ST-TEN08-001-BE-12` (steps written for this card from the LLD text below the tables) |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-001-BE-13 UsageDailyRepository

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/usage/repositories/usage_daily/contract.py` - New. Read side only; the write side belongs to EPIC-PLT-03 US-PLT03-001 (same folder) |
| Classes and methods | `UsageDailyRepository` (Protocol): `list_days` |
| What to do | 1. Write the Protocol with one method per name in the class row; each method takes the tenant as its first argument.<br>2. Add no update or delete method unless the LLD row lists it. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN08-001 and the card it supports. Closing card of the story: `ST-TEN08-001-BE-27` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (S1 Read the tenant usage), file table row of `ST-TEN08-001-BE-13` |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-001-BE-14 DatabaseUsageDailyRepository

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/usage/repositories/usage_daily/database.py` - New |
| Classes and methods | `DatabaseUsageDailyRepository`: `list_days` (parameterised, tenant filter) |
| What to do | 1. Implement each method of the Protocol; this is the only code that touches the table.<br>2. Every query is parameterised and carries the tenant filter (row-level security stays as the second lock).<br>3. Never build SQL text from a request value. |
| Depends on | `ST-TEN08-001-BE-13` |
| Test first | Write first: J02, J03 in backend/libs/usage/services/test_usage_period_service.py, backend/libs/usage/services/test_usage_query_service.py and backend/apps/admin_api/schemas/usage/test_usage_query_schema.py; P02, P03 in `backend/tests/api/usage/test_tenant_usage_api.py`; S06 in `backend/tests/security/usage/test_usage_read_security.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (S1 Read the tenant usage), file table row of `ST-TEN08-001-BE-14` |
| OWASP | A03 · AC-SEC-TEN-15-06 · Hostile text in the period is plain text and refused as invalid; queries are parameterised |
| Decision register | DR-11: `usage_daily` comes from migration 0015 usage_rollups (EPIC-PLT-03); LLD says migrations 0001 and 0005. DR-13: the counter writes the rows; this card only reads. |
| Done when | the tests J02, J03, P02, P03, S06 of story 001 pass; the security test S06 of AC-SEC-TEN-15-06 passes, and `@owasp A03 AC-SEC-TEN-15-06` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-001-BE-15 UsageMonthlyRepository

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/usage/repositories/usage_monthly/contract.py` - New |
| Classes and methods | `UsageMonthlyRepository` (Protocol): `get_month` |
| What to do | 1. Write the Protocol with one method per name in the class row; each method takes the tenant as its first argument.<br>2. Add no update or delete method unless the LLD row lists it. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN08-001 and the card it supports. Closing card of the story: `ST-TEN08-001-BE-27` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (S1 Read the tenant usage), file table row of `ST-TEN08-001-BE-15` |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-001-BE-16 DatabaseUsageMonthlyRepository

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/usage/repositories/usage_monthly/database.py` - New |
| Classes and methods | `DatabaseUsageMonthlyRepository`: `get_month` |
| What to do | 1. Implement each method of the Protocol; this is the only code that touches the table.<br>2. Every query is parameterised and carries the tenant filter (row-level security stays as the second lock).<br>3. Never build SQL text from a request value. |
| Depends on | `ST-TEN08-001-BE-15` |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN08-001 and the card it supports. Closing card of the story: `ST-TEN08-001-BE-27` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (S1 Read the tenant usage), file table row of `ST-TEN08-001-BE-16` |
| Decision register | DR-11: `usage_monthly` comes from migration 0015 usage_rollups (EPIC-PLT-03); LLD says migrations 0001 and 0005. DR-13: only reads. |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-001-BE-17 InvalidPeriodException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/usage/errors/invalid_period_exception.py` - New |
| Classes and methods | `InvalidPeriodException` (field, reason, oldest day) |
| What to do | 1. Create the exception with the code named in the class row; it carries the code and a plain message, no query, path or stack.<br>2. The platform exception handler turns it into the standard failure body. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN08-001 and the card it supports. Closing card of the story: `ST-TEN08-001-BE-27` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (S1 Read the tenant usage), file table row of `ST-TEN08-001-BE-17` |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-001-BE-18 IstDayService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/common/services/ist_day_service.py` - New. Shared with EPIC-PLT-03 and EPIC-API-02: one day rule; the first LLD to be built creates it |
| Classes and methods | `IstDayService`: `today`, `day_of`, `first_day_of_month` |
| What to do | 1. `today`: the IST day of now.<br>2. `day_of`: the IST day of a stored UTC time.<br>3. `first_day_of_month`: the first IST day of a month.<br>4. One rule shared with EPIC-PLT-03 and EPIC-API-02; the first LLD to be built creates it. Test the clock at the midnight IST edge. |
| Depends on | `ST-TEN08-001-BE-13`; `ST-TEN08-001-BE-15`; `ST-TEN08-001-BE-09`; `ST-TEN08-001-BE-11`; `ST-TEN08-001-BE-17` |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN08-001 and the card it supports. Closing card of the story: `ST-TEN08-001-BE-27` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (S1 Read the tenant usage), file table row of `ST-TEN08-001-BE-18` (steps written for this card from the LLD text below the tables) |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Date rule: uses the shared day helper (`IstDayService` (libs/common) on the server, `lib/time.ts` in the browser); a test with the clock at 23:00 local time and one at the 00:00 IST edge. Rollback test, credential question and late call: not applicable unless named above |

### ST-TEN08-001-BE-19 UsageSettings

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/config/usage.py` - New. `config/` has only .gitkeep |
| Classes and methods | `UsageSettings`: `day_retention_months`, `export_per_minute`, `max_export_days` |
| What to do | 1. Add `UsageSettings`: `day_retention_months` (start value 3), `export_per_minute`, `max_export_days`.<br>2. The day-level window comes from the setting, not from the code (LLD 5). |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN08-001 and the card it supports. Closing card of the story: `ST-TEN08-001-BE-27` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (S1 Read the tenant usage), file table row of `ST-TEN08-001-BE-19` (steps written for this card from the LLD text below the tables) |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Date rule: uses the shared day helper (`IstDayService` (libs/common) on the server, `lib/time.ts` in the browser); a test with the clock at 23:00 local time and one at the 00:00 IST edge. Rollback test, credential question and late call: not applicable unless named above |

### ST-TEN08-001-BE-20 UsageQueryService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/usage/__init__.py` - Extend (exists, skeleton) |
| Classes and methods | export `UsageQueryService`, `UsageExportService`, `UsagePeriodService`, ports (public door, B17) |
| What to do | 1. Export `UsageQueryService`, `UsageExportService`, `UsagePeriodService` and the two ports as the public door (rule B17). |
| Depends on | `ST-TEN08-001-BE-09`; `ST-TEN08-001-BE-11`; `ST-TEN08-001-BE-13`; `ST-TEN08-001-BE-15`; `ST-TEN08-001-BE-18`; `ST-TEN08-001-BE-07`; `ST-TEN08-001-BE-08`; `ST-TEN08-001-BE-10`; `ST-TEN08-001-BE-12` |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN08-001 and the card it supports. Closing card of the story: `ST-TEN08-001-BE-27` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (S1 Read the tenant usage), file table row of `ST-TEN08-001-BE-20` (steps written for this card from the LLD text below the tables) |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-001-BE-21 create_app

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/main.py` - Extend (exists, skeleton). `create_app` raises NotImplementedError today; the wiring is shared by all epics |
| Classes and methods | `create_app`: include `usage_router` (one line) |
| What to do | 1. Guards run before the handler: valid session, role allowed to read tenant usage, tenant taken from the session; a platform user, a missing or ended session is refused here and the refusal is audited (control A01).<br>2. The query is parsed and checked: `month`, `from`, `to`, `format`; any other name is dropped and logged, never used; hostile text is only text (control A03).<br>3. One service call with the tenant id and the period (JSON branch).<br>4. The reply is shaped by the presenter: dates and counts only, standard shape `request_id`, `outcome`, `data`, `error`.<br>5. Any failure goes to the platform handler: standard failure body, no stack, query or path (control A05). |
| Depends on | `ST-TEN08-001-BE-01`; `ST-TEN08-001-BE-04`; `ST-TEN08-001-BE-06`; `ST-TEN08-001-BE-08`; Reuse SessionAuthenticationService (EPIC-SEC-01); Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse TenantScopeService (EPIC-SEC-01); Reuse AuditService (EPIC-SEC-01) |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN08-001 and the card it supports. Closing card of the story: `ST-TEN08-001-BE-27` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (S1 Read the tenant usage), steps table `usage_router.read_usage` |
| Decision register | DR-02: the include line is for the one usage route with both scopes; the platform scope is added by EPIC-PLT-03 in the same function. |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-001-BE-22 TestUsagePeriodService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/usage/services/test_usage_period_service.py` - New |
| Classes and methods | `TestUsagePeriodService` (clock at the IST day edge, retention edge, bad ranges) |
| What to do | 1. Write the test class named in the class row with the cases listed there; write it before the code it tests.<br>2. Each case names its test-case id in its docstring. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: J04 in backend/libs/usage/services/test_usage_period_service.py, backend/libs/usage/services/test_usage_query_service.py and backend/apps/admin_api/schemas/usage/test_usage_query_schema.py; P04 in `backend/tests/api/usage/test_tenant_usage_api.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (S1 Read the tenant usage), file table row of `ST-TEN08-001-BE-22` |
| Done when | the tests J04, P04 of story 001 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-001-BE-23 TestUsageQueryService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/usage/services/test_usage_query_service.py` - New |
| Classes and methods | `TestUsageQueryService` (62 percent, empty, limit reached, allowance changed, gaps) |
| What to do | 1. Write the test class named in the class row with the cases listed there; write it before the code it tests.<br>2. Each case names its test-case id in its docstring. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: J01, J02, J05, J06, J07 in backend/libs/usage/services/test_usage_period_service.py, backend/libs/usage/services/test_usage_query_service.py and backend/apps/admin_api/schemas/usage/test_usage_query_schema.py; P01, P02, P05, P06, P07 in `backend/tests/api/usage/test_tenant_usage_api.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (S1 Read the tenant usage), file table row of `ST-TEN08-001-BE-23` |
| Done when | the tests J01, J02, J05, J06, J07, P01, P02, P05, P06, P07 of story 001 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-001-BE-24 TestUsageQuerySchema

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/usage/test_usage_query_schema.py` - New |
| Classes and methods | `TestUsageQuerySchema` (formats, hostile strings, unknown names) |
| What to do | 1. Write the test class named in the class row with the cases listed there; write it before the code it tests.<br>2. Each case names its test-case id in its docstring. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN08-001 and the card it supports. Closing card of the story: `ST-TEN08-001-BE-27` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (S1 Read the tenant usage), file table row of `ST-TEN08-001-BE-24` |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-001-BE-25 FakeUsageDailyRepository

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/usage/ports/usage_fakes.py` - New. Location to confirm with `check_structure.py` (Open point D-5) |
| Classes and methods | `FakeUsageDailyRepository`, `FakeUsageMonthlyRepository`, `FixedAllowanceReader`, `FixedWarning` (test stand-ins) |
| What to do | 1. Write the test stand-ins named in the class row; each follows the same contract as the real class.<br>2. The stand-ins live where `check_structure.py` allows (LLD open point). |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN08-001 and the card it supports. Closing card of the story: `ST-TEN08-001-BE-27` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (S1 Read the tenant usage), file table row of `ST-TEN08-001-BE-25` |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-001-BE-26 TestTenantUsageApi

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/usage/test_tenant_usage_api.py` - New |
| Classes and methods | `TestTenantUsageApi` (P: figures, days, month, range, empty, errors) |
| What to do | 1. Write the test file named in the class row with one case per test-case id of the story.<br>2. Cases are written first from the Given / When / Then of the criteria and fail until the code exists. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: J01, J02, J03, J04, J06 in backend/libs/usage/services/test_usage_period_service.py, backend/libs/usage/services/test_usage_query_service.py and backend/apps/admin_api/schemas/usage/test_usage_query_schema.py; P01, P02, P03, P04, P06 in `backend/tests/api/usage/test_tenant_usage_api.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (S1 Read the tenant usage), file table row of `ST-TEN08-001-BE-26` |
| Done when | the tests J01, J02, J03, J04, J06, P01, P02, P03, P04, P06 of story 001 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-001-BE-27 TestUsageReadSecurity

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/usage/test_usage_read_security.py` - New |
| Classes and methods | `TestUsageReadSecurity` (S: tenant swap, no session, Viewer write, platform user, hostile strings, failure body) |
| What to do | 1. Write the test file named in the class row with one case per test-case id of the story.<br>2. Cases are written first from the Given / When / Then of the criteria and fail until the code exists. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Closing card: write all test cases of this story first, red: J01, J02, J03, J04, J05, J06, J07, P01, P02, P03, P04, P05, P06, P07, S01, S02, S03, S04, S05, S06, S07. J in backend/libs/usage/services/test_usage_period_service.py, backend/libs/usage/services/test_usage_query_service.py and backend/apps/admin_api/schemas/usage/test_usage_query_schema.py. P in `backend/tests/api/usage/test_tenant_usage_api.py`. S in `backend/tests/security/usage/test_usage_read_security.py`. C in `backend/tests/contract/usage/test_tenant_usage_contract.py`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (S1 Read the tenant usage), file table row of `ST-TEN08-001-BE-27` |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

## 6. Trace

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-TEN08-001-BE-01` | TEN08-001.1, TEN08-001.10, TEN08-001.14 | J01, P01, S03, S07 | `usage_router.py` | 6.1 |
| `ST-TEN08-001-BE-02` | TEN08-001.8, TEN08-001.9, TEN08-001.11 | S01, S02, S04 | `tenant_usage_scope_dependency.py` | 6.1 |
| `ST-TEN08-001-BE-03` | (supporting) | - | `usage_query_dependency.py` | 6.1 |
| `ST-TEN08-001-BE-04` | TEN08-001.4, TEN08-001.12 | J04, P04, S05 | `usage_query_schema.py` | 6.1 |
| `ST-TEN08-001-BE-05` | TEN08-001.1 | J01, P01 | `usage_reply_schema.py` | 6.1 |
| `ST-TEN08-001-BE-06` | TEN08-001.1 | J01, P01 | `tenant_usage_presenter.py` | 6.1 |
| `ST-TEN08-001-BE-07` | TEN08-001.4 | J04, P04 | `usage_period_service.py` | 6.1 |
| `ST-TEN08-001-BE-08` | TEN08-001.1, TEN08-001.2, TEN08-001.3, TEN08-001.4, TEN08-001.5, TEN08-001.6, TEN08-001.7 | J01, J02, J03, J04, J05, J06, J07, P01, P02, P03, P04, P05, P06, P07 | `usage_query_service.py` | 6.1 |
| `ST-TEN08-001-BE-09` | TEN08-001.5 | J05, P05 | `allowance_reader_port.py` | 6.1 |
| `ST-TEN08-001-BE-10` | TEN08-001.5 | J05, P05 | `tenant_limits_allowance_service.py` | 6.1 |
| `ST-TEN08-001-BE-11` | (supporting) | - | `allowance_warning_port.py` | 6.1 |
| `ST-TEN08-001-BE-12` | (supporting) | - | `null_allowance_warning_service.py` | 6.1 |
| `ST-TEN08-001-BE-13` | (supporting) | - | `contract.py` | 6.1 |
| `ST-TEN08-001-BE-14` | TEN08-001.2, TEN08-001.3, TEN08-001.13 | J02, J03, P02, P03, S06 | `database.py` | 6.1 |
| `ST-TEN08-001-BE-15` | (supporting) | - | `contract.py` | 6.1 |
| `ST-TEN08-001-BE-16` | (supporting) | - | `database.py` | 6.1 |
| `ST-TEN08-001-BE-17` | (supporting) | - | `invalid_period_exception.py` | 6.1 |
| `ST-TEN08-001-BE-18` | (supporting) | - | `ist_day_service.py` | 6.1 |
| `ST-TEN08-001-BE-19` | (supporting) | - | `usage.py` | 6.1 |
| `ST-TEN08-001-BE-20` | (supporting) | - | `__init__.py` | 6.1 |
| `ST-TEN08-001-BE-21` | (supporting) | - | `main.py` | 6.1 |
| `ST-TEN08-001-BE-22` | TEN08-001.4 | J04, P04 | `test_usage_period_service.py` | 6.1 |
| `ST-TEN08-001-BE-23` | TEN08-001.1, TEN08-001.2, TEN08-001.5, TEN08-001.6, TEN08-001.7 | J01, J02, J05, J06, J07, P01, P02, P05, P06, P07 | `test_usage_query_service.py` | 6.1 |
| `ST-TEN08-001-BE-24` | (supporting) | - | `test_usage_query_schema.py` | 6.1 |
| `ST-TEN08-001-BE-25` | (supporting) | - | `usage_fakes.py` | 6.1 |
| `ST-TEN08-001-BE-26` | TEN08-001.1, TEN08-001.2, TEN08-001.3, TEN08-001.4, TEN08-001.6 | J01, J02, J03, J04, J06, P01, P02, P03, P04, P06 | `test_tenant_usage_api.py` | 6.1 |
| `ST-TEN08-001-BE-27` | (supporting) | - | `test_usage_read_security.py` | 6.1 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2 is not written yet: until it is, build the method from the steps named in the card).
- Test first: write the story's tests (closing card) and the card's own tests before the code, and see them fail.
- Update the LLD with the code in the same change; the LLD and the code never drift.
- Status values of a class block: pseudo -> elaborated -> built. A control class is not marked built before its security test passes and its `@owasp` tag is in the block.
- No secret, photo, template, password or token in a log line, a reply or a test fixture.
- Reuse platform classes by name (EPIC-SEC-01); do not write a second copy. Where the decision register and the LLD differ, the register applies and the card says so.
- Classes stay within 250 lines and methods within 30 lines; routers hold no query and no business rule.

## 8. Open points

| No. | Open point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | `ST-TEN08-001-BE-01`: DR-02: `GET /admin/v1/usage` is one route with two scopes; one router function dispatches on the session role (platform roles go to the EPIC-PLT-03 scope, tenant roles to this one). LLD says only a small dispatch to settle later (open point D-1). | The register applies; the LLD is corrected in v0.2 | Register |
| 2 | `ST-TEN08-001-BE-02`: DR-02: the tenant guard always refuses a platform session on the tenant scope (as LLD); the dispatch itself is in `read_usage` (LLD says to settle the dispatch file later). | The register applies; the LLD is corrected in v0.2 | Register |
| 3 | `ST-TEN08-001-BE-10`: DR-11: `tenant_limits` comes from migration 0007 tenant_limits_and_features (EPIC-PLT-02); LLD says migrations 0001 and 0005. | The register applies; the LLD is corrected in v0.2 | Register |
| 4 | `ST-TEN08-001-BE-14`: DR-11: `usage_daily` comes from migration 0015 usage_rollups (EPIC-PLT-03); LLD says migrations 0001 and 0005. DR-13: the counter writes the rows; this card only reads. | The register applies; the LLD is corrected in v0.2 | Register |
| 5 | `ST-TEN08-001-BE-16`: DR-11: `usage_monthly` comes from migration 0015 usage_rollups (EPIC-PLT-03); LLD says migrations 0001 and 0005. DR-13: only reads. | The register applies; the LLD is corrected in v0.2 | Register |
| 6 | TBD-Future EPIC-PLT-02: where the 80 percent warning is shown (Appendix B point 4) | {blue}Port `AllowanceWarningPort`, stand-in `NullAllowanceWarningService`; field `warning_80` omitted until the trigger.{/blue} | Open |
| 7 | Appendix B points 1, 7, 8: meaning of one check, behaviour at 100 percent, retention of day-level usage | {blue}Point 1: the page shows the counts as stored; point 7: no statement about further checks, `limit_reached` only; point 8: window from `UsageSettings.day_retention_months`.{/blue} | Open |
| 8 | Same path for two scopes (LLD open point D-1). | {blue}Register DR-02 settles it: one route, one dispatch by role; this epic's guard refuses a platform session whenever reached.{/blue} | Open |
| 9 | `libs/usage` imports `libs/tenants` in the same layer (LLD open point D-2). | {blue}If `check_structure.py` refuses, wire `TenantLimitsAllowanceService` in an `admin_api` dependency instead.{/blue} | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task, pseudo-code pending (pass 2) | Deepmindz |
