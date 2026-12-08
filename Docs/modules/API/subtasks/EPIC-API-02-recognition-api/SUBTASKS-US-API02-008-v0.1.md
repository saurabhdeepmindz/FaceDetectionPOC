# Sub-tasks US-API02-008: Tenant Admin sees every check in the log and the count, whatever the result

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: no screen, so no HF reference row.

## 1. Purpose and status

This document is the work list of one story. It names, for each reserved sub-task, the file, the class and method, what to do, what it needs, the test written first and when it is done. IDs come from the LLD and are not changed. Where the decision register (`docs/foundation/DECISIONS-LLD-v0.1.md`) differs from the LLD, the register wins and the card says so. The story: *As a Tenant Admin, I want one unchangeable log entry and one usage count for every verify or identify call, so that I can trace each check and my usage is correct.*

| Item | Value |
|---|---|
| Story | US-API02-008 Tenant Admin sees every check in the log and the count, whatever the result (BE) |
| Epic | EPIC-API-02 Recognition API |
| Built from | LLD-EPIC-API-02-recognition-api-v0.1.md; stories.json (v0.1); decision register DR-01..DR-22 |
| Contracts | none owned; uses C-API02-01, C-API02-02 |
| Sub-tasks (cards) | 5 (BE-01, BE-02, BE-03, BE-04, BE-05) |
| Test-pack card | ST-API02-008-BE-03 |
| Version | v0.1, 5 December 2026, draft for review |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD method steps instead. |

## 2. Acceptance criteria and tests

Test case id form: `TC-API02-008-<letter><nn>`. J = unit test (pytest, beside the code), P = API test (pytest and httpx), E = end-to-end journey (pytest and httpx in `backend/tests/e2e`, per DR-19), S = security test (one per security criterion, in `backend/tests/security`). The J, P and E numbers count the functional criteria only; the S numbers count the security criteria.

| Criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API02-008-01 | AC-API-02-18 | Given each result (matched, not matched, refused), when the call ends, then one check-log row and one usage count are written; the status codes are 200 for a completed check, 400 bad request, 401 or 403 credentials or scope, 422 refused check, 429 rate limit, 503 dependency down. | TC-API02-008-J01 (unit, `backend/libs/pipeline/services/test_check_record_rows.py`); TC-API02-008-P01 (API, `backend/tests/api/test_verify_identify.py` (class per story; file owned by ST-API02-015-IN-01)) | ST-API02-008-BE-01, ST-API02-008-BE-02, ST-API02-008-BE-04, ST-API02-008-BE-03 |
| AC-US-API02-008-02 | AC-SEC-API-02-10 | Given each verify or identify call is made, when it ends (accepted, refused or failed), then one log entry with time, tenant, key prefix, group, outcome, reason code, request ID and stage timings is written, without any image or template, and it cannot be changed afterwards; a refusal is logged as well as a success. | TC-API02-008-S01 (security test, `backend/tests/security/`) | ST-API02-008-BE-04, ST-API02-008-BE-03 |

## 3. What must exist first

This epic reserves no foundation sub-tasks with story number 000. Its thin foundation is slice 6.0 of the LLD; those cards carry their own story numbers and are listed here when this story needs them.

No card of another story is needed first.

Platform classes this story reuses and does not rebuild:

| Platform class | Used by |
|---|---|
| Reuse CallRecordService.record (EPIC-API-01) | ST-API02-008-BE-04 |
| Reuse UnitOfWork.run (EPIC-SEC-01) | ST-API02-008-BE-05 |

Stand-ins: the presence gate, the live-person check, the tenant policy, the check log and the usage counter are other epics. They are reached through ports and stand-ins of the LLD (section 8); a stand-in is bound only when `PIPELINE_STAND_INS=true` and never in the production profile.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API02-008-BE-03 | all cases of the story as placeholders: TC-API02-008-J01/TC-API02-008-P01, TC-API02-008-S01 | tests of backend/libs/pipeline/services/test_check_record_rows.py |
| 2 | ST-API02-008-BE-01 | TC-API02-008-J01, TC-API02-008-P01 | backend/libs/pipeline/ports/check_log_port.py |
| 3 | ST-API02-008-BE-02 | TC-API02-008-J01, TC-API02-008-P01 | backend/libs/pipeline/ports/check_log_fakes.py |
| 4 | ST-API02-008-BE-04 | TC-API02-008-J01, TC-API02-008-P01, TC-API02-008-S01 | CallRecordService.record |
| 5 | ST-API02-008-BE-05 | cases of the test-pack card stay green | UnitOfWork.run |

## 5. The sub-tasks

### ST-API02-008-BE-01 CallRow

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/pipeline/ports/check_log_port.py` (Extend; created by EPIC-API-01) |
| Classes and methods | CallRow (add matched, threshold_used, checks_skipped, candidate_count) |
| What to do | Write the `typing.Protocol` with the methods and data types named. No implementation. The real class of the other epic satisfies it without an adapter.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none).<br>**Per DR-12:** CallRow also carries the verification_logs columns: gate_figures (JSON), strictness_used, liveness_pass_mark, photos_count, is_test, besides matched, threshold_used, checks_skipped, candidate_count. |
| Depends on | None (no other card needed) |
| Test first | TC-API02-008-J01, TC-API02-008-P01 (written first in ST-API02-008-BE-03) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-12 value above is used, not the LLD value. |

### ST-API02-008-BE-02 LoggingUsageCounter.count

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/pipeline/ports/check_log_fakes.py` (Extend; created by EPIC-API-01) |
| Classes and methods | LoggingUsageCounter.count (stand-in: counts one per check in a structured line) |
| What to do | Write the stand-in. It is bound only when `PIPELINE_STAND_INS=true` (development and test; the production profile refuses to start with it) and marks the reply data `stand_in: true` where the LLD says so.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none).<br>**Per DR-13:** The real counter (EPIC-TEN-08) writes the daily and the monthly usage rows in the check transaction; the roll-up job recomputes the month from the daily sum and never adds. This stand-in only logs one count per check. |
| Depends on | None (no other card needed) |
| Test first | TC-API02-008-J01, TC-API02-008-P01 (written first in ST-API02-008-BE-03) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-13 value above is used, not the LLD value. |

### ST-API02-008-BE-03 TestCheckRecordRows.test_one_row_and_one_count_per_outcome

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/pipeline/services/test_check_record_rows.py` (New) |
| Classes and methods | TestCheckRecordRows.test_one_row_and_one_count_per_outcome |
| What to do | Write the tests named in Class and methods first. They fail until the cards they cover are built, and then they pass. |
| Depends on | None to start (written first). |
| Test first | Writes all cases of the story first: TC-API02-008-J01/TC-API02-008-P01, TC-API02-008-S01; named tests: TestCheckRecordRows.test_one_row_and_one_count_per_outcome |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-008-BE-04 Wire CallRecordService.record

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Extend `backend/libs/pipeline/services/check_pipeline_service.py` (the wiring site, CheckPipelineService.verify and .identify, with count on); built in backend/libs/pipeline/services/call_record_service.py (EPIC-API-01; writes through CheckLogService of EPIC-TEN-07) (not changed here) |
| Classes and methods | CallRecordService.record (platform class; contract C-API02-01; C-API02-02) |
| What to do | Do not rebuild `CallRecordService.record`. Call it from CheckPipelineService.verify and .identify, with count on (built by backend/libs/pipeline/services/call_record_service.py (EPIC-API-01; writes through CheckLogService of EPIC-TEN-07)). The card is the wiring and the test that proves the control.<br>Controls to prove: One unchangeable log row per check, accepted, refused or failed, with no image or template |
| Depends on | Reuse CallRecordService.record (EPIC-API-01) |
| Test first | TC-API02-008-J01, TC-API02-008-P01, TC-API02-008-S01 (written first in ST-API02-008-BE-03) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 reuse table (wiring row of CallRecordService.record) |
| OWASP | A09 · AC-SEC-API-02-10 · One unchangeable log row per check, accepted, refused or failed, with no image or template |
| Prevention checks | Rollback test: make the usage write fail and show the log row is undone (one unit of work). |
| Done when | the security test `S01` of `AC-SEC-API-02-10` passes, and `@owasp A09 AC-SEC-API-02-10` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-008-BE-05 Wire UnitOfWork.run

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Wiring in CallRecordService.record (log row and usage count commit together, Annex C C.6); built in backend/libs/database/services/ (EPIC-SEC-01, unit-of-work helper; name suggested) (not changed here) |
| Classes and methods | UnitOfWork.run (platform class; contract -) |
| What to do | Do not rebuild `UnitOfWork.run`. Call it from CallRecordService.record (log row and usage count commit together, Annex C C.6) (built by backend/libs/database/services/ (EPIC-SEC-01, unit-of-work helper; name suggested)). The card is the wiring and the test that proves the control.<br>Controls to prove: Log row and usage count commit together; a failed multi-step write is undone completely<br>**Per DR-13:** The log row and the daily and monthly usage rows commit together in one unit of work. |
| Depends on | Reuse UnitOfWork.run (EPIC-SEC-01) |
| Test first | No case of its own; the cases of ST-API02-008-BE-03 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 reuse table (wiring row of UnitOfWork.run) |
| OWASP | A04 · AC-SEC-API-02-11 · Log row and usage count commit together; a failed multi-step write is undone completely |
| Prevention checks | Rollback test: make the second write fail and show the first is undone; the reply is 503 and nothing is half-written. |
| Done when | the security test `TC-API02-012-S03` of `AC-SEC-API-02-11` passes, and `@owasp A04 AC-SEC-API-02-11` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-13 value above is used, not the LLD value. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API02-008-BE-01 | AC-US-API02-008-01 | TC-API02-008-J01, TC-API02-008-P01 | backend/libs/pipeline/ports/check_log_port.py | 6.4 |
| ST-API02-008-BE-02 | AC-US-API02-008-01 | TC-API02-008-J01, TC-API02-008-P01 | backend/libs/pipeline/ports/check_log_fakes.py | 6.4 |
| ST-API02-008-BE-03 | supporting | covered by ST-API02-008-BE-03 | backend/libs/pipeline/services/test_check_record_rows.py | 6.4 |
| ST-API02-008-BE-04 | AC-US-API02-008-01, AC-US-API02-008-02 | TC-API02-008-J01, TC-API02-008-P01, TC-API02-008-S01 | CallRecordService.record | 6.4 |
| ST-API02-008-BE-05 | supporting | covered by ST-API02-008-BE-03 | UnitOfWork.run | 6.4 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2 gives the file; until then use the LLD method steps named on the card). `@status` moves pseudo -> elaborated -> built; `/dev` does not mark a class built before its security test passes.
- Test first: the test-pack card writes every case of the story as a placeholder; each other card starts by making its own cases real.
- Update the LLD with the code when a name, path or step changes; the register of decisions wins over the LLD.
- A method stays under 30 lines and a service under 250 lines; split as the card says.
- No secrets, photos, templates or vectors in logs, errors or replies (secure coding baseline). Reuse the platform classes; do not copy them.
- The routes have no identifier in the path; the credential question (forms) and the late call after a sign-out do not apply to this API-only story.
- Sizes are relative; hours are shared out at sprint planning.

## 8. Open points

| # | Open point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | TBD-API02-03 (EPIC-TEN-07 and EPIC-TEN-08 log and usage; Q-014) | {blue}Stand-in `LoggingCheckLog`, `LoggingUsageCounter` behind `CheckLogPort`, `UsageCounterPort` until: Q-014 answered{/blue} | |
| 2 | ST-API02-008-BE-01: LLD adds matched, threshold_used, checks_skipped, candidate_count only. The register (DR-12) is used on the card. | {blue}Fold DR-12 into LLD v0.2{/blue} | |
| 3 | The LLD names no API-test file for this story; its P cases go in `backend/tests/api/test_verify_identify.py` (owned by ST-API02-015-IN-01), one class per story. | {blue}Keep one API test file per epic with a class per story{/blue} | |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First draft of the sub-tasks (written from LLD v0.1, stories v0.1 and the decision register). |
