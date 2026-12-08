# Sub-tasks US-TEN01-005 Tenant user: the table of a panel as a CSV file

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Blue text is Suggested - to confirm.

## 1. Purpose and status

This document breaks the story **US-TEN01-005** into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code is not written yet (pass 2); each card points to the LLD table its method steps come from.

| Item | Value |
|---|---|
| Story | US-TEN01-005 - Tenant user: the table of a panel as a CSV file (BE) |
| Epic | EPIC-TEN-01 Tenant dashboard (screen TEN-03) |
| Built from | LLD EPIC-TEN-01 v0.1 (5 December 2026); stories v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`), which wins where the LLD differs |
| Contracts | C-TEN01-05 |
| High-fidelity page | not a screen story |
| Sub-tasks | 3 (closing the tests: ST-TEN01-005-BE-02) |
| Test cases | 8 named in section 2 (6 security) |
| Pseudo-code | Not yet written (pass 2). Each card says which LLD table holds the method steps |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case id form: `TC-TEN01-005-<letter><nn>`. Letters for this BE story: J (unit, pytest) and P (API, pytest); S for each security criterion. Security criteria are counted apart (S01, S02, ...); the J, P and E numbers count the other criteria in order.

| Criterion | Epic criterion | What it says | Test cases | Cards that make it pass |
|---|---|---|---|---|
| AC-US-TEN01-005-01 | AC-TEN-03-09 | Given a panel in table view, when the user chooses Export CSV, then a CSV file of exactly that table is downloaded, with the same rows, period and gate. | TC-TEN01-005-J01, TC-TEN01-005-P01 | ST-TEN01-005-BE-01, ST-TEN01-005-BE-02 |
| AC-US-TEN01-005-02 | AC-SEC-TEN-03-01 | Given a signed-in user of tenant A, when they change a tenant identifier, gate or any ID in an export call to one of tenant B, then no figure of tenant B is returned and the answer is the standard refusal; the tenant always comes from the sign-in, never from the request. | TC-TEN01-005-S01 | ST-TEN01-005-BE-01 |
| AC-US-TEN01-005-03 | AC-SEC-TEN-03-04 | Given a period, gate, metric or step value that is wrong in type or range, or a metric name that is not on the allowed list, when it is sent to the export, then the server refuses it with the standard error naming the field and returns no data. | TC-TEN01-005-S02 | ST-TEN01-005-BE-01 |
| {blue}AC-US-TEN01-005-04{/blue} | AC-SEC-TEN-03-05 | {blue}Given a gate name or reason text that contains markup, quotes or a leading = + - @, when it is written to a CSV, then in the CSV it opens as text and not as a formula.{/blue} | TC-TEN01-005-S03 | ST-TEN01-005-BE-01 |
| AC-US-TEN01-005-05 | AC-SEC-TEN-03-06 | Given any CSV, when it is read, then it holds only counts, shares and times; it never holds a face image, a face template or an employee name. | TC-TEN01-005-S04 | ST-TEN01-005-BE-01 |
| AC-US-TEN01-005-06 | AC-SEC-TEN-03-07 | Given repeated export requests beyond the stated rate or a period beyond the stated limit, when they arrive, then they are limited or refused with the standard error and the service stays responsive for other tenants. | TC-TEN01-005-S05 | ST-TEN01-005-BE-01 |
| {blue}AC-US-TEN01-005-07{/blue} | AC-SEC-TEN-03-08 | {blue}Given a CSV export, when it is made, then an entry with who, what (panel, period, gate) and when is written to the audit log.{/blue} | TC-TEN01-005-S06 | ST-TEN01-005-BE-01 |

Which card makes a J, P or E case pass is a Suggested split by card kind (services and policies for J, routes for P, components and hooks for E); the card that closes the tests (ST-TEN01-005-BE-02) carries all of them.

## 3. What must exist first

Cards of other stories of this epic that this story's cards call (build them first, or use the stand-in).

| Sub-task | What | Why this story needs it |
|---|---|---|
| ST-TEN01-002-BE-06 | `SeriesService` (service) | used by ST-TEN01-005-BE-01 |

Platform classes used, not rebuilt: Reuse AuditService (EPIC-SEC-01); Reuse CsvSafeTextService (EPIC-PLT-03).

Stand-ins named in the LLD for this story: ST-TEN01-005-BE-03 (Reuse (owned by EPIC-PLT-03; stand-in: local safe_cell function)).

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then write |
|---|---|---|---|
| 1 | ST-TEN01-005-BE-02 (tests part) | all test cases of section 2 as failing placeholders, S cases from the Given/When/Then | the test files named in the card |
| 2 | ST-TEN01-005-BE-01 | TC-TEN01-005-{J01, S01-S06} | CsvExportService (service) |
| 3 | ST-TEN01-005-BE-03 | none (behaviour tested by the callers) | CsvSafeTextService (service) |
| 4 | ST-TEN01-005-BE-02 (code part) | the cases are red; make them green | kpis_router; then run the whole story suite |

## 5. The sub-tasks

### ST-TEN01-005-BE-01 CsvExportService.export_csv (service)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/telemetry/services/csv_export_service.py` - New (per DR-18, DR-20 v0.2; LLD 6.4 says a Viewer and a suspended tenant may export) |
| Classes and methods | CsvExportService.export_csv |
| What to do | Register (DR-18, DR-20): Per DR-18 refuse an export of more than 31 days or 100,000 rows (standard error naming the limit). Per DR-20 v0.2 a Viewer may export what it can see; platform roles are refused (403). The 31-day and 100,000-row limits apply to a Viewer too.<br>Create `CsvExportService` (CsvExportService.export_csv). Follow the steps below in order. Keep the file under 250 lines and every method under 30 lines.<br>Steps (from the LLD steps table):<br>1. Same session, role and parameter checks as the series call; format must be csv [AC-SEC-TEN-03-01, 04]<br>2. Read the series of the panel<br>3. Write the header and the rows; a cell starting with = + - or @ is made text [AC-SEC-TEN-03-05]<br>4. Write the audit entry (who, panel, period, gate, time) in the same unit of work; refuse the export if this fails [AC-SEC-TEN-03-08]<br>5. Return the file named from panel, period and gate, with Cache-Control no-store; rate limit answers 429 [AC-SEC-TEN-03-06, 07]<br>LLD note: test_csv_export_service.py beside. Uses CsvSafeTextService (EPIC-PLT-03). |
| Depends on | ST-TEN01-005-BE-03, ST-TEN01-002-BE-06, Reuse AuditService (EPIC-SEC-01), Reuse CsvSafeTextService (EPIC-PLT-03), ST-TEN01-005-BE-02 (the tests of the story, written first) |
| Test first | TC-TEN01-005-{J01} in `backend/libs/telemetry/services/test_csv_export_service.py` (beside the code); TC-TEN01-005-{S01-S06} in `backend/tests/security/test_kpi_series_csv_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 steps table "What happens (CsvExportService.export_csv)" (slice 6.4 Slice D - CSV export of a panel) |
| OWASP | A03 · AC-SEC-TEN-03-05 · The same text in the CSV opens as text, not as a formula; A09 · AC-SEC-TEN-03-08 · Every CSV export writes who, panel, period, gate, time in the same unit of work; export refused if the entry cannot be written; A01 · AC-SEC-TEN-03-01 · Same session, role and parameter checks as the series call; format must be csv; A03 · AC-SEC-TEN-03-04 · Same session, role and parameter checks as the series call; format must be csv; A02 · AC-SEC-TEN-03-06 · Return the file named from panel, period and gate, with Cache-Control no-store; rate limit answers 429; A04 · AC-SEC-TEN-03-07 · Return the file named from panel, period and gate, with Cache-Control no-store; rate limit answers 429 |
| Prevention checks | Rollback test: the audit write fails and no file is returned (supporting test); date rule: period limits by the IST day helper, test at 23:00 |
| Done when | the tests named in Test first pass; the security test `S01` of `AC-SEC-TEN-03-01`, `S02` of `AC-SEC-TEN-03-04`, `S03` of `AC-SEC-TEN-03-05`, `S04` of `AC-SEC-TEN-03-06`, `S05` of `AC-SEC-TEN-03-07`, `S06` of `AC-SEC-TEN-03-08` passes, and `@owasp A01 AC-SEC-TEN-03-01`, `@owasp A02 AC-SEC-TEN-03-06`, `@owasp A03 AC-SEC-TEN-03-04`, `@owasp A03 AC-SEC-TEN-03-05`, `@owasp A04 AC-SEC-TEN-03-07`, `@owasp A09 AC-SEC-TEN-03-08` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-005-BE-02 kpis_router.get_kpi_series (router)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/monitoring/kpis_router.py` - Same file as the kpis_router row (per DR-03, DR-20 v0.2; LLD 6.4 says a Viewer may export) |
| Classes and methods | kpis_router.get_kpi_series with format=csv (method row) |
| What to do | Register (DR-03, DR-20): DR-03: this epic owns the series route and its CSV. DR-20 v0.2: the role guard on format=csv allows a Tenant Admin and a Viewer (read-only otherwise); platform roles get 403.<br>Add the handler(s) `kpis_router` (kpis_router.get_kpi_series with format=csv (method row)). Thin: guard, schema, one service call, presenter. No repository or database import in the router (rule B4). Add the route to the hostile-input sweep and to the company-scope manifest.<br>Steps (from the LLD steps table):<br>1. Same session, role and parameter checks as the series call; format must be csv [AC-SEC-TEN-03-01, 04]<br>2. Read the series of the panel<br>3. Write the header and the rows; a cell starting with = + - or @ is made text [AC-SEC-TEN-03-05]<br>4. Write the audit entry (who, panel, period, gate, time) in the same unit of work; refuse the export if this fails [AC-SEC-TEN-03-08]<br>5. Return the file named from panel, period and gate, with Cache-Control no-store; rate limit answers 429 [AC-SEC-TEN-03-06, 07]<br>LLD note: Same path as the series route; one handler, format decides. |
| Depends on | ST-TEN01-005-BE-03, ST-TEN01-005-BE-01, Reuse AuditService (EPIC-SEC-01), Reuse CsvSafeTextService (EPIC-PLT-03) |
| Test first | Write all of these first (this card closes the story's tests): TC-TEN01-005-{J01} in the unit tests beside the code: `backend/libs/telemetry/services/test_csv_export_service.py`; TC-TEN01-005-{P01} in `backend/tests/api/test_kpi_series_csv.py` {blue}(Suggested name){/blue} (P01 also covers: a Viewer exports what it can see; the DR-18 limits (31 days, 100,000 rows) still apply; a platform role is refused); TC-TEN01-005-{S01-S06} in `backend/tests/security/test_kpi_series_csv_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 steps table "What happens (CsvExportService.export_csv)" (slice 6.4 Slice D - CSV export of a panel) |
| Prevention checks | Branch table: 400 TC-TEN01-005-S02; 401 supporting test (carries US-TEN01-005); 403 supporting test (carries US-TEN01-005); 404 TC-TEN01-005-S01; 429 TC-TEN01-005-S05; 500 and network: supporting test (standard body, no internal detail).<br>Identifiers in the path: none (period, gate, metric are query values checked by the schema); route added to the hostile-input sweep and the company-scope manifest. |
| Done when | every test case of section 2 passes (8 cases); the security cases run in the security suite and save under `test-results/security/`; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-005-BE-03 CsvSafeTextService.safe_cell (service)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/services/csv_safe_text_service.py` - Reuse (owned by EPIC-PLT-03; stand-in: local safe_cell function) |
| Classes and methods | CsvSafeTextService.safe_cell (reused) |
| What to do | Do not rebuild `CsvSafeTextService`. Import it from the path in Files and call it. If it does not exist yet, create it at the same path with the same name (stand-in rule of the LLD) and say so in the commit.<br>LLD note: Not built here. |
| Depends on | Reuse CsvSafeTextService (EPIC-PLT-03), ST-TEN01-005-BE-02 (the tests of the story, written first) |
| Test first | No new test; the behaviour is tested by the cards that call it. Test only that the import resolves. |
| Pseudo-code | Not yet written (pass 2). Method steps: none here; the class is owned by another epic (see its LLD). This card's LLD row: 6.4 file table row ST-TEN01-005-BE-03 |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the class is found at the path in Files, no copy of it exists in this epic, and the cards that call it pass their tests; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN01-005-BE-01 | AC-US-TEN01-005-01, AC-US-TEN01-005-02, AC-US-TEN01-005-03, AC-US-TEN01-005-04, AC-US-TEN01-005-05, AC-US-TEN01-005-06, AC-US-TEN01-005-07 | TC-TEN01-005-{J01, P01, S01-S06} | `backend/libs/telemetry/services/csv_export_service.py` | 6.4 Slice D - CSV export of a panel |
| ST-TEN01-005-BE-02 | AC-US-TEN01-005-01 | TC-TEN01-005-{J01, P01} | `backend/apps/admin_api/routers/monitoring/kpis_router.py` | 6.4 Slice D - CSV export of a panel |
| ST-TEN01-005-BE-03 | supports the story | none of its own | `backend/libs/common/services/csv_safe_text_service.py` | 6.4 Slice D - CSV export of a panel |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (when pass 2 exists, the card gains its file path). Until then build from the steps in the card.
- Test first: write the failing test of the card from the test-pack card, then the code.
- Update the LLD with the code in the same pull request; if code and LLD differ, the LLD is corrected first.
- Status values in the class block: `pseudo`, `elaborated`, `built`. A class with a security row is `built` only when its S test passes.
- Platform classes are reused, never copied (EPIC-SEC-01, EPIC-PLT-03, EPIC-LGN-01 as named in Depends on).
- No secret, name, image, template or token in any log line or test output.
- Where the LLD and the decision register differ, the register wins (it is named in the card).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | ST-TEN01-005-BE-01: DR-18 limits (31 days, 100,000 rows) apply; DR-20 v0.2: Viewer may export, as the LLD says | {blue}Follow the register{/blue} | Register applies |
| 2 | ST-TEN01-005-BE-02: DR-03: this epic owns the series route; DR-20 v0.2: Viewer may export, as the LLD says | {blue}Follow the register; LLD v0.2 folds it in{/blue} | Register applies |
| 3 | Decided 5 Dec 2026: Viewer may export (DR-20 v0.2); story and HF text stand. | {blue}No change to the cards.{/blue} | Decided |
| 4 | The LLD security table (7a) names no card of this story for: AC-SEC-TEN-03-01 (on ST-TEN01-005-BE-01); AC-SEC-TEN-03-04 (on ST-TEN01-005-BE-01); AC-SEC-TEN-03-06 (on ST-TEN01-005-BE-01); AC-SEC-TEN-03-07 (on ST-TEN01-005-BE-01). The OWASP row is put on the card where the LLD steps table names the control (or on the card that closes the tests) | {blue}Confirm the card, or move the row in LLD v0.2{/blue} | Open |
| 5 | Test file names marked Suggested are not named in the LLD | {blue}Accept the names, or give the project names at sprint planning{/blue} | Open |
| 6 | Pseudo-code does not exist yet (pass 2) | {blue}Cards carry the LLD steps; when pass 2 is done each card gains its pseudo-code file path{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, the stories v0.1 and the decision register |
