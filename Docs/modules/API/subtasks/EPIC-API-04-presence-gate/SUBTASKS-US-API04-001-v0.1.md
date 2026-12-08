# Sub-tasks US-API04-001 Gate rules: face size, one foreground face, centre zone and head angles

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: this story has no screen.

## 1. Purpose and status

As the owner of the check pipeline I want one gate that every check passes before any matching, so that only a person who is close, centred and facing the camera is read and passers-by behind them are ignored.

This document breaks the story into sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are never changed here. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API04-001 Gate rules: face size, one foreground face, centre zone and head angles |
| Epic | EPIC-API-04 Presence gate - user stories |
| Story type | BE (back end) |
| Built from | LLD-EPIC-API-04-presence-gate-v0.1.md (sections 6, 7a, 8, 10); stories.json v0.1; epic.json v0.1; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01..DR-22; the register wins where it differs) |
| Contracts | owns: C-API04-01; uses: none |
| Sub-tasks | 15 (`ST-API04-001-BE-01` to `ST-API04-001-BE-15`) |
| Test cases | 11 (C, J, P) |
| Test-pack card | `ST-API04-001-BE-13` closes the story's tests |
| Version | v0.1, 5 Dec 2026, draft (pass 1: pseudo-code does not exist yet; it comes in pass 2 of the LLD) |

## 2. Acceptance criteria and tests

Test case id form: `TC-API04-001-<letter><nn>`. Letters: J unit test (pytest, beside the code), P API test (pytest with httpx), E journey (pytest with httpx, DR-19: no Playwright in an API-only epic), C contract test, S security test. Security criteria are counted apart: S01, S02, ... The J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API04-001-01 | AC-API-04-01 | the reply is refused with `ROAMING_TOO_FAR` and the hint 'step closer'; no match is attempted and no template is read. | `TC-API04-001-J01` unit (pytest); `TC-API04-001-P01` API (pytest + httpx) | `ST-API04-001-BE-01`, `ST-API04-001-BE-02`, `ST-API04-001-BE-03`, `ST-API04-001-BE-04`, `ST-API04-001-BE-05`, `ST-API04-001-BE-11`, `ST-API04-001-BE-12`, `ST-API04-001-BE-13`, `ST-API04-001-BE-14`, `ST-API04-001-BE-15` |
| SC-API04-001-02 | AC-API-04-02 | the check runs for the largest face only; the smaller faces are ignored and their number is returned as `background_faces_ignored`. | `TC-API04-001-J02` unit (pytest); `TC-API04-001-P02` API (pytest + httpx) | `ST-API04-001-BE-10`, `ST-API04-001-BE-11`, `ST-API04-001-BE-12`, `ST-API04-001-BE-13` |
| SC-API04-001-03 | AC-API-04-03 | the reply is refused with `MULTIPLE_FOREGROUND_FACES` and the hint 'approach one at a time'. | `TC-API04-001-J03` unit (pytest); `TC-API04-001-P03` API (pytest + httpx) | `ST-API04-001-BE-10`, `ST-API04-001-BE-12`, `ST-API04-001-BE-13` |
| SC-API04-001-04 | AC-API-04-04 | the reply is refused with `FACE_OFF_CENTER`. | `TC-API04-001-J04` unit (pytest); `TC-API04-001-P04` API (pytest + httpx) | `ST-API04-001-BE-06`, `ST-API04-001-BE-11`, `ST-API04-001-BE-12`, `ST-API04-001-BE-13` |
| SC-API04-001-05 | AC-API-04-05 | the reply is refused with the head-pose code (`HEAD_TURNED_AWAY`, `HEAD_TILTED_AWAY` or `HEAD_TILTED_ROLL`) and the hint 'look at the camera'. | `TC-API04-001-J05` unit (pytest); `TC-API04-001-P05` API (pytest + httpx) | `ST-API04-001-BE-07`, `ST-API04-001-BE-08`, `ST-API04-001-BE-09`, `ST-API04-001-BE-11`, `ST-API04-001-BE-12`, `ST-API04-001-BE-13` |
| Contract of the story | C-API04-01 | Reply and errors match the OpenAPI file | `TC-API04-001-C01` contract (pytest) | `ST-API04-001-BE-13` |

Each security criterion is tested by one S case and is made true by the cards that carry an OWASP row.

## 3. What must exist first

The LLD reserves no foundation id with story number 000 for this epic. The thin foundation of slice 6.0 is reserved under story numbers (see the LLD file tables); the cards of this story need the items below. Platform classes are reused, never rebuilt.

| Needed | From | Why this story needs it |
|---|---|---|
| `ST-API04-002-BE-01` GateModelUnavailableException | this epic, slice 6.2 (story US-API04-002) | Built first so the cards below can call it and the tests can run |
| `ST-API04-003-BE-01` GateLimitsPort | this epic, slice 6.3 (story US-API04-003) | Built first so the cards below can call it and the tests can run |
| Reuse RejectionCode, PhotoRejectedException (EPIC-API-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |
| Reuse ImageCheckService, ModelIntegrityCheck, FaceDetectorPort, HeadPosePort (EPIC-SEC-01, libs/ml_runtime) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |

## 4. Work order (test first)

Step 1 writes every test case of the story as a failing placeholder from the criteria (the test-pack card). Every later card starts by making its own tests real, then writes the code. The test-pack card is closed last, when all cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-API04-001-BE-13` | all test cases of the story: TC-API04-001-C01, TC-API04-001-J01, TC-API04-001-J02, TC-API04-001-J03, TC-API04-001-J04, TC-API04-001-J05, TC-API04-001-P01, TC-API04-001-P02, TC-API04-001-P03, TC-API04-001-P04, TC-API04-001-P05 | no production code yet: placeholders only |
| 2 | `ST-API04-001-BE-01` | `TC-API04-001-J01`, `TC-API04-001-P01` | `GateLimits`: `as_figures` |
| 3 | `ST-API04-001-BE-02` | `TC-API04-001-J01`, `TC-API04-001-P01` | `FrameFaces`: `largest`, `count` |
| 4 | `ST-API04-001-BE-03` | `TC-API04-001-J01`, `TC-API04-001-P01` | `GateFigures`; `GateResult`: `refused` |
| 5 | `ST-API04-001-BE-04` | `TC-API04-001-J01`, `TC-API04-001-P01` | `NoFaceException` |
| 6 | `ST-API04-001-BE-05` | `TC-API04-001-J01`, `TC-API04-001-P01` | `RoamingTooFarException` |
| 7 | `ST-API04-001-BE-06` | `TC-API04-001-J04`, `TC-API04-001-P04` | `FaceOffCenterException` |
| 8 | `ST-API04-001-BE-07` | `TC-API04-001-J05`, `TC-API04-001-P05` | `HeadTurnedAwayException` |
| 9 | `ST-API04-001-BE-08` | `TC-API04-001-J05`, `TC-API04-001-P05` | `HeadTiltedAwayException` |
| 10 | `ST-API04-001-BE-09` | `TC-API04-001-J05`, `TC-API04-001-P05` | `HeadTiltedRollException` |
| 11 | `ST-API04-001-BE-10` | `TC-API04-001-J02`, `TC-API04-001-P02`, `TC-API04-001-J03`, `TC-API04-001-P03` | `MultipleForegroundFacesException` |
| 12 | `ST-API04-001-BE-11` | `TC-API04-001-J01`, `TC-API04-001-P01`, `TC-API04-001-J02`, `TC-API04-001-P02`, `TC-API04-001-J04`, `TC-API04-001-P04`, `TC-API04-001-J05`, `TC-API04-001-P05` | `FaceFiguresService`: `measure`, `area_of`, `centre_offset_pct` |
| 13 | `ST-API04-001-BE-12` | `TC-API04-001-J01`, `TC-API04-001-P01`, `TC-API04-001-J02`, `TC-API04-001-P02`, `TC-API04-001-J03`, `TC-API04-001-P03`, `TC-API04-001-J04`, `TC-API04-001-P04`, `TC-API04-001-J05`, `TC-API04-001-P05` | `GateRulesPolicy`: `check_height`, `check_centre`, `check_pose`, `check_dominance` |
| 14 | `ST-API04-001-BE-13` | `TC-API04-001-J01`, `TC-API04-001-P01`, `TC-API04-001-J02`, `TC-API04-001-P02`, `TC-API04-001-J03`, `TC-API04-001-P03`, `TC-API04-001-J04`, `TC-API04-001-P04`, `TC-API04-001-J05`, `TC-API04-001-P05`, `TC-API04-001-C01` | `PresenceGateService`: `assess`, `evaluate`, `_main_face` |
| 15 | `ST-API04-001-BE-14` | `TC-API04-001-J01`, `TC-API04-001-P01` | `FrameAnalysisService`: `analyse` |
| 16 | `ST-API04-001-BE-15` | `TC-API04-001-J01`, `TC-API04-001-P01` | public door: exports the service, policies, models, errors and port |

## 5. The sub-tasks

### ST-API04-001-BE-01 GateLimits value class

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/presence_gate/models/gate_limits_model.py` (New) |
| Classes and methods | `GateLimits`: `as_figures` |
| What to do | Write the frozen value class `GateLimits` (minimum face height %, centre zone %, yaw, pitch and roll limits, dominance ratio, minimum pixels, face confidence) and `as_figures`, which returns the limits as plain figures for the reply and the log. No database import (open point 8: plain value objects in `models/`). |
| Depends on | nothing in this story (platform stand-ins only) |
| Test first | `TC-API04-001-J01`, `TC-API04-001-P01` (SC-API04-001-01). A shape test: fields and `as_figures`. Supporting test. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this method) |
| Done when | the cases TC-API04-001-J01, TC-API04-001-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-001-BE-02 FrameFaces value class

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/presence_gate/models/frame_faces_model.py` (New) |
| Classes and methods | `FrameFaces`: `largest`, `count` |
| What to do | Write the frozen value class `FrameFaces` (faces with box, confidence and pose, and the frame size) with `largest` and `count`. |
| Depends on | nothing in this story (platform stand-ins only) |
| Test first | `TC-API04-001-J01`, `TC-API04-001-P01` (SC-API04-001-01). A shape test: `largest` returns the face of the biggest area, `count` the number of faces. Supporting test. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this method) |
| Done when | the cases TC-API04-001-J01, TC-API04-001-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-001-BE-03 GateFigures and GateResult value classes

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/presence_gate/models/gate_result_model.py` (New) |
| Classes and methods | `GateFigures`; `GateResult`: `refused` |
| What to do | Write `GateFigures` (face height %, centre offset %, yaw, pitch, roll, faces found, background faces ignored) and `GateResult` with `refused`: the code of the first refusal or none, and the figures. |
| Depends on | `ST-API04-001-BE-01`; `ST-API04-001-BE-02` |
| Test first | `TC-API04-001-J01`, `TC-API04-001-P01` (SC-API04-001-01). A shape test: `refused` is true when a code is set. Supporting test. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this method) |
| Done when | the cases TC-API04-001-J01, TC-API04-001-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-001-BE-04 NO_FACE code

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | No new file (per DR-16). LLD says `backend/libs/presence_gate/errors/no_face_exception.py`. The code `NO_FACE` is a member of `RejectionCode` (`backend/libs/common/enums/rejection_code_enum.py`, EPIC-API-01); the exception that carries it is `PhotoRejectedException` (EPIC-API-01). |
| Classes and methods | `NoFaceException` |
| What to do | Make the code `NO_FACE` available to the gate: a refusal when no face has a confidence of at least 0.72. Add the code, its message and hint to the reply policy of EPIC-API-01 and test that the gate result for an empty frame carries it with zero figures.<br>**Register DR-16:** one `PhotoRejectedException` carries a `RejectionCode`; there is no file per code, so `NoFaceException` is not created as a file. |
| Depends on | `ST-API04-001-BE-03`; Reuse RejectionCode, PhotoRejectedException (EPIC-API-01) |
| Test first | `TC-API04-001-J01`, `TC-API04-001-P01` (SC-API04-001-01). Written in the files named by the test-pack card `ST-API04-001-BE-13` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this method) |
| Done when | the cases TC-API04-001-J01, TC-API04-001-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-001-BE-05 ROAMING_TOO_FAR code

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | No new file (per DR-16). LLD says `backend/libs/presence_gate/errors/roaming_too_far_exception.py`. The code `ROAMING_TOO_FAR` is a member of `RejectionCode` (`backend/libs/common/enums/rejection_code_enum.py`, EPIC-API-01); the exception that carries it is `PhotoRejectedException` (EPIC-API-01). |
| Classes and methods | `RoamingTooFarException` |
| What to do | Make the code `ROAMING_TOO_FAR` available: face height below the limit (18 %, or 20 % at enrolment) or below 80 pixels. Add the code, its message and hint, and test that the rule gives it with the figures.<br>**Register DR-16:** one `PhotoRejectedException` carries a `RejectionCode`; there is no file per code, so `RoamingTooFarException` is not created as a file. |
| Depends on | `ST-API04-001-BE-03`; Reuse RejectionCode, PhotoRejectedException (EPIC-API-01) |
| Test first | `TC-API04-001-J01`, `TC-API04-001-P01` (SC-API04-001-01). Written in the files named by the test-pack card `ST-API04-001-BE-13` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this method) |
| Done when | the cases TC-API04-001-J01, TC-API04-001-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-001-BE-06 FACE_OFF_CENTER code

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | No new file (per DR-16). LLD says `backend/libs/presence_gate/errors/face_off_center_exception.py`. The code `FACE_OFF_CENTER` is a member of `RejectionCode` (`backend/libs/common/enums/rejection_code_enum.py`, EPIC-API-01); the exception that carries it is `PhotoRejectedException` (EPIC-API-01). |
| Classes and methods | `FaceOffCenterException` |
| What to do | Make the code `FACE_OFF_CENTER` available: the face centre lies outside 32 % of the frame centre. Add the code, its message and hint, and test that the rule gives it.<br>**Register DR-16:** one `PhotoRejectedException` carries a `RejectionCode`; there is no file per code, so `FaceOffCenterException` is not created as a file. |
| Depends on | `ST-API04-001-BE-03`; Reuse RejectionCode, PhotoRejectedException (EPIC-API-01) |
| Test first | `TC-API04-001-J04`, `TC-API04-001-P04` (SC-API04-001-04). Written in the files named by the test-pack card `ST-API04-001-BE-13` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this method) |
| Done when | the cases TC-API04-001-J04, TC-API04-001-P04 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-001-BE-07 HEAD_TURNED_AWAY code

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | No new file (per DR-16). LLD says `backend/libs/presence_gate/errors/head_turned_away_exception.py`. The code `HEAD_TURNED_AWAY` is a member of `RejectionCode` (`backend/libs/common/enums/rejection_code_enum.py`, EPIC-API-01); the exception that carries it is `PhotoRejectedException` (EPIC-API-01). |
| Classes and methods | `HeadTurnedAwayException` |
| What to do | Make the code `HEAD_TURNED_AWAY` available: yaw above the limit (22 degrees). Mapping as suggested in Appendix B item 3 (yaw gives TURNED_AWAY).<br>**Register DR-16:** one `PhotoRejectedException` carries a `RejectionCode`; there is no file per code, so `HeadTurnedAwayException` is not created as a file. |
| Depends on | `ST-API04-001-BE-03`; Reuse RejectionCode, PhotoRejectedException (EPIC-API-01) |
| Test first | `TC-API04-001-J05`, `TC-API04-001-P05` (SC-API04-001-05). Written in the files named by the test-pack card `ST-API04-001-BE-13` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this method) |
| Done when | the cases TC-API04-001-J05, TC-API04-001-P05 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-001-BE-08 HEAD_TILTED_AWAY code

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | No new file (per DR-16). LLD says `backend/libs/presence_gate/errors/head_tilted_away_exception.py`. The code `HEAD_TILTED_AWAY` is a member of `RejectionCode` (`backend/libs/common/enums/rejection_code_enum.py`, EPIC-API-01); the exception that carries it is `PhotoRejectedException` (EPIC-API-01). |
| Classes and methods | `HeadTiltedAwayException` |
| What to do | Make the code `HEAD_TILTED_AWAY` available: pitch above the limit (22 degrees).<br>**Register DR-16:** one `PhotoRejectedException` carries a `RejectionCode`; there is no file per code, so `HeadTiltedAwayException` is not created as a file. |
| Depends on | `ST-API04-001-BE-03`; Reuse RejectionCode, PhotoRejectedException (EPIC-API-01) |
| Test first | `TC-API04-001-J05`, `TC-API04-001-P05` (SC-API04-001-05). Written in the files named by the test-pack card `ST-API04-001-BE-13` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this method) |
| Done when | the cases TC-API04-001-J05, TC-API04-001-P05 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-001-BE-09 HEAD_TILTED_ROLL code

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | No new file (per DR-16). LLD says `backend/libs/presence_gate/errors/head_tilted_roll_exception.py`. The code `HEAD_TILTED_ROLL` is a member of `RejectionCode` (`backend/libs/common/enums/rejection_code_enum.py`, EPIC-API-01); the exception that carries it is `PhotoRejectedException` (EPIC-API-01). |
| Classes and methods | `HeadTiltedRollException` |
| What to do | Make the code `HEAD_TILTED_ROLL` available: roll above the limit (20 degrees).<br>**Register DR-16:** one `PhotoRejectedException` carries a `RejectionCode`; there is no file per code, so `HeadTiltedRollException` is not created as a file. |
| Depends on | `ST-API04-001-BE-03`; Reuse RejectionCode, PhotoRejectedException (EPIC-API-01) |
| Test first | `TC-API04-001-J05`, `TC-API04-001-P05` (SC-API04-001-05). Written in the files named by the test-pack card `ST-API04-001-BE-13` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this method) |
| Done when | the cases TC-API04-001-J05, TC-API04-001-P05 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-001-BE-10 MULTIPLE_FOREGROUND_FACES code

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | No new file (per DR-16). LLD says `backend/libs/presence_gate/errors/multiple_foreground_faces_exception.py`. The code `MULTIPLE_FOREGROUND_FACES` is a member of `RejectionCode` (`backend/libs/common/enums/rejection_code_enum.py`, EPIC-API-01); the exception that carries it is `PhotoRejectedException` (EPIC-API-01). |
| Classes and methods | `MultipleForegroundFacesException` |
| What to do | Make the code `MULTIPLE_FOREGROUND_FACES` available: the largest face is less than 1.8 times the area of the next. When the largest is at least 1.8 times, the check runs for it and the others are counted as ignored.<br>**Register DR-16:** one `PhotoRejectedException` carries a `RejectionCode`; there is no file per code, so `MultipleForegroundFacesException` is not created as a file. |
| Depends on | `ST-API04-001-BE-03`; Reuse RejectionCode, PhotoRejectedException (EPIC-API-01) |
| Test first | `TC-API04-001-J02`, `TC-API04-001-P02`, `TC-API04-001-J03`, `TC-API04-001-P03` (SC-API04-001-02, SC-API04-001-03). Written in the files named by the test-pack card `ST-API04-001-BE-13` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this method) |
| Done when | the cases TC-API04-001-J02, TC-API04-001-P02, TC-API04-001-J03, TC-API04-001-P03 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-001-BE-11 FaceFiguresService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/presence_gate/services/face_figures_service.py` (New) |
| Classes and methods | `FaceFiguresService`: `measure`, `area_of`, `centre_offset_pct` |
| What to do | Write `FaceFiguresService.measure` (height %, centre offset %, yaw, pitch, roll of a face), `area_of` and `centre_offset_pct`. Pure arithmetic on the detected faces. |
| Depends on | `ST-API04-001-BE-02`; `ST-API04-001-BE-03` |
| Test first | `TC-API04-001-J01`, `TC-API04-001-P01`, `TC-API04-001-J02`, `TC-API04-001-P02`, `TC-API04-001-J04`, `TC-API04-001-P04`, `TC-API04-001-J05`, `TC-API04-001-P05` (SC-API04-001-01, SC-API04-001-02, SC-API04-001-04, SC-API04-001-05). Written in the files named by the test-pack card `ST-API04-001-BE-13` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this method) |
| Done when | the cases TC-API04-001-J01, TC-API04-001-P01, TC-API04-001-J02, TC-API04-001-P02, TC-API04-001-J04, TC-API04-001-P04, TC-API04-001-J05, TC-API04-001-P05 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-001-BE-12 GateRulesPolicy: one method per rule

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/presence_gate/policies/gate_rules_policy.py` (New) |
| Classes and methods | `GateRulesPolicy`: `check_height`, `check_centre`, `check_pose`, `check_dominance` |
| What to do | Write `GateRulesPolicy` with one small method per rule: `check_height`, `check_centre`, `check_pose`, `check_dominance`. Each returns the refusal code with the figures, or nothing. `check_centre` has no steps table in the LLD: the face centre must lie inside the centre zone (32 % by default).<br>Steps (from the LLD, plain words):<br>**GateRulesPolicy.check_height**<br>1. Height % must be at least the limit (18, or 20 at enrolment) and the height in pixels at least 80; else `RoamingTooFarException`.<br>**GateRulesPolicy.check_pose**<br>1. Yaw above the limit gives `HeadTurnedAwayException`; pitch gives `HeadTiltedAwayException`; roll gives `HeadTiltedRollException`. Mapping as suggested in Appendix B 3.<br>**GateRulesPolicy.check_dominance**<br>1. Compare the area of the largest face with the next; below the ratio (1.8) raise `MultipleForegroundFacesException`; at or above it return the number of faces ignored. |
| Depends on | `ST-API04-001-BE-01`; `ST-API04-001-BE-03`; `ST-API04-001-BE-04`; `ST-API04-001-BE-11` |
| Test first | `TC-API04-001-J01`, `TC-API04-001-P01`, `TC-API04-001-J02`, `TC-API04-001-P02`, `TC-API04-001-J03`, `TC-API04-001-P03`, `TC-API04-001-J04`, `TC-API04-001-P04`, `TC-API04-001-J05`, `TC-API04-001-P05` (SC-API04-001-01, SC-API04-001-02, SC-API04-001-03, SC-API04-001-04, SC-API04-001-05). Written in the files named by the test-pack card `ST-API04-001-BE-13` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1, table "Steps of the non-trivial methods" |
| Done when | the cases TC-API04-001-J01, TC-API04-001-P01, TC-API04-001-J02, TC-API04-001-P02, TC-API04-001-J03, TC-API04-001-P03, TC-API04-001-J04, TC-API04-001-P04, TC-API04-001-J05, TC-API04-001-P05 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-001-BE-13 PresenceGateService: assess and evaluate

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/presence_gate/services/presence_gate_service.py` (New - POC logic to be moved in) |
| Classes and methods | `PresenceGateService`: `assess`, `evaluate`, `_main_face` |
| What to do | Write `PresenceGateService.assess` (the non-raising call used by inspect-frame), `evaluate` (the call used by every check) and `_main_face`. The first rule that fires decides. The gate keeps nothing between frames and never decides a match or a spoof (POC logic is moved in).<br>Steps (from the LLD, plain words):<br>**PresenceGateService.assess**<br>1. Take `FrameFaces` and `GateLimits`. If no face has confidence at least 0.72, return a refused `GateResult` with `NO_FACE` and zero figures.<br>2. `_main_face`: order faces by area with `FaceFiguresService.area_of`; take the largest.<br>3. Measure the largest face with `FaceFiguresService.measure` (height %, centre offset %, yaw, pitch, roll).<br>4. Run `GateRulesPolicy.check_height`, `check_centre`, `check_pose` in this order; the first refusal ends the call with its code and the figures.<br>5. If more than one face: `GateRulesPolicy.check_dominance`; a pass returns the count of the others as `background_faces_ignored`.<br>6. Return a passed `GateResult` with the figures.<br>**PresenceGateService.evaluate**<br>1. Call `assess`.<br>2. If refused, raise the exception of the code (a small table from code to exception class); the exception carries the figures and the code.<br>3. If passed, return the `GateResult` to the pipeline. The gate never decides a match or a spoof.<br>**Per DR-17:** the quality-gate port lives in `libs/pipeline/ports`; the pipeline reaches the gate through it.<br>**Register DR-16:** the gate returns the `RejectionCode` in `GateResult` and the pipeline raises one `PhotoRejectedException` carrying it; the layer rule B3 keeps `libs/presence_gate` from importing `libs/pipeline`. |
| Depends on | `ST-API04-001-BE-01`; `ST-API04-001-BE-02`; `ST-API04-001-BE-03`; `ST-API04-001-BE-04`; `ST-API04-001-BE-05`; `ST-API04-001-BE-06`; `ST-API04-001-BE-07`; `ST-API04-001-BE-08`; `ST-API04-001-BE-09`; `ST-API04-001-BE-10`; `ST-API04-001-BE-11`; `ST-API04-001-BE-12` |
| Test first | Write first, from the criteria, as failing placeholders: `TC-API04-001-C01`, `TC-API04-001-J01`, `TC-API04-001-J02`, `TC-API04-001-J03`, `TC-API04-001-J04`, `TC-API04-001-J05`, `TC-API04-001-P01`, `TC-API04-001-P02`, `TC-API04-001-P03`, `TC-API04-001-P04`, `TC-API04-001-P05`. Files: J cases in `backend/libs/presence_gate/services/test_presence_gate_service.py` (ST-API04-007-IN-03) and `backend/libs/presence_gate/policies/test_gate_rules_policy.py` (ST-API04-007-IN-04); P cases in `backend/tests/api/test_gate_in_checks.py` (ST-API04-007-IN-02); C case: the reply and errors compared with the OpenAPI file, written in the P file of the story. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1, table "Steps of the non-trivial methods" |
| Done when | every test case of the story is real and passes, and the results are saved under `test-results/` (security cases under `test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-001-BE-14 FrameAnalysisService: decode, detect, pose

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/presence_gate/services/frame_analysis_service.py` (New) |
| Classes and methods | `FrameAnalysisService`: `analyse` |
| What to do | Write `FrameAnalysisService.analyse`: decode the frame through the platform image check, then call the detector and head-pose ports of `libs/ml_runtime` (rule B16). A port failure or a checksum mismatch is the fail-closed path of slice B.<br>Steps (from the LLD, plain words):<br>**FrameAnalysisService.analyse**<br>1. Ask the image check (platform) to decode the frame; a bad image raises the platform `INVALID_IMAGE` error.<br>2. Ask `FaceDetectorPort.detect` for faces and `HeadPosePort.estimate` for each face. Control (fail closed): a port failure or a checksum mismatch raises `GateModelUnavailableException` (slice B).<br>3. Return `FrameFaces` with the frame size. |
| Depends on | `ST-API04-001-BE-02`; `ST-API04-002-BE-01`; Reuse ImageCheckService, ModelIntegrityCheck, FaceDetectorPort, HeadPosePort (EPIC-SEC-01, libs/ml_runtime) |
| Test first | `TC-API04-001-J01`, `TC-API04-001-P01` (SC-API04-001-01). Written in the files named by the test-pack card `ST-API04-001-BE-13` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1, table "Steps of the non-trivial methods" |
| Done when | the cases TC-API04-001-J01, TC-API04-001-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-001-BE-15 Public door of libs/presence_gate

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/presence_gate/__init__.py` (Extend - exists, empty `__all__`) |
| Classes and methods | public door: exports the service, policies, models, errors and port (rule B17) |
| What to do | Fill the public door of `libs/presence_gate`: export the service, the policies, the value classes, the errors and the port, and nothing else (rule B17). Add each name only when its class exists. |
| Depends on | `ST-API04-001-BE-13`; `ST-API04-003-BE-01` |
| Test first | `TC-API04-001-J01`, `TC-API04-001-P01` (SC-API04-001-01). An import test: other libraries import only the exported names from the door. Supporting test. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (no steps table for this method) |
| Done when | the cases TC-API04-001-J01, TC-API04-001-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-API04-001-BE-01` | SC-API04-001-01 | TC-API04-001-J01, TC-API04-001-P01 | backend/libs/presence_gate/models/gate_limits_model.py | LLD 6.1 |
| `ST-API04-001-BE-02` | SC-API04-001-01 | TC-API04-001-J01, TC-API04-001-P01 | backend/libs/presence_gate/models/frame_faces_model.py | LLD 6.1 |
| `ST-API04-001-BE-03` | SC-API04-001-01 | TC-API04-001-J01, TC-API04-001-P01 | backend/libs/presence_gate/models/gate_result_model.py | LLD 6.1 |
| `ST-API04-001-BE-04` | SC-API04-001-01 | TC-API04-001-J01, TC-API04-001-P01 | backend/libs/presence_gate/errors/no_face_exception.py | LLD 6.1 |
| `ST-API04-001-BE-05` | SC-API04-001-01 | TC-API04-001-J01, TC-API04-001-P01 | backend/libs/presence_gate/errors/roaming_too_far_exception.py | LLD 6.1 |
| `ST-API04-001-BE-06` | SC-API04-001-04 | TC-API04-001-J04, TC-API04-001-P04 | backend/libs/presence_gate/errors/face_off_center_exception.py | LLD 6.1 |
| `ST-API04-001-BE-07` | SC-API04-001-05 | TC-API04-001-J05, TC-API04-001-P05 | backend/libs/presence_gate/errors/head_turned_away_exception.py | LLD 6.1 |
| `ST-API04-001-BE-08` | SC-API04-001-05 | TC-API04-001-J05, TC-API04-001-P05 | backend/libs/presence_gate/errors/head_tilted_away_exception.py | LLD 6.1 |
| `ST-API04-001-BE-09` | SC-API04-001-05 | TC-API04-001-J05, TC-API04-001-P05 | backend/libs/presence_gate/errors/head_tilted_roll_exception.py | LLD 6.1 |
| `ST-API04-001-BE-10` | SC-API04-001-02, SC-API04-001-03 | TC-API04-001-J02, TC-API04-001-P02, TC-API04-001-J03, TC-API04-001-P03 | backend/libs/presence_gate/errors/multiple_foreground_faces_exception.py | LLD 6.1 |
| `ST-API04-001-BE-11` | SC-API04-001-01, SC-API04-001-02, SC-API04-001-04, SC-API04-001-05 | TC-API04-001-J01, TC-API04-001-P01, TC-API04-001-J02, TC-API04-001-P02, TC-API04-001-J04, TC-API04-001-P04, TC-API04-001-J05, TC-API04-001-P05 | backend/libs/presence_gate/services/face_figures_service.py | LLD 6.1 |
| `ST-API04-001-BE-12` | SC-API04-001-01, SC-API04-001-02, SC-API04-001-03, SC-API04-001-04, SC-API04-001-05 | TC-API04-001-J01, TC-API04-001-P01, TC-API04-001-J02, TC-API04-001-P02, TC-API04-001-J03, TC-API04-001-P03, TC-API04-001-J04, TC-API04-001-P04, TC-API04-001-J05, TC-API04-001-P05 | backend/libs/presence_gate/policies/gate_rules_policy.py | LLD 6.1 |
| `ST-API04-001-BE-13` | SC-API04-001-01, SC-API04-001-02, SC-API04-001-03, SC-API04-001-04, SC-API04-001-05, contract of the story | TC-API04-001-J01, TC-API04-001-P01, TC-API04-001-J02, TC-API04-001-P02, TC-API04-001-J03, TC-API04-001-P03, TC-API04-001-J04, TC-API04-001-P04, TC-API04-001-J05, TC-API04-001-P05, TC-API04-001-C01 | backend/libs/presence_gate/services/presence_gate_service.py | LLD 6.1 |
| `ST-API04-001-BE-14` | SC-API04-001-01 | TC-API04-001-J01, TC-API04-001-P01 | backend/libs/presence_gate/services/frame_analysis_service.py | LLD 6.1 |
| `ST-API04-001-BE-15` | SC-API04-001-01 | TC-API04-001-J01, TC-API04-001-P01 | backend/libs/presence_gate/__init__.py | LLD 6.1 |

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
| 1 | {blue}Register DR-16{/blue} on `ST-API04-001-BE-04`: the register says: one `PhotoRejectedException` carries a `RejectionCode`; there is no file per code, so `NoFaceException` is not created as a file. LLD says: one exception file per gate code (`NoFaceException`, rule B7). | {blue}Follow the register; the LLD is corrected in v0.2.{/blue} | - |
| 2 | {blue}Register DR-16{/blue} on `ST-API04-001-BE-05`: the register says: one `PhotoRejectedException` carries a `RejectionCode`; there is no file per code, so `RoamingTooFarException` is not created as a file. LLD says: one exception file per gate code (`RoamingTooFarException`, rule B7). | {blue}Follow the register; the LLD is corrected in v0.2.{/blue} | - |
| 3 | {blue}Register DR-16{/blue} on `ST-API04-001-BE-06`: the register says: one `PhotoRejectedException` carries a `RejectionCode`; there is no file per code, so `FaceOffCenterException` is not created as a file. LLD says: one exception file per gate code (`FaceOffCenterException`, rule B7). | {blue}Follow the register; the LLD is corrected in v0.2.{/blue} | - |
| 4 | {blue}Register DR-16{/blue} on `ST-API04-001-BE-07`: the register says: one `PhotoRejectedException` carries a `RejectionCode`; there is no file per code, so `HeadTurnedAwayException` is not created as a file. LLD says: one exception file per gate code (`HeadTurnedAwayException`, rule B7). | {blue}Follow the register; the LLD is corrected in v0.2.{/blue} | - |
| 5 | {blue}Register DR-16{/blue} on `ST-API04-001-BE-08`: the register says: one `PhotoRejectedException` carries a `RejectionCode`; there is no file per code, so `HeadTiltedAwayException` is not created as a file. LLD says: one exception file per gate code (`HeadTiltedAwayException`, rule B7). | {blue}Follow the register; the LLD is corrected in v0.2.{/blue} | - |
| 6 | {blue}Register DR-16{/blue} on `ST-API04-001-BE-09`: the register says: one `PhotoRejectedException` carries a `RejectionCode`; there is no file per code, so `HeadTiltedRollException` is not created as a file. LLD says: one exception file per gate code (`HeadTiltedRollException`, rule B7). | {blue}Follow the register; the LLD is corrected in v0.2.{/blue} | - |
| 7 | {blue}Register DR-16{/blue} on `ST-API04-001-BE-10`: the register says: one `PhotoRejectedException` carries a `RejectionCode`; there is no file per code, so `MultipleForegroundFacesException` is not created as a file. LLD says: one exception file per gate code (`MultipleForegroundFacesException`, rule B7). | {blue}Follow the register; the LLD is corrected in v0.2.{/blue} | - |
| 8 | {blue}Register DR-16{/blue} on `ST-API04-001-BE-13`: the register says: the gate returns the `RejectionCode` in `GateResult` and the pipeline raises one `PhotoRejectedException` carrying it; the layer rule B3 keeps `libs/presence_gate` from importing `libs/pipeline`. LLD says: `evaluate` raises the exception of the code, from a table of code to exception class. | {blue}Follow the register; the LLD is corrected in v0.2.{/blue} | - |
| 9 | Order of the rules (epic edge case 9d): height, centre, head angles, then dominance (LLD choice). | {blue}Keep the LLD order; the first rule that fires decides.{/blue} | - |
| 10 | Plain value objects in `libs/*/models/` (LLD open point 8). | {blue}Allow frozen dataclasses with no database import, or move them to `values/`.{/blue} | - |
| 11 | DR-16 removes the file per code, but `libs/presence_gate` (domain, layer 3) may not import `libs/pipeline` (layer 4) where `PhotoRejectedException` lives (rule B3). | {blue}The gate returns the code in `GateResult`; `GateStepService` (libs/pipeline) raises `PhotoRejectedException`. Decided 5 Dec 2026: confirmed.{/blue} | - |
| 12 | Head-pose code mapping and the meaning of 'equally close' (Appendix B 3, 9). | {blue}Yaw gives TURNED_AWAY, pitch and roll give the two tilt codes; equally close means a ratio under 1.8.{/blue} | - |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First sub-task document from LLD v0.1 (pass 1, no pseudo-code yet) and the decision register v0.1. |
