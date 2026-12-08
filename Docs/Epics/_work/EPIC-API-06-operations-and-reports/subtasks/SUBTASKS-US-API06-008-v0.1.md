# Sub-tasks US-API06-008 Download a report file safely (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Colour rule: black is stated or agreed; {blue}blue is Suggested, to confirm{/blue}. Paths are relative to `source-code/`. Tests: J unit (pytest, beside the code), P API test in `tests/api`, E journey (pytest with httpx in `tests/e2e`, DR-19), C contract, S security (`tests/security`).

## 1. Purpose and status

As a Tenant Admin I want to download my finished report in a safe form, so that no other tenant can read it and it is removed after 30 days.

| Item | Value |
|---|---|
| Story | US-API06-008 Download a report file safely |
| Epic | EPIC-API-06 Operations and reports |
| Story type | BE (back end; no screen) |
| Built from | LLD EPIC-API-06 v0.1 (slices E3), stories v0.1, decision register DR-01 to DR-22 (the register wins where it differs) |
| Contracts | C-API06-08 |
| Sub-tasks | 5 (ST-API06-008-BE-01 to ST-API06-008-BE-05) |
| Criteria | 4 (2 functional, 2 security) |
| Version and status | v0.1, draft. Pass 1: pseudo-code is not yet written (pass 2 follows the LLD acceptance). |

## 2. Acceptance criteria and tests

Each criterion has its tests named; the card that makes it pass is in the last column. Every test is written first. A criterion that no card names on its own is made to pass by the card that closes the story's tests (**ST-API06-008-BE-04**).

| Story criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API06-008-01 | AC-API-06-11 | {blue}Given a finished report job, when the Tenant Admin calls `GET /admin/v1/reports/{id}/download`, then the file is downloaded (CSV; PDF only if confirmed, Appendix B 3) and holds only that tenant's rows for the period, with no image or template. | `TC-API06-008-J01`, `TC-API06-008-P01` | ST-API06-008-BE-04 |
| SC-API06-008-02 | AC-API-06-14 | {blue}Given a finished report, when 30 days have passed, then the file is removed from storage and the download is refused as not found (HLD 19.4). | `TC-API06-008-J02`, `TC-API06-008-P02` | ST-API06-008-BE-04 |
| SC-API06-008-03 | AC-SEC-API-06-12 (security) | {blue}Given a report cell that starts with `=`, `+`, `-` or `@`, when the CSV file is opened in a spreadsheet, then the cell is written as plain text and no formula runs. | `TC-API06-008-S01` | ST-API06-008-BE-01 |
| SC-API06-008-04 | AC-SEC-API-06-14 (security) | Given a report download link, when it is used after it has expired, or by another tenant, then it is refused; the response is marked not to be stored by browsers or proxies; the file lies in the tenant's own export folder. | `TC-API06-008-S02` | ST-API06-008-BE-04 |

Contract tests of the story (letter C):

| Contract | Test case | Written in | Made to pass by |
|---|---|---|---|
| C-API06-08 | `TC-API06-008-C08` | `backend/tests/api/test_reports_api.py` | ST-API06-008-BE-04 |

Test layers: J is a pytest unit test beside the code; P an API test in `backend/tests/api`; E a pytest journey with httpx in `backend/tests/e2e` (DR-19); C a contract check through the API client; S a security test in `backend/tests/security`, saved under `.../test-results/security/`. Supporting tests without a case id of their own are allowed; they carry the story and the criterion.

## 3. What must exist first

The LLD of EPIC-API-06 reserves no foundation sub-tasks (no story number 000). What this story needs is already built, is built by another epic, or has a stand-in.

| Needed first | Used by cards | If it is not built yet |
|---|---|---|
| Reuse `AuditService.record` (EPIC-SEC-01) | ST-API06-008-BE-04 | build it in its own epic first, or use the stand-in below |
| ST-API06-006-BE-06 `ReportJobRepository` | ST-API06-008-BE-04, ST-API06-008-BE-05 | build that card first (LLD build order) |
| ST-API06-007-BE-06 `ReportStoragePort` | ST-API06-008-BE-04, ST-API06-008-BE-05 | build that card first (LLD build order) |

Stand-ins from the LLD (section 8.1) for the slices of this story:

| Needs | From | Stand-in until it exists |
|---|---|---|
| Guards, route registry, validator, repeat protection, audit, log masking, queue schema, no-store header, outside-call client | EPIC-SEC-01 | fakes in `tests/api/support` |
| Object storage for report files (HLD 19.4) | platform | a local folder adapter for tests |

## 4. Work order (test first)

Step 1 writes the failing tests of the whole story. After that every card starts by writing its own tests from that list, then writes its code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-API06-008-BE-04 | `TC-API06-008-C08`, `TC-API06-008-J01`, `TC-API06-008-J02`, `TC-API06-008-P01`, `TC-API06-008-P02`, `TC-API06-008-S01`, `TC-API06-008-S02` (the full list of the story) | service `report_download_service.py` (ReportDownloadService) |
| 2 | ST-API06-008-BE-01 | `TC-API06-008-S01` | policy `csv_cell_policy.py` (CsvCellPolicy) |
| 3 | ST-API06-008-BE-02 | supporting test (no case id) | service `csv_writer_service.py` (CsvWriterService) |
| 4 | ST-API06-008-BE-03 | supporting test (no case id) | service `object_storage_adapter_service.py` (ObjectStorageAdapterService) |
| 5 | ST-API06-008-BE-05 | supporting test (no case id) | task `report_retention_task.py` (ReportRetentionTask) |

## 5. The sub-tasks

### ST-API06-008-BE-01 CsvCellPolicy (policy, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/reports/policies/csv_cell_policy.py` (New) |
| Classes and methods | `CsvCellPolicy`: `neutralise` |
| What to do | **`CsvCellPolicy.neutralise`**<br>1. {blue}Control (A03, AC-SEC-API-06-12): a text cell that starts with `=`, `+`, `-` or `@` (also after a tab or space) is written with a leading apostrophe-style prefix, so a spreadsheet shows it as plain text and runs no formula. Numbers are left as numbers.{/blue} |
| Depends on | ST-API06-008-BE-04 (the story's tests are written first) |
| Test first | `TC-API06-008-S01` in `backend/tests/security/test_reports_tenant_boundary.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 slice E3, steps table |
| OWASP | A03 · AC-SEC-API-06-12 · {blue}A report cell that starts with =, +, - or @ is written as plain text{/blue} |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S01 of AC-SEC-API-06-12 passes, and `@owasp A03 AC-SEC-API-06-12` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-008-BE-02 CsvWriterService (service, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/reports/services/csv_writer_service.py` (New) |
| Classes and methods | `CsvWriterService`: `write` |
| What to do | **`CsvWriterService.write`**<br>1. Write the header and the rows; run each text cell through `CsvCellPolicy.neutralise`; quote per RFC 4180; no image, template, key or password is ever a column. |
| Depends on | ST-API06-008-BE-01 `CsvCellPolicy`; ST-API06-008-BE-04 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/reports/services/test_csv_writer_service.py` (no case id of its own; carries US-API06-008). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 slice E3, steps table |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-008-BE-03 ObjectStorageAdapterService (service, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/reports/services/object_storage_adapter_service.py` (New) |
| Classes and methods | `ObjectStorageAdapterService`: `put`, `signed_url`, `delete_older_than` |
| What to do | 1. `ObjectStorageAdapterService` implements `ReportStoragePort` over the object-storage client (HLD 19.4): `put` under `tenant/<id>/exports/`, `signed_url` for a short life, `delete_older_than`.<br>2. A local-folder adapter is used in tests.<br>3. The client library enters the lock file and the dependency audit when this card is built (platform change register 3). |
| Depends on | ST-API06-008-BE-04 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/reports/services/test_object_storage_adapter_service.py` (no case id of its own; carries US-API06-008). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 slice E3 |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-008-BE-04 ReportDownloadService (service, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/reports/services/report_download_service.py` (New) |
| Classes and methods | `ReportDownloadService`: `link_for` |
| What to do | **`ReportDownloadService.link_for`**<br>1. Load the job with the tenant filter; another tenant's job or a missing file gives `NOT_FOUND`; an expired job gives `NOT_FOUND` (AC-API-06-14).<br>2. Control (A02, A01, AC-SEC-API-06-14): ask `ReportStoragePort.signed_url` for a link that lives {blue}5 minutes{/blue} and points into the tenant's own export folder.<br>3. `ReportsRouter.download_report` answers a 307 redirect to that link with `Cache-Control: no-store` (the platform `SecurityHeadersMiddleware`), so browsers and proxies do not keep it.<br>4. `AuditService.record` writes who downloaded which report (AC-SEC-API-06-18). |
| Depends on | ST-API06-006-BE-06 `ReportJobRepository`; ST-API06-007-BE-06 `ReportStoragePort`; Reuse `AuditService.record` (EPIC-SEC-01); this card writes the story's tests first |
| Test first | `TC-API06-008-C08` in `backend/tests/api/test_reports_api.py`; `TC-API06-008-J01` in `backend/libs/reports/policies/test_csv_cell_policy.py`; `TC-API06-008-J02` in `backend/libs/reports/policies/test_csv_cell_policy.py`; `TC-API06-008-P01` in `backend/tests/api/test_reports_api.py`; `TC-API06-008-P02` in `backend/tests/api/test_reports_api.py`; `TC-API06-008-S01` in `backend/tests/security/test_reports_tenant_boundary.py`; `TC-API06-008-S02` in `backend/tests/security/test_reports_tenant_boundary.py`<br>This card closes the story's tests: every other card of the story starts from this list. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 slice E3, steps table |
| OWASP | A02 · AC-SEC-API-06-14 · A download link is short-lived, tenant-scoped and marked not to be stored |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: expiry check from the shared helper; test at 23:00 local time; Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S02 of AC-SEC-API-06-14 passes, and `@owasp A02 AC-SEC-API-06-14` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-008-BE-05 ReportRetentionTask (task, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/scheduler/tasks/report_retention_task.py` (New) |
| Classes and methods | `ReportRetentionTask`: `run` |
| What to do | **`ReportRetentionTask.run`**<br>1. Daily: mark `done` jobs older than 30 days `expired`; call `ReportStoragePort.delete_older_than` for the tenant folders; the download then answers `NOT_FOUND`. {blue}An object-storage lifecycle rule of 30 days is a second safety net (section 11 point 19).{/blue} |
| Depends on | ST-API06-007-BE-06 `ReportStoragePort`; ST-API06-006-BE-06 `ReportJobRepository`; ST-API06-008-BE-04 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/apps/scheduler/tasks/test_report_retention_task.py` (no case id of its own; carries US-API06-008). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 slice E3, steps table |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: 30-day cut-off from the shared helper; test at 23:00 local time; Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-API06-008-BE-01 | AC-SEC-API-06-12 | TC-API06-008-S01 | `backend/libs/reports/policies/csv_cell_policy.py` | 6.7 slice E3 |
| ST-API06-008-BE-02 | - | supporting | `backend/libs/reports/services/csv_writer_service.py` | 6.7 slice E3 |
| ST-API06-008-BE-03 | - | supporting | `backend/libs/reports/services/object_storage_adapter_service.py` | 6.7 slice E3 |
| ST-API06-008-BE-04 | AC-API-06-11, AC-API-06-14, AC-SEC-API-06-14 | TC-API06-008-C08, TC-API06-008-J01, TC-API06-008-J02, TC-API06-008-P01, TC-API06-008-P02, TC-API06-008-S01, TC-API06-008-S02 | `backend/libs/reports/services/report_download_service.py` | 6.7 slice E3 |
| ST-API06-008-BE-05 | - | supporting | `backend/apps/scheduler/tasks/report_retention_task.py` | 6.7 slice E3 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD steps; when pass 2 of the LLD exists the card gains the file path, and `@status` moves pseudo -> elaborated -> built.
- Test first: write the failing test of the card from the criterion's Given / When / Then, then the code, then run it green.
- Reuse the platform classes of EPIC-SEC-01 (and the owners named by the decision register); never build a copy.
- Limits: 250 lines a class, 30 lines a method; one job per class; the router stays thin.
- Update the LLD with the code when a file, class or method changes; the sub-task id never changes.
- No secret, key, image, template or token in a log line, a reply or a test fixture; use test values only.
- A control card is not marked built until its security test passes and `@owasp <code> <criterion>` is in the class block.

## 8. Open points

| # | Question | Suggested answer | Decision made |
|---|---|---|---|
| 1 | Phase of reports: FRD says Phase 2; Annex D and HLD list the calls (LLD point 1) | {blue}Decide before slice E is planned: Phase 1 API only, or Phase 2. Until then slice E stays blue.{/blue} | Open: suggested answer applies |
| 2 | Format: CSV or PDF (LLD point 3) | {blue}CSV only in Phase 1; PDF later.{/blue} | Open: suggested answer applies |
| 3 | `format=csv` on telemetry calls against report jobs (LLD point 13) | {blue}Keep csv for dashboard tables, jobs for reports; confirm with EPIC-TEN-10.{/blue} | Open: suggested answer applies |
| 4 | Download: redirect or stream, and the mailed link (LLD point 17) | {blue}307 redirect to a 5-minute signed link; the mailed link goes to a console page that needs sign-in.{/blue} | Open: suggested answer applies |
| 5 | Object-storage client library (S3) (LLD point 18) | {blue}Add to the lock file and the dependency audit when slice E is built; the port keeps it out of the rest.{/blue} | Open: suggested answer applies |
| 6 | Removal after 30 days: task or storage rule (LLD point 19) | {blue}Both: `ReportRetentionTask` and a 30-day lifecycle rule.{/blue} | Open: suggested answer applies |
| 7 | Slice E is blue until the phase decision (LLD Appendix B 1). | {blue}Build slice E only after the decision; the FR-025 stories do not depend on it.{/blue} | Open: suggested answer applies |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task id of the LLD; pseudo-code not yet written (pass 2) | Deepmindz |
