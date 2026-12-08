# Sub-tasks US-TEN07-002 Read and filter the tenant's log (console route)

{blue}Text in blue is Suggested by Deepmindz for ABC to confirm; black text is stated in the story, the LLD, the decision register or agreed.{/blue}

## 1. Purpose and status

This document gives the developer one card for every sub-task the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test to write first and when it is done. IDs are fixed by the LLD and are not changed here.

| Item | Value |
|---|---|
| Story | US-TEN07-002 Read and filter the tenant's log (console route) (back end) |
| Epic | EPIC-TEN-07 Audit log (screen TEN-14, module M007) |
| Built from | `LLD-EPIC-TEN-07-audit-log-v0.1.md` (slices 6.2); `stories.json` of the epic; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Sub-tasks | 14 (`ST-TEN07-002-BE-01` to `ST-TEN07-002-BE-14`) |
| Acceptance criteria | 12 (8 security) |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD table its method steps come from |
| Closing card (test pack) | `ST-TEN07-002-BE-13` |
| Version | v0.1 draft, 5 December 2026 |

## 2. Acceptance criteria and tests

Test letters: J = pytest unit test; P = pytest API test; S = security test (one per security criterion); C = contract test (one per story, listed on the closing card). Test-case id form `TC-TEN07-002-<letter><nn>`.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN07-002-AC01 | AC-TEN-14-05 | Given the filters, when a time range, an employee ID, a group, an outcome or a reason code are sent (alone or together), then only the rows that match all chosen filters are returned. | TC-TEN07-002-J01, TC-TEN07-002-P01 | `ST-TEN07-002-BE-02`, `ST-TEN07-002-BE-05`, `ST-TEN07-002-BE-07`, `ST-TEN07-002-BE-10` |
| TEN07-002-AC02 | AC-TEN-14-06 | Given a signed-in user of tenant A, when they read the log through the console, then only tenant A's rows are returned. | TC-TEN07-002-J02, TC-TEN07-002-P02 | `ST-TEN07-002-BE-07`, `ST-TEN07-002-BE-13` |
| TEN07-002-AC03 | AC-TEN-14-08 | Given more rows than one page, when the list is returned, then it is paged (50 by default, at most 200) with a cursor. | TC-TEN07-002-J03, TC-TEN07-002-P03 | `ST-TEN07-002-BE-06`, `ST-TEN07-002-BE-07`, `ST-TEN07-002-BE-10`, `ST-TEN07-002-BE-11` |
| TEN07-002-AC04 | AC-TEN-14-11 | Given the cloud-hosted service, when a period older than 3 months is asked for, then no entry is returned and the reply carries the retention so the page can say so. | TC-TEN07-002-J04, TC-TEN07-002-P04 | `ST-TEN07-002-BE-02`, `ST-TEN07-002-BE-04`, `ST-TEN07-002-BE-07`, `ST-TEN07-002-BE-11` |
| TEN07-002-AC05 | AC-SEC-TEN-14-01 | Given a signed-in user of tenant A, when they change a check identifier, filter value or tenant identifier in a request to the log or detail call, then nothing of tenant B is returned, the standard error is returned and the attempt is recorded. | TC-TEN07-002-S01 | `ST-TEN07-002-BE-07` |
| TEN07-002-AC06 | AC-SEC-TEN-14-02 | Given a Viewer, when they call any write or delete on the log, then the server refuses it; reading and exporting are allowed. | TC-TEN07-002-S02 | `ST-TEN07-002-BE-13` |
| TEN07-002-AC07 | AC-SEC-TEN-14-03 | Given a Platform Super Admin or Platform Support user, when they call the tenant log, then the server refuses it until a decision gives them a right (Appendix B). | TC-TEN07-002-S03 | `ST-TEN07-002-BE-13` |
| TEN07-002-AC08 | AC-SEC-TEN-14-05 | Given a direct call that asks for entries older than the retention period, when it reaches the server, then nothing older is returned. | TC-TEN07-002-S04 | `ST-TEN07-002-BE-02` |
| TEN07-002-AC09 | AC-SEC-TEN-14-06 | Given a filter value that is not valid (an employee ID over 64 characters, a reason code with spaces or symbols, an outcome not on the list, an end before the start, or a sort or filter name not on the allowed list), when it is sent, then the server refuses it with the standard error naming the field and no query is changed. | TC-TEN07-002-S05 | `ST-TEN07-002-BE-10` |
| TEN07-002-AC10 | AC-SEC-TEN-14-07 | Given hostile strings (quote, comment, statement separator) in the Employee ID or Reason code filter, when they are sent, then they are treated as plain text and return no extra rows. | TC-TEN07-002-S06 | `ST-TEN07-002-BE-07` |
| TEN07-002-AC11 | AC-SEC-TEN-14-10 | Given a page size above 200 or more requests per minute than the key's limit, when it is sent, then it is refused or limited with the standard error (429 with the wait time for the rate). | TC-TEN07-002-S07 | `ST-TEN07-002-BE-10` |
| TEN07-002-AC12 | AC-SEC-TEN-14-16 | Given any failure of the log routes, when the server answers, then the body is the standard failure body without stack, query or path. | TC-TEN07-002-S08 | `ST-TEN07-002-BE-13` |

Each security test (S) is written first from the criterion's Given / When / Then as a placeholder that becomes real as the control cards are built. It runs in the security suite and saves under `.../test-results/security/`.

## 3. What must exist first

**Sub-tasks of other stories this story builds on**

| Needs | Used by | Why |
|---|---|---|
| `ST-TEN07-001-BE-04` (contract.py) | `ST-TEN07-002-BE-07` | `CheckLogRepository` (Protocol): `add`, `page`, `get_one`, `stream` |
| `ST-TEN07-001-BE-07` (check_log_service.py) | `ST-TEN07-002-BE-07` | `CheckLogService.write(tenant_id, facts)` (the read methods are rows of slice B) |

**Platform and other-epic pieces (reuse, never rebuilt here)**

| Piece | Owner | Used by | If not built yet |
|---|---|---|---|
| `ExceptionHandler` | EPIC-SEC-01 | `BE-13` | Stand-in of LLD section 8 (fake in `tests/`) |
| `RateLimitService` | EPIC-SEC-01 | `BE-10` | Stand-in of LLD section 8 (fake in `tests/`) |
| `RolePermissionPolicy` | EPIC-SEC-01 | `BE-13` | Stand-in of LLD section 8 (fake in `tests/`) |
| `SessionAuthenticationService` | EPIC-SEC-01 | `BE-13` | Stand-in of LLD section 8 (fake in `tests/`) |
| `TenantScopeService` | EPIC-SEC-01 | `BE-07`, `BE-13` | Stand-in of LLD section 8 (fake in `tests/`) |

This epic reserves no foundation sub-task (`ST-TEN07-000-..` does not exist in the LLD); the thin foundation of LLD 6.0 is reuse of platform and shared pieces.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-TEN07-002-BE-13` | all: J01, J02, J03, J04, P01, P02, P03, P04, S01, S02, S03, S04, S05, S06, S07, S08 (red) | `logs_router.list_logs` (guard, `LogQuerySchema`, one service call) |
| 2 | `ST-TEN07-002-BE-01` | supporting test only | `AuditSettings` (retention months, deployment, page limits, export limits, cursor and ... |
| 3 | `ST-TEN07-002-BE-02` | J01, J04, P01, P04, S04 | `LogFilterPolicy.validate(raw, now)` returns `CheckLogFilter` |
| 4 | `ST-TEN07-002-BE-03` | supporting test only | `LogOutcomePolicy`: `to_stored`, `to_view` |
| 5 | `ST-TEN07-002-BE-04` | J04, P04 | `LogRetentionPolicy`: `months`, `oldest_available(now)` |
| 6 | `ST-TEN07-002-BE-05` | J01, P01 | `CheckLogFilter`, `CheckLogRowView`, `CheckLogDetailView`, `CheckLogPage` (read shapes, ... |
| 7 | `ST-TEN07-002-BE-06` | J03, P03 | `LogCursorService`: `encode`, `decode` (signed opaque cursor) |
| 8 | `ST-TEN07-002-BE-07` | J01, J02, J03, J04, P01, P02, P03, P04, S01, S06 | `CheckLogService.read(tenant_id, flt, group_names)` |
| 9 | `ST-TEN07-002-BE-08` | supporting test only | `GroupNamePort.names(tenant_id, group_ids)` (Protocol) |
| 10 | `ST-TEN07-002-BE-09` | supporting test only | `get_group_names` (fills the port from `libs.sites`; stand-in `IdAsNameGroupNames`) |
| 11 | `ST-TEN07-002-BE-10` | J01, J03, P01, P03, S05, S07 | `LogQuerySchema` (field types and lengths), `LogQuerySchema.to_filter` |
| 12 | `ST-TEN07-002-BE-11` | J03, J04, P03, P04 | `LogRowSchema`, `LogMetaSchema`, `LogPageSchema` (reply shapes) |
| 13 | `ST-TEN07-002-BE-12` | supporting test only | `LogRowPresenter.present_page(page)` |
| 14 | `ST-TEN07-002-BE-14` | supporting test only | `create_app` includes the monitoring router |

## 5. The sub-tasks

### ST-TEN07-002-BE-01 AuditSettings

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/config/audit.py` - New |
| Classes and methods | `AuditSettings` (retention months, deployment, page limits, export limits, cursor and row-seal keys read from the environment) |
| What to do | 1. Add the settings of the class row: retention months (3), deployment, default page 50 and maximum 200, `export_max_days` 31, `export_max_rows` 100,000 (DR-18), cursor key and row-seal key.<br>2. Keys are read from the environment; none has a default value. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN07-002 and the card it supports. Closing card of the story: `ST-TEN07-002-BE-13` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 (Slice B: read and filter, and detail), file table row of `ST-TEN07-002-BE-01` (steps written for this card from the LLD text below the tables) |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Date rule: uses the shared day helper (`ClockService` (libs/common) on the server, `lib/time.ts` in the browser); a test with the clock at 23:00 local time and one at the 00:00 IST edge. Rollback test, credential question and late call: not applicable unless named above |

### ST-TEN07-002-BE-02 LogFilterPolicy.validate(raw, now)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/audit/policies/log_filter_policy.py` - New |
| Classes and methods | `LogFilterPolicy.validate(raw, now)` returns `CheckLogFilter` |
| What to do | 1. Accept only the names `from, to, employee_id, group_id, outcome, reason_code, limit, cursor, format`; any other name gives VALIDATION_ERROR naming it<br>2. `employee_id`: 1 to 64 characters of letters, digits, dash, underscore, dot; `reason_code`: `^[A-Z0-9_]{1,64}$`; `outcome` on the list of `LogOutcomePolicy`<br>3. `from`, `to` parsed as UTC ISO 8601; `to` not before `from`; otherwise VALIDATION_ERROR on the field<br>4. Clamp `from` to `LogRetentionPolicy.oldest_available(now)`; when `to` is before it the page is empty and `meta.oldest_available` says why (A01, AC-SEC-TEN-14-05)<br>5. `limit` default 50; above 200 is refused, not clamped (A04)<br>6. Return a frozen `CheckLogFilter`; values stay plain data and are passed only as query parameters |
| Depends on | `ST-TEN07-002-BE-03`; `ST-TEN07-002-BE-04` |
| Test first | Write first: J01, J04 in `backend/tests/unit/audit/test_check_log_read.py`; P01, P04 in `backend/tests/api/audit/test_check_log_read_api.py`; S04 in `backend/tests/security/test_audit_log_security.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 (Slice B: read and filter, and detail), steps table `LogQuerySchema.to_filter and LogFilterPolicy.validate(raw, now)` |
| OWASP | A01 · AC-SEC-TEN-14-05 · Nothing older than the retention period is returned, even on a direct call |
| Done when | the tests J01, J04, P01, P04, S04 of story 002 pass; the security test S04 of AC-SEC-TEN-14-05 passes, and `@owasp A01 AC-SEC-TEN-14-05` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Date rule: uses the shared day helper (`ClockService` (libs/common) on the server, `lib/time.ts` in the browser); a test with the clock at 23:00 local time and one at the 00:00 IST edge. Rollback test, credential question and late call: not applicable unless named above |

### ST-TEN07-002-BE-03 LogOutcomePolicy

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/audit/policies/log_outcome_policy.py` - New |
| Classes and methods | `LogOutcomePolicy`: `to_stored`, `to_view` |
| What to do | 1. `to_stored`: turn a view outcome of the filter into the stored predicate.<br>2. `to_view`: matched gives verified; rejected with a spoof code gives spoof_blocked; rejected with another code, or error, gives refused; no-match gives not_matched (shown on the row; the filter accepts it only after LLD open point 3).<br>3. Read the spoof codes from `RejectionCode` (DR-16). |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN07-002 and the card it supports. Closing card of the story: `ST-TEN07-002-BE-13` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 (Slice B: read and filter, and detail), file table row of `ST-TEN07-002-BE-03` (steps written for this card from the LLD text below the tables) |
| Decision register | DR-16: spoof codes are read from `RejectionCode` (SPOOF_SUSPECTED mapped to the Annex D code); LLD says a list held in the policy. |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-002-BE-04 LogRetentionPolicy

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/audit/policies/log_retention_policy.py` - New |
| Classes and methods | `LogRetentionPolicy`: `months`, `oldest_available(now)` |
| What to do | 1. `months`: read `AuditSettings` retention months (3 for the cloud).<br>2. `oldest_available(now)`: the first moment that may still be read; the read side and the retention job both use it (AC-SEC-TEN-14-05). |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: J04 in `backend/tests/unit/audit/test_check_log_read.py`; P04 in `backend/tests/api/audit/test_check_log_read_api.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 (Slice B: read and filter, and detail), file table row of `ST-TEN07-002-BE-04` (steps written for this card from the LLD text below the tables) |
| Done when | the tests J04, P04 of story 002 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Date rule: uses the shared day helper (`ClockService` (libs/common) on the server, `lib/time.ts` in the browser); a test with the clock at 23:00 local time and one at the 00:00 IST edge. Rollback test, credential question and late call: not applicable unless named above |

### ST-TEN07-002-BE-05 CheckLogFilter

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/audit/models/check_log_view_model.py` - New |
| Classes and methods | `CheckLogFilter`, `CheckLogRowView`, `CheckLogDetailView`, `CheckLogPage` (read shapes, plain data) |
| What to do | 1. Create the class named above in this file with the fields listed in the LLD (section 5.2 for the table, the story fields for plain data).<br>2. Keep every field plain data. No field for a photo, face template, password, key secret or token.<br>3. Make the plain-data classes frozen so a value cannot be changed after it is built. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: J01 in `backend/tests/unit/audit/test_check_log_read.py`; P01 in `backend/tests/api/audit/test_check_log_read_api.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 (Slice B: read and filter, and detail), file table row of `ST-TEN07-002-BE-05` |
| Done when | the tests J01, P01 of story 002 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-002-BE-06 LogCursorService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/audit/services/log_cursor_service.py` - New |
| Classes and methods | `LogCursorService`: `encode`, `decode` (signed opaque cursor) |
| What to do | 1. `encode`: pack the created time and the id of the last row, sign them with the cursor key, return one opaque text.<br>2. `decode`: check the signature; a bad or changed cursor gives VALIDATION_ERROR on `cursor`. |
| Depends on | `ST-TEN07-002-BE-02`; `ST-TEN07-002-BE-03`; `ST-TEN07-002-BE-04` |
| Test first | Write first: J03 in `backend/tests/unit/audit/test_check_log_read.py`; P03 in `backend/tests/api/audit/test_check_log_read_api.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 (Slice B: read and filter, and detail), file table row of `ST-TEN07-002-BE-06` (steps written for this card from the LLD text below the tables) |
| Done when | the tests J03, P03 of story 002 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-002-BE-07 CheckLogService.read(tenant_id, flt, group_names)

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/audit/services/check_log_service.py` - New (same file as `write`) |
| Classes and methods | `CheckLogService.read(tenant_id, flt, group_names)` |
| What to do | 1. Decode the cursor when given; a bad signature gives VALIDATION_ERROR on `cursor`<br>2. Map the outcome filter to the stored predicate<br>3. Run one parameterised query with the tenant, the period, the filters, order `created_at desc, id desc`, `limit + 1` rows (A01, A03)<br>4. Resolve group names for the ids on the page in one call<br>5. Build `CheckLogRowView` rows (outcome mapped to the view value, employee empty when null)<br>6. Make the next cursor from the last row when there is one more<br>7. Return `CheckLogPage` with `meta` (retention months, deployment, oldest available) |
| Depends on | `ST-TEN07-001-BE-04`; `ST-TEN07-001-BE-07`; `ST-TEN07-002-BE-03`; `ST-TEN07-002-BE-04`; `ST-TEN07-002-BE-05`; `ST-TEN07-002-BE-06`; `ST-TEN07-002-BE-08`; `ST-TEN07-002-BE-02`; Reuse TenantScopeService (EPIC-SEC-01) |
| Test first | Write first: J01, J02, J03, J04 in `backend/tests/unit/audit/test_check_log_read.py`; P01, P02, P03, P04 in `backend/tests/api/audit/test_check_log_read_api.py`; S01, S06 in `backend/tests/security/test_audit_log_security.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 (Slice B: read and filter, and detail), steps table `CheckLogService.read(tenant_id, flt, group_names)` |
| OWASP | A01 · AC-SEC-TEN-14-01 · Tenant comes from the session, every query filtered by tenant; foreign check or tenant id gives nothing / A03 · AC-SEC-TEN-14-07 · they are treated as plain text and return no extra rows (built here for this story; the LLD 7a row sits on another card) |
| Done when | the tests J01, J02, J03, J04, P01, P02, P03, P04, S01, S06 of story 002 pass; the security test S01 of AC-SEC-TEN-14-01 and S06 of AC-SEC-TEN-14-07 passes, and `@owasp A01 AC-SEC-TEN-14-01 @owasp A03 AC-SEC-TEN-14-07` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-002-BE-08 GroupNamePort.names(tenant_id, group_ids)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/audit/ports/group_name_port.py` - New |
| Classes and methods | `GroupNamePort.names(tenant_id, group_ids)` (Protocol) |
| What to do | 1. Write the `GroupNamePort` Protocol: `names(tenant_id, group_ids)` returns a map of id to name.<br>2. `libs/audit` does not import `libs/sites` (layer rule); the app fills the port. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN07-002 and the card it supports. Closing card of the story: `ST-TEN07-002-BE-13` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 (Slice B: read and filter, and detail), file table row of `ST-TEN07-002-BE-08` (steps written for this card from the LLD text below the tables) |
| Decision register | DR-08: the group id is the `site_id` as text; the `groups` table is not built. |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-002-BE-09 get_group_names

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/dependencies/group_name_dependency.py` - New |
| Classes and methods | `get_group_names` (fills the port from `libs.sites`; stand-in `IdAsNameGroupNames`) |
| What to do | 1. `get_group_names` returns the port filled from the `sites` table through `libs.sites` (group id is the site id as text, DR-08).<br>2. Until EPIC-TEN-04 exists, return `IdAsNameGroupNames` (the id is shown as the name). |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN07-002 and the card it supports. Closing card of the story: `ST-TEN07-002-BE-13` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 (Slice B: read and filter, and detail), file table row of `ST-TEN07-002-BE-09` (steps written for this card from the LLD text below the tables) |
| Decision register | DR-08: names come from the `sites` table through EPIC-TEN-04. |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Branch table: each answer class (400, 401, 403, 405, 429, 500, network) has one test, ids TC-TEN07-002-S01 to S08 and the P/E cases of section 2. Rollback test, credential question and late call: not applicable unless named above |

### ST-TEN07-002-BE-10 LogQuerySchema

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/schemas/monitoring/log_query_schema.py` - New |
| Classes and methods | `LogQuerySchema` (field types and lengths), `LogQuerySchema.to_filter` |
| What to do | 1. Accept only the names `from, to, employee_id, group_id, outcome, reason_code, limit, cursor, format`; any other name gives VALIDATION_ERROR naming it<br>2. `employee_id`: 1 to 64 characters of letters, digits, dash, underscore, dot; `reason_code`: `^[A-Z0-9_]{1,64}$`; `outcome` on the list of `LogOutcomePolicy`<br>3. `from`, `to` parsed as UTC ISO 8601; `to` not before `from`; otherwise VALIDATION_ERROR on the field<br>4. Clamp `from` to `LogRetentionPolicy.oldest_available(now)`; when `to` is before it the page is empty and `meta.oldest_available` says why (A01, AC-SEC-TEN-14-05)<br>5. `limit` default 50; above 200 is refused, not clamped (A04)<br>6. Return a frozen `CheckLogFilter`; values stay plain data and are passed only as query parameters |
| Depends on | `ST-TEN07-002-BE-02`; `ST-TEN07-002-BE-03`; `ST-TEN07-002-BE-04`; Reuse RateLimitService (EPIC-SEC-01) |
| Test first | Write first: J01, J03 in `backend/tests/unit/audit/test_check_log_read.py`; P01, P03 in `backend/tests/api/audit/test_check_log_read_api.py`; S05, S07 in `backend/tests/security/test_audit_log_security.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 (Slice B: read and filter, and detail), steps table `LogQuerySchema.to_filter and LogFilterPolicy.validate(raw, now)` |
| OWASP | A03 · AC-SEC-TEN-14-06 · Invalid filter value, unknown filter or sort name, end before start: refused naming the field / A04 · AC-SEC-TEN-14-10 · Page size above 200 refused; rate per minute limited (429 with the wait time) |
| Done when | the tests J01, J03, P01, P03, S05, S07 of story 002 pass; the security test S05 of AC-SEC-TEN-14-06 and S07 of AC-SEC-TEN-14-10 passes, and `@owasp A03 AC-SEC-TEN-14-06 @owasp A04 AC-SEC-TEN-14-10` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-002-BE-11 LogRowSchema

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/monitoring/log_page_schema.py` - New |
| Classes and methods | `LogRowSchema`, `LogMetaSchema`, `LogPageSchema` (reply shapes) |
| What to do | 1. Write the schema classes named in the class row with types, lengths and allowed characters from the story's field tables.<br>2. Refuse unknown names; the error names the field. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: J03, J04 in `backend/tests/unit/audit/test_check_log_read.py`; P03, P04 in `backend/tests/api/audit/test_check_log_read_api.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 (Slice B: read and filter, and detail), file table row of `ST-TEN07-002-BE-11` |
| Done when | the tests J03, J04, P03, P04 of story 002 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-002-BE-12 LogRowPresenter.present_page(page)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/presenters/log_row_presenter.py` - New |
| Classes and methods | `LogRowPresenter.present_page(page)` |
| What to do | 1. Shape the reply from the service view with the allowed fields only.<br>2. Drop anything not on the list; no secret, no image, no stack text. |
| Depends on | `ST-TEN07-002-BE-10`; `ST-TEN07-002-BE-11`; `ST-TEN07-002-BE-05` |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN07-002 and the card it supports. Closing card of the story: `ST-TEN07-002-BE-13`. Security test of AC-SEC-TEN-14-12 is TC-TEN07-001-S01, TC-TEN07-003-S02 (written in that story) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 (Slice B: read and filter, and detail), file table row of `ST-TEN07-002-BE-12` |
| OWASP | A02 · AC-SEC-TEN-14-12 · Reply shapes carry only the allowed fields |
| Done when | its supporting unit test passes and the closing card's tests do not break; the security test TC-TEN07-001-S01 of AC-SEC-TEN-14-12 passes, and `@owasp A02 AC-SEC-TEN-14-12` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-002-BE-13 logs_router.list_logs

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/monitoring/logs_router.py` - Extend (skeleton, `APIRouter(prefix="/logs")`) |
| Classes and methods | `logs_router.list_logs` (guard, `LogQuerySchema`, one service call) |
| What to do | 1. Guard: session valid and role 20001 or 20002; platform roles refused (A01)<br>2. Tenant from the session, never from the request<br>3. Schema: types, lengths, characters, `limit` at most 200<br>4. Turn the schema into a checked filter<br>5. `format=csv` goes to slice C, otherwise one call<br>6. Shape the reply, no secret |
| Depends on | `ST-TEN07-002-BE-07`; `ST-TEN07-002-BE-12`; `ST-TEN07-002-BE-10`; `ST-TEN07-002-BE-11`; `ST-TEN07-002-BE-06`; Reuse SessionAuthenticationService (EPIC-SEC-01); Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse TenantScopeService (EPIC-SEC-01); Reuse ExceptionHandler (EPIC-SEC-01) |
| Test first | Closing card: write all test cases of this story first, red: J01, J02, J03, J04, P01, P02, P03, P04, S01, S02, S03, S04, S05, S06, S07, S08. J in `backend/tests/unit/audit/test_check_log_read.py`. P in `backend/tests/api/audit/test_check_log_read_api.py`. S in `backend/tests/security/test_audit_log_security.py`. C in `backend/tests/contract/audit/test_check_log_read_contract.py`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 (Slice B: read and filter, and detail), steps table `logs_router.list_logs` |
| OWASP | A01 · AC-SEC-TEN-14-02 · Viewer may read and export; no write route exists; any write is refused / A01 · AC-SEC-TEN-14-03 · Platform Super Admin and Support are refused on the tenant log / A05 · AC-SEC-TEN-14-16 · Any failure of the log routes gives the standard failure body: no stack, query or path |
| Decision register | DR-10: failure body by `ErrorBodyService` and `ErrorPresenter` (LLD says `ExceptionHandler`; LLD says the standard body only). DR-20 v0.2: platform roles refused (as LLD); the Viewer may read and export (as LLD). |
| Done when | the tests J02, P02, S02, S03, S08 of story 002 pass; the security test S02 of AC-SEC-TEN-14-02 and S03 of AC-SEC-TEN-14-03 and S08 of AC-SEC-TEN-14-16 passes, and `@owasp A01 AC-SEC-TEN-14-02 @owasp A01 AC-SEC-TEN-14-03 @owasp A05 AC-SEC-TEN-14-16` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Branch table: each answer class (400, 401, 403, 405, 429, 500, network) has one test, ids TC-TEN07-002-S01 to S08 and the P/E cases of section 2; Identifiers in the path: no path identifier on this route (query values only, each checked by the schema); the route is added to the hostile-input sweep and to the company-scope manifest (EPIC-SEC-01). Rollback test, credential question and late call: not applicable unless named above |

### ST-TEN07-002-BE-14 create_app

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/main.py` - Extend (skeleton, `create_app` not built) |
| Classes and methods | `create_app` includes the monitoring router |
| What to do | 1. Add one line to `create_app` that includes the router of this epic; touch nothing else in the file. |
| Depends on | `ST-TEN07-002-BE-13` |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN07-002 and the card it supports. Closing card of the story: `ST-TEN07-002-BE-13` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 (Slice B: read and filter, and detail), file table row of `ST-TEN07-002-BE-14` |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

## 6. Trace

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-TEN07-002-BE-01` | (supporting) | - | `audit.py` | 6.2 |
| `ST-TEN07-002-BE-02` | TEN07-002-AC01, TEN07-002-AC04, TEN07-002-AC08 | J01, J04, P01, P04, S04 | `log_filter_policy.py` | 6.2 |
| `ST-TEN07-002-BE-03` | (supporting) | - | `log_outcome_policy.py` | 6.2 |
| `ST-TEN07-002-BE-04` | TEN07-002-AC04 | J04, P04 | `log_retention_policy.py` | 6.2 |
| `ST-TEN07-002-BE-05` | TEN07-002-AC01 | J01, P01 | `check_log_view_model.py` | 6.2 |
| `ST-TEN07-002-BE-06` | TEN07-002-AC03 | J03, P03 | `log_cursor_service.py` | 6.2 |
| `ST-TEN07-002-BE-07` | TEN07-002-AC01, TEN07-002-AC02, TEN07-002-AC03, TEN07-002-AC04, TEN07-002-AC05, TEN07-002-AC10 | J01, J02, J03, J04, P01, P02, P03, P04, S01, S06 | `check_log_service.py` | 6.2 |
| `ST-TEN07-002-BE-08` | (supporting) | - | `group_name_port.py` | 6.2 |
| `ST-TEN07-002-BE-09` | (supporting) | - | `group_name_dependency.py` | 6.2 |
| `ST-TEN07-002-BE-10` | TEN07-002-AC01, TEN07-002-AC03, TEN07-002-AC09, TEN07-002-AC11 | J01, J03, P01, P03, S05, S07 | `log_query_schema.py` | 6.2 |
| `ST-TEN07-002-BE-11` | TEN07-002-AC03, TEN07-002-AC04 | J03, J04, P03, P04 | `log_page_schema.py` | 6.2 |
| `ST-TEN07-002-BE-12` | (supporting) | - | `log_row_presenter.py` | 6.2 |
| `ST-TEN07-002-BE-13` | TEN07-002-AC02, TEN07-002-AC06, TEN07-002-AC07, TEN07-002-AC12 | J02, P02, S02, S03, S08 | `logs_router.py` | 6.2 |
| `ST-TEN07-002-BE-14` | (supporting) | - | `main.py` | 6.2 |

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
| 1 | `ST-TEN07-002-BE-03`: DR-16: spoof codes are read from `RejectionCode` (SPOOF_SUSPECTED mapped to the Annex D code); LLD says a list held in the policy. | The register applies; the LLD is corrected in v0.2 | Register |
| 2 | `ST-TEN07-002-BE-13`: DR-10: failure body by `ErrorBodyService` and `ErrorPresenter` (LLD says `ExceptionHandler`; LLD says the standard body only). | The register applies; the LLD is corrected in v0.2 | Register |
| 3 | `ST-TEN07-002-BE-13`: DR-20 v0.2: platform roles refused (as LLD); the Viewer may read and export (as LLD). | Register agrees with the LLD | Register |
| 4 | TBD-Future: platform and Viewer rules (Appendix B point 5); outcome list (point 3) | {blue}`RolePermissionPolicy.allows`; `LogOutcomePolicy` Platform roles refused; Viewer reads; list of three plus `not_matched` on the row only Product owner{/blue} | Open |
| 5 | The LLD reserves no separate test sub-task for this story. The closing card is `ST-TEN07-002-BE-13`; test file paths are Suggested (LLD section 10 names the tools only). | {blue}Keep the closing card as chosen; if the team wants test sub-tasks, add them at sprint planning without changing a reserved id.{/blue} | Open |
| 6 | Decided 5 Dec 2026: Viewer may export (DR-20 v0.2); story and HF text stand. | {blue}No change to the cards.{/blue} | Decided |
| 7 | Console path against key-based path (LLD open point 1). | {blue}Console uses `/admin/v1/logs`; both routes call one service.{/blue} | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task, pseudo-code pending (pass 2) | Deepmindz |
