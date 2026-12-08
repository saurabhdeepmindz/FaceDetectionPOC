# Sub-tasks US-API02-002: Integrator developer gets presence and live-person checks before any comparison

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: no screen, so no HF reference row.

## 1. Purpose and status

This document is the work list of one story. It names, for each reserved sub-task, the file, the class and method, what to do, what it needs, the test written first and when it is done. IDs come from the LLD and are not changed. Where the decision register (`docs/foundation/DECISIONS-LLD-v0.1.md`) differs from the LLD, the register wins and the card says so. The story: *As an integrator developer, I want verify to accept a burst, one photo, or one photo plus an infrared image in the same call, and to run the presence and live-person checks before any comparison, so that a photo held up to the camera is never compared.*

| Item | Value |
|---|---|
| Story | US-API02-002 Integrator developer gets presence and live-person checks before any comparison (BE) |
| Epic | EPIC-API-02 Recognition API |
| Built from | LLD-EPIC-API-02-recognition-api-v0.1.md; stories.json (v0.1); decision register DR-01..DR-22 |
| Contracts | none owned; uses C-API02-01 |
| Sub-tasks (cards) | 4 (BE-01, BE-02, BE-03, BE-04) |
| Test-pack card | ST-API02-002-BE-03 |
| Version | v0.1, 5 December 2026, draft for review |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD method steps instead. |

## 2. Acceptance criteria and tests

Test case id form: `TC-API02-002-<letter><nn>`. J = unit test (pytest, beside the code), P = API test (pytest and httpx), E = end-to-end journey (pytest and httpx in `backend/tests/e2e`, per DR-19), S = security test (one per security criterion, in `backend/tests/security`). The J, P and E numbers count the functional criteria only; the S numbers count the security criteria.

| Criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API02-002-01 | AC-API-02-04 | Given a burst of photos, one photo, or one photo plus an infrared image, when it is sent, then the same call handles all three and the reply states which live-person tier ran. | TC-API02-002-J01 (unit, `backend/libs/pipeline/services/test_check_pipeline_service.py`); TC-API02-002-P01 (API, `backend/tests/api/test_verify_identify.py` (class per story; file owned by ST-API02-015-IN-01)) | ST-API02-002-BE-01, ST-API02-002-BE-03 |
| AC-US-API02-002-02 | AC-API-02-05 | Given the tenant policy has the presence checks (FR-021) and live-person checks (M005) on, when a verification is sent, then both run before any comparison; if either refuses, the reply is rejected with its reason code and the employee's face is not compared. | TC-API02-002-J02 (unit, `backend/libs/pipeline/services/test_check_pipeline_service.py`); TC-API02-002-P02 (API, `backend/tests/api/test_verify_identify.py` (class per story; file owned by ST-API02-015-IN-01)) | ST-API02-002-BE-01, ST-API02-002-BE-02, ST-API02-002-BE-03 |
| {blue}AC-US-API02-002-03{/blue} | {blue}AC-API-02-06{/blue} | {blue}Given the tenant policy switches the presence check or the live-person check off, when a verification is sent, then the reply states that the check was not run.{/blue} | TC-API02-002-J03 (unit, `backend/libs/pipeline/services/test_check_pipeline_service.py`); TC-API02-002-P03 (API, `backend/tests/api/test_verify_identify.py` (class per story; file owned by ST-API02-015-IN-01)) | ST-API02-002-BE-01, ST-API02-002-BE-02, ST-API02-002-BE-03 |
| {blue}AC-US-API02-002-04{/blue} | {blue}AC-SEC-API-02-17{/blue} | {blue}Given the tenant policy turns the presence or live-person check off, when the policy value is changed, then the change is an audited administrator action (who, when, old and new value) and every reply made while it is off states the check was not run; a key cannot switch a check off by itself.{/blue} | TC-API02-002-S01 (security test, `backend/tests/security/`) | ST-API02-002-BE-01, ST-API02-002-BE-03 |

## 3. What must exist first

This epic reserves no foundation sub-tasks with story number 000. Its thin foundation is slice 6.0 of the LLD; those cards carry their own story numbers and are listed here when this story needs them.

| Needed first | Used by | Note |
|---|---|---|
| ST-API02-013-BE-01 | ST-API02-002-BE-01 | backend/libs/pipeline/services/check_pipeline_service.py |
| ST-API01-003-BE-03 (EPIC-API-01) | ST-API02-002-BE-01 | backend/libs/pipeline/ports/policy_reader_port.py |
| ST-API01-002-BE-11 (EPIC-API-01) | ST-API02-002-BE-01 | backend/libs/pipeline/services/capture_stage_service.py |
| ST-API01-004-BE-01 (EPIC-API-01) | ST-API02-002-BE-01 | backend/libs/ml_runtime/ports/face_embedder_port.py |
| ST-API02-001-BE-07 | ST-API02-002-BE-01 | backend/libs/recognition/services/verify_service.py |
| ST-API02-003-BE-04 | ST-API02-002-BE-01 | backend/libs/recognition/services/identify_service.py |
| ST-API01-010-BE-03 (EPIC-API-01) | ST-API02-002-BE-01 | backend/libs/pipeline/services/call_record_service.py |

Platform classes this story reuses and does not rebuild:

| Platform class | Used by |
|---|---|
| Reuse CaptureStageService.run (EPIC-API-01) | ST-API02-002-BE-04 |

Stand-ins: the presence gate, the live-person check, the tenant policy, the check log and the usage counter are other epics. They are reached through ports and stand-ins of the LLD (section 8); a stand-in is bound only when `PIPELINE_STAND_INS=true` and never in the production profile.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API02-002-BE-03 | all cases of the story as placeholders: TC-API02-002-J01/TC-API02-002-P01, TC-API02-002-J02/TC-API02-002-P02, TC-API02-002-J03/TC-API02-002-P03, TC-API02-002-S01 | tests of backend/libs/pipeline/services/test_check_pipeline_service.py |
| 2 | ST-API02-002-BE-01 | TC-API02-002-J01, TC-API02-002-P01, TC-API02-002-J02, TC-API02-002-P02, TC-API02-002-J03, TC-API02-002-P03, TC-API02-002-S01 | backend/libs/pipeline/services/check_pipeline_service.py |
| 3 | ST-API02-002-BE-02 | TC-API02-002-J02, TC-API02-002-P02, TC-API02-002-J03, TC-API02-002-P03 | backend/libs/pipeline/policies/gate_profile_policy.py |
| 4 | ST-API02-002-BE-04 | cases of the test-pack card stay green | CaptureStageService.run |

## 5. The sub-tasks

### ST-API02-002-BE-01 CheckPipelineService.verify

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/pipeline/services/check_pipeline_service.py` (New); the same file is also touched by ST-API02-013-BE-01 |
| Classes and methods | CheckPipelineService.verify; CheckPipelineService.identify; CheckPipelineService._capture; CheckPipelineService.skipped_checks |
| What to do | Write the service class. Keep every method under 30 lines; split a long method into the private helpers named.<br>Steps (from LLD 6.3, CheckPipelineService.verify and identify (US-API02-002, 006, 013)):<br>1. If challenge_id was sent, consume it once. Unknown, expired, used or another tenant's challenge is INVALID_OR_REPLAYED_CHALLENGE; no decision is returned (CheckPipelineService.consume_challenge)<br>2. Read the tenant policy: presence check on or off, live-person check on or off, threshold and platform minimum (PolicyReaderPort.read)<br>3. Run the capture stage with the check profile; stop with the code on a refusal (CaptureStageService.run)<br>4. Embed the best photo (FaceEmbedderPort.embed)<br>5. Verify or identify; the decision step applies the threshold (VerifyService.verify; IdentifyService.identify)<br>6. Record the call once (also a refusal) with one usage count, in one unit of work (CallRecordService.record)<br>7. List the checks that were off so the reply and the log row say 'not run' for each (CheckPipelineService.skipped_checks)<br>Controls built here: {blue}Every reply and log row made while a presence or live-person check is off says the check was not run; the policy change itself is an audited action of EPIC-TEN-06{/blue} |
| Depends on | ST-API02-013-BE-01; ST-API01-003-BE-03 (EPIC-API-01); ST-API01-002-BE-11 (EPIC-API-01); ST-API01-004-BE-01 (EPIC-API-01); ST-API02-001-BE-07; ST-API02-003-BE-04; ST-API01-010-BE-03 (EPIC-API-01) |
| Test first | TC-API02-002-J01, TC-API02-002-P01, TC-API02-002-J02, TC-API02-002-P02, TC-API02-002-J03, TC-API02-002-P03, TC-API02-002-S01 (written first in ST-API02-002-BE-03) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 table "Steps: CheckPipelineService.verify and identify (US-API02-002, 006, 013)" |
| OWASP | A09 · AC-SEC-API-02-17 · {blue}Every reply and log row made while a presence or live-person check is off says the check was not run; the policy change itself is an audited action of EPIC-TEN-06{/blue} |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the security test `S01` of `AC-SEC-API-02-17` passes, and `@owasp A09 AC-SEC-API-02-17` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-002-BE-02 GateProfilePolicy.check_profile

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/pipeline/policies/gate_profile_policy.py` (Extend; created by EPIC-API-01) |
| Classes and methods | GateProfilePolicy.check_profile (face height 18 percent, sharpness 30; same other limits) |
| What to do | Write the policy class as a small pure function with no database or network call.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none). |
| Depends on | None (no other card needed) |
| Test first | TC-API02-002-J02, TC-API02-002-P02, TC-API02-002-J03, TC-API02-002-P03 (written first in ST-API02-002-BE-03) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-002-BE-03 TestCheckPipeline.test_gate_then_live_then_compare

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/pipeline/services/test_check_pipeline_service.py` (New) |
| Classes and methods | TestCheckPipeline.test_gate_then_live_then_compare; TestCheckPipeline.test_refusal_stops_before_compare; TestCheckPipeline.test_check_off_is_marked_not_run |
| What to do | Write the tests named in Class and methods first. They fail until the cards they cover are built, and then they pass. |
| Depends on | None to start (written first). |
| Test first | Writes all cases of the story first: TC-API02-002-J01/TC-API02-002-P01, TC-API02-002-J02/TC-API02-002-P02, TC-API02-002-J03/TC-API02-002-P03, TC-API02-002-S01; named tests: TestCheckPipeline.test_gate_then_live_then_compare; TestCheckPipeline.test_refusal_stops_before_compare; TestCheckPipeline.test_check_off_is_marked_not_run |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-002-BE-04 Wire CaptureStageService.run

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Extend `backend/libs/pipeline/services/check_pipeline_service.py` (the wiring site, CheckPipelineService._capture (profile check)); built in backend/libs/pipeline/services/capture_stage_service.py (EPIC-API-01) (not changed here) |
| Classes and methods | CaptureStageService.run (platform class; contract C-API02-01; C-API02-02) |
| What to do | Do not rebuild `CaptureStageService.run`. Call it from CheckPipelineService._capture (profile check) (built by backend/libs/pipeline/services/capture_stage_service.py (EPIC-API-01)). The card is the wiring and the test that proves the control.<br>**Per DR-17:** Inside verify and identify a live-person refusal is HTTP 422 (the standalone live-person route answers 200 with is_live false, EPIC-API-03). |
| Depends on | Reuse CaptureStageService.run (EPIC-API-01) |
| Test first | No case of its own; the cases of ST-API02-002-BE-03 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 reuse table (wiring row of CaptureStageService.run) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-17 value above is used, not the LLD value. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API02-002-BE-01 | AC-US-API02-002-01, AC-US-API02-002-02, AC-US-API02-002-03, AC-US-API02-002-04 | TC-API02-002-J01, TC-API02-002-P01, TC-API02-002-J02, TC-API02-002-P02, TC-API02-002-J03, TC-API02-002-P03, TC-API02-002-S01 | backend/libs/pipeline/services/check_pipeline_service.py | 6.3 |
| ST-API02-002-BE-02 | AC-US-API02-002-02, AC-US-API02-002-03 | TC-API02-002-J02, TC-API02-002-P02, TC-API02-002-J03, TC-API02-002-P03 | backend/libs/pipeline/policies/gate_profile_policy.py | 6.3 |
| ST-API02-002-BE-03 | supporting | covered by ST-API02-002-BE-03 | backend/libs/pipeline/services/test_check_pipeline_service.py | 6.3 |
| ST-API02-002-BE-04 | supporting | covered by ST-API02-002-BE-03 | CaptureStageService.run | 6.3 |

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
| 1 | TBD-API02-01 (EPIC-API-03 live-person and EPIC-API-04 presence gate ports) | {blue}Stand-in `FakePresenceGate`, `FakeLivePerson` behind `PresenceGatePort`, `LivePersonPort` until: Their LLD or build{/blue} | |
| 2 | TBD-API02-02 (EPIC-TEN-06 match strictness and policy) | {blue}Stand-in `DefaultPolicyReader` behind `PolicyReaderPort.read` until: EPIC-TEN-06 built{/blue} | |
| 3 | The LLD names no API-test file for this story; its P cases go in `backend/tests/api/test_verify_identify.py` (owned by ST-API02-015-IN-01), one class per story. | {blue}Keep one API test file per epic with a class per story{/blue} | |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First draft of the sub-tasks (written from LLD v0.1, stories v0.1 and the decision register). |
