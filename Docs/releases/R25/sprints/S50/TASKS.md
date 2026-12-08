# Tasks R25 / S50 - EPIC-API: API02-007, API02-008

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Planned**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S49 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: TestProcessingTime.test_header_and_field_present (P0)  [ST-API02-007-BE-02]
  - Story: US-API02-007 Integrator developer gets a request ID, timing, rate-limit headers and a reason for every refusal
  - Tests first: Writes all cases of the story first: TC-API02-007-J01/TC-API02-007-P01, TC-API02-007-J02/TC-API02-007-P02; named tests: TestProcessingTime.test_header_and_field_present; TestProcessingTime.test_request_id_kept
  - Files: `backend/apps/recognition_api/middleware/test_processing_time_middleware.py` (New)
  - Pseudo-code: `backend/apps/recognition_api/middleware/test_processing_time_middleware.py`
  - Depends on: none
  - Acceptance: every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: Wire RejectionReplyPolicy.reply_for (P0)  [ST-API02-007-BE-04]
  - Story: US-API02-007 Integrator developer gets a request ID, timing, rate-limit headers and a reason for every refusal
  - Tests first: TC-API02-007-J02, TC-API02-007-P02 (written first in ST-API02-007-BE-02)
  - Files: Wiring in CheckPipelineService (every refusal maps to code, message, hint); built in backend/libs/common/policies/rejection_reply_policy.py (EPIC-API-01 stand-in; list owned by EPIC-API-05) (not changed here)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: none
  - Acceptance: the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-16 value above is used, not the LLD value. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: TestCheckRecordRows.test_one_row_and_one_count_per_outcome (P0)  [ST-API02-008-BE-03]
  - Story: US-API02-008 Tenant Admin sees every check in the log and the count, whatever the result
  - Tests first: Writes all cases of the story first: TC-API02-008-J01/TC-API02-008-P01, TC-API02-008-S01; named tests: TestCheckRecordRows.test_one_row_and_one_count_per_outcome
  - Files: `backend/libs/pipeline/services/test_check_record_rows.py` (New)
  - Pseudo-code: `backend/libs/pipeline/services/test_check_record_rows.py`
  - Depends on: none
  - Acceptance: every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: Wire UnitOfWork.run (P0)  [ST-API02-008-BE-05]
  - Story: US-API02-008 Tenant Admin sees every check in the log and the count, whatever the result
  - Tests first: No case of its own; the cases of ST-API02-008-BE-03 cover it
  - Files: Wiring in CallRecordService.record (log row and usage count commit together, Annex C C.6); built in backend/libs/database/services/ (EPIC-SEC-01, unit-of-work helper; name suggested) (not changed here)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Security: A04 · AC-SEC-API-02-11 · Log row and usage count commit together; a failed multi-step write is undone completely
  - Depends on: none
  - Acceptance: the security test `TC-API02-012-S03` of `AC-SEC-API-02-11` passes, and `@owasp A04 AC-SEC-API-02-11` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-13 value above is used, not the LLD value. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: Regression and close of the sprint: re-run every test of S01 to S50, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.

- [x] Task 7: Release gate R25: regression of all earlier releases and of this release, run `source-code/scripts/db/run_pg_gate.sh` (PostgreSQL 16), save to `releases/R25/test-results/regression/<date>_release/`, write the result and go / no-go into `RELEASE.md` (P0)  [none]
  - Acceptance: no open S1 or S2 defect; S-series cases pass; PostgreSQL 16 run passes; go / no-go written. A failure blocks the next release until fixed or accepted in writing by the owner.
