# Sub-tasks US-PLT03-002 Platform administrator: usage counts are rolled up and can be rebuilt

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026

## 1. Purpose and status

This document turns story US-PLT03-002 into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD comes later), so each card points to the LLD steps table of its method.

| Item | Value |
|---|---|
| Story | US-PLT03-002 Platform administrator: usage counts are rolled up and can be rebuilt (BE) |
| Epic | EPIC-PLT-03 Platform overview and usage |
| Goal | As a Platform Super Administrator, I want the daily and monthly counts to be rolled up on a schedule and rebuilt if lost, so that the overview and the report always show the same totals. |
| Built from | `LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md` (sections 6, 7a, 8, 10); `stories.json` US-PLT03-002; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22); skeleton `source-code` (path check only) |
| Contracts | owns: none; uses: none |
| Sub-tasks | 5 cards (002-BE-01, 002-BE-02, 002-BE-03, 002-BE-04, 002-BE-05) |
| Security criteria | 0 of 2 |
| Version | v0.1, 5 December 2026, draft for review. Blue text is Suggested - to confirm. |

## 2. Acceptance criteria and tests

The full test case id is `TC-PLT03-002-<letter><nn>`. J and P (or J and E, or P and E) count the non-security criteria in order; S counts the security criteria separately.

| Criterion | Epic criterion | Meaning | Unit test J (pytest) | API test P (pytest) | Security test S | Made to pass by |
|---|---|---|---|---|---|---|
| AC-US-PLT03-002-01 | AC-PLT-02-05 | Given the totals on the overview and the usage report for the same month, when they are compared, then they are equal. | `TC-PLT03-002-J01` | `TC-PLT03-002-P01` | - | `ST-PLT03-002-BE-03` |
| AC-US-PLT03-002-02 | AC-PLT-02-09 | {blue}Given a check that was just counted, when the overview is opened, then the figures include it within the refresh time. The refresh time is not stated.{/blue} | `TC-PLT03-002-J02` | `TC-PLT03-002-P02` | - | `ST-PLT03-002-BE-03` |

Where the tests live (file names marked Suggested are not in the LLD):

| Letter | File | Note |
|---|---|---|
| J | `backend/apps/scheduler/tasks/test_usage_rollup_task.py` | Suggested name (not in the LLD). |
| P | `backend/tests/api/test_usage_rollup_002_api.py` | Suggested name (not in the LLD). |

## 3. What must exist first

Sub-tasks of other stories of this epic that these cards use (build them first, or use the stand-in named on the card):

| Sub-task | What | Needed by |
|---|---|---|
| `ST-PLT03-001-BE-06` | `backend/libs/usage/repositories/usage_daily/contract.py` (UsageDailyRepository) | `ST-PLT03-002-BE-03` |
| `ST-PLT03-001-BE-08` | `backend/libs/usage/repositories/usage_monthly/contract.py` (UsageMonthlyRepository) | `ST-PLT03-002-BE-03` |

The test database, the fixed clock and the security test kit of EPIC-SEC-01 must be available before the first test is run.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 0 | `ST-PLT03-002-BE-03` | every test case of this story as a placeholder: J01, P01, J02, P02 | tests only (`backend/libs/usage/services/usage_rollup_service.py` and the files of section 2) |
| 1 | `ST-PLT03-002-BE-01` | supporting test beside the file | usage_rollup_state_model.py: UsageRollupStateModel |
| 2 | `ST-PLT03-002-BE-02` | supporting test beside the file | contract.py: UsageRollupStateRepository (Protocol): read, write |
| 3 | `ST-PLT03-002-BE-04` | supporting test beside the file | usage_rollup_task.py: UsageRollupTask.run, UsageRollupTask.rebuild |
| 4 | `ST-PLT03-002-BE-05` | supporting test beside the file | main.py: main (register the job, every minute) |
| 5 | `ST-PLT03-002-BE-03` | all placeholders turn real and green | closes the story's tests |

## 5. The sub-tasks

The test-pack card of this story (the card that closes its tests) is `ST-PLT03-002-BE-03`. The card order below is the LLD order.

### ST-PLT03-002-BE-01 UsageRollupStateModel

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/libs/usage/models/usage_rollup_state_model.py` - New (not in the skeleton) |
| Classes and methods | UsageRollupStateModel |
| What to do | 1. Write `UsageRollupStateModel` in `usage_rollup_state_model.py` as the table model. One row: job name, complete_up_to. Suggested (open point 6).<br>2. Names and types must match the migration card exactly (the model test compares them).<br>3. No query and no rule in the model. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/libs/usage/models/test_usage_rollup_state_model.py`; it carries story US-PLT03-002 and the criteria of the cards that use it. The card is covered by `ST-PLT03-002-BE-03`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table (row ST-PLT03-002-BE-01); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-002-BE-02 UsageRollupStateRepository

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/libs/usage/repositories/usage_rollup_state/contract.py` - New (not in the skeleton) |
| Classes and methods | UsageRollupStateRepository (Protocol): read, write |
| What to do | 1. Write the Protocol `UsageRollupStateRepository` with `the methods named in the LLD`: signatures and short doc only.<br>2. Note from the LLD: database.py and __init__.py in the same folder (same sub-task).<br>3. Services depend on this Protocol (rule B5); the database class is the next card. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/libs/usage/repositories/usage_rollup_state/test_contract.py`; it carries story US-PLT03-002 and the criteria of the cards that use it. The card is covered by `ST-PLT03-002-BE-03`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table (row ST-PLT03-002-BE-02); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-002-BE-03 UsageRollupService

| Row | Detail |
|---|---|
| Relative size | Large (6 steps, 3 method(s)) |
| Files | `backend/libs/usage/services/usage_rollup_service.py` - New (not in the skeleton). Test beside: `test_usage_rollup_service.py` |
| Classes and methods | UsageRollupService.roll_up, UsageRollupService.reconcile_month, UsageRollupService.rebuild_month |
| What to do | 1. Write `UsageRollupService` in `usage_rollup_service.py` with `roll_up, reconcile_month, rebuild_month`. test_usage_rollup_service.py beside.<br>2. Keep the class under 250 lines and every method under 30 lines (split into private helpers as the steps show).<br>3. Follow the LLD 6.2 steps of `UsageRollupService.roll_up and reconcile_month` in this order:<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 1: Read last good complete_up_to. Calls: UsageRollupStateRepository.read. Control: Failure keeps earlier totals.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 2: Find months with daily rows touched since then. Calls: UsageDailyRepository.sum_range. Control: Counts older than 3 months stay from counters.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 3: For each month, lock the monthly row. Calls: UsageMonthlyRepository.lock_month. Control: Counts written meanwhile wait, none lost.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 4: Sum the daily rows of the month and set the monthly figures. Calls: UsageDailyRepository.sum_month, UsageMonthlyRepository.set_month. Control: Overview and report read the same totals (AC-PLT-02-05).<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 5: Write the new complete_up_to in the same transaction. Calls: UsageRollupStateRepository.write. Control: One transaction; rollback test.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 6: rebuild_month: recompute one month from the daily rows (and the check log for the last 3 months through a read port when EPIC-API-06 exists). Calls: UsageRollupService.reconcile_month. Control: Single transaction. |
| Depends on | `ST-PLT03-001-BE-06`; `ST-PLT03-001-BE-08`; `ST-PLT03-002-BE-02`; `ST-PLT03-002-BE-01` |
| Test first | This card closes the story's tests. Written first, as placeholders from the Given/When/Then of each criterion: J: `TC-PLT03-002-J01`, `TC-PLT03-002-J02` in `backend/apps/scheduler/tasks/test_usage_rollup_task.py`; P: `TC-PLT03-002-P01`, `TC-PLT03-002-P02` in `backend/tests/api/test_usage_rollup_002_api.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps of `UsageRollupService.roll_up and reconcile_month` |
| Done when | the tests J01, P01, J02, P02 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30. |
| Prevention checks | Rollback test: a test makes the second write fail and shows the first is undone (LLD names `test_rollback_undoes_count` for the counter); Date rule: uses the shared day helper ClockService (back end), no hand-made date; a test with the clock at 23:00 local time (18:30 UTC) and one across midnight IST; Not applicable here: branch table, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-002-BE-04 UsageRollupTask

| Row | Detail |
|---|---|
| Relative size | Medium (one screen or one job) |
| Files | `backend/apps/scheduler/tasks/usage_rollup_task.py` - New (not in the skeleton) |
| Classes and methods | UsageRollupTask.run, UsageRollupTask.rebuild |
| What to do | 1. Write `UsageRollupTask` with `run, rebuild` in `usage_rollup_task.py`: it only calls the service and logs the result. Folder has .gitkeep only; delete it with the first file (G5).<br>2. No rule inside the task. Failures are logged without personal data and the transaction is undone. |
| Depends on | `ST-PLT03-002-BE-01`; `ST-PLT03-002-BE-02` |
| Test first | Supporting test with no TC id of its own: `backend/apps/scheduler/tasks/test_usage_rollup_task.py`; it carries story US-PLT03-002 and the criteria of the cards that use it. The card is covered by `ST-PLT03-002-BE-03`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table (row ST-PLT03-002-BE-04); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-002-BE-05 scheduler main (register the job)

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/apps/scheduler/main.py` - Extend (exists in the skeleton) |
| Classes and methods | main (register the job, every minute) |
| What to do | 1. Add only the line that registers the job in `main.py`. Only the registration line.<br>2. Test: the application starts and the route (or job) is listed. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/apps/scheduler/test_main.py`; it carries story US-PLT03-002 and the criteria of the cards that use it. The card is covered by `ST-PLT03-002-BE-03`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table (row ST-PLT03-002-BE-05); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-PLT03-002-BE-01` | - | supporting | `backend/libs/usage/models/usage_rollup_state_model.py` | 6.2 Slice B - Roll-up and rebuild (US-PLT03-002, back end) |
| `ST-PLT03-002-BE-02` | - | supporting | `backend/libs/usage/repositories/usage_rollup_state/contract.py` | 6.2 Slice B - Roll-up and rebuild (US-PLT03-002, back end) |
| `ST-PLT03-002-BE-03` | AC-US-PLT03-002-01, AC-US-PLT03-002-02 | J01, P01, J02, P02 | `backend/libs/usage/services/usage_rollup_service.py` | 6.2 Slice B - Roll-up and rebuild (US-PLT03-002, back end) |
| `ST-PLT03-002-BE-04` | - | supporting | `backend/apps/scheduler/tasks/usage_rollup_task.py` | 6.2 Slice B - Roll-up and rebuild (US-PLT03-002, back end) |
| `ST-PLT03-002-BE-05` | - | supporting | `backend/apps/scheduler/main.py` | 6.2 Slice B - Roll-up and rebuild (US-PLT03-002, back end) |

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
| 1 | `usage_rollup_state` is created in migration 0015 (ST-PLT03-001-BE-05), not by a file of this story (DR-11, DR-12). | {blue}This story's model card uses that table.{/blue} | - |
| 2 | TBD-PLT03-04: Overview route, refresh time and the contents of PLT-02 (from Decision P-D1 and Annex D). | {blue}Stand-in until it exists: One minute refresh, top 3 tenants (5 suggested){/blue} | - |
| 3 | Test file names for P, E and UX cases are not in the LLD. | {blue}As in section 2; rename at sprint planning if the project test folders differ.{/blue} | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft of the sub-tasks from the LLD v0.1 (pass 1) and decision register v0.1 |
