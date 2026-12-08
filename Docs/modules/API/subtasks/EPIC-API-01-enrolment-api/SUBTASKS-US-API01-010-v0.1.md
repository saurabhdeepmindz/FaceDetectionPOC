# Sub-tasks US-API01-010: Tenant Admin can see every enrolment in the log, including refusals and replaced faces

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: no screen, so no HF reference row.

## 1. Purpose and status

This document is the work list of one story. It names, for each reserved sub-task, the file, the class and method, what to do, what it needs, the test written first and when it is done. IDs come from the LLD and are not changed. Where the decision register (`docs/foundation/DECISIONS-LLD-v0.1.md`) differs from the LLD, the register wins and the card says so. The story: *As a Tenant Admin, I want one unchangeable log entry for every enrolment call, so that I can trace who enrolled or replaced a face, and a refused photo is as visible as an accepted one.*

| Item | Value |
|---|---|
| Story | US-API01-010 Tenant Admin can see every enrolment in the log, including refusals and replaced faces (BE) |
| Epic | EPIC-API-01 Enrolment API |
| Built from | LLD-EPIC-API-01-enrolment-api-v0.1.md; stories.json (v0.1); decision register DR-01..DR-22 |
| Contracts | none owned; uses C-API01-01 |
| Sub-tasks (cards) | 4 (BE-01, BE-02, BE-03, BE-04) |
| Test-pack card | ST-API01-010-BE-03 |
| Version | v0.1, 5 December 2026, draft for review |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD method steps instead. |

## 2. Acceptance criteria and tests

Test case id form: `TC-API01-010-<letter><nn>`. J = unit test (pytest, beside the code), P = API test (pytest and httpx), E = end-to-end journey (pytest and httpx in `backend/tests/e2e`, per DR-19), S = security test (one per security criterion, in `backend/tests/security`). The J, P and E numbers count the functional criteria only; the S numbers count the security criteria.

| Criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API01-010-01 | AC-SEC-API-01-10 | Given each enrolment call is made, when it ends (accepted, refused or failed), then one log entry with time, tenant, key prefix, group, outcome, reason code, request ID and stage timings is written, without any image or template, and it cannot be changed afterwards; a refusal is logged as well as a success. | TC-API01-010-S01 (security test, `backend/tests/security/test_enroll_log_row.py`) | ST-API01-010-BE-03 |
| {blue}AC-US-API01-010-02{/blue} | {blue}AC-SEC-API-01-17{/blue} | {blue}Given an enrolment replaces an existing face, when it completes, then the log entry records that a template was replaced (old and new template version, no template content), so that a changed face can be traced to a key and a time.{/blue} | TC-API01-010-S02 (security test, `backend/tests/security/test_enroll_log_row.py`) | ST-API01-010-BE-03 |

## 3. What must exist first

This epic reserves no foundation sub-tasks with story number 000. Its thin foundation is slice 6.0 of the LLD; those cards carry their own story numbers and are listed here when this story needs them.

No card of another story is needed first.

Platform classes this story reuses and does not rebuild:

| Platform class | Used by |
|---|---|
| Reuse CheckLogService.write (EPIC-TEN-07) | ST-API01-010-BE-04 |

Stand-ins: the presence gate, the live-person check, the tenant policy, the check log and the usage counter are other epics. They are reached through ports and stand-ins of the LLD (section 8); a stand-in is bound only when `PIPELINE_STAND_INS=true` and never in the production profile.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API01-010-BE-03 | all cases of the story as placeholders: TC-API01-010-S01, TC-API01-010-S02 | backend/libs/pipeline/services/call_record_service.py and backend/tests/security/test_enroll_log_row.py |
| 2 | ST-API01-010-BE-01 | cases of the test-pack card stay green | backend/libs/pipeline/ports/check_log_port.py |
| 3 | ST-API01-010-BE-02 | cases of the test-pack card stay green | backend/libs/pipeline/ports/check_log_fakes.py |
| 4 | ST-API01-010-BE-04 | cases of the test-pack card stay green | CheckLogService.write |

## 5. The sub-tasks

### ST-API01-010-BE-01 CheckLogPort.write

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/pipeline/ports/check_log_port.py` (New) |
| Classes and methods | CheckLogPort.write; UsageCounterPort.count; CallRow |
| What to do | Write the `typing.Protocol` with the methods and data types named. No implementation. The real class of the other epic satisfies it without an adapter.<br>Steps (from LLD 6.5, CallRecordService.record (US-API01-010)):<br>1. Write the row through the port. A write failure is raised to the operations list and is not hidden (CheckLogPort.write)<br>2. Enrolment is not counted against the check allowance until Q-014 is answered; the usage port is called with count off (UsageCounterPort.count)<br>**Per DR-12:** CallRow carries the verification_logs columns (table made by EPIC-TEN-07, migration 0013): gate_figures (JSON), strictness_used, liveness_pass_mark, photos_count, is_test, besides the fields the LLD names. |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API01-010-BE-03 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 table "Steps: CallRecordService.record (US-API01-010)" |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-12 value above is used, not the LLD value. |

### ST-API01-010-BE-02 LoggingCheckLog.write

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/pipeline/ports/check_log_fakes.py` (New) |
| Classes and methods | LoggingCheckLog.write; NullUsageCounter.count |
| What to do | Write the stand-in. It is bound only when `PIPELINE_STAND_INS=true` (development and test; the production profile refuses to start with it) and marks the reply data `stand_in: true` where the LLD says so.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none). |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API01-010-BE-03 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-010-BE-03 CallRecordService.record

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/pipeline/services/call_record_service.py` (New); also New (Suggested, the LLD names no test file for this story): `backend/tests/security/test_enroll_log_row.py` |
| Classes and methods | CallRecordService.record; CallRecordService.replacement_details; CallRecordService._build_row |
| What to do | Write the service class. Keep every method under 30 lines; split a long method into the private helpers named.<br>Steps (from LLD 6.5, CallRecordService.record (US-API01-010)):<br>1. Collect the outcome, reason code, stage timings and the request ID while the call runs (CallRecordService._build_row)<br>2. Build one row: time, tenant, key prefix, group, outcome, reason code, request ID, timings. No image, no template, no employee name (CallRecordService._build_row)<br>3. When a face was replaced, add the old and new template version numbers (not the template) (CallRecordService.replacement_details)<br>4. Write the row through the port. A write failure is raised to the operations list and is not hidden (CheckLogPort.write)<br>5. Enrolment is not counted against the check allowance until Q-014 is answered; the usage port is called with count off (UsageCounterPort.count)<br>Controls built here: One unchangeable log row per call, accepted, refused or failed, with no image or template / {blue}A replaced face is logged with the old and new template version (no template content){/blue}<br>**Per DR-12:** The row built here fills the DR-12 columns: gate_figures, strictness_used, liveness_pass_mark, photos_count, is_test. Still no image, template or name. |
| Depends on | ST-API01-010-BE-01 |
| Test first | Writes all cases of the story first: TC-API01-010-S01, TC-API01-010-S02 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 table "Steps: CallRecordService.record (US-API01-010)" |
| OWASP | A09 · AC-SEC-API-01-10 · One unchangeable log row per call, accepted, refused or failed, with no image or template ; A09 · AC-SEC-API-01-17 · {blue}A replaced face is logged with the old and new template version (no template content){/blue} |
| Prevention checks | Rollback test: make the usage write fail and show the log row is undone (one unit of work). |
| Done when | the security test `S01` of `AC-SEC-API-01-10` and `S02` of `AC-SEC-API-01-17` passes, and `@owasp A09 AC-SEC-API-01-10, AC-SEC-API-01-17` is in the class block of the pseudo-code; every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-12 value above is used, not the LLD value. |

### ST-API01-010-BE-04 Wire CheckLogService.write

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Extend `backend/libs/pipeline/services/call_record_service.py` (the wiring site, CallRecordService.record through CheckLogPort); built in backend/libs/audit/services/check_log_service.py (EPIC-TEN-07, with AuditService of EPIC-SEC-01); stand-in LoggingCheckLog (not changed here) |
| Classes and methods | CheckLogService.write (platform class; contract -) |
| What to do | Do not rebuild `CheckLogService.write`. Call it from CallRecordService.record through CheckLogPort (built by backend/libs/audit/services/check_log_service.py (EPIC-TEN-07, with AuditService of EPIC-SEC-01); stand-in LoggingCheckLog). The card is the wiring and the test that proves the control. |
| Depends on | Reuse CheckLogService.write (EPIC-TEN-07) |
| Test first | No case of its own; the cases of ST-API01-010-BE-03 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 reuse table (wiring row of CheckLogService.write) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API01-010-BE-01 | supporting | covered by ST-API01-010-BE-03 | backend/libs/pipeline/ports/check_log_port.py | 6.0 |
| ST-API01-010-BE-02 | supporting | covered by ST-API01-010-BE-03 | backend/libs/pipeline/ports/check_log_fakes.py | 6.0 |
| ST-API01-010-BE-03 | AC-US-API01-010-01, AC-US-API01-010-02 | TC-API01-010-S01, TC-API01-010-S02 | backend/libs/pipeline/services/call_record_service.py | 6.5 |
| ST-API01-010-BE-04 | supporting | covered by ST-API01-010-BE-03 | CheckLogService.write | 6.5 |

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
| 1 | TBD-API01-02 (EPIC-TEN-07 and EPIC-TEN-08 log and usage; Q-014) | {blue}Stand-in `LoggingCheckLog`, `NullUsageCounter` behind `CheckLogPort.write`, `UsageCounterPort.count` until: Q-014 answered{/blue} | |
| 2 | LLD open point 6: Counting. Does an enrolment count against the monthly allowance and appear in the check log (FR-023.1 says every check)? Annex D D.5 ALLOWANCE_EXCEEDED speaks of checks. | {blue}Suggested: log every enrolment; do not count it against the check allowance (Q-014).{/blue} | |
| 3 | ST-API01-010-BE-01: LLD names time, tenant, key prefix, group, outcome, reason code, request ID, timings. The register (DR-12) is used on the card. | {blue}Fold DR-12 into LLD v0.2{/blue} | |
| 4 | ST-API01-010-BE-03: LLD names the shorter list of fields. The register (DR-12) is used on the card. | {blue}Fold DR-12 into LLD v0.2{/blue} | |
| 5 | The LLD reserves no test-file card for this story; the test-pack card is ST-API01-010-BE-03. | {blue}Add the test file `backend/tests/security/test_enroll_log_row.py`{/blue} | |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First draft of the sub-tasks (written from LLD v0.1, stories v0.1 and the decision register). |
