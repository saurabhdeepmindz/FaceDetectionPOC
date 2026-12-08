# Sub-tasks US-API01-002: Integrator developer gets a clear reason when a photo is not good enough

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: no screen, so no HF reference row.

## 1. Purpose and status

This document is the work list of one story. It names, for each reserved sub-task, the file, the class and method, what to do, what it needs, the test written first and when it is done. IDs come from the LLD and are not changed. Where the decision register (`docs/foundation/DECISIONS-LLD-v0.1.md`) differs from the LLD, the register wins and the card says so. The story: *As an integrator developer, I want a photo that is blurry, dark, off-centre, too small or shows more than one face to be refused with a clear reason code, so that my application can ask the person for the right retake.*

| Item | Value |
|---|---|
| Story | US-API01-002 Integrator developer gets a clear reason when a photo is not good enough (BE) |
| Epic | EPIC-API-01 Enrolment API |
| Built from | LLD-EPIC-API-01-enrolment-api-v0.1.md; stories.json (v0.1); decision register DR-01..DR-22 |
| Contracts | none owned; uses C-API01-01 |
| Sub-tasks (cards) | 14 (BE-01, BE-02, BE-03, BE-04, BE-05, BE-06, BE-07, BE-08, BE-09, BE-10, BE-11, BE-12, BE-13, BE-14) |
| Test-pack card | ST-API01-002-BE-14 |
| Version | v0.1, 5 December 2026, draft for review |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD method steps instead. |

## 2. Acceptance criteria and tests

Test case id form: `TC-API01-002-<letter><nn>`. J = unit test (pytest, beside the code), P = API test (pytest and httpx), E = end-to-end journey (pytest and httpx in `backend/tests/e2e`, per DR-19), S = security test (one per security criterion, in `backend/tests/security`). The J, P and E numbers count the functional criteria only; the S numbers count the security criteria.

| Criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API01-002-01 | AC-API-01-05 | Given a photo that is blurry, too dark, too bright, too small in the frame, off-centre or with the head turned or tilted beyond the limit, when it is enrolled, then the reply is HTTP 422 with outcome rejected and the matching code (TOO_BLURRY, TOO_DARK, TOO_BRIGHT, ROAMING_TOO_FAR, FACE_OFF_CENTER, HEAD_TURNED_AWAY, HEAD_TILTED_AWAY or HEAD_TILTED_ROLL), a message and a hint, and no employee or template is written. | TC-API01-002-J01 (unit, `backend/libs/pipeline/services/test_capture_stage_service.py`); TC-API01-002-P01 (API, `backend/tests/api/test_enroll.py` (class per story; file owned by ST-API01-013-IN-01)) | ST-API01-002-BE-11, ST-API01-002-BE-06, ST-API01-002-BE-12, ST-API01-002-BE-14 |
| AC-US-API01-002-02 | AC-API-01-06 | Given a photo with no face, an unreadable image, or a second face whose area is 20 percent or more of the main face, when it is enrolled, then the reply is rejected with NO_FACE, INVALID_IMAGE or MULTIPLE_FACES and nothing is stored. | TC-API01-002-J02 (unit, `backend/libs/pipeline/services/test_capture_stage_service.py`); TC-API01-002-P02 (API, `backend/tests/api/test_enroll.py` (class per story; file owned by ST-API01-013-IN-01)) | ST-API01-002-BE-11, ST-API01-002-BE-03, ST-API01-002-BE-06, ST-API01-002-BE-14 |
| AC-US-API01-002-03 | AC-API-01-08 | Given a photo that would pass a gate check at the gate, when the face is under 20 percent of the frame height or the sharpness is under 45, then it is refused at enrolment, because enrolment uses a stricter gate than a check (face height 20 percent instead of 18, sharpness 45 instead of 30). | TC-API01-002-J03 (unit, `backend/libs/pipeline/services/test_capture_stage_service.py`); TC-API01-002-P03 (API, `backend/tests/api/test_enroll.py` (class per story; file owned by ST-API01-013-IN-01)) | ST-API01-002-BE-11, ST-API01-002-BE-06, ST-API01-002-BE-12, ST-API01-002-BE-14 |
| AC-US-API01-002-04 | AC-API-01-09 | Given any refusal, when the reply is made, then it carries a reason code from the rejection-code list (Annex D D.5), the person-facing message and the hint; there is never an empty or silent failure. | TC-API01-002-J04 (unit, `backend/libs/pipeline/services/test_capture_stage_service.py`); TC-API01-002-P04 (API, `backend/tests/api/test_enroll.py` (class per story; file owned by ST-API01-013-IN-01)) | ST-API01-002-BE-11, ST-API01-002-BE-06, ST-API01-002-BE-10, ST-API01-002-BE-14 |

## 3. What must exist first

This epic reserves no foundation sub-tasks with story number 000. Its thin foundation is slice 6.0 of the LLD; those cards carry their own story numbers and are listed here when this story needs them.

| Needed first | Used by | Note |
|---|---|---|
| ST-API01-003-BE-05 | ST-API01-002-BE-10 | backend/libs/pipeline/policies/enrol_requirement_policy.py |
| ST-API01-004-BE-01 | ST-API01-002-BE-10 | backend/libs/ml_runtime/ports/face_embedder_port.py |
| ST-API01-005-BE-06 | ST-API01-002-BE-10 | backend/libs/employees/services/enrollment_service.py |
| ST-API01-010-BE-03 | ST-API01-002-BE-10 | backend/libs/pipeline/services/call_record_service.py |
| ST-API01-003-BE-01 | ST-API01-002-BE-11 | backend/libs/pipeline/ports/live_person_port.py |

Stand-ins: the presence gate, the live-person check, the tenant policy, the check log and the usage counter are other epics. They are reached through ports and stand-ins of the LLD (section 8); a stand-in is bound only when `PIPELINE_STAND_INS=true` and never in the production profile.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API01-002-BE-14 | all cases of the story as placeholders: TC-API01-002-J01/TC-API01-002-P01, TC-API01-002-J02/TC-API01-002-P02, TC-API01-002-J03/TC-API01-002-P03, TC-API01-002-J04/TC-API01-002-P04 | tests of backend/libs/pipeline/services/test_capture_stage_service.py |
| 2 | ST-API01-002-BE-01 | cases of the test-pack card stay green | backend/libs/common/enums/rejection_code_enum.py |
| 3 | ST-API01-002-BE-02 | cases of the test-pack card stay green | backend/libs/common/policies/rejection_reply_policy.py |
| 4 | ST-API01-002-BE-03 | TC-API01-002-J02, TC-API01-002-P02 | backend/libs/ml_runtime/ports/image_decoder_port.py |
| 5 | ST-API01-002-BE-04 | cases of the test-pack card stay green | backend/libs/ml_runtime/services/opencv_image_decoder_service.py |
| 6 | ST-API01-002-BE-05 | cases of the test-pack card stay green | backend/libs/ml_runtime/ports/ml_fakes.py |
| 7 | ST-API01-002-BE-07 | cases of the test-pack card stay green | backend/libs/pipeline/ports/presence_gate_fakes.py |
| 8 | ST-API01-002-BE-08 | cases of the test-pack card stay green | backend/config/enrolment.py |
| 9 | ST-API01-002-BE-13 | cases of the test-pack card stay green | backend/libs/pipeline/errors/photo_rejected_exception.py |
| 10 | ST-API01-002-BE-06 | TC-API01-002-J01, TC-API01-002-P01, TC-API01-002-J02, TC-API01-002-P02, TC-API01-002-J03, TC-API01-002-P03, TC-API01-002-J04, TC-API01-002-P04 | backend/libs/pipeline/ports/presence_gate_port.py |
| 11 | ST-API01-002-BE-12 | TC-API01-002-J01, TC-API01-002-P01, TC-API01-002-J03, TC-API01-002-P03 | backend/libs/pipeline/policies/gate_profile_policy.py |
| 12 | ST-API01-002-BE-11 | TC-API01-002-J01, TC-API01-002-P01, TC-API01-002-J02, TC-API01-002-P02, TC-API01-002-J03, TC-API01-002-P03, TC-API01-002-J04, TC-API01-002-P04 | backend/libs/pipeline/services/capture_stage_service.py |
| 13 | ST-API01-002-BE-10 | TC-API01-002-J04, TC-API01-002-P04 | backend/libs/pipeline/services/enrollment_pipeline_service.py |
| 14 | ST-API01-002-BE-09 | cases of the test-pack card stay green | backend/libs/pipeline/__init__.py |

## 5. The sub-tasks

### ST-API01-002-BE-01 RejectionCode.from_text

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/enums/rejection_code_enum.py` (New) |
| Classes and methods | RejectionCode.from_text |
| What to do | Write the enum and its `from_text` helper.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract C-API01-01.<br>**Per DR-16:** Add the codes INVALID_REQUEST, PAYLOAD_TOO_LARGE (413), CONFLICT, INTERNAL_ERROR and GROUP_INACTIVE, and map the photo codes the HF page shows (FACE_TOO_SMALL, SPOOF_SUSPECTED) to their Annex D codes in RejectionCode. |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API01-002-BE-14 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-16 value above is used, not the LLD value. |

### ST-API01-002-BE-02 RejectionReplyPolicy.reply_for

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/policies/rejection_reply_policy.py` (New) |
| Classes and methods | RejectionReplyPolicy.reply_for |
| What to do | Write the policy class as a small pure function with no database or network call.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract C-API01-01.<br>**Per DR-16:** Give each added code (INVALID_REQUEST, PAYLOAD_TOO_LARGE, CONFLICT, INTERNAL_ERROR, GROUP_INACTIVE) a message and hint in the reply policy. |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API01-002-BE-14 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-16 value above is used, not the LLD value. |

### ST-API01-002-BE-03 ImageDecoderPort.decode

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/ml_runtime/ports/image_decoder_port.py` (New) |
| Classes and methods | ImageDecoderPort.decode |
| What to do | Write the `typing.Protocol` with the methods and data types named. No implementation. The real class of the other epic satisfies it without an adapter.<br>Steps (from LLD 6.2, CaptureStageService.run (US-API01-002 and 003)):<br>1. Decode every photo in memory. An unreadable or wrong-type image is INVALID_IMAGE. The images are never written (ImageDecoderPort.decode) |
| Depends on | None (no other card needed) |
| Test first | TC-API01-002-J02, TC-API01-002-P02 (written first in ST-API01-002-BE-14) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 table "Steps: CaptureStageService.run (US-API01-002 and 003)" |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-002-BE-04 OpenCvImageDecoderService.decode

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/ml_runtime/services/opencv_image_decoder_service.py` (New) |
| Classes and methods | OpenCvImageDecoderService.decode; OpenCvImageDecoderService._downscale |
| What to do | Write the service class. Keep every method under 30 lines; split a long method into the private helpers named.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none). |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API01-002-BE-14 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-002-BE-05 FakeImageDecoder.decode

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/ml_runtime/ports/ml_fakes.py` (New) |
| Classes and methods | FakeImageDecoder.decode; FakeFaceEmbedder.embed |
| What to do | Write the stand-in. It is bound only when `PIPELINE_STAND_INS=true` (development and test; the production profile refuses to start with it) and marks the reply data `stand_in: true` where the LLD says so.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none). |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API01-002-BE-14 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-002-BE-06 PresenceGatePort.assess

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/pipeline/ports/presence_gate_port.py` (New) |
| Classes and methods | PresenceGatePort.assess; GateVerdict; GateProfile |
| What to do | Write the `typing.Protocol` with the methods and data types named. No implementation. The real class of the other epic satisfies it without an adapter.<br>Steps (from LLD 6.2, CaptureStageService.run (US-API01-002 and 003)):<br>1. Run the gate with the enrolment profile: face height at least 20 percent and 80 pixels, sharpness 45, brightness 38 to 225, second face under 20 percent of the main face, centre and head pose. Return the first failing code with message and hint (GateProfilePolicy.enrol_profile; PresenceGatePort.assess) |
| Depends on | ST-API01-002-BE-12 |
| Test first | TC-API01-002-J01, TC-API01-002-P01, TC-API01-002-J02, TC-API01-002-P02, TC-API01-002-J03, TC-API01-002-P03, TC-API01-002-J04, TC-API01-002-P04 (written first in ST-API01-002-BE-14) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 table "Steps: CaptureStageService.run (US-API01-002 and 003)" |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-002-BE-07 FakePresenceGate.assess

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/pipeline/ports/presence_gate_fakes.py` (New) |
| Classes and methods | FakePresenceGate.assess |
| What to do | Write the stand-in. It is bound only when `PIPELINE_STAND_INS=true` (development and test; the production profile refuses to start with it) and marks the reply data `stand_in: true` where the LLD says so.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none). |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API01-002-BE-14 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-002-BE-08 EnrolmentSettings

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/config/enrolment.py` (New) |
| Classes and methods | EnrolmentSettings (gate profile, field limits, same-ID scope) |
| What to do | Write the settings class. Settings are read from `config/` only (rule B12); nothing is read from the environment elsewhere.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none). |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API01-002-BE-14 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-002-BE-09 __init__.py

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/pipeline/__init__.py` (Extend; empty door today) |
| Classes and methods | __all__ = EnrollmentPipelineService, CaptureStageService, ports |
| What to do | Replace the empty `__all__` with the names listed in the LLD and import each from its file. Nothing else goes in this file; the door lists what other libraries may import (rule B17).<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none). |
| Depends on | ST-API01-002-BE-10; ST-API01-002-BE-11 |
| Test first | No case of its own; the cases of ST-API01-002-BE-14 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-002-BE-10 EnrollmentPipelineService.enroll

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/pipeline/services/enrollment_pipeline_service.py` (New) |
| Classes and methods | EnrollmentPipelineService.enroll; EnrollmentPipelineService._embed_best |
| What to do | Write the service class. Keep every method under 30 lines; split a long method into the private helpers named.<br>Steps (from LLD 6.2, EnrollmentPipelineService.enroll (stays under 30 lines)):<br>1. Read the effective requirement (EnrolRequirementPolicy.effective)<br>2. Run the capture stage; a refusal raises PhotoRejectedException or the live-person refusal and ends the call (CaptureStageService.run)<br>3. Embed the best photo with the current model; record the model version (FaceEmbedderPort.embed)<br>4. Store employee and template in one unit of work (EnrollmentService.store)<br>5. Record the call (also on a refusal) and return (CallRecordService.record) |
| Depends on | ST-API01-003-BE-05; ST-API01-002-BE-11; ST-API01-004-BE-01; ST-API01-005-BE-06; ST-API01-010-BE-03 |
| Test first | TC-API01-002-J04, TC-API01-002-P04 (written first in ST-API01-002-BE-14) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 table "Steps: EnrollmentPipelineService.enroll (stays under 30 lines)" |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-002-BE-11 CaptureStageService.run

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/pipeline/services/capture_stage_service.py` (New) |
| Classes and methods | CaptureStageService.run; CaptureStageService._pick_tier; CaptureStageService._gate; CaptureStageService._live |
| What to do | Write the service class. Keep every method under 30 lines; split a long method into the private helpers named.<br>Steps (from LLD 6.2, CaptureStageService.run (US-API01-002 and 003)):<br>1. If a challenge_id was sent, consume it once; unknown, expired, used or another tenant's challenge is INVALID_OR_REPLAYED_CHALLENGE and nothing else runs (LivePersonPort.consume_challenge)<br>2. Decode every photo in memory. An unreadable or wrong-type image is INVALID_IMAGE. The images are never written (ImageDecoderPort.decode)<br>3. Choose the tier from the input: frames (burst), image (single photo), ir_image added (CaptureStageService._pick_tier)<br>4. Run the gate with the enrolment profile: face height at least 20 percent and 80 pixels, sharpness 45, brightness 38 to 225, second face under 20 percent of the main face, centre and head pose. Return the first failing code with message and hint (GateProfilePolicy.enrol_profile; PresenceGatePort.assess)<br>5. Pick the best photo by the gate figures (the gate returns its index) (GateVerdict.best)<br>6. Run the live-person check for the tier. A failed infrared check overrides a pass. A spoof returns its code and stops (LivePersonPort.check)<br>7. Return the best photo, the gate figures and the live verdict. Nothing is stored here (CaptureResult)<br>**Per DR-17:** Inside enrol the live-person refusal is HTTP 422. The challenge is optional for a burst, behind a setting that is off by default. Stand-ins are bound only when PIPELINE_STAND_INS=true and the production profile refuses it. |
| Depends on | ST-API01-003-BE-01; ST-API01-002-BE-03; ST-API01-002-BE-12; ST-API01-002-BE-06 |
| Test first | TC-API01-002-J01, TC-API01-002-P01, TC-API01-002-J02, TC-API01-002-P02, TC-API01-002-J03, TC-API01-002-P03, TC-API01-002-J04, TC-API01-002-P04 (written first in ST-API01-002-BE-14) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 table "Steps: CaptureStageService.run (US-API01-002 and 003)" |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-17 value above is used, not the LLD value. |

### ST-API01-002-BE-12 GateProfilePolicy.enrol_profile

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/pipeline/policies/gate_profile_policy.py` (New) |
| Classes and methods | GateProfilePolicy.enrol_profile |
| What to do | Write the policy class as a small pure function with no database or network call.<br>Steps (from LLD 6.2, CaptureStageService.run (US-API01-002 and 003)):<br>1. Run the gate with the enrolment profile: face height at least 20 percent and 80 pixels, sharpness 45, brightness 38 to 225, second face under 20 percent of the main face, centre and head pose. Return the first failing code with message and hint (GateProfilePolicy.enrol_profile; PresenceGatePort.assess) |
| Depends on | ST-API01-002-BE-06 |
| Test first | TC-API01-002-J01, TC-API01-002-P01, TC-API01-002-J03, TC-API01-002-P03 (written first in ST-API01-002-BE-14) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 table "Steps: CaptureStageService.run (US-API01-002 and 003)" |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-002-BE-13 PhotoRejectedException.__init__

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/pipeline/errors/photo_rejected_exception.py` (New) |
| Classes and methods | PhotoRejectedException.__init__ |
| What to do | Write the exception class named. It carries the code and a message that is safe to show.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract C-API01-01.<br>**Per DR-16:** One PhotoRejectedException carries a RejectionCode; there is no exception file per code. |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API01-002-BE-14 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-16 value above is used, not the LLD value. |

### ST-API01-002-BE-14 TestCaptureStage.test_first_refusal_stops

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/pipeline/services/test_capture_stage_service.py` (New) |
| Classes and methods | TestCaptureStage.test_first_refusal_stops; TestCaptureStage.test_no_template_for_refusal; TestCaptureStage.test_stricter_than_check; TestCaptureStage.test_unreadable_image |
| What to do | Write the tests named in Class and methods first. They fail until the cards they cover are built, and then they pass. |
| Depends on | None to start (written first). |
| Test first | Writes all cases of the story first: TC-API01-002-J01/TC-API01-002-P01, TC-API01-002-J02/TC-API01-002-P02, TC-API01-002-J03/TC-API01-002-P03, TC-API01-002-J04/TC-API01-002-P04; named tests: TestCaptureStage.test_first_refusal_stops; TestCaptureStage.test_no_template_for_refusal; TestCaptureStage.test_stricter_than_check; TestCaptureStage.test_unreadable_image |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API01-002-BE-01 | supporting | covered by ST-API01-002-BE-14 | backend/libs/common/enums/rejection_code_enum.py | 6.0 |
| ST-API01-002-BE-02 | supporting | covered by ST-API01-002-BE-14 | backend/libs/common/policies/rejection_reply_policy.py | 6.0 |
| ST-API01-002-BE-03 | AC-US-API01-002-02 | TC-API01-002-J02, TC-API01-002-P02 | backend/libs/ml_runtime/ports/image_decoder_port.py | 6.0 |
| ST-API01-002-BE-04 | supporting | covered by ST-API01-002-BE-14 | backend/libs/ml_runtime/services/opencv_image_decoder_service.py | 6.0 |
| ST-API01-002-BE-05 | supporting | covered by ST-API01-002-BE-14 | backend/libs/ml_runtime/ports/ml_fakes.py | 6.0 |
| ST-API01-002-BE-06 | AC-US-API01-002-01, AC-US-API01-002-02, AC-US-API01-002-03, AC-US-API01-002-04 | TC-API01-002-J01, TC-API01-002-P01, TC-API01-002-J02, TC-API01-002-P02, TC-API01-002-J03, TC-API01-002-P03, TC-API01-002-J04, TC-API01-002-P04 | backend/libs/pipeline/ports/presence_gate_port.py | 6.0 |
| ST-API01-002-BE-07 | supporting | covered by ST-API01-002-BE-14 | backend/libs/pipeline/ports/presence_gate_fakes.py | 6.0 |
| ST-API01-002-BE-08 | supporting | covered by ST-API01-002-BE-14 | backend/config/enrolment.py | 6.0 |
| ST-API01-002-BE-09 | supporting | covered by ST-API01-002-BE-14 | backend/libs/pipeline/__init__.py | 6.0 |
| ST-API01-002-BE-10 | AC-US-API01-002-04 | TC-API01-002-J04, TC-API01-002-P04 | backend/libs/pipeline/services/enrollment_pipeline_service.py | 6.2 |
| ST-API01-002-BE-11 | AC-US-API01-002-01, AC-US-API01-002-02, AC-US-API01-002-03, AC-US-API01-002-04 | TC-API01-002-J01, TC-API01-002-P01, TC-API01-002-J02, TC-API01-002-P02, TC-API01-002-J03, TC-API01-002-P03, TC-API01-002-J04, TC-API01-002-P04 | backend/libs/pipeline/services/capture_stage_service.py | 6.2 |
| ST-API01-002-BE-12 | AC-US-API01-002-01, AC-US-API01-002-03 | TC-API01-002-J01, TC-API01-002-P01, TC-API01-002-J03, TC-API01-002-P03 | backend/libs/pipeline/policies/gate_profile_policy.py | 6.2 |
| ST-API01-002-BE-13 | supporting | covered by ST-API01-002-BE-14 | backend/libs/pipeline/errors/photo_rejected_exception.py | 6.2 |
| ST-API01-002-BE-14 | supporting | covered by ST-API01-002-BE-14 | backend/libs/pipeline/services/test_capture_stage_service.py | 6.2 |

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
| 1 | TBD-API01-01 (EPIC-API-03 live-person and EPIC-API-04 presence gate ports) | {blue}Stand-in `FakeLivePerson`, `FakePresenceGate`; tenant policy by `DefaultPolicyReader` behind `LivePersonPort`, `PresenceGatePort` in `libs/pipeline/ports` until: Those epics reach their LLD or build{/blue} | |
| 2 | LLD open point 11: HR photos and the live-person check. W4 and FR-012.3 apply the live-person check to uploaded photos; a digital HR photo may be judged a print or screen. This call has require_liveness and FR-011.2 says spoofs are blocked. | {blue}Decide whether photos from HR are enrolled with the live-person check off (console only, logged) and live captures always with it on.{/blue} | |
| 3 | ST-API01-002-BE-01: LLD lists the Annex D D.5 list only. The register (DR-16) is used on the card. | {blue}Fold DR-16 into LLD v0.2{/blue} | |
| 4 | ST-API01-002-BE-02: LLD lists the Annex D D.5 messages only. The register (DR-16) is used on the card. | {blue}Fold DR-16 into LLD v0.2{/blue} | |
| 5 | The LLD names no API-test file for this story; its P cases go in `backend/tests/api/test_enroll.py` (owned by ST-API01-013-IN-01), one class per story. | {blue}Keep one API test file per epic with a class per story{/blue} | |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First draft of the sub-tasks (written from LLD v0.1, stories v0.1 and the decision register). |
