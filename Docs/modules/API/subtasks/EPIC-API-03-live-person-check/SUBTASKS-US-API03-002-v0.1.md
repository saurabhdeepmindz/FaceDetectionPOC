# Sub-tasks US-API03-002 Integrator developer sends a burst of photos and gets the burst check by default

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: this story has no screen.

## 1. Purpose and status

As an integrator developer, I want 2 to 5 photos about 300 ms apart to be checked by two live-person models and for identical frames, small movement and glare, and this burst check to be the default for verify and identify, so that a held-up photo or screen is caught.

This document breaks the story into sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are never changed here. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API03-002 Integrator developer sends a burst of photos and gets the burst check by default |
| Epic | EPIC-API-03 Live-person check |
| Story type | BE (back end) |
| Built from | LLD-EPIC-API-03-live-person-check-v0.1.md (sections 6, 7a, 8, 10); stories.json v0.1; epic.json v0.1; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01..DR-22; the register wins where it differs) |
| Contracts | owns: none; uses: C-API03-01 |
| Sub-tasks | 10 (`ST-API03-002-BE-01` to `ST-API03-002-BE-10`) |
| Test cases | 9 (C, J, P) |
| Test-pack card | `ST-API03-002-BE-10` closes the story's tests |
| Version | v0.1, 5 Dec 2026, draft (pass 1: pseudo-code does not exist yet; it comes in pass 2 of the LLD) |

## 2. Acceptance criteria and tests

Test case id form: `TC-API03-002-<letter><nn>`. Letters: J unit test (pytest, beside the code), P API test (pytest with httpx), E journey (pytest with httpx, DR-19: no Playwright in an API-only epic), C contract test, S security test. Security criteria are counted apart: S01, S02, ... The J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API03-002-01 | AC-API-03-01 | the burst check (Tier 2) runs: two live-person models score each photo, and the photos are checked for identical frames, small movement and screen glare or moire; a frames list of fewer than 2 or more than 5 is refused with 400. | `TC-API03-002-J01` unit (pytest); `TC-API03-002-P01` API (pytest + httpx) | `ST-API03-002-BE-01`, `ST-API03-002-BE-02`, `ST-API03-002-BE-03`, `ST-API03-002-BE-04`, `ST-API03-002-BE-05`, `ST-API03-002-BE-08`, `ST-API03-002-BE-09`, `ST-API03-002-BE-10` |
| AC-US-API03-002-02 | AC-API-03-03 | the burst check runs by default without any extra setting. | `TC-API03-002-J02` unit (pytest); `TC-API03-002-P02` API (pytest + httpx) | `ST-API03-002-BE-06`, `ST-API03-002-BE-07` |
| AC-US-API03-002-03 | AC-API-03-04 | it is processed within the speed targets of EPIC-API-02; the number of photos per check stays open until Q-001 and Q-002 are answered. | `TC-API03-002-J03` unit (pytest); `TC-API03-002-P03` API (pytest + httpx) | `ST-API03-002-BE-06`, `ST-API03-002-BE-08`, `ST-API03-002-BE-09` |
| AC-US-API03-002-04 | AC-API-03-07 | it states the tier (burst), the score and the reason LIVE_MULTI_FRAME_VERIFIED, or LIVE_CHALLENGE_FLOW_VERIFIED when a valid challenge was used. | `TC-API03-002-J04` unit (pytest); `TC-API03-002-P04` API (pytest + httpx) | `ST-API03-002-BE-05`, `ST-API03-002-BE-06`, `ST-API03-002-BE-07` |
| Contract of the story | C-API03-01 | Reply and errors match the OpenAPI file | `TC-API03-002-C01` contract (pytest) | `ST-API03-001-BE-09` |

Each security criterion is tested by one S case and is made true by the cards that carry an OWASP row.

## 3. What must exist first

The LLD reserves no foundation id with story number 000 for this epic. The thin foundation of slice 6.0 is reserved under story numbers (see the LLD file tables); the cards of this story need the items below. Platform classes are reused, never rebuilt.

| Needed | From | Why this story needs it |
|---|---|---|
| `ST-API03-001-BE-02` Live-person check port and value classes | this epic, slice 6.0 (story US-API03-001) | Built first so the cards below can call it and the tests can run |
| `ST-API03-003-BE-01` Pass codes enum | this epic, slice 6.0 (story US-API03-003) | Built first so the cards below can call it and the tests can run |
| `ST-API03-003-BE-03` LivenessSettings | this epic, slice 6.0 (story US-API03-003) | Built first so the cards below can call it and the tests can run |
| `ST-API03-003-BE-04` Burst decision policy: five ordered rules | this epic, slice 6.2 (story US-API03-003) | Built first so the cards below can call it and the tests can run |
| `ST-API03-004-BE-01` Single-photo liveness service | this epic, slice 6.3 (story US-API03-004) | Built first so the cards below can call it and the tests can run |
| `ST-API03-005-BE-01` Infrared statistics port | this epic, slice 6.0 (story US-API03-005) | Built first so the cards below can call it and the tests can run |
| `ST-API03-005-BE-02` Infrared hook service | this epic, slice 6.3 (story US-API03-005) | Built first so the cards below can call it and the tests can run |
| `ST-API03-006-BE-04` ChallengeService: issue and consume | this epic, slice 6.4 (story US-API03-006) | Built first so the cards below can call it and the tests can run |
| `ST-API03-007-BE-01` WeakerTierPolicy and the fail-closed path | this epic, slice 6.4 (story US-API03-007) | Built first so the cards below can call it and the tests can run |
| Reuse MlFactory (EPIC-API-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |
| Reuse LivePersonPort (EPIC-API-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |

## 4. Work order (test first)

Step 1 writes every test case of the story as a failing placeholder from the criteria (the test-pack card). Every later card starts by making its own tests real, then writes the code. The test-pack card is closed last, when all cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-API03-002-BE-10` | all test cases of the story: TC-API03-002-C01, TC-API03-002-J01, TC-API03-002-J02, TC-API03-002-J03, TC-API03-002-J04, TC-API03-002-P01, TC-API03-002-P02, TC-API03-002-P03, TC-API03-002-P04 | no production code yet: placeholders only |
| 2 | `ST-API03-002-BE-01` | `TC-API03-002-J01`, `TC-API03-002-P01` | LivePersonModelPort.score |
| 3 | `ST-API03-002-BE-02` | `TC-API03-002-J01`, `TC-API03-002-P01` | BurstSignalsPort.burst_signals; BurstSignals |
| 4 | `ST-API03-002-BE-03` | `TC-API03-002-J01`, `TC-API03-002-P01` | MlFactory.live_person_model; MlFactory.burst_signals; MlFactory.infrared_stats |
| 5 | `ST-API03-002-BE-04` | `TC-API03-002-J01`, `TC-API03-002-P01` | FakeLivePersonModel.score; FakeBurstSignals.burst_signals; FakeInfraredStats.infrared_stat |
| 6 | `ST-API03-002-BE-05` | `TC-API03-002-J01`, `TC-API03-002-P01`, `TC-API03-002-J04`, `TC-API03-002-P04` | BurstLivenessService.check; BurstLivenessService._score_frames; BurstLivenessService._majo |
| 7 | `ST-API03-002-BE-06` | `TC-API03-002-J02`, `TC-API03-002-P02`, `TC-API03-002-J03`, `TC-API03-002-P03`, `TC-API03-002-J04`, `TC-API03-002-P04` | LivenessCheckService.check; LivenessCheckService._choose_tier; LivenessCheckService._combi |
| 8 | `ST-API03-002-BE-07` | `TC-API03-002-J02`, `TC-API03-002-P02`, `TC-API03-002-J04`, `TC-API03-002-P04` | LivePersonStageService.consume_challenge; LivePersonStageService.check |
| 9 | `ST-API03-002-BE-08` | `TC-API03-002-J01`, `TC-API03-002-P01`, `TC-API03-002-J03`, `TC-API03-002-P03` | MiniFasNetLivePersonService.score; MiniFasNetLivePersonService._load_pair |
| 10 | `ST-API03-002-BE-09` | `TC-API03-002-J01`, `TC-API03-002-P01`, `TC-API03-002-J03`, `TC-API03-002-P03` | OpenCvBurstSignalsService.burst_signals; OpenCvBurstSignalsService._face_change; OpenCvBur |

## 5. The sub-tasks

### ST-API03-002-BE-01 Live-person model port

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/ml_runtime/ports/live_person_model_port.py` (New) |
| Classes and methods | LivePersonModelPort.score |
| What to do | Write `LivePersonModelPort.score` as a `typing.Protocol`: it takes one decoded photo and returns the real score of each of the two models. `libs/liveness` names no back-end (rules B16 and B18). |
| Depends on | `ST-API03-003-BE-01` |
| Test first | `TC-API03-002-J01`, `TC-API03-002-P01` (AC-US-API03-002-01). A shape test with `FakeLivePersonModel`. Supporting test, no own case id. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (no steps table for this method) |
| Done when | the cases TC-API03-002-J01, TC-API03-002-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-002-BE-02 Burst signals port

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/ml_runtime/ports/burst_signals_port.py` (New) |
| Classes and methods | BurstSignalsPort.burst_signals; BurstSignals |
| What to do | Write `BurstSignalsPort.burst_signals` and `BurstSignals`: the largest pixel change inside the face, the rigidity and speed of the face flow, the landmark movement and the glare. Only the port is here; `cv2` stays in `libs/ml_runtime`. |
| Depends on | nothing in this story (platform stand-ins only) |
| Test first | `TC-API03-002-J01`, `TC-API03-002-P01` (AC-US-API03-002-01). A shape test with `FakeBurstSignals`. Supporting test, no own case id. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (no steps table for this method) |
| Done when | the cases TC-API03-002-J01, TC-API03-002-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-002-BE-03 Model factory entries

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/ml_runtime/factory.py` (Extend - created by EPIC-API-01) |
| Classes and methods | MlFactory.live_person_model; MlFactory.burst_signals; MlFactory.infrared_stats |
| What to do | Extend `MlFactory` (created by EPIC-API-01) with `live_person_model`, `burst_signals` and `infrared_stats`. Each returns the real back-end, or the fake when the profile says so. |
| Depends on | `ST-API03-002-BE-01`; `ST-API03-002-BE-02`; `ST-API03-005-BE-01`; Reuse MlFactory (EPIC-API-01) |
| Test first | `TC-API03-002-J01`, `TC-API03-002-P01` (AC-US-API03-002-01). A factory test: each method returns an object that satisfies its port, real or fake by profile. Supporting test. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (no steps table for this method) |
| Done when | the cases TC-API03-002-J01, TC-API03-002-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-002-BE-04 Fakes for the three model ports

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/ml_runtime/ports/ml_fakes.py` (Extend - created by EPIC-API-01) |
| Classes and methods | FakeLivePersonModel.score; FakeBurstSignals.burst_signals; FakeInfraredStats.infrared_stats |
| What to do | Extend `ml_fakes.py` with `FakeLivePersonModel.score`, `FakeBurstSignals.burst_signals` and `FakeInfraredStats.infrared_stats`. Each returns settable values so every decision rule and every tier can be tested without model files. |
| Depends on | `ST-API03-002-BE-01`; `ST-API03-002-BE-02`; `ST-API03-005-BE-01` |
| Test first | `TC-API03-002-J01`, `TC-API03-002-P01` (AC-US-API03-002-01). Each fake returns what the test sets. Supporting test. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (no steps table for this method) |
| Done when | the cases TC-API03-002-J01, TC-API03-002-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-002-BE-05 Burst liveness service

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/liveness/services/burst_liveness_service.py` (New) |
| Classes and methods | BurstLivenessService.check; BurstLivenessService._score_frames; BurstLivenessService._majority |
| What to do | Write `BurstLivenessService.check`, `_score_frames` and `_majority`. It scores each photo, takes the mean, the lowest and the share labelled real, asks the signal port, and hands everything to `BurstDecisionPolicy`.<br>Steps (from the LLD, plain words):<br>1. Check the frame count against 2 to 5; otherwise 400 naming frames (the schema stops it first; this is the second lock). [calls LivenessSettings]<br>2. Score each photo with both models through the port; take the mean, the lowest and the share labelled real (majority). [calls LivePersonModelPort.score; BurstLivenessService._majority]<br>3. Ask the signal port for the largest pixel change inside the face, the rigidity and speed of the face flow against its surround, the landmark movement and the glare. [calls BurstSignalsPort.burst_signals]<br>4. Pass scores and signals to the decision rules. [calls BurstDecisionPolicy.decide]<br>5. Return tier 2, score and reason; keep the signals for the log only. Pass code is LIVE_CHALLENGE_FLOW_VERIFIED when a valid challenge was used, otherwise LIVE_MULTI_FRAME_VERIFIED. [calls LivenessVerdict] |
| Depends on | `ST-API03-002-BE-01`; `ST-API03-002-BE-02`; `ST-API03-003-BE-03`; `ST-API03-003-BE-04`; `ST-API03-001-BE-02` |
| Test first | `TC-API03-002-J01`, `TC-API03-002-P01`, `TC-API03-002-J04`, `TC-API03-002-P04` (AC-US-API03-002-01, AC-US-API03-002-04). Written in the files named by the test-pack card `ST-API03-002-BE-10` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2, table "Steps: BurstLivenessService.check (US-API03-002)" |
| Done when | the cases TC-API03-002-J01, TC-API03-002-P01, TC-API03-002-J04, TC-API03-002-P04 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-002-BE-06 Liveness facade: choose the tier

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/liveness/services/liveness_check_service.py` (New) |
| Classes and methods | LivenessCheckService.check; LivenessCheckService._choose_tier; LivenessCheckService._combine |
| What to do | Write `LivenessCheckService.check`, `_choose_tier` and `_combine`. Frames give the burst (tier 2); one image gives the single photo (tier 1); an ir_image adds the infrared tier (tier 3). Both frames and image: frames wins; exactly one frame is refused (Appendix B item 4, Suggested). A failed infrared check overrides a pass. |
| Depends on | `ST-API03-002-BE-05`; `ST-API03-004-BE-01`; `ST-API03-005-BE-02`; `ST-API03-001-BE-02` |
| Test first | `TC-API03-002-J02`, `TC-API03-002-P02`, `TC-API03-002-J03`, `TC-API03-002-P03`, `TC-API03-002-J04`, `TC-API03-002-P04` (AC-US-API03-002-02, AC-US-API03-002-03, AC-US-API03-002-04). Written in the files named by the test-pack card `ST-API03-002-BE-10` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table (no steps table for this method) |
| Done when | the cases TC-API03-002-J02, TC-API03-002-P02, TC-API03-002-J03, TC-API03-002-P03, TC-API03-002-J04, TC-API03-002-P04 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-002-BE-07 Stage adapter LivePersonStageService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/pipeline/services/live_person_stage_service.py` (New) |
| Classes and methods | LivePersonStageService.consume_challenge; LivePersonStageService.check |
| What to do | Write `LivePersonStageService.consume_challenge` and `check`. It makes `LivenessCheckService` satisfy the `LivePersonPort` that EPIC-API-01 defined (consume the challenge, then check) and replaces `FakeLivePerson`. It also holds the fail-closed rule of slice 6.4.<br>**Per DR-17:** the challenge is optional for a burst, behind a setting (`challenge_required_for_burst`) that is off by default; a spoof refusal inside enrol, verify and identify is HTTP 422. |
| Depends on | `ST-API03-002-BE-06`; `ST-API03-006-BE-04`; `ST-API03-007-BE-01`; Reuse LivePersonPort (EPIC-API-01) |
| Test first | `TC-API03-002-J02`, `TC-API03-002-P02`, `TC-API03-002-J04`, `TC-API03-002-P04` (AC-US-API03-002-02, AC-US-API03-002-04). Written in the files named by the test-pack card `ST-API03-002-BE-10` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table (no steps table for this method) |
| Done when | the cases TC-API03-002-J02, TC-API03-002-P02, TC-API03-002-J04, TC-API03-002-P04 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-002-BE-08 MiniFASNet live-person back-end

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/ml_runtime/services/minifasnet_live_person_service.py` (New) |
| Classes and methods | MiniFasNetLivePersonService.score; MiniFasNetLivePersonService._load_pair |
| What to do | Write `MiniFasNetLivePersonService.score` and `_load_pair`: load the two ONNX models (MiniFASNetV2 and V1SE) once, run them in the bounded model pool and return the two real scores. `onnxruntime` is imported only here (B16). The model files are checked by checksum at start (US-API03-013). |
| Depends on | `ST-API03-002-BE-01` |
| Test first | `TC-API03-002-J01`, `TC-API03-002-P01`, `TC-API03-002-J03`, `TC-API03-002-P03` (AC-US-API03-002-01, AC-US-API03-002-03). Written in the files named by the test-pack card `ST-API03-002-BE-10` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table (no steps table for this method) |
| Done when | the cases TC-API03-002-J01, TC-API03-002-P01, TC-API03-002-J03, TC-API03-002-P03 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-002-BE-09 OpenCV burst signals back-end

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/ml_runtime/services/opencv_burst_signals_service.py` (New) |
| Classes and methods | OpenCvBurstSignalsService.burst_signals; OpenCvBurstSignalsService._face_change; OpenCvBurstSignalsService._flow; OpenCvBurstSignalsService._landmark_motion; OpenCvBurstSignalsService._glare |
| What to do | Write `OpenCvBurstSignalsService.burst_signals` with `_face_change`, `_flow`, `_landmark_motion` and `_glare`: the four measures the rules read. `cv2` is imported only here. The work runs in the one bounded pool of `ml_runtime` (risk 5). |
| Depends on | `ST-API03-002-BE-02` |
| Test first | `TC-API03-002-J01`, `TC-API03-002-P01`, `TC-API03-002-J03`, `TC-API03-002-P03` (AC-US-API03-002-01, AC-US-API03-002-03). Written in the files named by the test-pack card `ST-API03-002-BE-10` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table (no steps table for this method) |
| Done when | the cases TC-API03-002-J01, TC-API03-002-P01, TC-API03-002-J03, TC-API03-002-P03 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-002-BE-10 Unit tests of the burst service

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/liveness/services/test_burst_liveness_service.py` (New) |
| Classes and methods | TestBurstLiveness.test_two_to_five_frames; TestBurstLiveness.test_majority_of_photos; TestBurstLiveness.test_burst_is_default; TestBurstLiveness.test_tier_and_score_in_verdict |
| What to do | Write the four unit tests first: `test_two_to_five_frames`, `test_majority_of_photos`, `test_burst_is_default`, `test_tier_and_score_in_verdict`. Use the fakes of ST-API03-002-BE-04. |
| Depends on | `ST-API03-002-BE-05`; `ST-API03-002-BE-04` |
| Test first | Write first, from the criteria, as failing placeholders: `TC-API03-002-C01`, `TC-API03-002-J01`, `TC-API03-002-J02`, `TC-API03-002-J03`, `TC-API03-002-J04`, `TC-API03-002-P01`, `TC-API03-002-P02`, `TC-API03-002-P03`, `TC-API03-002-P04`. Files: J cases in `backend/libs/liveness/services/test_burst_liveness_service.py` (ST-API03-002-BE-10); P cases in `backend/tests/api/test_liveness.py` (file reserved by ST-API03-014-IN-01; the card that needs it first creates it); C case in `backend/tests/api/test_liveness_contract.py` (ST-API03-001-BE-09). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table (no steps table for this method) |
| Done when | every test case of the story is real and passes, and the results are saved under `test-results/` (security cases under `test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-API03-002-BE-01` | AC-US-API03-002-01 | TC-API03-002-J01, TC-API03-002-P01 | backend/libs/ml_runtime/ports/live_person_model_port.py | LLD 6.0 |
| `ST-API03-002-BE-02` | AC-US-API03-002-01 | TC-API03-002-J01, TC-API03-002-P01 | backend/libs/ml_runtime/ports/burst_signals_port.py | LLD 6.0 |
| `ST-API03-002-BE-03` | AC-US-API03-002-01 | TC-API03-002-J01, TC-API03-002-P01 | backend/libs/ml_runtime/factory.py | LLD 6.0 |
| `ST-API03-002-BE-04` | AC-US-API03-002-01 | TC-API03-002-J01, TC-API03-002-P01 | backend/libs/ml_runtime/ports/ml_fakes.py | LLD 6.0 |
| `ST-API03-002-BE-05` | AC-US-API03-002-01, AC-US-API03-002-04 | TC-API03-002-J01, TC-API03-002-P01, TC-API03-002-J04, TC-API03-002-P04 | backend/libs/liveness/services/burst_liveness_service.py | LLD 6.2 |
| `ST-API03-002-BE-06` | AC-US-API03-002-02, AC-US-API03-002-03, AC-US-API03-002-04 | TC-API03-002-J02, TC-API03-002-P02, TC-API03-002-J03, TC-API03-002-P03, TC-API03-002-J04, TC-API03-002-P04 | backend/libs/liveness/services/liveness_check_service.py | LLD 6.2 |
| `ST-API03-002-BE-07` | AC-US-API03-002-02, AC-US-API03-002-04 | TC-API03-002-J02, TC-API03-002-P02, TC-API03-002-J04, TC-API03-002-P04 | backend/libs/pipeline/services/live_person_stage_service.py | LLD 6.2 |
| `ST-API03-002-BE-08` | AC-US-API03-002-01, AC-US-API03-002-03 | TC-API03-002-J01, TC-API03-002-P01, TC-API03-002-J03, TC-API03-002-P03 | backend/libs/ml_runtime/services/minifasnet_live_person_service.py | LLD 6.2 |
| `ST-API03-002-BE-09` | AC-US-API03-002-01, AC-US-API03-002-03 | TC-API03-002-J01, TC-API03-002-P01, TC-API03-002-J03, TC-API03-002-P03 | backend/libs/ml_runtime/services/opencv_burst_signals_service.py | LLD 6.2 |
| `ST-API03-002-BE-10` | AC-US-API03-002-01 | TC-API03-002-J01, TC-API03-002-P01 | backend/libs/liveness/services/test_burst_liveness_service.py | LLD 6.2 |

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
| 1 | Photos per check stay open until Q-001 and Q-002 are answered (ABC). | {blue}Build for 2 to 5; 3 is the planned default.{/blue} | - |
| 2 | The server cannot check the 300 ms spacing (Appendix B item 9). | {blue}Check frame count and frame difference only.{/blue} | - |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First sub-task document from LLD v0.1 (pass 1, no pseudo-code yet) and the decision register v0.1. |
