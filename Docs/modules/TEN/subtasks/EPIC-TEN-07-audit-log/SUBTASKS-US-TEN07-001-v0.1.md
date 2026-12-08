# Sub-tasks US-TEN07-001 Record one row per check in a log nobody can change

{blue}Text in blue is Suggested by Deepmindz for ABC to confirm; black text is stated in the story, the LLD, the decision register or agreed.{/blue}

## 1. Purpose and status

This document gives the developer one card for every sub-task the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test to write first and when it is done. IDs are fixed by the LLD and are not changed here.

| Item | Value |
|---|---|
| Story | US-TEN07-001 Record one row per check in a log nobody can change (back end) |
| Epic | EPIC-TEN-07 Audit log (screen TEN-14, module M007) |
| Built from | `LLD-EPIC-TEN-07-audit-log-v0.1.md` (slices 6.1); `stories.json` of the epic; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Sub-tasks | 11 (`ST-TEN07-001-BE-01` to `ST-TEN07-001-BE-11`) |
| Acceptance criteria | 6 (2 security) |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD table its method steps come from |
| Closing card (test pack) | `ST-TEN07-001-BE-07` |
| Version | v0.1 draft, 5 December 2026 |

## 2. Acceptance criteria and tests

Test letters: J = pytest unit test; P = pytest API test; S = security test (one per security criterion); C = contract test (one per story, listed on the closing card). Test-case id form `TC-TEN07-001-<letter><nn>`.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN07-001-AC01 | AC-TEN-14-01 | Given a check has been made, when the log is written, then it holds one row with time, key (prefix), employee, group, outcome, reason code, score and time taken. | TC-TEN07-001-J01, TC-TEN07-001-P01 | `ST-TEN07-001-BE-01`, `ST-TEN07-001-BE-02`, `ST-TEN07-001-BE-03`, `ST-TEN07-001-BE-05`, `ST-TEN07-001-BE-07` |
| TEN07-001-AC02 | AC-TEN-14-03 | Given any row, reply or export of this epic, when it is read, then no photo and no face data is in it. | TC-TEN07-001-J02, TC-TEN07-001-P02 | `ST-TEN07-001-BE-02`, `ST-TEN07-001-BE-03`, `ST-TEN07-001-BE-07` |
| TEN07-001-AC03 | AC-TEN-14-04 | Given the log, when anyone looks for a way to edit or delete an entry, then the service has no update or delete method and the API has no route for it. | TC-TEN07-001-J03, TC-TEN07-001-P03 | `ST-TEN07-001-BE-04`, `ST-TEN07-001-BE-05`, `ST-TEN07-001-BE-07` |
| TEN07-001-AC04 | AC-TEN-14-14 | {blue}Given an employee whose data was deleted, when earlier rows are read, then they remain for the retention period, hold the employee ID only and no face data (T-D6). | TC-TEN07-001-J04, TC-TEN07-001-P04 | `ST-TEN07-001-BE-01`, `ST-TEN07-001-BE-02`, `ST-TEN07-001-BE-05` |
| TEN07-001-AC05 | AC-SEC-TEN-14-12 | Given any reply, row, detail panel, log line or export, when it is read, then it holds no photo, no face template, no password, no key secret and no token; the key shows its prefix only. | TC-TEN07-001-S01 | `ST-TEN07-001-BE-07` |
| TEN07-001-AC06 | AC-SEC-TEN-14-14 | Given an existing entry, when anyone tries to change or remove it through the application, then the attempt is refused and any change made behind the application is detected; only the retention job removes entries. | TC-TEN07-001-S02 | `ST-TEN07-001-BE-04`, `ST-TEN07-001-BE-08` |

Each security test (S) is written first from the criterion's Given / When / Then as a placeholder that becomes real as the control cards are built. It runs in the security suite and saves under `.../test-results/security/`.

## 3. What must exist first

**Sub-tasks of other stories this story builds on**

| Needs | Used by | Why |
|---|---|---|
| `ST-TEN07-002-BE-01` (audit.py) | `ST-TEN07-001-BE-08` | `AuditSettings` (retention months, deployment, page limits, export limits, curso |

**Platform and other-epic pieces (reuse, never rebuilt here)**

| Piece | Owner | Used by | If not built yet |
|---|---|---|---|
| `ClockService` | libs/common | `BE-07` | Stand-in of LLD section 8 (fake in `tests/`) |

This epic reserves no foundation sub-task (`ST-TEN07-000-..` does not exist in the LLD); the thin foundation of LLD 6.0 is reuse of platform and shared pieces.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-TEN07-001-BE-07` | all: J01, J02, J03, J04, P01, P02, P03, P04, S01, S02 (red) | `CheckLogService.write(tenant_id, facts)` (the read methods are rows of slice B) |
| 2 | `ST-TEN07-001-BE-01` | J01, J04, P01, P04 | `upgrade`, `downgrade`: table `verification_logs` partitioned by month, indexes, ... |
| 3 | `ST-TEN07-001-BE-02` | J01, J02, J04, P01, P02, P04 | `CheckLogModel` (columns of the table; no image, template or secret column) |
| 4 | `ST-TEN07-001-BE-03` | J01, J02, P01, P02 | `CheckFacts` (frozen dataclass, the only input of `write`; plain data, not a table) |
| 5 | `ST-TEN07-001-BE-04` | J03, P03, S02 | `CheckLogRepository` (Protocol): `add`, `page`, `get_one`, `stream` |
| 6 | `ST-TEN07-001-BE-05` | J01, J03, J04, P01, P03, P04 | `DatabaseCheckLogRepository`: `add`, `page`, `get_one`, `stream` (the only code that ... |
| 7 | `ST-TEN07-001-BE-06` | supporting test only | exports `CheckLogRepository`, `DatabaseCheckLogRepository` |
| 8 | `ST-TEN07-001-BE-08` | S02 | `CheckLogSealService`: `row_mac`, `seal_day`, `verify_day` |
| 9 | `ST-TEN07-001-BE-09` | supporting test only | `LogWriteFailedException` (code LOG_WRITE_FAILED) |
| 10 | `ST-TEN07-001-BE-10` | supporting test only | `LogIntegrityTask.run`: daily check of yesterday's rows, seal of the day |
| 11 | `ST-TEN07-001-BE-11` | supporting test only | `__all__` gets the public names of this epic |

## 5. The sub-tasks

### ST-TEN07-001-BE-01 upgrade

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/migrations/versions/0005_verification_logs.py` - New |
| Classes and methods | `upgrade`, `downgrade`: table `verification_logs` partitioned by month, indexes, row-level security, INSERT and SELECT only for the application role |
| What to do | 1. Create the migration `0013_verification_logs.py` (register DR-11).<br>2. `upgrade`: create `verification_logs` partitioned by month on `created_at`, primary key `(id, created_at)`; columns of LLD 5.2 plus `gate_figures` (JSON) and `is_test` (DR-12); no image, template or secret column.<br>3. Create the indexes `(tenant_id, created_at desc)`, `(tenant_id, outcome, created_at)` and `(tenant_id, request_id)`, and the first three monthly partitions.<br>4. Turn on row-level security with the policy `tenant_id = current_setting('app.tenant_id')`.<br>5. Grant INSERT and SELECT only to the application role; no UPDATE, DELETE or TRUNCATE. Create the separate retention role that owns partition drops (LLD open point 20).<br>6. `downgrade`: drop what `upgrade` made; test upgrade, downgrade, upgrade on an empty database. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: J01, J04 in `backend/tests/unit/audit/test_check_log_write.py`; P01, P04 in `backend/tests/api/audit/test_check_log_write_api.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (Slice A: write one row per check), file table row of `ST-TEN07-001-BE-01` (steps written for this card from the LLD text below the tables) |
| Decision register | DR-11: the migration file is `backend/migrations/versions/0013_verification_logs.py` (LLD says `0005_verification_logs.py`). DR-12: the table also gets `gate_figures` (JSON) and `is_test` (LLD lists only `strictness_used`, `liveness_pass_mark`, `photos_count`, `row_mac`; LLD says these four only). |
| Done when | the tests J01, J04, P01, P04 of story 001 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-001-BE-02 CheckLogModel

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/audit/models/check_log_model.py` - New |
| Classes and methods | `CheckLogModel` (columns of the table; no image, template or secret column) |
| What to do | 1. Create the class named above in this file with the fields listed in the LLD (section 5.2 for the table, the story fields for plain data).<br>2. Keep every field plain data. No field for a photo, face template, password, key secret or token.<br>3. Make the plain-data classes frozen so a value cannot be changed after it is built. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: J01, J02, J04 in `backend/tests/unit/audit/test_check_log_write.py`; P01, P02, P04 in `backend/tests/api/audit/test_check_log_write_api.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (Slice A: write one row per check), file table row of `ST-TEN07-001-BE-02` |
| Decision register | DR-12: the model carries `gate_figures` and `is_test` besides the LLD columns (LLD says they are not there). |
| Done when | the tests J01, J02, J04, P01, P02, P04 of story 001 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-001-BE-03 CheckFacts

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/audit/models/check_facts_model.py` - New |
| Classes and methods | `CheckFacts` (frozen dataclass, the only input of `write`; plain data, not a table) |
| What to do | 1. Create the class named above in this file with the fields listed in the LLD (section 5.2 for the table, the story fields for plain data).<br>2. Keep every field plain data. No field for a photo, face template, password, key secret or token.<br>3. Make the plain-data classes frozen so a value cannot be changed after it is built. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: J01, J02 in `backend/tests/unit/audit/test_check_log_write.py`; P01, P02 in `backend/tests/api/audit/test_check_log_write_api.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (Slice A: write one row per check), file table row of `ST-TEN07-001-BE-03` |
| Decision register | DR-12: `CheckFacts` gets `gate_figures` and `is_test` (LLD says neither exists). |
| Done when | the tests J01, J02, P01, P02 of story 001 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-001-BE-04 CheckLogRepository

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/audit/repositories/check_log/contract.py` - New |
| Classes and methods | `CheckLogRepository` (Protocol): `add`, `page`, `get_one`, `stream` |
| What to do | 1. Write the Protocol with one method per name in the class row; each method takes the tenant as its first argument.<br>2. Add no update or delete method unless the LLD row lists it. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: J03 in `backend/tests/unit/audit/test_check_log_write.py`; P03 in `backend/tests/api/audit/test_check_log_write_api.py`; S02 in `backend/tests/security/test_audit_log_security.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (Slice A: write one row per check), file table row of `ST-TEN07-001-BE-04` |
| OWASP | A08 · AC-SEC-TEN-14-14 · Application role has INSERT and SELECT only; no update or delete method exists |
| Done when | the tests J03, P03, S02 of story 001 pass; the security test S02 of AC-SEC-TEN-14-14 passes, and `@owasp A08 AC-SEC-TEN-14-14` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-001-BE-05 DatabaseCheckLogRepository

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/audit/repositories/check_log/database.py` - New |
| Classes and methods | `DatabaseCheckLogRepository`: `add`, `page`, `get_one`, `stream` (the only code that touches the table; every method takes the tenant) |
| What to do | 1. Implement each method of the Protocol; this is the only code that touches the table.<br>2. Every query is parameterised and carries the tenant filter (row-level security stays as the second lock).<br>3. Never build SQL text from a request value. |
| Depends on | `ST-TEN07-001-BE-04`; `ST-TEN07-001-BE-02`; `ST-TEN07-001-BE-03` |
| Test first | Write first: J01, J03, J04 in `backend/tests/unit/audit/test_check_log_write.py`; P01, P03, P04 in `backend/tests/api/audit/test_check_log_write_api.py`. Test cases are named in section 2. Security test of AC-SEC-TEN-14-07 is TC-TEN07-002-S06, TC-TEN07-015-S03 (written in that story) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (Slice A: write one row per check), file table row of `ST-TEN07-001-BE-05` |
| OWASP | A03 · AC-SEC-TEN-14-07 · Hostile strings are plain text: parameterised query only |
| Done when | the tests J01, J03, J04, P01, P03, P04 of story 001 pass; the security test TC-TEN07-002-S06 of AC-SEC-TEN-14-07 passes, and `@owasp A03 AC-SEC-TEN-14-07` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-001-BE-06 CheckLogRepository

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/audit/repositories/check_log/__init__.py` - New |
| Classes and methods | exports `CheckLogRepository`, `DatabaseCheckLogRepository` |
| What to do | 1. Export the contract and the database class by name so other code imports only the folder. |
| Depends on | `ST-TEN07-001-BE-05` |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN07-001 and the card it supports. Closing card of the story: `ST-TEN07-001-BE-07` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (Slice A: write one row per check), file table row of `ST-TEN07-001-BE-06` |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-001-BE-07 CheckLogService.write(tenant_id, facts)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/audit/services/check_log_service.py` - New |
| Classes and methods | `CheckLogService.write(tenant_id, facts)` (the read methods are rows of slice B) |
| What to do | 1. Take `facts` (a `CheckFacts` dataclass: request id, key prefix, endpoint, group id, outcome, reason code, scores, strictness used, pass mark, photos count, step times, matched employee id)<br>2. Control step (A02): refuse the write when `facts` carries a field outside the allowed list, or a value that looks like an image, template or secret (length and prefix check); raise `LogWriteFailedException`<br>3. Build the row with `tenant_id`, `created_at` = now in UTC<br>4. Compute `row_mac` over the fields and the tenant<br>5. Insert in the monthly partition on the caller's session (same transaction as the usage count)<br>6. On any database error raise `LogWriteFailedException`; the pipeline decides the check outcome; no partial row remains because the transaction rolls back |
| Depends on | `ST-TEN07-001-BE-03`; `ST-TEN07-001-BE-04`; `ST-TEN07-001-BE-08`; `ST-TEN07-001-BE-09`; Reuse ClockService (libs/common) |
| Test first | Closing card: write all test cases of this story first, red: J01, J02, J03, J04, P01, P02, P03, P04, S01, S02. J in `backend/tests/unit/audit/test_check_log_write.py`. P in `backend/tests/api/audit/test_check_log_write_api.py`. S in `backend/tests/security/test_audit_log_security.py`. C in `backend/tests/contract/audit/test_check_log_write_contract.py`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (Slice A: write one row per check), steps table `CheckLogService.write(tenant_id, facts)` |
| OWASP | A02 · AC-SEC-TEN-14-12 · No photo, template, password, key secret or token in a row, reply, detail or export; key shows its prefix only |
| Done when | the tests J01, J02, J03, P01, P02, P03, S01 of story 001 pass; the security test S01 of AC-SEC-TEN-14-12 passes, and `@owasp A02 AC-SEC-TEN-14-12` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Rollback test: the check transaction writes the log row and the usage count; a test makes the second write fail and shows the log row is undone (LOG_WRITE_FAILED), id TC-TEN07-001-P01. Date rule: `created_at` comes from `ClockService` in UTC; test with the clock at 23:00 local time. Others: not applicable (internal call, no route, no form) |

### ST-TEN07-001-BE-08 CheckLogSealService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/audit/services/check_log_seal_service.py` - New |
| Classes and methods | `CheckLogSealService`: `row_mac`, `seal_day`, `verify_day` |
| What to do | 1. Join the fixed field list in a fixed order<br>2. HMAC-SHA256 with the key from `AuditSettings` (A08) |
| Depends on | `ST-TEN07-002-BE-01`; `ST-TEN07-001-BE-04` |
| Test first | Write first: S02 in `backend/tests/security/test_audit_log_security.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (Slice A: write one row per check), steps table `CheckLogSealService.row_mac` |
| OWASP | A08 · AC-SEC-TEN-14-14 · Existing entry cannot be changed or removed through the application; a change behind it is detected |
| Decision register | DR-18: tamper rule is a row MAC plus a daily sealed digest, no hash chain (LLD says the seal entry is chained by the platform helper). |
| Done when | the tests S02 of story 001 pass; the security test S02 of AC-SEC-TEN-14-14 passes, and `@owasp A08 AC-SEC-TEN-14-14` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Date rule: uses the shared day helper (`ClockService` (libs/common) on the server, `lib/time.ts` in the browser); a test with the clock at 23:00 local time and one at the 00:00 IST edge. Rollback test, credential question and late call: not applicable unless named above |

### ST-TEN07-001-BE-09 LogWriteFailedException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/audit/errors/log_write_failed_exception.py` - New |
| Classes and methods | `LogWriteFailedException` (code LOG_WRITE_FAILED) |
| What to do | 1. Create the exception with the code named in the class row; it carries the code and a plain message, no query, path or stack.<br>2. The platform exception handler turns it into the standard failure body. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN07-001 and the card it supports. Closing card of the story: `ST-TEN07-001-BE-07` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (Slice A: write one row per check), file table row of `ST-TEN07-001-BE-09` |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-001-BE-10 LogIntegrityTask.run

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/scheduler/tasks/log_integrity_task.py` - New |
| Classes and methods | `LogIntegrityTask.run`: daily check of yesterday's rows, seal of the day |
| What to do | 1. For each tenant call `CheckLogSealService.verify_day` for yesterday.<br>2. When it returns a difference or a missing-rows flag: raise an alert to the named owner (AC-SEC-PLT-49) and write an audit entry through `AuditService.record`. Never repair a row.<br>3. Then call `seal_day` for the day: one digest of the day's row MACs, no hash chain (DR-18).<br>4. The task is registered daily in `ST-TEN07-006-BE-07`. |
| Depends on | `ST-TEN07-001-BE-07`; `ST-TEN07-001-BE-08` |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN07-001 and the card it supports. Closing card of the story: `ST-TEN07-001-BE-07` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (Slice A: write one row per check), file table row of `ST-TEN07-001-BE-10` (steps written for this card from the LLD text below the tables) |
| Decision register | DR-18: daily check and seal use the row MAC and the sealed digest, no hash chain (LLD says chained by the platform). |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Date rule: uses the shared day helper (`ClockService` (libs/common) on the server, `lib/time.ts` in the browser); a test with the clock at 23:00 local time and one at the 00:00 IST edge. Rollback test, credential question and late call: not applicable unless named above |

### ST-TEN07-001-BE-11 __all__

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/audit/__init__.py` - Extend (skeleton, empty `__all__`) |
| Classes and methods | `__all__` gets the public names of this epic |
| What to do | 1. Add the public names of this epic to `__all__`; nothing is imported from inside the library by other code (rule B17). |
| Depends on | `ST-TEN07-001-BE-07`; `ST-TEN07-001-BE-08`; `ST-TEN07-001-BE-02`; `ST-TEN07-001-BE-03` |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN07-001 and the card it supports. Closing card of the story: `ST-TEN07-001-BE-07` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 (Slice A: write one row per check), file table row of `ST-TEN07-001-BE-11` |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

## 6. Trace

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-TEN07-001-BE-01` | TEN07-001-AC01, TEN07-001-AC04 | J01, J04, P01, P04 | `0005_verification_logs.py` | 6.1 |
| `ST-TEN07-001-BE-02` | TEN07-001-AC01, TEN07-001-AC02, TEN07-001-AC04 | J01, J02, J04, P01, P02, P04 | `check_log_model.py` | 6.1 |
| `ST-TEN07-001-BE-03` | TEN07-001-AC01, TEN07-001-AC02 | J01, J02, P01, P02 | `check_facts_model.py` | 6.1 |
| `ST-TEN07-001-BE-04` | TEN07-001-AC03, TEN07-001-AC06 | J03, P03, S02 | `contract.py` | 6.1 |
| `ST-TEN07-001-BE-05` | TEN07-001-AC01, TEN07-001-AC03, TEN07-001-AC04 | J01, J03, J04, P01, P03, P04 | `database.py` | 6.1 |
| `ST-TEN07-001-BE-06` | (supporting) | - | `__init__.py` | 6.1 |
| `ST-TEN07-001-BE-07` | TEN07-001-AC01, TEN07-001-AC02, TEN07-001-AC03, TEN07-001-AC05 | J01, J02, J03, P01, P02, P03, S01 | `check_log_service.py` | 6.1 |
| `ST-TEN07-001-BE-08` | TEN07-001-AC06 | S02 | `check_log_seal_service.py` | 6.1 |
| `ST-TEN07-001-BE-09` | (supporting) | - | `log_write_failed_exception.py` | 6.1 |
| `ST-TEN07-001-BE-10` | (supporting) | - | `log_integrity_task.py` | 6.1 |
| `ST-TEN07-001-BE-11` | (supporting) | - | `__init__.py` | 6.1 |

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
| 1 | `ST-TEN07-001-BE-01`: DR-11: the migration file is `backend/migrations/versions/0013_verification_logs.py` (LLD says `0005_verification_logs.py`). | The register applies; the LLD is corrected in v0.2 | Register |
| 2 | `ST-TEN07-001-BE-01`: DR-12: the table also gets `gate_figures` (JSON) and `is_test` (LLD lists only `strictness_used`, `liveness_pass_mark`, `photos_count`, `row_mac`; LLD says these four only). | The register applies; the LLD is corrected in v0.2 | Register |
| 3 | `ST-TEN07-001-BE-02`: DR-12: the model carries `gate_figures` and `is_test` besides the LLD columns (LLD says they are not there). | The register applies; the LLD is corrected in v0.2 | Register |
| 4 | `ST-TEN07-001-BE-03`: DR-12: `CheckFacts` gets `gate_figures` and `is_test` (LLD says neither exists). | The register applies; the LLD is corrected in v0.2 | Register |
| 5 | `ST-TEN07-001-BE-08`: DR-18: tamper rule is a row MAC plus a daily sealed digest, no hash chain (LLD says the seal entry is chained by the platform helper). | The register applies; the LLD is corrected in v0.2 | Register |
| 6 | `ST-TEN07-001-BE-10`: DR-18: daily check and seal use the row MAC and the sealed digest, no hash chain (LLD says chained by the platform). | The register applies; the LLD is corrected in v0.2 | Register |
| 7 | TBD-Future: tamper rule for verification_logs and erasure on request (Appendix B points 4 and 9) | {blue}`CheckLogSealService` (row MAC and daily seal) and a flag column reserved for erasure Row MAC and daily seal as designed; no erasure ABC counsel (4), architect (9){/blue} | Open |
| 8 | The LLD reserves no separate test sub-task for this story. The closing card is `ST-TEN07-001-BE-07`; test file paths are Suggested (LLD section 10 names the tools only). | {blue}Keep the closing card as chosen; if the team wants test sub-tasks, add them at sprint planning without changing a reserved id.{/blue} | Open |
| 9 | Tamper design: DR-18 fixes row MAC plus daily sealed digest; the LLD also says the seal is chained by the platform helper (open point 14). | {blue}Use the digest only; no chain across days. Confirm with the architect.{/blue} | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task, pseudo-code pending (pass 2) | Deepmindz |
