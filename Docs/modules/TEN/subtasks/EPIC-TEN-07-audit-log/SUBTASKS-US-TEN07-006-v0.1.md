# Sub-tasks US-TEN07-006 Remove entries older than the retention period

{blue}Text in blue is Suggested by Deepmindz for ABC to confirm; black text is stated in the story, the LLD, the decision register or agreed.{/blue}

## 1. Purpose and status

This document gives the developer one card for every sub-task the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test to write first and when it is done. IDs are fixed by the LLD and are not changed here.

| Item | Value |
|---|---|
| Story | US-TEN07-006 Remove entries older than the retention period (back end) |
| Epic | EPIC-TEN-07 Audit log (screen TEN-14, module M007) |
| Built from | `LLD-EPIC-TEN-07-audit-log-v0.1.md` (slices 6.5); `stories.json` of the epic; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Sub-tasks | 7 (`ST-TEN07-006-BE-01` to `ST-TEN07-006-BE-07`) |
| Acceptance criteria | 3 (1 security) |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD table its method steps come from |
| Closing card (test pack) | `ST-TEN07-006-BE-06` |
| Version | v0.1 draft, 5 December 2026 |

## 2. Acceptance criteria and tests

Test letters: J = pytest unit test; P = pytest API test; S = security test (one per security criterion); C = contract test (one per story, listed on the closing card). Test-case id form `TC-TEN07-006-<letter><nn>`.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN07-006-AC01 | AC-TEN-14-12 | Given an entry older than 3 months, when the daily retention job runs, then the entry is removed. | TC-TEN07-006-J01, TC-TEN07-006-P01 | `ST-TEN07-006-BE-01`, `ST-TEN07-006-BE-04`, `ST-TEN07-006-BE-06` |
| TEN07-006-AC02 | AC-TEN-14-13 | {blue}Given an on-premise delivery, when the retention is read, then it is 3 months until ABC says otherwise (T-D4), and the period can be changed by ABC's administrator (Q-003 suggestion). | TC-TEN07-006-J02, TC-TEN07-006-P02 | `ST-TEN07-006-BE-04`, `ST-TEN07-006-BE-06` |
| TEN07-006-AC03 | AC-SEC-TEN-14-14 | Given an entry, when anyone tries to remove it through the application, then it is refused; only the retention job removes entries. | TC-TEN07-006-S01 | `ST-TEN07-006-BE-04` |

Each security test (S) is written first from the criterion's Given / When / Then as a placeholder that becomes real as the control cards are built. It runs in the security suite and saves under `.../test-results/security/`.

## 3. What must exist first

**Sub-tasks of other stories this story builds on**

| Needs | Used by | Why |
|---|---|---|
| `ST-TEN07-002-BE-04` (log_retention_policy.py) | `ST-TEN07-006-BE-04` | `LogRetentionPolicy`: `months`, `oldest_available(now)` |

**Platform and other-epic pieces (reuse, never rebuilt here)**

| Piece | Owner | Used by | If not built yet |
|---|---|---|---|
| `AuditService` | EPIC-SEC-01 | `BE-04` | Stand-in of LLD section 8 (fake in `tests/`) |

This epic reserves no foundation sub-task (`ST-TEN07-000-..` does not exist in the LLD); the thin foundation of LLD 6.0 is reuse of platform and shared pieces.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-TEN07-006-BE-06` | all: J01, J02, P01, P02, S01 (red) | `LogRetentionTask.run` |
| 2 | `ST-TEN07-006-BE-01` | J01, P01 | `LogPartitionRepository` (Protocol): `list_partitions`, `create_partition`, ... |
| 3 | `ST-TEN07-006-BE-02` | supporting test only | `DatabaseLogPartitionRepository` (DDL only, run by the retention role) |
| 4 | `ST-TEN07-006-BE-03` | supporting test only | exports |
| 5 | `ST-TEN07-006-BE-04` | J01, J02, P01, P02, S01 | `LogPartitionService`: `ensure_ahead(now)`, `drop_expired(now)` |
| 6 | `ST-TEN07-006-BE-05` | supporting test only | `LogJobFailedException` (code JOB_FAILED) |
| 7 | `ST-TEN07-006-BE-07` | supporting test only | registers `LogRetentionTask` (daily) and `LogIntegrityTask` (daily) |

## 5. The sub-tasks

### ST-TEN07-006-BE-01 LogPartitionRepository

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/audit/repositories/log_partition/contract.py` - New |
| Classes and methods | `LogPartitionRepository` (Protocol): `list_partitions`, `create_partition`, `drop_partition` |
| What to do | 1. Write the Protocol with one method per name in the class row; each method takes the tenant as its first argument.<br>2. Add no update or delete method unless the LLD row lists it. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: J01 in `backend/tests/unit/audit/test_log_retention.py`; P01 in `backend/tests/api/audit/test_log_retention_api.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 (Slice E: retention), file table row of `ST-TEN07-006-BE-01` |
| Done when | the tests J01, P01 of story 006 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-006-BE-02 DatabaseLogPartitionRepository

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/audit/repositories/log_partition/database.py` - New |
| Classes and methods | `DatabaseLogPartitionRepository` (DDL only, run by the retention role) |
| What to do | 1. Implement each method of the Protocol; this is the only code that touches the table.<br>2. Every query is parameterised and carries the tenant filter (row-level security stays as the second lock).<br>3. Never build SQL text from a request value. |
| Depends on | `ST-TEN07-006-BE-01` |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN07-006 and the card it supports. Closing card of the story: `ST-TEN07-006-BE-06` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 (Slice E: retention), file table row of `ST-TEN07-006-BE-02` |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-006-BE-03 __init__.py

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/audit/repositories/log_partition/__init__.py` - New |
| Classes and methods | exports |
| What to do | 1. Export the contract and the database class by name so other code imports only the folder. |
| Depends on | `ST-TEN07-006-BE-02` |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN07-006 and the card it supports. Closing card of the story: `ST-TEN07-006-BE-06` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 (Slice E: retention), file table row of `ST-TEN07-006-BE-03` |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-006-BE-04 LogPartitionService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/audit/services/log_partition_service.py` - New |
| Classes and methods | `LogPartitionService`: `ensure_ahead(now)`, `drop_expired(now)` |
| What to do | 1. Read the period (3 months; on premise the configured value, {blue}start value 3 months, open point 2{/blue})<br>2. List the partitions of `verification_logs`<br>3. A partition is dropped only when its whole month is older than the period<br>4. Drop each one as the retention role; the application role cannot<br>5. Record the number removed in the job log and one audit entry (A09)<br>6. On any failure raise `LogJobFailedException`; the scheduler alerts the named owner; nothing is retried in a way that could drop a wrong partition |
| Depends on | `ST-TEN07-002-BE-04`; `ST-TEN07-006-BE-01`; `ST-TEN07-006-BE-05`; `ST-TEN07-006-BE-06`; Reuse AuditService (EPIC-SEC-01) |
| Test first | Write first: J01, J02 in `backend/tests/unit/audit/test_log_retention.py`; P01, P02 in `backend/tests/api/audit/test_log_retention_api.py`; S01 in `backend/tests/security/test_audit_log_security.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 (Slice E: retention), steps table `LogPartitionService.drop_expired(now)` |
| OWASP | A08 · AC-SEC-TEN-14-14 · Only the retention job removes entries |
| Done when | the tests J01, J02, P01, P02, S01 of story 006 pass; the security test S01 of AC-SEC-TEN-14-14 passes, and `@owasp A08 AC-SEC-TEN-14-14` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Date rule: uses the shared day helper (`ClockService` (libs/common) on the server, `lib/time.ts` in the browser); a test with the clock at 23:00 local time and one at the 00:00 IST edge. Rollback test, credential question and late call: not applicable unless named above |

### ST-TEN07-006-BE-05 LogJobFailedException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/audit/errors/log_job_failed_exception.py` - New |
| Classes and methods | `LogJobFailedException` (code JOB_FAILED) |
| What to do | 1. Create the exception with the code named in the class row; it carries the code and a plain message, no query, path or stack.<br>2. The platform exception handler turns it into the standard failure body. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN07-006 and the card it supports. Closing card of the story: `ST-TEN07-006-BE-06` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 (Slice E: retention), file table row of `ST-TEN07-006-BE-05` |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-006-BE-06 LogRetentionTask.run

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/scheduler/tasks/log_retention_task.py` - New |
| Classes and methods | `LogRetentionTask.run` |
| What to do | 1. `run` calls `LogPartitionService.ensure_ahead(now)` first, then `drop_expired(now)`.<br>2. On any failure raise `LogJobFailedException`; the scheduler alerts the named owner. |
| Depends on | `ST-TEN07-006-BE-04` |
| Test first | Closing card: write all test cases of this story first, red: J01, J02, P01, P02, S01. J in `backend/tests/unit/audit/test_log_retention.py`. P in `backend/tests/api/audit/test_log_retention_api.py`. S in `backend/tests/security/test_audit_log_security.py`. C in `backend/tests/contract/audit/test_log_retention_contract.py`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 (Slice E: retention), file table row of `ST-TEN07-006-BE-06` (steps written for this card from the LLD text below the tables) |
| Done when | the tests J01, J02, P01, P02 of story 006 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Date rule: uses the shared day helper (`ClockService` (libs/common) on the server, `lib/time.ts` in the browser); a test with the clock at 23:00 local time and one at the 00:00 IST edge. Rollback test, credential question and late call: not applicable unless named above |

### ST-TEN07-006-BE-07 LogRetentionTask

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/scheduler/main.py` - Extend (skeleton) |
| Classes and methods | registers `LogRetentionTask` (daily) and `LogIntegrityTask` (daily) |
| What to do | 1. Add one line to `create_app` that includes the router of this epic; touch nothing else in the file. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN07-006 and the card it supports. Closing card of the story: `ST-TEN07-006-BE-06` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 (Slice E: retention), file table row of `ST-TEN07-006-BE-07` |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Date rule: uses the shared day helper (`ClockService` (libs/common) on the server, `lib/time.ts` in the browser); a test with the clock at 23:00 local time and one at the 00:00 IST edge. Rollback test, credential question and late call: not applicable unless named above |

## 6. Trace

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-TEN07-006-BE-01` | TEN07-006-AC01 | J01, P01 | `contract.py` | 6.5 |
| `ST-TEN07-006-BE-02` | (supporting) | - | `database.py` | 6.5 |
| `ST-TEN07-006-BE-03` | (supporting) | - | `__init__.py` | 6.5 |
| `ST-TEN07-006-BE-04` | TEN07-006-AC01, TEN07-006-AC02, TEN07-006-AC03 | J01, J02, P01, P02, S01 | `log_partition_service.py` | 6.5 |
| `ST-TEN07-006-BE-05` | (supporting) | - | `log_job_failed_exception.py` | 6.5 |
| `ST-TEN07-006-BE-06` | TEN07-006-AC01, TEN07-006-AC02 | J01, J02, P01, P02 | `log_retention_task.py` | 6.5 |
| `ST-TEN07-006-BE-07` | (supporting) | - | `main.py` | 6.5 |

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
| 1 | TBD-Future: on-premise retention (Q-003, Appendix B point 2); retention of administrator audit (point 7) | {blue}`LogRetentionPolicy.months` reading `AuditSettings.retention_months` 3 months; 12 months for the administrator audit stays suggested and is not built here ABC{/blue} | Open |
| 2 | The LLD reserves no separate test sub-task for this story. The closing card is `ST-TEN07-006-BE-06`; test file paths are Suggested (LLD section 10 names the tools only). | {blue}Keep the closing card as chosen; if the team wants test sub-tasks, add them at sprint planning without changing a reserved id.{/blue} | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task, pseudo-code pending (pass 2) | Deepmindz |
