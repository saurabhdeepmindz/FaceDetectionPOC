# Sub-tasks US-TEN07-004 Export the filtered log as CSV

{blue}Text in blue is Suggested by Deepmindz for ABC to confirm; black text is stated in the story, the LLD, the decision register or agreed.{/blue}

## 1. Purpose and status

This document gives the developer one card for every sub-task the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test to write first and when it is done. IDs are fixed by the LLD and are not changed here.

| Item | Value |
|---|---|
| Story | US-TEN07-004 Export the filtered log as CSV (back end) |
| Epic | EPIC-TEN-07 Audit log (screen TEN-14, module M007) |
| Built from | `LLD-EPIC-TEN-07-audit-log-v0.1.md` (slices 6.3); `stories.json` of the epic; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Sub-tasks | 5 (`ST-TEN07-004-BE-01` to `ST-TEN07-004-BE-05`) |
| Acceptance criteria | 6 (5 security) |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD table its method steps come from |
| Closing card (test pack) | `ST-TEN07-004-BE-05` |
| Version | v0.1 draft, 5 December 2026 |

## 2. Acceptance criteria and tests

Test letters: J = pytest unit test; P = pytest API test; S = security test (one per security criterion); C = contract test (one per story, listed on the closing card). Test-case id form `TC-TEN07-004-<letter><nn>`.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN07-004-AC01 | AC-TEN-14-09 | Given the filters chosen, when an export is requested, then a CSV of the same filtered rows is returned (Annex G.8: a tenant administrator can read and export its own rows). | TC-TEN07-004-J01, TC-TEN07-004-P01 | `ST-TEN07-004-BE-01`, `ST-TEN07-004-BE-04`, `ST-TEN07-004-BE-05` |
| TEN07-004-AC02 | AC-SEC-TEN-14-09 | Given an employee ID that begins with =, +, - or @, when the log is exported to CSV, then the cell is neutralised so a spreadsheet does not run it. | TC-TEN07-004-S01 | `ST-TEN07-004-BE-04` |
| TEN07-004-AC03 | AC-SEC-TEN-14-11 | Given an export for a very large period, when it is requested, then the export is limited in size or run as a queued job, so one request cannot stop other tenants' checks. | TC-TEN07-004-S02 | `ST-TEN07-004-BE-01` |
| TEN07-004-AC04 | AC-SEC-TEN-14-13 | Given a CSV download, when the reply headers are read, then it tells browsers and proxies not to store it. | TC-TEN07-004-S03 | `ST-TEN07-004-BE-04` |
| TEN07-004-AC05 | AC-SEC-TEN-14-15 | Given a CSV export or a refused request on the log, when it happens, then an administrator audit entry records who, what (period and filters), when and result. | TC-TEN07-004-S04 | `ST-TEN07-004-BE-01` |
| TEN07-004-AC06 | AC-SEC-TEN-14-12 | Given a CSV download, when it is read, then it holds no photo, face template, password, key secret or token; the key shows its prefix only. | TC-TEN07-004-S05 | `ST-TEN07-004-BE-04` |

Each security test (S) is written first from the criterion's Given / When / Then as a placeholder that becomes real as the control cards are built. It runs in the security suite and saves under `.../test-results/security/`.

## 3. What must exist first

**Sub-tasks of other stories this story builds on**

| Needs | Used by | Why |
|---|---|---|
| `ST-TEN07-001-BE-04` (contract.py) | `ST-TEN07-004-BE-01`, `ST-TEN07-004-BE-05` | `CheckLogRepository` (Protocol): `add`, `page`, `get_one`, `stream` |
| `ST-TEN07-002-BE-02` (log_filter_policy.py) | `ST-TEN07-004-BE-01`, `ST-TEN07-004-BE-05` | `LogFilterPolicy.validate(raw, now)` returns `CheckLogFilter` |
| `ST-TEN07-002-BE-13` (logs_router.py) | `ST-TEN07-004-BE-05` | `logs_router.list_logs` (guard, `LogQuerySchema`, one service call) |
| `ST-TEN07-003-BE-05` (logs_router.py) | `ST-TEN07-004-BE-05` | `logs_router.get_log_detail` |

**Platform and other-epic pieces (reuse, never rebuilt here)**

| Piece | Owner | Used by | If not built yet |
|---|---|---|---|
| `AuditService` | EPIC-SEC-01 | `BE-01`, `BE-05` | Stand-in of LLD section 8 (fake in `tests/`) |

This epic reserves no foundation sub-task (`ST-TEN07-000-..` does not exist in the LLD); the thin foundation of LLD 6.0 is reuse of platform and shared pieces.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-TEN07-004-BE-05` | all: J01, P01, S01, S02, S03, S04, S05 (red) | `logs_router.list_logs` branch `format=csv` calls `LogExportService.export_csv` |
| 2 | `ST-TEN07-004-BE-01` | J01, P01, S02, S04 | `LogExportService.export_csv(tenant_id, actor, flt)`, `_check_size` |
| 3 | `ST-TEN07-004-BE-02` | supporting test only | `LargeExportPort.submit` (Protocol; stand-in `RefuseLargeExport`) |
| 4 | `ST-TEN07-004-BE-03` | supporting test only | `ExportTooLargeException` (code EXPORT_TOO_LARGE) |
| 5 | `ST-TEN07-004-BE-04` | J01, P01, S01, S03, S05 | `LogCsvPresenter`: `header_row`, `data_row`, `neutralise`, `response_headers` |

## 5. The sub-tasks

### ST-TEN07-004-BE-01 LogExportService.export_csv(tenant_id, actor, flt)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/audit/services/log_export_service.py` - New |
| Classes and methods | `LogExportService.export_csv(tenant_id, actor, flt)`, `_check_size` |
| What to do | 1. Validate the filter as for the list (same schema and policy)<br>2. Control step (A04): refuse when the period is over `export_max_days` or the counted rows are over `export_max_rows`; raise `ExportTooLargeException`. {blue}Start values 31 days and 100,000 rows (open point 15).{/blue} A larger export would go to `LargeExportPort.submit`; the stand-in refuses<br>3. Stream rows in batches of 1,000 by keyset, so memory stays small and no long lock is held<br>4. For each row write the CSV line; every text cell goes through `neutralise`<br>5. Write one administrator audit entry: who, what (period and filters), when, result (A09). A refused export is written with result refused<br>6. Return the stream with `Content-Type: text/csv`, `Cache-Control: no-store`, `Content-Disposition: attachment` (A02) |
| Depends on | `ST-TEN07-001-BE-04`; `ST-TEN07-002-BE-02`; `ST-TEN07-004-BE-02`; `ST-TEN07-004-BE-03`; `ST-TEN07-004-BE-04`; Reuse AuditService (EPIC-SEC-01) |
| Test first | Write first: J01 in `backend/tests/unit/audit/test_log_export.py`; P01 in `backend/tests/api/audit/test_log_export_api.py`; S02, S04 in `backend/tests/security/test_audit_log_security.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 (Slice C: CSV export), steps table `LogExportService.export_csv(tenant_id, actor, flt)` |
| OWASP | A04 · AC-SEC-TEN-14-11 · Export limited by period and rows; very large exports go to the queue port, never run inline / A09 · AC-SEC-TEN-14-15 · Export and refused requests are audited: who, what, when, result |
| Decision register | DR-18: export limit 31 days and 100,000 rows is decided, not Suggested (LLD says Suggested). DR-20 v0.2: a Viewer may export; the 31-day and 100,000-row limits (DR-18) still apply to it. |
| Done when | the tests J01, P01, S02, S04 of story 004 pass; the security test S02 of AC-SEC-TEN-14-11 and S04 of AC-SEC-TEN-14-15 passes, and `@owasp A04 AC-SEC-TEN-14-11 @owasp A09 AC-SEC-TEN-14-15` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-004-BE-02 LargeExportPort.submit

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/audit/ports/large_export_port.py` - New |
| Classes and methods | `LargeExportPort.submit` (Protocol; stand-in `RefuseLargeExport`) |
| What to do | 1. Write the Protocol exactly as named in the class row; it has no body.<br>2. Keep the stand-in named in LLD section 8 ready so callers can run before the owner epic is built. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN07-004 and the card it supports. Closing card of the story: `ST-TEN07-004-BE-05` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 (Slice C: CSV export), file table row of `ST-TEN07-004-BE-02` |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-004-BE-03 ExportTooLargeException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/audit/errors/export_too_large_exception.py` - New |
| Classes and methods | `ExportTooLargeException` (code EXPORT_TOO_LARGE) |
| What to do | 1. Create the exception with the code named in the class row; it carries the code and a plain message, no query, path or stack.<br>2. The platform exception handler turns it into the standard failure body. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN07-004 and the card it supports. Closing card of the story: `ST-TEN07-004-BE-05` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 (Slice C: CSV export), file table row of `ST-TEN07-004-BE-03` |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-004-BE-04 LogCsvPresenter

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/presenters/log_csv_presenter.py` - New |
| Classes and methods | `LogCsvPresenter`: `header_row`, `data_row`, `neutralise`, `response_headers` |
| What to do | 1. `header_row` and `data_row` write the CSV lines; numbers are written by the number path.<br>2. `neutralise(cell)`: when the text starts with `=`, `+`, `-` or `@` (or a tab or carriage return) put a single quote before it; double any quote and wrap in quotes when the text holds a comma, quote or line break.<br>3. `response_headers`: `Content-Type: text/csv`, `Cache-Control: no-store`, `Content-Disposition: attachment`. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: J01 in `backend/tests/unit/audit/test_log_export.py`; P01 in `backend/tests/api/audit/test_log_export_api.py`; S01, S03, S05 in `backend/tests/security/test_audit_log_security.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 (Slice C: CSV export), file table row of `ST-TEN07-004-BE-04` (steps written for this card from the LLD text below the tables) |
| OWASP | A02 · AC-SEC-TEN-14-13 · CSV reply tells browsers and proxies not to store it / A03 · AC-SEC-TEN-14-09 · Cells that start with = + - @ are neutralised in the CSV / A02 · AC-SEC-TEN-14-12 · it holds no photo, face template, password, key secret or token; the key shows its prefix only (built here for this story; the LLD 7a row sits on another card) |
| Done when | the tests J01, P01, S01, S03, S05 of story 004 pass; the security test S01 of AC-SEC-TEN-14-09 and S03 of AC-SEC-TEN-14-13 and S05 of AC-SEC-TEN-14-12 passes, and `@owasp A02 AC-SEC-TEN-14-13 @owasp A03 AC-SEC-TEN-14-09 @owasp A02 AC-SEC-TEN-14-12` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-004-BE-05 logs_router.list_logs

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/monitoring/logs_router.py` - Extend (same file) |
| Classes and methods | `logs_router.list_logs` branch `format=csv` calls `LogExportService.export_csv` |
| What to do | 1. Validate the filter as for the list (same schema and policy)<br>2. Control step (A04): refuse when the period is over `export_max_days` or the counted rows are over `export_max_rows`; raise `ExportTooLargeException`. {blue}Start values 31 days and 100,000 rows (open point 15).{/blue} A larger export would go to `LargeExportPort.submit`; the stand-in refuses<br>3. Stream rows in batches of 1,000 by keyset, so memory stays small and no long lock is held<br>4. For each row write the CSV line; every text cell goes through `neutralise`<br>5. Write one administrator audit entry: who, what (period and filters), when, result (A09). A refused export is written with result refused<br>6. Return the stream with `Content-Type: text/csv`, `Cache-Control: no-store`, `Content-Disposition: attachment` (A02) |
| Depends on | `ST-TEN07-001-BE-04`; `ST-TEN07-002-BE-02`; `ST-TEN07-002-BE-13`; `ST-TEN07-003-BE-05`; `ST-TEN07-004-BE-02`; `ST-TEN07-004-BE-03`; `ST-TEN07-004-BE-04`; `ST-TEN07-004-BE-01`; Reuse AuditService (EPIC-SEC-01) |
| Test first | Closing card: write all test cases of this story first, red: J01, P01, S01, S02, S03, S04, S05. Case P01 also covers: a Viewer exports what it can see; the DR-18 limits (31 days, 100,000 rows) still apply; a platform role is refused. J in `backend/tests/unit/audit/test_log_export.py`. P in `backend/tests/api/audit/test_log_export_api.py`. S in `backend/tests/security/test_audit_log_security.py`. C in `backend/tests/contract/audit/test_log_export_contract.py`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 (Slice C: CSV export), steps table `LogExportService.export_csv(tenant_id, actor, flt)` |
| Decision register | DR-20 v0.2: the branch allows a Viewer to export (read-only otherwise); platform roles are refused with FORBIDDEN. |
| Done when | the tests J01, P01 of story 004 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Branch table: each answer class (400, 401, 403, 405, 429, 500, network) has one test, ids TC-TEN07-004-S01 to S05 and the P/E cases of section 2; Identifiers in the path: no path identifier on this route (query values only, each checked by the schema); the route is added to the hostile-input sweep and to the company-scope manifest (EPIC-SEC-01). Rollback test, credential question and late call: not applicable unless named above |

## 6. Trace

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-TEN07-004-BE-01` | TEN07-004-AC01, TEN07-004-AC03, TEN07-004-AC05 | J01, P01, S02, S04 | `log_export_service.py` | 6.3 |
| `ST-TEN07-004-BE-02` | (supporting) | - | `large_export_port.py` | 6.3 |
| `ST-TEN07-004-BE-03` | (supporting) | - | `export_too_large_exception.py` | 6.3 |
| `ST-TEN07-004-BE-04` | TEN07-004-AC01, TEN07-004-AC02, TEN07-004-AC04, TEN07-004-AC06 | J01, P01, S01, S03, S05 | `log_csv_presenter.py` | 6.3 |
| `ST-TEN07-004-BE-05` | TEN07-004-AC01 | J01, P01 | `logs_router.py` | 6.3 |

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
| 1 | `ST-TEN07-004-BE-01`: DR-18: export limit 31 days and 100,000 rows is decided, not Suggested (LLD says Suggested). | The register applies; the LLD is corrected in v0.2 | Register |
| 2 | `ST-TEN07-004-BE-01`: DR-20 v0.2: a Viewer may export; the 31-day and 100,000-row limits (DR-18) still apply to it. | Register agrees with the LLD | Register |
| 3 | `ST-TEN07-004-BE-05`: DR-20 v0.2: the branch allows a Viewer to export (read-only otherwise); platform roles are refused with FORBIDDEN. | Register agrees with the LLD | Register |
| 4 | TBD-Future: CSV size limit and format parameter (Appendix B point 6) | {blue}`LargeExportPort.submit`, `AuditSettings.export_max_days`, `export_max_rows` `RefuseLargeExport`; 31 days and 100,000 rows Product owner{/blue} | Open |
| 5 | The LLD reserves no separate test sub-task for this story. The closing card is `ST-TEN07-004-BE-05`; test file paths are Suggested (LLD section 10 names the tools only). | {blue}Keep the closing card as chosen; if the team wants test sub-tasks, add them at sprint planning without changing a reserved id.{/blue} | Open |
| 6 | Decided 5 Dec 2026: Viewer may export (DR-20 v0.2); story and HF text stand. | {blue}No change to the cards.{/blue} | Decided |
| 7 | Export path and parameter (LLD open points 6 and 19). | {blue}Keep `GET /admin/v1/logs?format=csv`; the router branches on the validated format.{/blue} | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task, pseudo-code pending (pass 2) | Deepmindz |
