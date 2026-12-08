# Sub-tasks US-API03-001 Integrator developer asks only whether a real person is in front of the camera

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: this story has no screen.

## 1. Purpose and status

As an integrator developer, I want to call POST /v1/faces/liveness and get a verdict on whether a live person is present, without searching or matching anyone, so that a kiosk can check presence without enrolling people.

This document breaks the story into sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are never changed here. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API03-001 Integrator developer asks only whether a real person is in front of the camera |
| Epic | EPIC-API-03 Live-person check |
| Story type | BE (back end) |
| Built from | LLD-EPIC-API-03-live-person-check-v0.1.md (sections 6, 7a, 8, 10); stories.json v0.1; epic.json v0.1; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01..DR-22; the register wins where it differs) |
| Contracts | owns: C-API03-01; uses: none |
| Sub-tasks | 11 (`ST-API03-001-BE-01` to `ST-API03-001-BE-11`) |
| Test cases | 10 (C, J, P, S) |
| Test-pack card | `ST-API03-001-BE-08` closes the story's tests |
| Version | v0.1, 5 Dec 2026, draft (pass 1: pseudo-code does not exist yet; it comes in pass 2 of the LLD) |

## 2. Acceptance criteria and tests

Test case id form: `TC-API03-001-<letter><nn>`. Letters: J unit test (pytest, beside the code), P API test (pytest with httpx), E journey (pytest with httpx, DR-19: no Playwright in an API-only epic), C contract test, S security test. Security criteria are counted apart: S01, S02, ... The J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API03-001-01 | AC-API-03-15 | only the live-person check runs and the reply is HTTP 200 with the verdict. | `TC-API03-001-J01` unit (pytest); `TC-API03-001-P01` API (pytest + httpx) | `ST-API03-001-BE-01`, `ST-API03-001-BE-02`, `ST-API03-001-BE-03`, `ST-API03-001-BE-06`, `ST-API03-001-BE-07`, `ST-API03-001-BE-10` |
| AC-US-API03-001-02 | AC-API-03-16 | it holds is_live, the tier, the score, the reason code and the signals, and it carries no employee ID, no similarity and no candidate; no face is searched, matched or stored, and the person need not be enrolled. | `TC-API03-001-J02` unit (pytest); `TC-API03-001-P02` API (pytest + httpx) | `ST-API03-001-BE-04`, `ST-API03-001-BE-05`, `ST-API03-001-BE-06` |
| AC-US-API03-001-03 | AC-API-03-17 | it takes about 32 ms (measured in the POC; target, to be validated on ABC's site). | `TC-API03-001-J03` unit (pytest); `TC-API03-001-P03` API (pytest + httpx) | `ST-API03-001-BE-06`, `ST-API03-001-BE-08` |
| {blue}AC-US-API03-001-04{/blue} | AC-API-03-18 | {blue}it is refused with FORBIDDEN and nothing is run; the tenant switch is set in EPIC-PLT-02.{/blue} | `TC-API03-001-J04` unit (pytest); `TC-API03-001-P04` API (pytest + httpx) | `ST-API03-001-BE-06`, `ST-API03-001-BE-08`, `ST-API03-001-BE-11` |
| AC-US-API03-001-05 | AC-SEC-API-03-16 | the reply cannot be used to find out who is enrolled: it holds no employee ID, similarity or candidate, and a call for an unknown person and for an enrolled person look the same. | `TC-API03-001-S01` security (pytest) | `ST-API03-001-BE-05`, `ST-API03-001-BE-06`, `ST-API03-001-BE-08` |
| Contract of the story | C-API03-01 | Reply and errors match the OpenAPI file | `TC-API03-001-C01` contract (pytest) | `ST-API03-001-BE-09` |

Each security criterion is tested by one S case and is made true by the cards that carry an OWASP row.

## 3. What must exist first

The LLD reserves no foundation id with story number 000 for this epic. The thin foundation of slice 6.0 is reserved under story numbers (see the LLD file tables); the cards of this story need the items below. Platform classes are reused, never rebuilt.

| Needed | From | Why this story needs it |
|---|---|---|
| `ST-API03-002-BE-06` Liveness facade: choose the tier | this epic, slice 6.2 (story US-API03-002) | Built first so the cards below can call it and the tests can run |
| `ST-API03-002-BE-07` Stage adapter LivePersonStageService | this epic, slice 6.2 (story US-API03-002) | Built first so the cards below can call it and the tests can run |
| `ST-API03-003-BE-01` Pass codes enum | this epic, slice 6.0 (story US-API03-003) | Built first so the cards below can call it and the tests can run |
| `ST-API03-006-BE-02` Challenge route POST /v1/sessions/challenge | this epic, slice 6.4 (story US-API03-006) | Built first so the cards below can call it and the tests can run |
| `ST-API03-006-BE-04` ChallengeService: issue and consume | this epic, slice 6.4 (story US-API03-006) | Built first so the cards below can call it and the tests can run |
| `ST-API03-008-BE-01` SpoofAttemptService | this epic, slice 6.5 (story US-API03-008) | Built first so the cards below can call it and the tests can run |
| `ST-API03-008-BE-03` Wire CallRecordService for every live-person call | this epic, slice 6.5 (story US-API03-008) | Built first so the cards below can call it and the tests can run |
| `ST-API03-010-BE-01` Liveness request schema | this epic, slice 6.6 (story US-API03-010) | Built first so the cards below can call it and the tests can run |
| Reuse api_key_dependency, tenant_dependency, rate_limit_dependency (EPIC-SEC-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |
| Reuse CaptureStageService, CallRecordService (EPIC-API-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |
| Reuse PolicyReaderPort (EPIC-API-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |

## 4. Work order (test first)

Step 1 writes every test case of the story as a failing placeholder from the criteria (the test-pack card). Every later card starts by making its own tests real, then writes the code. The test-pack card is closed last, when all cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-API03-001-BE-08` | all test cases of the story: TC-API03-001-C01, TC-API03-001-J01, TC-API03-001-J02, TC-API03-001-J03, TC-API03-001-J04, TC-API03-001-P01, TC-API03-001-P02, TC-API03-001-P03, TC-API03-001-P04, TC-API03-001-S01 | no production code yet: placeholders only |
| 2 | `ST-API03-001-BE-02` | `TC-API03-001-J01`, `TC-API03-001-P01` | LivePersonCheckPort.check; LivenessInput; LivenessVerdict |
| 3 | `ST-API03-001-BE-01` | `TC-API03-001-J01`, `TC-API03-001-P01` | __all__ = LivenessCheckService, ChallengeService, LivePersonCheckPort, LivenessVerdict |
| 4 | `ST-API03-001-BE-04` | `TC-API03-001-J02`, `TC-API03-001-P02` | LivenessResponse.from_verdict; LivenessData |
| 5 | `ST-API03-001-BE-05` | `TC-API03-001-J02`, `TC-API03-001-P02`, `TC-API03-001-S01` | LivenessResponsePresenter.present; LivenessResponsePresenter.visible_signals |
| 6 | `ST-API03-001-BE-10` | `TC-API03-001-J01`, `TC-API03-001-P01` | CaptureStageService.run |
| 7 | `ST-API03-001-BE-11` | `TC-API03-001-J04`, `TC-API03-001-P04` | PolicyReaderPort.read |
| 8 | `ST-API03-001-BE-06` | `TC-API03-001-J01`, `TC-API03-001-P01`, `TC-API03-001-J02`, `TC-API03-001-P02`, `TC-API03-001-J03`, `TC-API03-001-P03`, `TC-API03-001-J04`, `TC-API03-001-P04`, `TC-API03-001-S01` | LivenessOnlyPipelineService.run |
| 9 | `ST-API03-001-BE-07` | `TC-API03-001-J01`, `TC-API03-001-P01` | pipeline_dependency.get_liveness_pipeline |
| 10 | `ST-API03-001-BE-03` | `TC-API03-001-J01`, `TC-API03-001-P01` | liveness_router.check |
| 11 | `ST-API03-001-BE-09` | `TC-API03-001-C01` | TestLivenessContract.test_reply_matches_openapi |

## 5. The sub-tasks

### ST-API03-001-BE-01 Public door of libs/liveness

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/liveness/__init__.py` (Extend - empty door today) |
| Classes and methods | __all__ = LivenessCheckService, ChallengeService, LivePersonCheckPort, LivenessVerdict |
| What to do | Fill the public door of `libs/liveness`: export `LivenessCheckService`, `ChallengeService`, `LivePersonCheckPort` and `LivenessVerdict`, nothing else (rule B17). Add each name only when its class exists. |
| Depends on | `ST-API03-001-BE-02`; `ST-API03-002-BE-06`; `ST-API03-006-BE-04` |
| Test first | `TC-API03-001-J01`, `TC-API03-001-P01` (AC-US-API03-001-01). A small import test: other libraries import only these four names from the door (`__all__` holds exactly them). Supporting test, no own case id. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (no steps table for this method) |
| Done when | the cases TC-API03-001-J01, TC-API03-001-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-001-BE-02 Live-person check port and value classes

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/liveness/ports/live_person_check_port.py` (New) |
| Classes and methods | LivePersonCheckPort.check; LivenessInput; LivenessVerdict |
| What to do | Write `LivePersonCheckPort.check` as a `typing.Protocol`, with two plain frozen classes: `LivenessInput` (frames, image, ir_image, challenge, tenant switches) and `LivenessVerdict` (is_live, tier, score, reason, signals). The real service satisfies the port without an adapter file. |
| Depends on | `ST-API03-003-BE-01` |
| Test first | `TC-API03-001-J01`, `TC-API03-001-P01` (AC-US-API03-001-01). A shape test: `LivenessVerdict` has is_live, tier, score, reason, signals; a fake satisfies the port. Supporting test, no own case id. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (no steps table for this method) |
| Done when | the cases TC-API03-001-J01, TC-API03-001-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-001-BE-03 Standalone route POST /v1/faces/liveness

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/routers/liveness/liveness_router.py` (Extend - stub with prefix /liveness today) |
| Classes and methods | liveness_router.check |
| What to do | Extend the stub router: change the prefix from `/liveness` to `/faces` and add the route `/liveness`, so the call is `POST /v1/faces/liveness` (C-API03-01). The router checks the guards, validates the body with `LivenessRequest` and makes one call to `LivenessOnlyPipelineService.run` (through `get_liveness_pipeline`), then returns the presenter reply. No repository and no database tool is imported (rule B4).<br>**Per DR-17:** a standalone call that finds the person not live answers HTTP 200 with `is_live: false` and the reason code (the check completed); only enrol, verify and identify answer 422. |
| Depends on | `ST-API03-001-BE-04`; `ST-API03-001-BE-05`; `ST-API03-001-BE-06`; `ST-API03-001-BE-07`; `ST-API03-010-BE-01`; Reuse api_key_dependency, tenant_dependency, rate_limit_dependency (EPIC-SEC-01) |
| Test first | `TC-API03-001-J01`, `TC-API03-001-P01` (AC-US-API03-001-01). Written in the files named by the test-pack card `ST-API03-001-BE-08` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this method) |
| Done when | the cases TC-API03-001-J01, TC-API03-001-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Branch table (answer classes of the route): 400 INVALID_REQUEST, 401, 403, 413, 429, 503 and the 200 answer; each has a test, P cases of this story plus the S and P cases of stories 009 to 012 (for example TC-API03-009-S01 to S04, TC-API03-010-S01 to S03, TC-API03-011-S01, TC-API03-012-S01 to S03). Identifiers in the path: none (the route takes no path identifier); the route is added to the hostile-input sweep and to the company-scope manifest. Credential question: not applicable (no form). Late call: not applicable. |

### ST-API03-001-BE-04 Liveness reply schema

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/schemas/liveness/liveness_response_schema.py` (New) |
| Classes and methods | LivenessResponse.from_verdict; LivenessData |
| What to do | Write `LivenessResponse.from_verdict` and `LivenessData`: the reply `{request_id, outcome, data:{is_live, tier, score, reason, signals}, error:null}`. The model refuses any other field, so no employee ID, similarity or candidate can be added by mistake. |
| Depends on | `ST-API03-001-BE-02` |
| Test first | `TC-API03-001-J02`, `TC-API03-001-P02` (AC-US-API03-001-02). Written in the files named by the test-pack card `ST-API03-001-BE-08` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this method) |
| Done when | the cases TC-API03-001-J02, TC-API03-001-P02 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-001-BE-05 Liveness reply presenter

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/presenters/liveness_response_presenter.py` (New) |
| Classes and methods | LivenessResponsePresenter.present; LivenessResponsePresenter.visible_signals |
| What to do | Write `LivenessResponsePresenter.present` and `visible_signals`. A device-scope key gets verdict, tier, score band and reason; an administrator-scope key and the log get the full signals (Appendix B item 8, DQ-05). The reply holds no employee ID, similarity or candidate, and no photo, key secret or token. A single-photo result is marked as the weaker tier. |
| Depends on | `ST-API03-001-BE-04`; `ST-API03-001-BE-02` |
| Test first | `TC-API03-001-J02`, `TC-API03-001-P02`, `TC-API03-001-S01` (AC-US-API03-001-02, AC-US-API03-001-05). Written in the files named by the test-pack card `ST-API03-001-BE-08` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this method) |
| OWASP | A02 · AC-SEC-API-03-16 · The reply holds no employee ID, similarity or candidate; device keys get verdict, tier, score band and reason only<br>A02 · AC-SEC-API-03-08 · No photo, key secret or token in a reply, error or log line |
| Done when | the cases TC-API03-001-J02, TC-API03-001-P02, TC-API03-001-S01 pass; the security test S01 of AC-SEC-API-03-16 passes, and `@owasp A02 AC-SEC-API-03-16`; `@owasp A02 AC-SEC-API-03-08` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-001-BE-06 Standalone live-person pipeline

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/pipeline/services/liveness_only_pipeline_service.py` (New) |
| Classes and methods | LivenessOnlyPipelineService.run |
| What to do | Write `LivenessOnlyPipelineService.run`. It has no path to the recognition or employee libraries, so it cannot be used to probe who is enrolled. It stops after the live-person decision: no embedding, no search, no storage.<br>Steps (from the LLD, plain words):<br>1. Read the tenant switch for the standalone call; when it is off refuse with FORBIDDEN and run nothing (blue; stand-in: on). [calls PolicyReaderPort.read]<br>2. Consume the challenge if one was sent. [calls LivePersonPort.consume_challenge]<br>3. Decode the photos and run the presence gate with the check profile. Open point 5 of the epic asks whether the gate applies; HLD 12.4 says it does. [calls CaptureStageService.run]<br>4. Run the live-person service for the tier chosen by the input (burst, single photo, infrared added). The call ends here: no embedding, no search, no storage. [calls LivenessCheckService.check]<br>5. Record the call once, including a refusal. [calls CallRecordService.record]<br>6. Build the reply: verdict, tier, score band, reason code. Full signals only for administrator-scope keys and the log. [calls LivenessResponsePresenter.present]<br>**Per DR-17:** the gate and policy stand-ins (`FakePresenceGate`, `DefaultPolicyReader`) are bound only when `PIPELINE_STAND_INS=true` and are refused by the production profile; the standalone non-live answer is HTTP 200 with `is_live: false`. |
| Depends on | `ST-API03-001-BE-02`; `ST-API03-001-BE-10`; `ST-API03-001-BE-11`; `ST-API03-002-BE-06`; `ST-API03-008-BE-03`; `ST-API03-008-BE-01`; Reuse CaptureStageService, CallRecordService (EPIC-API-01) |
| Test first | `TC-API03-001-J01`, `TC-API03-001-P01`, `TC-API03-001-J02`, `TC-API03-001-P02`, `TC-API03-001-J03`, `TC-API03-001-P03`, `TC-API03-001-J04`, `TC-API03-001-P04`, `TC-API03-001-S01` (AC-US-API03-001-01, AC-US-API03-001-02, AC-US-API03-001-03, AC-US-API03-001-04, AC-US-API03-001-05). Written in the files named by the test-pack card `ST-API03-001-BE-08` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1, table "Steps: LivenessOnlyPipelineService.run (US-API03-001)" |
| OWASP | A01 · AC-SEC-API-03-16 · The standalone call never reads or compares any employee: its pipeline has no path to the recognition or employee libraries, so it cannot be used to probe who is enrolled |
| Done when | the cases TC-API03-001-J01, TC-API03-001-P01, TC-API03-001-J02, TC-API03-001-P02, TC-API03-001-J03, TC-API03-001-P03, TC-API03-001-J04, TC-API03-001-P04, TC-API03-001-S01 pass; the security test S01 of AC-SEC-API-03-16 passes, and `@owasp A01 AC-SEC-API-03-16` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-001-BE-07 Pipeline dependency for the liveness route

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/dependencies/pipeline_dependency.py` (Extend - created by EPIC-API-01) |
| Classes and methods | pipeline_dependency.get_liveness_pipeline |
| What to do | Extend `pipeline_dependency.py` (created by EPIC-API-01): add `get_liveness_pipeline`, which builds `LivenessOnlyPipelineService`. In the same file change one line so `LivePersonStageService` replaces `FakeLivePerson` (DQ-09). |
| Depends on | `ST-API03-001-BE-06`; `ST-API03-002-BE-07` |
| Test first | `TC-API03-001-J01`, `TC-API03-001-P01` (AC-US-API03-001-01). Written in the files named by the test-pack card `ST-API03-001-BE-08` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this method) |
| Done when | the cases TC-API03-001-J01, TC-API03-001-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-001-BE-08 Unit tests of the standalone pipeline

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/pipeline/services/test_liveness_only_pipeline_service.py` (New) |
| Classes and methods | TestLivenessOnly.test_switch_off_is_forbidden; TestLivenessOnly.test_no_employee_fields_in_reply; TestLivenessOnly.test_stops_after_live_step; TestLivenessOnly.test_tier_always_stated |
| What to do | Write the four unit tests of `TestLivenessOnly` first: `test_switch_off_is_forbidden`, `test_no_employee_fields_in_reply`, `test_stops_after_live_step`, `test_tier_always_stated`. The speed case J03 / P03 (about 32 ms) is measured by ST-API03-015-IN-03; the unit side asserts that the standalone path calls no embedding and no search. |
| Depends on | `ST-API03-001-BE-06` |
| Test first | Write first, from the criteria, as failing placeholders: `TC-API03-001-C01`, `TC-API03-001-J01`, `TC-API03-001-J02`, `TC-API03-001-J03`, `TC-API03-001-J04`, `TC-API03-001-P01`, `TC-API03-001-P02`, `TC-API03-001-P03`, `TC-API03-001-P04`, `TC-API03-001-S01`. Files: J cases in `backend/libs/pipeline/services/test_liveness_only_pipeline_service.py` (ST-API03-001-BE-08); P cases in `backend/tests/api/test_liveness.py` (file reserved by ST-API03-014-IN-01; the card that needs it first creates it); S cases in {blue}`backend/tests/security/test_liveness_controls.py` (Suggested file: the LLD reserves no security test file for this story){/blue}, saved under `test-results/security/`; C case in `backend/tests/api/test_liveness_contract.py` (ST-API03-001-BE-09). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this method) |
| Done when | every test case of the story is real and passes, and the results are saved under `test-results/` (security cases under `test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-001-BE-09 Contract test of both routes

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_liveness_contract.py` (New) |
| Classes and methods | TestLivenessContract.test_reply_matches_openapi (one case per story, both routes) |
| What to do | Write `TestLivenessContract.test_reply_matches_openapi` once, with one case per story and both routes: the reply and the error answers are compared with the OpenAPI file (the file wins over Annex D). |
| Depends on | `ST-API03-001-BE-03`; `ST-API03-006-BE-02` |
| Test first | `TC-API03-001-C01` (contract of the story). This card is a test file: write the test methods named in Classes and methods first, from the criteria. Test-pack card: `ST-API03-001-BE-08`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this method) |
| Done when | the cases TC-API03-001-C01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-001-BE-10 Wire CaptureStageService into the standalone call

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | No new file (reuse). Built by: backend/libs/pipeline/services/capture_stage_service.py (EPIC-API-01). Wired in: LivenessOnlyPipelineService.run (decode, gate, live person; no embed). Action: reuse and wire |
| Classes and methods | CaptureStageService.run |
| What to do | Reuse `CaptureStageService.run` (backend/libs/pipeline/services/capture_stage_service.py (EPIC-API-01)). Do not rebuild it. Call it where the LLD says: LivenessOnlyPipelineService.run (decode, gate, live person; no embed). Write the test that proves the behaviour.<br>**Per DR-17:** the quality-gate port lives in `libs/pipeline/ports`; the capture stage calls the presence gate through it (EPIC-API-04 satisfies it). |
| Depends on | nothing in this story (platform stand-ins only) |
| Test first | `TC-API03-001-J01`, `TC-API03-001-P01` (AC-US-API03-001-01). Written in the files named by the test-pack card `ST-API03-001-BE-08` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this method) |
| Done when | the cases TC-API03-001-J01, TC-API03-001-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-001-BE-11 Wire the standalone switch (PolicyReaderPort)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | No new file (reuse). Built by: backend/libs/pipeline/ports/policy_reader_port.py (EPIC-API-01; PolicyService by EPIC-TEN-06; switch from EPIC-PLT-02). Wired in: LivenessOnlyPipelineService.run (standalone switch). Action: reuse and wire |
| Classes and methods | PolicyReaderPort.read |
| What to do | Reuse `PolicyReaderPort.read` (backend/libs/pipeline/ports/policy_reader_port.py (EPIC-API-01; PolicyService by EPIC-TEN-06; switch from EPIC-PLT-02)). Do not rebuild it. Call it where the LLD says: LivenessOnlyPipelineService.run (standalone switch). Write the test that proves the behaviour. Read the standalone switch through `PolicyReaderPort.read`. Until EPIC-PLT-02 gives it, `DefaultPolicyReader` answers (standalone on, blue); when the switch is off the call is refused with FORBIDDEN and nothing runs.<br>**Per DR-17:** the stand-in is bound only when `PIPELINE_STAND_INS=true`. |
| Depends on | Reuse PolicyReaderPort (EPIC-API-01) |
| Test first | `TC-API03-001-J04`, `TC-API03-001-P04` (AC-US-API03-001-04). Written in the files named by the test-pack card `ST-API03-001-BE-08` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this method) |
| Done when | the cases TC-API03-001-J04, TC-API03-001-P04 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-API03-001-BE-01` | AC-US-API03-001-01 | TC-API03-001-J01, TC-API03-001-P01 | backend/libs/liveness/__init__.py | LLD 6.0 |
| `ST-API03-001-BE-02` | AC-US-API03-001-01 | TC-API03-001-J01, TC-API03-001-P01 | backend/libs/liveness/ports/live_person_check_port.py | LLD 6.0 |
| `ST-API03-001-BE-03` | AC-US-API03-001-01 | TC-API03-001-J01, TC-API03-001-P01 | backend/apps/recognition_api/routers/liveness/liveness_router.py | LLD 6.1 |
| `ST-API03-001-BE-04` | AC-US-API03-001-02 | TC-API03-001-J02, TC-API03-001-P02 | backend/apps/recognition_api/schemas/liveness/liveness_response_schema.py | LLD 6.1 |
| `ST-API03-001-BE-05` | AC-US-API03-001-02, AC-US-API03-001-05 | TC-API03-001-J02, TC-API03-001-P02, TC-API03-001-S01 | backend/apps/recognition_api/presenters/liveness_response_presenter.py | LLD 6.1 |
| `ST-API03-001-BE-06` | AC-US-API03-001-01, AC-US-API03-001-02, AC-US-API03-001-03, AC-US-API03-001-04, AC-US-API03-001-05 | TC-API03-001-J01, TC-API03-001-P01, TC-API03-001-J02, TC-API03-001-P02, TC-API03-001-J03, TC-API03-001-P03, TC-API03-001-J04, TC-API03-001-P04, TC-API03-001-S01 | backend/libs/pipeline/services/liveness_only_pipeline_service.py | LLD 6.1 |
| `ST-API03-001-BE-07` | AC-US-API03-001-01 | TC-API03-001-J01, TC-API03-001-P01 | backend/apps/recognition_api/dependencies/pipeline_dependency.py | LLD 6.1 |
| `ST-API03-001-BE-08` | AC-US-API03-001-03, AC-US-API03-001-04, AC-US-API03-001-05 | TC-API03-001-J03, TC-API03-001-P03, TC-API03-001-J04, TC-API03-001-P04, TC-API03-001-S01 | backend/libs/pipeline/services/test_liveness_only_pipeline_service.py | LLD 6.1 |
| `ST-API03-001-BE-09` | contract of the story | TC-API03-001-C01 | backend/tests/api/test_liveness_contract.py | LLD 6.1 |
| `ST-API03-001-BE-10` | AC-US-API03-001-01 | TC-API03-001-J01, TC-API03-001-P01 | CaptureStageService.run | LLD 6.1 |
| `ST-API03-001-BE-11` | AC-US-API03-001-04 | TC-API03-001-J04, TC-API03-001-P04 | PolicyReaderPort.read | LLD 6.1 |

## 7. Rules for the developer

- Start from the pseudo-code once pass 2 exists: copy it into the class, then write the code. Until then use the numbered steps of the card (taken from the LLD).
- Test first: write the card's test cases from the test-pack card before the code. A test that cannot fail is not a test.
- Update the LLD with the code: if the real method differs from the LLD, change the LLD in the same pull request.
- Status values in the class block: `pseudo` -> `elaborated` -> `built`. Do not mark `built` before the card's Done when is true.
- No secrets in logs, replies or tests: no photo, key secret, token, threshold or model name. Images stay in memory.
- Reuse the platform classes of EPIC-SEC-01 and the classes of the other epics named in the cards. Do not write a second copy (DR-01).
- Stand-ins (fake gate, default policy reader) are bound only when `PIPELINE_STAND_INS=true`; the production profile refuses them (DR-17).
- Write "secure coding baseline" in comments and documents, and say only what the tests show.

## 8. Open points

| # | Open point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | Whether the presence gate applies to the standalone call (Appendix B item 5; HLD 12.4 says it does). | {blue}Run the gate with the check profile, as the LLD steps say; confirm with the product owner.{/blue} | - |
| 2 | `liveness_router.py` prefix: skeleton has `/liveness`, contract path is `/v1/faces/liveness` (DQ-04, Appendix B item 3). | {blue}Prefix `/faces`, route `/liveness`; correct HLD 5.5.{/blue} | - |
| 3 | No reserved file for the security cases of this epic's stories. | {blue}One shared file `backend/tests/security/test_liveness_controls.py`; the LLD should reserve it.{/blue} | - |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First sub-task document from LLD v0.1 (pass 1, no pseudo-code yet) and the decision register v0.1. |
