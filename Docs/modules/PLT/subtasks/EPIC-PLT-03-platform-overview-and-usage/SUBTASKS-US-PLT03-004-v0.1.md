# Sub-tasks US-PLT03-004 Platform administrator: usage figures downloaded as a CSV file

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026

## 1. Purpose and status

This document turns story US-PLT03-004 into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD comes later), so each card points to the LLD steps table of its method.

| Item | Value |
|---|---|
| Story | US-PLT03-004 Platform administrator: usage figures downloaded as a CSV file (BE) |
| Epic | EPIC-PLT-03 Platform overview and usage |
| Goal | As a Platform Super Administrator or View-only Support user, I want to download the usage figures as a CSV file that opens in Excel, so that the vendor's finance team can take the totals into its own invoicing. |
| Built from | `LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md` (sections 6, 7a, 8, 10); `stories.json` US-PLT03-004; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22); skeleton `source-code` (path check only) |
| Contracts | owns: C-PLT03-02; uses: none |
| Sub-tasks | 3 cards (004-BE-01, 004-BE-02, 004-IN-01) |
| Security criteria | 5 of 7 |
| Version | v0.1, 5 December 2026, draft for review. Blue text is Suggested - to confirm. |

## 2. Acceptance criteria and tests

The full test case id is `TC-PLT03-004-<letter><nn>`. J and P (or J and E, or P and E) count the non-security criteria in order; S counts the security criteria separately.

| Criterion | Epic criterion | Meaning | Unit test J (pytest) | API test P (pytest) | Security test S | Made to pass by |
|---|---|---|---|---|---|---|
| AC-US-PLT03-004-01 | AC-PLT-07-07 | Given Export CSV, when the administrator presses it, then a CSV file that opens in Excel is downloaded with the same period, tenants and figures as the table, named for the period (decision P-D9). | `TC-PLT03-004-J01` | `TC-PLT03-004-P01` | - | `ST-PLT03-004-BE-02` |
| AC-US-PLT03-004-02 | AC-PLT-07-08 | {blue}Given a period in which no tenant made a check, when it is exported, then the file holds the header row only.{/blue} | `TC-PLT03-004-J02` | `TC-PLT03-004-P02` | - | `ST-PLT03-004-BE-02` |
| AC-US-PLT03-004-03 | AC-SEC-PLT-07-03 | {blue}Given a tenant name or code in the exported file that starts with =, +, - or @, when the file is made, then the cell is made safe so that Excel does not run it as a formula.{/blue} | - | - | `TC-PLT03-004-S01` | `ST-PLT03-004-BE-01`, `ST-PLT03-004-BE-02` |
| AC-US-PLT03-004-04 | AC-SEC-PLT-07-04 | Given the exported file and the download response, when they are read, then they hold counts and tenant names and codes only, no personal data and no template, the file name holds no personal data, and the response tells the browser not to store it. | - | - | `TC-PLT03-004-S02` | `ST-PLT03-004-BE-02` |
| AC-US-PLT03-004-05 | AC-SEC-PLT-07-05 | Given repeated export requests, when the size or rate limit is passed, then the request is refused or limited with the standard error. | - | - | `TC-PLT03-004-S03` | `ST-PLT03-004-BE-02` |
| AC-US-PLT03-004-06 | AC-SEC-PLT-07-06 | Given an export, when it is made, then an entry with who, when, the period and the tenant filter is written to the audit log. | - | - | `TC-PLT03-004-S04` | `ST-PLT03-004-BE-02` |
| AC-US-PLT03-004-07 | AC-SEC-PLT-07-08 | Given any failure of the export, when the server answers, then the body is the standard failure body without stack, query or path. | - | - | `TC-PLT03-004-S05` | `ST-PLT03-004-BE-02` |

Where the tests live (file names marked Suggested are not in the LLD):

| Letter | File | Note |
|---|---|---|
| J | `backend/libs/usage/services/test_usage_export_service.py` | |
| P | `backend/tests/api/test_usage_export_004_api.py` | Suggested name (not in the LLD). |
| S | `backend/tests/security/test_usage_csv_safety.py` | |

## 3. What must exist first

Sub-tasks of other stories of this epic that these cards use (build them first, or use the stand-in named on the card):

| Sub-task | What | Needed by |
|---|---|---|
| `ST-PLT03-003-BE-08` | `backend/libs/usage/services/usage_report_service.py` (UsageReportService) | `ST-PLT03-004-BE-02` |
| `ST-PLT03-003-BE-09` | `backend/apps/admin_api/presenters/usage/usage_presenter.py` (UsagePresenter) | `ST-PLT03-004-BE-02` |
| `ST-PLT03-003-BE-12` | `backend/apps/admin_api/routers/usage/usage_router.py` (usage_router) | `ST-PLT03-004-BE-02` |

Platform and other-epic classes reused (not rebuilt here; each card names what it calls):

- Reuse AuditService (EPIC-SEC-01)

The test database, the fixed clock and the security test kit of EPIC-SEC-01 must be available before the first test is run.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 0 | `ST-PLT03-004-IN-01` | every test case of this story as a placeholder: J01, P01, J02, P02, S01, S02, S03, S04, S05 | tests only (`backend/tests/security/test_usage_csv_safety.py` and the files of section 2) |
| 1 | `ST-PLT03-004-BE-01` | S01 | csv_safe_text_service.py: CsvSafeTextService.safe_cell, CsvSafeTextService.write_row |
| 2 | `ST-PLT03-004-BE-02` | J01, P01, J02, P02, S01, S02, S03, S04, S05 | usage_export_service.py: UsageExportService.export, UsageExportService.build_csv |
| 3 | `ST-PLT03-004-IN-01` | all placeholders turn real and green | closes the story's tests |

## 5. The sub-tasks

The test-pack card of this story (the card that closes its tests) is `ST-PLT03-004-IN-01`. The card order below is the LLD order.

### ST-PLT03-004-BE-01 CsvSafeTextService

| Row | Detail |
|---|---|
| Relative size | Medium (0 steps) |
| Files | `backend/libs/common/services/csv_safe_text_service.py` - New (not in the skeleton) |
| Classes and methods | CsvSafeTextService.safe_cell, CsvSafeTextService.write_row |
| What to do | 1. Write `CsvSafeTextService` in `csv_safe_text_service.py` with `safe_cell, write_row`. Also reused by EPIC-TEN-01 and other CSV exports. Open point 3.<br>2. Keep the class under 250 lines and every method under 30 lines (split into private helpers as the steps show). |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | `TC-PLT03-004-S01` (write first from the pack; they fail before the code). Test file: `backend/libs/common/services/test_csv_safe_text_service.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT03-004-BE-01); no separate steps table |
| OWASP | A03 · AC-SEC-PLT-07-03 · A cell starting with = + - or @ is made text in the CSV |
| Done when | the tests S01 pass; the security test `TC-PLT03-004-S01` of `AC-SEC-PLT-07-03` passes, and `@owasp A03 AC-SEC-PLT-07-03` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-004-BE-02 UsageExportService

| Row | Detail |
|---|---|
| Relative size | Medium (5 steps) |
| Files | `backend/libs/usage/services/usage_export_service.py` - New (not in the skeleton). Test beside: `test_usage_export_service.py` |
| Classes and methods | UsageExportService.export, UsageExportService.build_csv |
| What to do | 1. Write `UsageExportService` in `usage_export_service.py` with `export, build_csv`. test_usage_export_service.py beside. Audit and file in one unit of work.<br>2. Keep the class under 250 lines and every method under 30 lines (split into private helpers as the steps show).<br>3. Follow the LLD 6.4 steps of `UsageExportService.export` in this order:<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 1: Same guard, schema and period checks as the report (format must be csv). Calls: usage_router.get_usage. Control: AC-SEC-PLT-07-01, 02.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 2: Build the same rows. Calls: UsageReportService.build_report.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 3: Write BOM, header, one row per tenant, total row; make unsafe cells text. Calls: UsageExportService.build_csv, CsvSafeTextService.safe_cell. Control: AC-SEC-PLT-07-03.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 4: Write the audit entry (who, when, period, tenant filter) in the same unit of work; refuse the export if this fails. Calls: AuditService (EPIC-SEC-01). Control: AC-SEC-PLT-07-06.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 5: Return file `platform-usage-<period>.csv` with Cache-Control no-store; the rate limit answers 429. Calls: UsagePresenter.csv_headers. Control: AC-SEC-PLT-07-04, 05. |
| Depends on | `ST-PLT03-004-BE-01`; `ST-PLT03-003-BE-08`; `ST-PLT03-003-BE-09`; `ST-PLT03-003-BE-12`; Reuse AuditService (EPIC-SEC-01) |
| Test first | `TC-PLT03-004-J01`, `TC-PLT03-004-P01`, `TC-PLT03-004-J02`, `TC-PLT03-004-P02`, `TC-PLT03-004-S01`, `TC-PLT03-004-S02`, `TC-PLT03-004-S03`, `TC-PLT03-004-S04`, `TC-PLT03-004-S05` (write first from the pack; they fail before the code). Test file: `backend/libs/usage/services/test_usage_export_service.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 steps of `UsageExportService.export` |
| OWASP | A02 · AC-SEC-PLT-07-04 · CSV holds counts and tenant names and codes only; file name without personal data; no-store header; A09 · AC-SEC-PLT-07-06 · Every export writes who, when, period and tenant filter in the same unit of work; export refused if the entry cannot be written |
| Done when | the tests J01, P01, J02, P02, S01, S02, S03, S04, S05 pass; the security test `TC-PLT03-004-S02` of `AC-SEC-PLT-07-04` passes, and `@owasp A02 AC-SEC-PLT-07-04` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT03-004-S04` of `AC-SEC-PLT-07-06` passes, and `@owasp A09 AC-SEC-PLT-07-06` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30. |
| Prevention checks | Rollback test: a test makes the second write fail and shows the first is undone (LLD names `test_rollback_undoes_count` for the counter); Date rule: uses the shared day helper ClockService (back end), no hand-made date; a test with the clock at 23:00 local time (18:30 UTC) and one across midnight IST; Not applicable here: branch table, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-004-IN-01 TestUsageCsvSafety

| Row | Detail |
|---|---|
| Relative size | Medium (a short list of cases) |
| Files | `backend/tests/security/test_usage_csv_safety.py` - New (not in the skeleton) |
| Classes and methods | TestUsageCsvSafety.test_formula_cells_made_safe, .test_no_store_header, .test_rate_limit |
| What to do | 1. Write `test_usage_csv_safety.py` with the test methods `test_formula_cells_made_safe, test_no_store_header, test_rate_limit`. Belongs to the security criteria of story 004.<br>2. Each method starts as a placeholder from the Given/When/Then of its criterion and turns real as the other cards of story US-PLT03-004 are built.<br>3. Use the shared test kit (fixed clock, test database, role matrix); write nothing to a shared fixture. |
| Depends on | `ST-PLT03-004-BE-01`; `ST-PLT03-004-BE-02` |
| Test first | This card closes the story's tests. Written first, as placeholders from the Given/When/Then of each criterion: J: `TC-PLT03-004-J01`, `TC-PLT03-004-J02` in `backend/libs/usage/services/test_usage_export_service.py`; P: `TC-PLT03-004-P01`, `TC-PLT03-004-P02` in `backend/tests/api/test_usage_export_004_api.py`; S: `TC-PLT03-004-S01`, `TC-PLT03-004-S02`, `TC-PLT03-004-S03`, `TC-PLT03-004-S04`, `TC-PLT03-004-S05` in `backend/tests/security/test_usage_csv_safety.py` (security suite, saves under `test-results/security/`) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table (row ST-PLT03-004-IN-01); no separate steps table |
| OWASP | A04 · AC-SEC-PLT-07-05 · tested here (built in ST-PLT03-003-BE-05): Period over 24 months refused; repeated exports limited with 429 and Retry-After; A05 · AC-SEC-PLT-07-08 · tested here (built in ST-PLT03-003-BE-12): Any failure answers with the standard failure body: no stack, query or path |
| Done when | the tests J01, P01, J02, P02, S01, S02, S03, S04, S05 pass; the security test `TC-PLT03-004-S03` of `AC-SEC-PLT-07-05` passes, and `@owasp A04 AC-SEC-PLT-07-05` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT03-004-S05` of `AC-SEC-PLT-07-08` passes, and `@owasp A05 AC-SEC-PLT-07-08` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-PLT03-004-BE-01` | AC-US-PLT03-004-03 | S01 | `backend/libs/common/services/csv_safe_text_service.py` | 6.0 Foundation (shared, thin) |
| `ST-PLT03-004-BE-02` | AC-US-PLT03-004-01, AC-US-PLT03-004-02, AC-US-PLT03-004-03, AC-US-PLT03-004-04, AC-US-PLT03-004-05, AC-US-PLT03-004-06, AC-US-PLT03-004-07 | J01, P01, J02, P02, S01, S02, S03, S04, S05 | `backend/libs/usage/services/usage_export_service.py` | 6.4 Slice D - CSV export (US-PLT03-004, back end) |
| `ST-PLT03-004-IN-01` | AC-US-PLT03-004-01, AC-US-PLT03-004-02, AC-US-PLT03-004-03, AC-US-PLT03-004-04, AC-US-PLT03-004-05, AC-US-PLT03-004-06, AC-US-PLT03-004-07 | J01, P01, J02, P02, S01, S02, S03, S04, S05 | `backend/tests/security/test_usage_csv_safety.py` | 6.4 Slice D - CSV export (US-PLT03-004, back end) |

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
| 1 | DR-18 sets an export limit (31 days, 100,000 rows) for exports. The platform usage CSV has one row per tenant and a 24 month period limit. | {blue}DR-18 does not apply to this file; confirm.{/blue} | - |
| 2 | TBD-PLT03-02: Invoicing system takes the exported totals (from ABC or Deepmindz finance). | {blue}Stand-in until it exists: No API; file only{/blue} | - |
| 3 | TBD-PLT03-03: Platform export route and CSV details (columns, byte-order mark, file name, daily breakdown, empty file) (from Annex D (not yet listed)). | {blue}Stand-in until it exists: Suggested design in this LLD{/blue} | - |
| 4 | LLD open point 3: CsvSafeTextService is a platform class but not in the SEC-01 list. | Add it to EPIC-SEC-01; this LLD builds it first (sub-task of story 004). | - |
| 5 | Test file names for P, E and UX cases are not in the LLD. | {blue}As in section 2; rename at sprint planning if the project test folders differ.{/blue} | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft of the sub-tasks from the LLD v0.1 (pass 1) and decision register v0.1 |
