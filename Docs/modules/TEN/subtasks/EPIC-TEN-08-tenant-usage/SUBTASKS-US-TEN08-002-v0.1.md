# Sub-tasks US-TEN08-002 Export the usage of a chosen period as CSV

{blue}Text in blue is Suggested by Deepmindz for ABC to confirm; black text is stated in the story, the LLD, the decision register or agreed.{/blue}

## 1. Purpose and status

This document gives the developer one card for every sub-task the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test to write first and when it is done. IDs are fixed by the LLD and are not changed here.

| Item | Value |
|---|---|
| Story | US-TEN08-002 Export the usage of a chosen period as CSV (back end) |
| Epic | EPIC-TEN-08 Tenant usage (screen TEN-15, module M002) |
| Built from | `LLD-EPIC-TEN-08-tenant-usage-v0.1.md` (slices 6.2); `stories.json` of the epic; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Sub-tasks | 8 (`ST-TEN08-002-BE-01` to `ST-TEN08-002-BE-08`) |
| Acceptance criteria | 8 (6 security) |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD table its method steps come from |
| Closing card (test pack) | `ST-TEN08-002-BE-08` |
| Version | v0.1 draft, 5 December 2026 |

## 2. Acceptance criteria and tests

Test letters: J = pytest unit test; P = pytest API test; S = security test (one per security criterion); C = contract test (one per story, listed on the closing card). Test-case id form `TC-TEN08-002-<letter><nn>`.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN08-002.1 | AC-TEN-15-09 | {blue}Given a chosen period, when the Tenant Administrator or Viewer calls the export, then a CSV with `day`, `checks` and `photos` for that period is returned. | TC-TEN08-002-J01, TC-TEN08-002-P01 | `ST-TEN08-002-BE-01`, `ST-TEN08-002-BE-03`, `ST-TEN08-002-BE-04`, `ST-TEN08-002-BE-06`, `ST-TEN08-002-BE-07` |
| TEN08-002.2 | AC-TEN-15-10 | {blue}Given the export, when it is opened, then the sum of its rows equals the totals returned by the usage call for the same period. | TC-TEN08-002-J02, TC-TEN08-002-P02 | `ST-TEN08-002-BE-04`, `ST-TEN08-002-BE-05`, `ST-TEN08-002-BE-07` |
| TEN08-002.3 | AC-SEC-TEN-15-05 | Given a period with a start after the end, a non-date, an impossible date or a span longer than the data kept, when it is sent to the export, then the server refuses it with the standard error naming the field and nothing is exported. | TC-TEN08-002-S01 | `ST-TEN08-002-BE-01` |
| TEN08-002.4 | AC-SEC-TEN-15-06 | Given hostile strings in the period parameters of the export, when they are sent, then they are treated as plain text and no query is altered. | TC-TEN08-002-S02 | `ST-TEN08-002-BE-04` |
| TEN08-002.5 | AC-SEC-TEN-15-07 | Given repeated export requests above the key or session rate, when they are sent, then they are limited with the standard error (RATE_LIMITED) and the wait time. | TC-TEN08-002-S03 | `ST-TEN08-002-BE-02` |
| TEN08-002.6 | AC-SEC-TEN-15-08 | Given the usage reply and the CSV, when they are read, then they hold only dates and counts (no employee ID, no name, no photo, no key), and the CSV reply tells browsers not to store it (`Cache-Control: no-store`). | TC-TEN08-002-S04 | `ST-TEN08-002-BE-03` |
| TEN08-002.7 | AC-SEC-TEN-15-09 | {blue}Given an export or a refused request, when it happens, then an administrator audit entry records who, what (period), when and result. | TC-TEN08-002-S05 | `ST-TEN08-002-BE-04` |
| TEN08-002.8 | AC-SEC-TEN-15-10 | Given any failure of the export, when the server answers, then the body is the standard failure body without stack, query or path. | TC-TEN08-002-S06 | `ST-TEN08-002-BE-01` |

Each security test (S) is written first from the criterion's Given / When / Then as a placeholder that becomes real as the control cards are built. It runs in the security suite and saves under `.../test-results/security/`.

## 3. What must exist first

**Sub-tasks of other stories this story builds on**

| Needs | Used by | Why |
|---|---|---|
| `ST-TEN08-001-BE-01` (usage_router.py) | `ST-TEN08-002-BE-01` | `usage_router`: `read_usage` (GET, JSON), `refuse_write` (POST, PUT, PATCH, DELE |
| `ST-TEN08-001-BE-04` (usage_query_schema.py) | `ST-TEN08-002-BE-01` | `UsageQuerySchema`: `check_month`, `check_range`, `drop_unknown` [security] |
| `ST-TEN08-001-BE-07` (usage_period_service.py) | `ST-TEN08-002-BE-01` | `UsagePeriodService`: `resolve`, `oldest_day` |

**Platform and other-epic pieces (reuse, never rebuilt here)**

| Piece | Owner | Used by | If not built yet |
|---|---|---|---|
| `AuditService` | EPIC-SEC-01 | `BE-01`, `BE-04` | Stand-in of LLD section 8 (fake in `tests/`) |
| `RateLimitService` | EPIC-SEC-01 | `BE-01`, `BE-02` | Stand-in of LLD section 8 (fake in `tests/`) |

This epic reserves no foundation sub-task (`ST-TEN08-000-..` does not exist in the LLD); the thin foundation of LLD 6.0 is reuse of platform and shared pieces.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-TEN08-002-BE-08` | all: J01, J02, P01, P02, S01, S02, S03, S04, S05, S06 (red) | `TestUsageExportSecurity` (S: period rules, hostile text, rate limit, only dates and ... |
| 2 | `ST-TEN08-002-BE-01` | J01, P01, S01, S06 | `usage_router`: `_csv_reply` (branch of `read_usage` when `format=csv`); same file as S1 |
| 3 | `ST-TEN08-002-BE-02` | S03 | `usage_export_limit_dependency`: `limit_usage_export` [security] |
| 4 | `ST-TEN08-002-BE-03` | J01, P01, S04 | `UsageCsvPresenter`: `render`, `headers`, `_safe_cell` [security] |
| 5 | `ST-TEN08-002-BE-04` | J01, J02, P01, P02, S02, S05 | `UsageExportService`: `export_rows`, `record_export` |
| 6 | `ST-TEN08-002-BE-05` | J02, P02 | `TestUsageExportService` (rows equal the page totals, audit written) |
| 7 | `ST-TEN08-002-BE-06` | J01, P01 | `TestUsageCsvPresenter` (header row, no total row, no-store, safe cells) |
| 8 | `ST-TEN08-002-BE-07` | J01, J02, P01, P02 | `TestUsageExportApi` (P: file, attachment name, errors) |

## 5. The sub-tasks

### ST-TEN08-002-BE-01 usage_router

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/usage/usage_router.py` - Extend (exists, skeleton). Same file as ST of S1; method added |
| Classes and methods | `usage_router`: `_csv_reply` (branch of `read_usage` when `format=csv`); same file as S1 |
| What to do | 1. Same guards as the JSON branch, then the rate limit of the export per user (429 with the wait time).<br>2. `from`, `to` and `format=csv` are required; the same period rules as S1.<br>3. Read the day rows for the period; no total row (the sum of the rows equals the page total).<br>4. Write the file: header `day,checks,photos`, one row per day; headers `Cache-Control: no-store` and `Content-Disposition: attachment`.<br>5. Write the audit entry (who, period, when, result) for an allowed export; a refusal at the guard, the schema or the rate limit writes its own entry. |
| Depends on | `ST-TEN08-001-BE-01`; `ST-TEN08-001-BE-04`; `ST-TEN08-001-BE-07`; `ST-TEN08-002-BE-03`; `ST-TEN08-002-BE-04`; Reuse AuditService (EPIC-SEC-01); Reuse RateLimitService (EPIC-SEC-01) |
| Test first | Write first: J01 in backend/libs/usage/services/test_usage_export_service.py and backend/apps/admin_api/presenters/test_usage_csv_presenter.py; P01 in `backend/tests/api/usage/test_usage_export_api.py`; S01, S06 in `backend/tests/security/usage/test_usage_export_security.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 (S2 Export the usage as CSV), steps table `usage_router._csv_reply` |
| OWASP | A03 · AC-SEC-TEN-15-05 · the server refuses it with the standard error naming the field and nothing is exported (built here for this story; the LLD 7a row sits on another card) / A05 · AC-SEC-TEN-15-10 · the body is the standard failure body without stack, query or path (built here for this story; the LLD 7a row sits on another card) |
| Decision register | DR-20 v0.2: a Viewer may export (read-only otherwise); platform roles are refused; the DR-18 limits apply (agrees with the LLD). DR-02: same route function as the JSON branch. |
| Done when | the tests J01, P01, S01, S06 of story 002 pass; the security test S01 of AC-SEC-TEN-15-05 and S06 of AC-SEC-TEN-15-10 passes, and `@owasp A03 AC-SEC-TEN-15-05 @owasp A05 AC-SEC-TEN-15-10` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Branch table: each answer class (400, 401, 403, 405, 429, 500, network) has one test, ids TC-TEN08-002-S01 to S06 and the P/E cases of section 2; Identifiers in the path: no path identifier on this route (query values only, each checked by the schema); the route is added to the hostile-input sweep and to the company-scope manifest (EPIC-SEC-01). Rollback test, credential question and late call: not applicable unless named above |

### ST-TEN08-002-BE-02 usage_export_limit_dependency

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/dependencies/usage_export_limit_dependency.py` - New |
| Classes and methods | `usage_export_limit_dependency`: `limit_usage_export` [security] |
| What to do | 1. Write the dependency function named in the class row; it calls the platform class and returns a context or refuses.<br>2. If the check itself fails, refuse; never allow by default. |
| Depends on | Reuse RateLimitService (EPIC-SEC-01) |
| Test first | Write first: S03 in `backend/tests/security/usage/test_usage_export_security.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 (S2 Export the usage as CSV), file table row of `ST-TEN08-002-BE-02` |
| OWASP | A04 · AC-SEC-TEN-15-07 · Repeated exports above the rate are limited with the wait time |
| Done when | the tests S03 of story 002 pass; the security test S03 of AC-SEC-TEN-15-07 passes, and `@owasp A04 AC-SEC-TEN-15-07` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Branch table: each answer class (400, 401, 403, 405, 429, 500, network) has one test, ids TC-TEN08-002-S01 to S06 and the P/E cases of section 2. Rollback test, credential question and late call: not applicable unless named above |

### ST-TEN08-002-BE-03 UsageCsvPresenter

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/presenters/usage_csv_presenter.py` - New |
| Classes and methods | `UsageCsvPresenter`: `render`, `headers`, `_safe_cell` [security] |
| What to do | 1. Shape the reply from the service view with the allowed fields only.<br>2. Drop anything not on the list; no secret, no image, no stack text. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: J01 in backend/libs/usage/services/test_usage_export_service.py and backend/apps/admin_api/presenters/test_usage_csv_presenter.py; P01 in `backend/tests/api/usage/test_usage_export_api.py`; S04 in `backend/tests/security/usage/test_usage_export_security.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 (S2 Export the usage as CSV), file table row of `ST-TEN08-002-BE-03` |
| OWASP | A02 · AC-SEC-TEN-15-08 · Reply and CSV hold only dates and counts; CSV carries no-store |
| Done when | the tests J01, P01, S04 of story 002 pass; the security test S04 of AC-SEC-TEN-15-08 passes, and `@owasp A02 AC-SEC-TEN-15-08` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-002-BE-04 UsageExportService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/usage/services/usage_export_service.py` - New |
| Classes and methods | `UsageExportService`: `export_rows`, `record_export` |
| What to do | 1. Write the service class named in the class row; keep each method at 30 lines or fewer and the class at 250 lines or fewer.<br>2. Call repositories and ports only through their contracts. |
| Depends on | Reuse AuditService (EPIC-SEC-01) |
| Test first | Write first: J01, J02 in backend/libs/usage/services/test_usage_export_service.py and backend/apps/admin_api/presenters/test_usage_csv_presenter.py; P01, P02 in `backend/tests/api/usage/test_usage_export_api.py`; S02, S05 in `backend/tests/security/usage/test_usage_export_security.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 (S2 Export the usage as CSV), file table row of `ST-TEN08-002-BE-04` |
| OWASP | A09 · AC-SEC-TEN-15-09 · An export, a refused request and a cross-tenant attempt are audited (who, period, when, result) / A03 · AC-SEC-TEN-15-06 · they are treated as plain text and no query is altered (built here for this story; the LLD 7a row sits on another card) |
| Done when | the tests J01, J02, P01, P02, S02, S05 of story 002 pass; the security test S02 of AC-SEC-TEN-15-06 and S05 of AC-SEC-TEN-15-09 passes, and `@owasp A09 AC-SEC-TEN-15-09 @owasp A03 AC-SEC-TEN-15-06` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-002-BE-05 TestUsageExportService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/usage/services/test_usage_export_service.py` - New |
| Classes and methods | `TestUsageExportService` (rows equal the page totals, audit written) |
| What to do | 1. Write the test class named in the class row with the cases listed there; write it before the code it tests.<br>2. Each case names its test-case id in its docstring. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: J02 in backend/libs/usage/services/test_usage_export_service.py and backend/apps/admin_api/presenters/test_usage_csv_presenter.py; P02 in `backend/tests/api/usage/test_usage_export_api.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 (S2 Export the usage as CSV), file table row of `ST-TEN08-002-BE-05` |
| Done when | the tests J02, P02 of story 002 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-002-BE-06 TestUsageCsvPresenter

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/presenters/test_usage_csv_presenter.py` - New |
| Classes and methods | `TestUsageCsvPresenter` (header row, no total row, no-store, safe cells) |
| What to do | 1. Write the test class named in the class row with the cases listed there; write it before the code it tests.<br>2. Each case names its test-case id in its docstring. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: J01 in backend/libs/usage/services/test_usage_export_service.py and backend/apps/admin_api/presenters/test_usage_csv_presenter.py; P01 in `backend/tests/api/usage/test_usage_export_api.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 (S2 Export the usage as CSV), file table row of `ST-TEN08-002-BE-06` |
| Done when | the tests J01, P01 of story 002 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-002-BE-07 TestUsageExportApi

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/usage/test_usage_export_api.py` - New |
| Classes and methods | `TestUsageExportApi` (P: file, attachment name, errors) |
| What to do | 1. Write the test file named in the class row with one case per test-case id of the story.<br>2. Cases are written first from the Given / When / Then of the criteria and fail until the code exists. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: J01, J02 in backend/libs/usage/services/test_usage_export_service.py and backend/apps/admin_api/presenters/test_usage_csv_presenter.py; P01, P02 in `backend/tests/api/usage/test_usage_export_api.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 (S2 Export the usage as CSV), file table row of `ST-TEN08-002-BE-07` |
| Done when | the tests J01, J02, P01, P02 of story 002 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-002-BE-08 TestUsageExportSecurity

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/usage/test_usage_export_security.py` - New |
| Classes and methods | `TestUsageExportSecurity` (S: period rules, hostile text, rate limit, only dates and counts, audit, failure body) |
| What to do | 1. Write the test file named in the class row with one case per test-case id of the story.<br>2. Cases are written first from the Given / When / Then of the criteria and fail until the code exists. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Closing card: write all test cases of this story first, red: J01, J02, P01, P02, S01, S02, S03, S04, S05, S06. J in backend/libs/usage/services/test_usage_export_service.py and backend/apps/admin_api/presenters/test_usage_csv_presenter.py. P in `backend/tests/api/usage/test_usage_export_api.py`. S in `backend/tests/security/usage/test_usage_export_security.py`. C in `backend/tests/contract/usage/test_usage_export_contract.py`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 (S2 Export the usage as CSV), file table row of `ST-TEN08-002-BE-08` |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

## 6. Trace

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-TEN08-002-BE-01` | TEN08-002.1, TEN08-002.3, TEN08-002.8 | J01, P01, S01, S06 | `usage_router.py` | 6.2 |
| `ST-TEN08-002-BE-02` | TEN08-002.5 | S03 | `usage_export_limit_dependency.py` | 6.2 |
| `ST-TEN08-002-BE-03` | TEN08-002.1, TEN08-002.6 | J01, P01, S04 | `usage_csv_presenter.py` | 6.2 |
| `ST-TEN08-002-BE-04` | TEN08-002.1, TEN08-002.2, TEN08-002.4, TEN08-002.7 | J01, J02, P01, P02, S02, S05 | `usage_export_service.py` | 6.2 |
| `ST-TEN08-002-BE-05` | TEN08-002.2 | J02, P02 | `test_usage_export_service.py` | 6.2 |
| `ST-TEN08-002-BE-06` | TEN08-002.1 | J01, P01 | `test_usage_csv_presenter.py` | 6.2 |
| `ST-TEN08-002-BE-07` | TEN08-002.1, TEN08-002.2 | J01, J02, P01, P02 | `test_usage_export_api.py` | 6.2 |
| `ST-TEN08-002-BE-08` | (supporting) | - | `test_usage_export_security.py` | 6.2 |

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
| 1 | `ST-TEN08-002-BE-01`: DR-20 v0.2: a Viewer may export; platform roles are refused. DR-02: same route function as the JSON branch. | Register agrees with the LLD | Register |
| 2 | Appendix B point 3: `format=csv` not in Annex D.4 (path suggested) | {blue}Path suggested and built as written; changed with Annex D.4.{/blue} | Open |
| 3 | Appendix B point 8: retention of day-level usage | {blue}Same setting as above; a longer period is refused with the oldest day available.{/blue} | Open |
| 4 | DR-20 conflict between the register and the story criteria (AC-TEN-15-09, AC-SEC-TEN-15-03) and the HF banner. | Decided 5 Dec 2026: Viewer may export (DR-20 v0.2); story and HF text stand. | Decided |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task, pseudo-code pending (pass 2) | Deepmindz |
