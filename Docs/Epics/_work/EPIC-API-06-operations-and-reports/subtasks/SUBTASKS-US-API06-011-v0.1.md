# Sub-tasks US-API06-011 Operations and reports test pack (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Colour rule: black is stated or agreed; {blue}blue is Suggested, to confirm{/blue}. Paths are relative to `source-code/`. Tests: J unit (pytest, beside the code), P API test in `tests/api`, E journey (pytest with httpx in `tests/e2e`, DR-19), C contract, S security (`tests/security`).

## 1. Purpose and status

As a Security reviewer I want one test pack that checks the headers, metrics labels, report roles and tenant isolation, so that operations features do not leak data.

| Item | Value |
|---|---|
| Story | US-API06-011 Operations and reports test pack |
| Epic | EPIC-API-06 Operations and reports |
| Story type | INT (integration; no screen) |
| Built from | LLD EPIC-API-06 v0.1 (slices G), stories v0.1, decision register DR-01 to DR-22 (the register wins where it differs) |
| Contracts | none owned (test, document or integration story) |
| Sub-tasks | 8 (ST-API06-011-IN-01 to ST-API06-011-IN-08) |
| Criteria | 5 (3 functional, 2 security) |
| Version and status | v0.1, draft. Pass 1: pseudo-code is not yet written (pass 2 follows the LLD acceptance). |

## 2. Acceptance criteria and tests

Each criterion has its tests named; the card that makes it pass is in the last column. Every test is written first. A criterion that no card names on its own is made to pass by the card that closes the story's tests (**ST-API06-011-IN-01**).

| Story criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API06-011-01 | AC-API-06-05 | Given any call, accepted or refused (including 401, 413 and 429), when the reply headers are read, then `X-Request-Id` and `X-Process-Time-Ms` are present. | `TC-API06-011-P01`, `TC-API06-011-E01` | ST-API06-011-IN-01 |
| SC-API06-011-02 | AC-API-06-06 | Given a call that sends its own valid `X-Request-Id`, when the reply is read, then the same id is returned in the header and in `request_id` of the body; without one, a new id is generated. | `TC-API06-011-P02`, `TC-API06-011-E02` | ST-API06-011-IN-01 |
| SC-API06-011-03 | AC-API-06-09 | Given a check has completed, when `/metrics` is read, then each stage time is recorded in a histogram, labelled by stage and without tenant secrets or personal data. | `TC-API06-011-P03`, `TC-API06-011-E03` | ST-API06-011-IN-01 |
| SC-API06-011-04 | AC-SEC-API-06-04 (security) | Given the metrics, headers and logs of any call, when they are scanned, then no image, template, key, token, employee name or employee id appears as a value or label. | `TC-API06-011-S01` | ST-API06-011-IN-04 |
| SC-API06-011-05 | AC-SEC-API-06-10 (security) | Given a report id that belongs to another tenant, when its status or download is requested, then `NOT_FOUND`; nothing of the other tenant is shown. | `TC-API06-011-S02` | ST-API06-011-IN-05 |

Contract tests of the story (letter C):

| Contract | Test case | Written in | Made to pass by |
|---|---|---|---|
| C-API06-04 | `TC-API06-011-C04` | `backend/tests/api/test_health_routes.py, test_request_headers.py, test_reports_api.py (by contract)` | ST-API06-011-IN-01 |
| C-API06-05 | `TC-API06-011-C05` | `backend/tests/api/test_health_routes.py, test_request_headers.py, test_reports_api.py (by contract)` | ST-API06-011-IN-01 |
| C-API06-06 | `TC-API06-011-C06` | `backend/tests/api/test_health_routes.py, test_request_headers.py, test_reports_api.py (by contract)` | ST-API06-011-IN-01 |
| C-API06-07 | `TC-API06-011-C07` | `backend/tests/api/test_health_routes.py, test_request_headers.py, test_reports_api.py (by contract)` | ST-API06-011-IN-01 |
| C-API06-08 | `TC-API06-011-C08` | `backend/tests/api/test_health_routes.py, test_request_headers.py, test_reports_api.py (by contract)` | ST-API06-011-IN-01 |
| C-API06-09 | `TC-API06-011-C09` | `backend/tests/api/test_health_routes.py, test_request_headers.py, test_reports_api.py (by contract)` | ST-API06-011-IN-01 |
| C-API06-10 | `TC-API06-011-C10` | `backend/tests/api/test_health_routes.py, test_request_headers.py, test_reports_api.py (by contract)` | ST-API06-011-IN-01 |

Test layers: J is a pytest unit test beside the code; P an API test in `backend/tests/api`; E a pytest journey with httpx in `backend/tests/e2e` (DR-19); C a contract check through the API client; S a security test in `backend/tests/security`, saved under `.../test-results/security/`. Supporting tests without a case id of their own are allowed; they carry the story and the criterion.

## 3. What must exist first

The LLD of EPIC-API-06 reserves no foundation sub-tasks (no story number 000). What this story needs is already built, is built by another epic, or has a stand-in.

| Needed first | Used by cards | If it is not built yet |
|---|---|---|
| none outside this story | - | - |

Stand-ins from the LLD (section 8.1) for the slices of this story:

| Needs | From | Stand-in until it exists |
|---|---|---|
| Guards, route registry, validator, repeat protection, audit, log masking, queue schema, no-store header, outside-call client | EPIC-SEC-01 | fakes in `tests/api/support` |

## 4. Work order (test first)

Step 1 writes the failing tests of the whole story. After that every card starts by writing its own tests from that list, then writes its code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-API06-011-IN-01 | `TC-API06-011-C04`, `TC-API06-011-C05`, `TC-API06-011-C06`, `TC-API06-011-C07`, `TC-API06-011-C08`, `TC-API06-011-C09`, `TC-API06-011-C10`, `TC-API06-011-E01`, `TC-API06-011-E02`, `TC-API06-011-E03`, `TC-API06-011-P01`, `TC-API06-011-P02`, `TC-API06-011-P03`, `TC-API06-011-S01`, `TC-API06-011-S02` (the full list of the story) | test `test_health_routes.py` |
| 2 | ST-API06-011-IN-02 | supporting test (no case id) | test `test_request_headers.py` |
| 3 | ST-API06-011-IN-03 | supporting test (no case id) | test `test_reports_api.py` |
| 4 | ST-API06-011-IN-04 | `TC-API06-011-S01` | test `test_ops_security.py` |
| 5 | ST-API06-011-IN-05 | `TC-API06-011-S02` | test `test_reports_tenant_boundary.py` |
| 6 | ST-API06-011-IN-06 | supporting test (no case id) | test `test_health_service.py` |
| 7 | ST-API06-011-IN-07 | supporting test (no case id) | test `test_csv_cell_policy.py` |
| 8 | ST-API06-011-IN-08 | supporting test (no case id) | test `test_report_services.py` |

## 5. The sub-tasks

### ST-API06-011-IN-01 test_health_routes.py (test, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_health_routes.py` (New) |
| Classes and methods | test file |
| What to do | 1. Create `backend/tests/api/test_health_routes.py`: live is 200 and status only; ready is 200 only when warm and 503 otherwise; metrics format and access.<br>2. This is the card that closes the story's tests: it lists every test case of the pack; the other files fill in from it. |
| Depends on | this card writes the story's tests first |
| Test first | `TC-API06-011-C04` in `backend/tests/api/test_health_routes.py, test_request_headers.py, test_reports_api.py (by contract)`; `TC-API06-011-C05` in `backend/tests/api/test_health_routes.py, test_request_headers.py, test_reports_api.py (by contract)`; `TC-API06-011-C06` in `backend/tests/api/test_health_routes.py, test_request_headers.py, test_reports_api.py (by contract)`; `TC-API06-011-C07` in `backend/tests/api/test_health_routes.py, test_request_headers.py, test_reports_api.py (by contract)`; `TC-API06-011-C08` in `backend/tests/api/test_health_routes.py, test_request_headers.py, test_reports_api.py (by contract)`; `TC-API06-011-C09` in `backend/tests/api/test_health_routes.py, test_request_headers.py, test_reports_api.py (by contract)`; `TC-API06-011-C10` in `backend/tests/api/test_health_routes.py, test_request_headers.py, test_reports_api.py (by contract)`; `TC-API06-011-E01` in `backend/tests/e2e/test_monitoring_hookup.py`; `TC-API06-011-E02` in `backend/tests/e2e/test_monitoring_hookup.py`; `TC-API06-011-E03` in `backend/tests/e2e/test_monitoring_hookup.py`; `TC-API06-011-P01` in `backend/tests/api/test_health_routes.py, test_request_headers.py, test_reports_api.py (by contract)`; `TC-API06-011-P02` in `backend/tests/api/test_health_routes.py, test_request_headers.py, test_reports_api.py (by contract)`; `TC-API06-011-P03` in `backend/tests/api/test_health_routes.py, test_request_headers.py, test_reports_api.py (by contract)`; `TC-API06-011-S01` in `backend/tests/security/test_reports_tenant_boundary.py`; `TC-API06-011-S02` in `backend/tests/security/test_reports_tenant_boundary.py`<br>This card closes the story's tests: every other card of the story starts from this list. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.10 slice G |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-011-IN-02 test_request_headers.py (test, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_request_headers.py` (New) |
| Classes and methods | test file |
| What to do | 1. Create `backend/tests/api/test_request_headers.py`: `X-Request-Id` and `X-Process-Time-Ms` on 200, 401, 413, 429 and 503; an unsafe id is replaced; the stage block in a recognition reply. |
| Depends on | ST-API06-011-IN-01 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/tests/api/test_health_routes.py, test_request_headers.py, test_reports_api.py (by contract)` (no case id of its own; carries US-API06-011). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.10 slice G |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-011-IN-03 test_reports_api.py (test, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_reports_api.py` (New) |
| Classes and methods | test file |
| What to do | 1. Create `backend/tests/api/test_reports_api.py`: request, status, failure, download (redirect, short life, no-store), schedule create and delete, repeat request gives one job. |
| Depends on | ST-API06-011-IN-01 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/tests/api/test_health_routes.py, test_request_headers.py, test_reports_api.py (by contract)` (no case id of its own; carries US-API06-011). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.10 slice G |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-011-IN-04 test_ops_security.py (test, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_ops_security.py` (New) |
| Classes and methods | test file (S tests of the operations criteria) |
| What to do | 1. Create `backend/tests/security/test_ops_security.py` with the `S` tests of the operations criteria (AC-SEC-API-06-01 to -07).<br>2. Each is written first from the criterion's Given / When / Then and becomes real as the control cards are built. |
| Depends on | ST-API06-011-IN-01 (the story's tests are written first) |
| Test first | `TC-API06-011-S01` in `backend/tests/security/test_reports_tenant_boundary.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.10 slice G |
| OWASP | A02 · AC-SEC-API-06-04 · the S test that no image, template, key, token, employee name or id appears in metrics, headers or logs is written here; the control itself is built by ST-API06-003-BE-02 and ST-API06-004-BE-01; A09 · AC-SEC-API-06-04 · the same S test also scans the log lines of a call |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S01 of AC-SEC-API-06-04 passes, and `@owasp A02 AC-SEC-API-06-04` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-011-IN-05 test_reports_tenant_boundary.py (test, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_reports_tenant_boundary.py` (New) |
| Classes and methods | test file (S tests of the report criteria) |
| What to do | 1. Create `backend/tests/security/test_reports_tenant_boundary.py` with the `S` tests of the report criteria (AC-SEC-API-06-08 to -18): another tenant's job and schedule, role refusals, cell neutralising, signed link, audit entries. |
| Depends on | ST-API06-011-IN-01 (the story's tests are written first) |
| Test first | `TC-API06-011-S02` in `backend/tests/security/test_reports_tenant_boundary.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.10 slice G |
| OWASP | A01 · AC-SEC-API-06-10 · the S test that a report id of another tenant gives NOT_FOUND on status and download is written here; the control itself is built by ST-API06-007-BE-01 |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S02 of AC-SEC-API-06-10 passes, and `@owasp A01 AC-SEC-API-06-10` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-011-IN-06 test_health_service.py (test, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/observability/services/test_health_service.py` (New) |
| Classes and methods | test file |
| What to do | 1. Create `backend/libs/observability/services/test_health_service.py`: readiness with a false probe, a raising probe, a timing-out probe, and all good. |
| Depends on | ST-API06-011-IN-01 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/tests/api/test_health_routes.py, test_request_headers.py, test_reports_api.py (by contract)` (no case id of its own; carries US-API06-011). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.10 slice G |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-011-IN-07 test_csv_cell_policy.py (test, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/reports/policies/test_csv_cell_policy.py` (New) |
| Classes and methods | test file |
| What to do | 1. Create `backend/libs/reports/policies/test_csv_cell_policy.py`: cells starting with `=`, `+`, `-`, `@`, also after a tab or space, are written as text; numbers stay numbers. |
| Depends on | ST-API06-011-IN-01 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/tests/api/test_health_routes.py, test_request_headers.py, test_reports_api.py (by contract)` (no case id of its own; carries US-API06-011). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.10 slice G |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-011-IN-08 test_report_services.py (test, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/reports/services/test_report_services.py` (New) |
| Classes and methods | test file |
| What to do | 1. Create `backend/libs/reports/services/test_report_services.py`: request, repeat request, status, builder (test-key rows left out, partial-period line), worker failure and retry. |
| Depends on | ST-API06-011-IN-01 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/tests/api/test_health_routes.py, test_request_headers.py, test_reports_api.py (by contract)` (no case id of its own; carries US-API06-011). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.10 slice G |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-API06-011-IN-01 | AC-API-06-05, AC-API-06-06, AC-API-06-09 | TC-API06-011-C04, TC-API06-011-C05, TC-API06-011-C06, TC-API06-011-C07, TC-API06-011-C08, TC-API06-011-C09, TC-API06-011-C10, TC-API06-011-E01, TC-API06-011-E02, TC-API06-011-E03, TC-API06-011-P01, TC-API06-011-P02, TC-API06-011-P03, TC-API06-011-S01, TC-API06-011-S02 | `backend/tests/api/test_health_routes.py` | 6.10 slice G |
| ST-API06-011-IN-02 | - | supporting | `backend/tests/api/test_request_headers.py` | 6.10 slice G |
| ST-API06-011-IN-03 | - | supporting | `backend/tests/api/test_reports_api.py` | 6.10 slice G |
| ST-API06-011-IN-04 | AC-SEC-API-06-04 | TC-API06-011-S01 | `backend/tests/security/test_ops_security.py` | 6.10 slice G |
| ST-API06-011-IN-05 | AC-SEC-API-06-10 | TC-API06-011-S02 | `backend/tests/security/test_reports_tenant_boundary.py` | 6.10 slice G |
| ST-API06-011-IN-06 | - | supporting | `backend/libs/observability/services/test_health_service.py` | 6.10 slice G |
| ST-API06-011-IN-07 | - | supporting | `backend/libs/reports/policies/test_csv_cell_policy.py` | 6.10 slice G |
| ST-API06-011-IN-08 | - | supporting | `backend/libs/reports/services/test_report_services.py` | 6.10 slice G |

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
| 1 | No workflow for FR-025 or FR-026 (LLD point 14) | {blue}Add an operations workflow if ABC wants one.{/blue} | Open: suggested answer applies |
| 2 | Independent security testing not included (LLD point 15) | {blue}Keep as written (CR-baseline).{/blue} | Open: suggested answer applies |
| 3 | The E cases of this story have no reserved file. | {blue}Suggested: write them in `backend/tests/e2e/test_monitoring_hookup.py` (ST-API06-010-IN-03), or a new `backend/tests/e2e/test_ops_journeys.py` with no sub-task id.{/blue} | Open: suggested answer applies |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task id of the LLD; pseudo-code not yet written (pass 2) | Deepmindz |
