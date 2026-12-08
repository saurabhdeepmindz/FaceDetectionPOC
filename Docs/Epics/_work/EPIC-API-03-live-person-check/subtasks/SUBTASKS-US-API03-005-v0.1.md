# Sub-tasks US-API03-005 Integrator developer can add an infrared image where the device has one

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: this story has no screen.

## 1. Purpose and status

As an integrator developer, I want an optional ir_image to add an infrared check, so that a printed face or a flat surface is refused by a camera that can see it.

This document breaks the story into sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are never changed here. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API03-005 Integrator developer can add an infrared image where the device has one |
| Epic | EPIC-API-03 Live-person check |
| Story type | BE (back end) |
| Built from | LLD-EPIC-API-03-live-person-check-v0.1.md (sections 6, 7a, 8, 10); stories.json v0.1; epic.json v0.1; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01..DR-22; the register wins where it differs) |
| Contracts | owns: none; uses: C-API03-01 |
| Sub-tasks | 5 (`ST-API03-005-BE-01` to `ST-API03-005-BE-05`) |
| Test cases | 7 (C, J, P) |
| Test-pack card | `ST-API03-005-BE-04` closes the story's tests |
| Version | v0.1, 5 Dec 2026, draft (pass 1: pseudo-code does not exist yet; it comes in pass 2 of the LLD) |

## 2. Acceptance criteria and tests

Test case id form: `TC-API03-005-<letter><nn>`. Letters: J unit test (pytest, beside the code), P API test (pytest with httpx), E journey (pytest with httpx, DR-19: no Playwright in an API-only epic), C contract test, S security test. Security criteria are counted apart: S01, S02, ... The J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API03-005-01 | AC-API-03-12 | it is accepted and the infrared tier (Tier 3) is added to the check. | `TC-API03-005-J01` unit (pytest); `TC-API03-005-P01` API (pytest + httpx) | `ST-API03-005-BE-01`, `ST-API03-005-BE-02`, `ST-API03-005-BE-03` |
| AC-US-API03-005-02 | AC-API-03-13 | the capture is refused with IR_NO_LIVE_FACE or IR_FLAT_SURFACE_SPOOF, and a failed infrared check overrides a pass of the other checks. | `TC-API03-005-J02` unit (pytest); `TC-API03-005-P02` API (pytest + httpx) | `ST-API03-005-BE-02`, `ST-API03-005-BE-03` |
| {blue}AC-US-API03-005-03{/blue} | AC-API-03-14 | {blue}the image is not used and the reply says so (the alternative of refusing the call is an open point).{/blue} | `TC-API03-005-J03` unit (pytest); `TC-API03-005-P03` API (pytest + httpx) | `ST-API03-005-BE-02`, `ST-API03-005-BE-05` |
| Contract of the story | C-API03-01 | Reply and errors match the OpenAPI file | `TC-API03-005-C01` contract (pytest) | `ST-API03-001-BE-09` |

Each security criterion is tested by one S case and is made true by the cards that carry an OWASP row.

## 3. What must exist first

The LLD reserves no foundation id with story number 000 for this epic. The thin foundation of slice 6.0 is reserved under story numbers (see the LLD file tables); the cards of this story need the items below. Platform classes are reused, never rebuilt.

| Needed | From | Why this story needs it |
|---|---|---|
| `ST-API03-001-BE-02` Live-person check port and value classes | this epic, slice 6.0 (story US-API03-001) | Built first so the cards below can call it and the tests can run |
| `ST-API03-002-BE-04` Fakes for the three model ports | this epic, slice 6.0 (story US-API03-002) | Built first so the cards below can call it and the tests can run |
| `ST-API03-003-BE-03` LivenessSettings | this epic, slice 6.0 (story US-API03-003) | Built first so the cards below can call it and the tests can run |
| Reuse PolicyReaderPort (EPIC-API-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |

## 4. Work order (test first)

Step 1 writes every test case of the story as a failing placeholder from the criteria (the test-pack card). Every later card starts by making its own tests real, then writes the code. The test-pack card is closed last, when all cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-API03-005-BE-04` | all test cases of the story: TC-API03-005-C01, TC-API03-005-J01, TC-API03-005-J02, TC-API03-005-J03, TC-API03-005-P01, TC-API03-005-P02, TC-API03-005-P03 | no production code yet: placeholders only |
| 2 | `ST-API03-005-BE-01` | `TC-API03-005-J01`, `TC-API03-005-P01` | InfraredStatsPort.infrared_stats; InfraredStats |
| 3 | `ST-API03-005-BE-05` | `TC-API03-005-J03`, `TC-API03-005-P03` | PolicyReaderPort.read |
| 4 | `ST-API03-005-BE-02` | `TC-API03-005-J01`, `TC-API03-005-P01`, `TC-API03-005-J02`, `TC-API03-005-P02`, `TC-API03-005-J03`, `TC-API03-005-P03` | InfraredHookService.check; InfraredHookService.combine |
| 5 | `ST-API03-005-BE-03` | `TC-API03-005-J01`, `TC-API03-005-P01`, `TC-API03-005-J02`, `TC-API03-005-P02` | OpenCvInfraredStatsService.infrared_stats |

## 5. The sub-tasks

### ST-API03-005-BE-01 Infrared statistics port

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/ml_runtime/ports/infrared_stats_port.py` (New) |
| Classes and methods | InfraredStatsPort.infrared_stats; InfraredStats |
| What to do | Write `InfraredStatsPort.infrared_stats` and `InfraredStats` (contrast, mean brightness, live-face flag). Only the port is here. |
| Depends on | nothing in this story (platform stand-ins only) |
| Test first | `TC-API03-005-J01`, `TC-API03-005-P01` (AC-US-API03-005-01). A shape test with `FakeInfraredStats`. Supporting test. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (no steps table for this method) |
| Done when | the cases TC-API03-005-J01, TC-API03-005-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-005-BE-02 Infrared hook service

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/liveness/services/infrared_hook_service.py` (New) |
| Classes and methods | InfraredHookService.check; InfraredHookService.combine |
| What to do | Write `InfraredHookService.check` and `combine`. The hook can only make a pass fail; it can never turn a refusal into a pass.<br>Steps (from the LLD, plain words):<br>1. Read the tenant switch for infrared (it arrives in the input; blue; stand-in: off). If off, ignore the image and note it in the reply. [calls LivenessInput]<br>2. Measure contrast and mean brightness. [calls InfraredStatsPort.infrared_stats]<br>3. Contrast below 14 or brightness outside 20 to 245: IR_FLAT_SURFACE_SPOOF; no live face: IR_NO_LIVE_FACE. [calls InfraredHookService.check]<br>4. Combine with the other tiers: a failed infrared check overrides a pass of the burst or single photo. [calls InfraredHookService.combine] |
| Depends on | `ST-API03-005-BE-01`; `ST-API03-005-BE-05`; `ST-API03-003-BE-03`; `ST-API03-001-BE-02` |
| Test first | `TC-API03-005-J01`, `TC-API03-005-P01`, `TC-API03-005-J02`, `TC-API03-005-P02`, `TC-API03-005-J03`, `TC-API03-005-P03` (AC-US-API03-005-01, AC-US-API03-005-02, AC-US-API03-005-03). Written in the files named by the test-pack card `ST-API03-005-BE-04` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3, table "Steps: InfraredHookService (US-API03-005)" |
| Done when | the cases TC-API03-005-J01, TC-API03-005-P01, TC-API03-005-J02, TC-API03-005-P02, TC-API03-005-J03, TC-API03-005-P03 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-005-BE-03 OpenCV infrared statistics back-end

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/ml_runtime/services/opencv_infrared_stats_service.py` (New) |
| Classes and methods | OpenCvInfraredStatsService.infrared_stats |
| What to do | Write `OpenCvInfraredStatsService.infrared_stats`: measure the contrast and the mean brightness of the infrared image and whether a live face is seen. `cv2` is imported only here. ABC has no infrared device (Q-002): test with sample infrared data. |
| Depends on | `ST-API03-005-BE-01` |
| Test first | `TC-API03-005-J01`, `TC-API03-005-P01`, `TC-API03-005-J02`, `TC-API03-005-P02` (AC-US-API03-005-01, AC-US-API03-005-02). Written in the files named by the test-pack card `ST-API03-005-BE-04` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table (no steps table for this method) |
| Done when | the cases TC-API03-005-J01, TC-API03-005-P01, TC-API03-005-J02, TC-API03-005-P02 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-005-BE-04 Unit tests of the infrared hook

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/liveness/services/test_infrared_hook_service.py` (New) |
| Classes and methods | TestInfraredHook.test_flat_surface_refused; TestInfraredHook.test_fail_overrides_pass; TestInfraredHook.test_switch_off_ignored_and_said |
| What to do | Write `test_flat_surface_refused`, `test_fail_overrides_pass` and `test_switch_off_ignored_and_said` first. |
| Depends on | `ST-API03-005-BE-02`; `ST-API03-002-BE-04` |
| Test first | Write first, from the criteria, as failing placeholders: `TC-API03-005-C01`, `TC-API03-005-J01`, `TC-API03-005-J02`, `TC-API03-005-J03`, `TC-API03-005-P01`, `TC-API03-005-P02`, `TC-API03-005-P03`. Files: J cases in `backend/libs/liveness/services/test_infrared_hook_service.py` (ST-API03-005-BE-04); P cases in `backend/tests/api/test_liveness.py` (file reserved by ST-API03-014-IN-01; the card that needs it first creates it); C case in `backend/tests/api/test_liveness_contract.py` (ST-API03-001-BE-09). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table (no steps table for this method) |
| Done when | every test case of the story is real and passes, and the results are saved under `test-results/` (security cases under `test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-005-BE-05 Wire the infrared switch (PolicyReaderPort)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | No new file (reuse). Built by: backend/libs/pipeline/ports/policy_reader_port.py (EPIC-API-01; switch from EPIC-PLT-02, FR-003.3 blue). Wired in: LivenessCheckService._choose_tier (infrared switch comes in the input). Action: reuse and wire |
| Classes and methods | PolicyReaderPort.read |
| What to do | Reuse `PolicyReaderPort.read` (backend/libs/pipeline/ports/policy_reader_port.py (EPIC-API-01; switch from EPIC-PLT-02, FR-003.3 blue)). Do not rebuild it. Call it where the LLD says: LivenessCheckService._choose_tier (infrared switch comes in the input). Write the test that proves the behaviour. The infrared switch comes in the input of `LivenessCheckService._choose_tier`. Until EPIC-PLT-02 gives it, `DefaultPolicyReader` answers: infrared off (blue). When it is off the image is ignored and the reply says so.<br>**Per DR-17:** the stand-in is bound only when `PIPELINE_STAND_INS=true`. |
| Depends on | Reuse PolicyReaderPort (EPIC-API-01) |
| Test first | `TC-API03-005-J03`, `TC-API03-005-P03` (AC-US-API03-005-03). Written in the files named by the test-pack card `ST-API03-005-BE-04` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table (no steps table for this method) |
| Done when | the cases TC-API03-005-J03, TC-API03-005-P03 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-API03-005-BE-01` | AC-US-API03-005-01 | TC-API03-005-J01, TC-API03-005-P01 | backend/libs/ml_runtime/ports/infrared_stats_port.py | LLD 6.0 |
| `ST-API03-005-BE-02` | AC-US-API03-005-01, AC-US-API03-005-02, AC-US-API03-005-03 | TC-API03-005-J01, TC-API03-005-P01, TC-API03-005-J02, TC-API03-005-P02, TC-API03-005-J03, TC-API03-005-P03 | backend/libs/liveness/services/infrared_hook_service.py | LLD 6.3 |
| `ST-API03-005-BE-03` | AC-US-API03-005-01, AC-US-API03-005-02 | TC-API03-005-J01, TC-API03-005-P01, TC-API03-005-J02, TC-API03-005-P02 | backend/libs/ml_runtime/services/opencv_infrared_stats_service.py | LLD 6.3 |
| `ST-API03-005-BE-04` | supports all criteria of the story | support tests | backend/libs/liveness/services/test_infrared_hook_service.py | LLD 6.3 |
| `ST-API03-005-BE-05` | AC-US-API03-005-03 | TC-API03-005-J03, TC-API03-005-P03 | PolicyReaderPort.read | LLD 6.3 |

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
| 1 | ABC may have no infrared device (Q-002); an ir_image sent while the feature is off: ignore or refuse (Appendix B item 7). | {blue}Test with sample infrared data; ignore and say so in the reply.{/blue} | - |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First sub-task document from LLD v0.1 (pass 1, no pseudo-code yet) and the decision register v0.1. |
