# Workflow coverage matrix - module API device and integration interface (v0.1)

Version 0.1 | 6 December 2026 | made with check-workflow-coverage v1.0 | read-only on all sources | moment: after the test cases (S19 to S24), before any code

[TOC]

## 1. How to read this

- Step numbers are the position of the step in the workflow swimlane of the FRD (1 is the start marker), the same numbering the journeys of S22 use.
- **designed**: a story names the step, sub-task cards and test cases exist, and the workflow has a journey. The skill reserves `covered` for a step whose test has passed; no test exists yet, so no row can be `covered` today.
- **partly**, **missing**, **other workflow** (the step runs another workflow and is as covered as that one), **not applicable** (start and end markers).
- A decision is designed only when the other outcome has an alternative flow or a named error.

## 2. Summary

| Workflow | Title | Kind | Steps | Designed | Partly | Missing | Other workflow | Not applicable | Journey |
|---|---|---|---|---|---|---|---|---|---|
| W5 | Enroll an employee through the API | module | 10 | 7 | 0 | 0 | 0 | 3 | TC-API01-013-E03 |
| W6 | Identify a person at the gate (one-to-many) | module | 19 | 17 | 0 | 0 | 0 | 2 | TC-API02-015-E03 |
| W7 | Verify a person against an employee ID (one-to-one) | module | 15 | 13 | 0 | 0 | 0 | 2 | TC-API02-015-E04 |
| W8 | Guide the person and trigger the check (dwell) | module | 6 | 4 | 0 | 0 | 0 | 2 | TC-API04-007-E06 |
| W9 | Delete an employee's data | module | 7 | 5 | 0 | 0 | 0 | 2 | TC-API07-011-E02 |
| W12 | Pass the result to ABC's attendance system | integration | 4 | 2 | 0 | 0 | 0 | 2 | TC-API05-014-E02 |
| IBW2 | A shift start with a refusal and a dispute | integrated | 6 | 4 | 0 | 0 | 0 | 2 | TC-API02-015-E05 |
| IBW3 | An employee joins through the API, enters with card and face, and leaves | integrated | 6 | 4 | 0 | 0 | 0 | 2 | TC-API05-014-E03 |

## W5 Enroll an employee through the API

Steps 10; home story US-API01-013; journey TC-API01-013-E03.

| Step | What happens | Type | Screen | FRD ID | Epic | Stories | LLD methods (sub-task cards) | Test cases | Workflow test | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Application has an employee ID and a photo | start | - | FR-011.1, FR-011.2 | API-01 | API01-001, API01-013 | faces_router.enroll, PhotoInput.check_photos, EnrollRequest.check_text_fields (+6 more) | 21 named, e.g. TC-API01-001-J01, TC-API01-001-J02 | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |
| 2 | Sends the enrollment call with the API key | auto | - | FR-011.1 | API-01 | API01-001, API01-005, API01-006, API01-009, API01-012, API01-013, API01-014 | faces_router.enroll, PhotoInput.check_photos, EnrollRequest.check_text_fields (+26 more) | 53 named, e.g. TC-API01-001-J01, TC-API01-001-J02 | TC-API01-013-E03 | designed |
| 3 | Checks the key, tenant and request limit | auto | - | FR-044.1 | API-01 | API01-007, API01-008, API01-009, API01-012, API01-013, API01-014 | TestGuardOrder.test_key_before_body_before_images, Wire KeyVerificationService (EPIC-TEN-05), Wire RolePermissionPolicy.allow_key_scope (+15 more) | 36 named, e.g. TC-API01-007-J01, TC-API01-007-P01 | TC-API01-013-E03 | designed |
| 4 | reads M4 · M2 | data | - | FR-011.1, FR-011.2 | API-01 | API01-002, API01-003, API01-013, API01-015 | RejectionCode.from_text, RejectionReplyPolicy.reply_for, ImageDecoderPort.decode (+17 more) | 40 named, e.g. TC-API01-002-J01, TC-API01-002-J02 | TC-API01-013-E03 | designed |
| 5 | Photo passes quality and live-person checks? | decision | - | FR-011.2 | API-01 | API01-004, API01-005, API01-009, API01-013 | FaceEmbedderPort.embed, AuraFaceEmbedderService.embed, MlFactory.image_decoder (+22 more) | 34 named, e.g. TC-API01-004-J01, TC-API01-004-J02 | TC-API01-013-E03 | designed |
| 6 | Stores the face record against the user ID | auto | - | FR-011.3 | API-01 | API01-001, API01-005, API01-010, API01-013 | faces_router.enroll, PhotoInput.check_photos, EnrollRequest.check_text_fields (+20 more) | 37 named, e.g. TC-API01-001-J01, TC-API01-001-J02 | TC-API01-013-E03 | designed |
| 7 | writes M3 employee | data | - | FR-011.1, FR-011.2 | API-01 | API01-002, API01-003, API01-005, API01-010, API01-013 | RejectionCode.from_text, RejectionReplyPolicy.reply_for, ImageDecoderPort.decode (+30 more) | 47 named, e.g. TC-API01-002-J01, TC-API01-002-J02 | TC-API01-013-E03 | designed |
| 8 | Receives the enrolled confirmation | end | - | FR-011.1 | API-01 | API01-002, API01-013 | RejectionCode.from_text, RejectionReplyPolicy.reply_for, ImageDecoderPort.decode (+11 more) | 21 named, e.g. TC-API01-002-J01, TC-API01-002-J02 | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |
| 9 | Returns the reason code, for example TOO_BLURRY | auto | - | FR-011.4 | API-01 | API01-002 | RejectionCode.from_text, RejectionReplyPolicy.reply_for, ImageDecoderPort.decode (+11 more) | 14 named, e.g. TC-API01-002-J01, TC-API01-002-J02 | TC-API01-013-E03 | designed |
| 10 | Application asks for another photo | end | - | FR-011.1, FR-011.2 | API-01 | API01-002 | RejectionCode.from_text, RejectionReplyPolicy.reply_for, ImageDecoderPort.decode (+11 more) | 14 named, e.g. TC-API01-002-J01, TC-API01-002-J02 | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |

## W6 Identify a person at the gate (one-to-many)

Steps 19; home story US-API02-015; journey TC-API02-015-E03.

| Step | What happens | Type | Screen | FRD ID | Epic | Stories | LLD methods (sub-task cards) | Test cases | Workflow test | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Person walks up and stands at the terminal | start | - | FR-015.1, FR-015.4 | - | - | - | - | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |
| 2 | Waits about 0.6 s in position (W8), then sends 3 photos | auto | - | FR-022.2 | API-02, API-03 | API02-015, API03-006, API03-014 | InvalidChallengeException, Challenge route POST /v1/sessions/challenge, Challenge reply schema (+5 more) | 26 named, e.g. TC-API02-015-E01, TC-API02-015-E02 | TC-API02-015-E03 | designed |
| 3 | Sends the identify call with the API key | auto | - | FR-015.1 | API-02, API-03 | API02-003, API02-010, API02-012, API02-015, API03-010, API03-012 | identify_router.identify, IdentifyResponse.from_result, IdentifyResponsePresenter.present (+20 more) | 31 named, e.g. TC-API02-003-J01, TC-API02-003-J02 | TC-API02-015-E03 | designed |
| 4 | Checks the key, tenant and request limit | auto | - | FR-044.1 | API-02, API-03 | API02-003, API02-009, API02-011, API02-012, API02-016, API03-007, API03-009, API03-011, API03-012, API03-016 | identify_router.identify, IdentifyResponse.from_result, IdentifyResponsePresenter.present (+23 more) | 31 named, e.g. TC-API02-003-J01, TC-API02-003-J02 | TC-API02-015-E03 | designed |
| 5 | reads M4 · M2 | data | - | FR-015.1, FR-015.4 | API-02, API-03 | API02-012, API03-012 | Wire ErrorBodyService and ErrorPresenter (EPIC-SEC-01), Wire AppSettings.require_secure_transport, Wire api_key_dependency.require_api_key (+4 more) | 3 named, e.g. TC-API02-012-P01, TC-API02-012-P02 | TC-API02-015-E03 | designed |
| 6 | Presence gate passed (size, centre, facing)? | decision | - | FR-021.1 | API-02, API-03 | API02-012, API02-013, API03-001, API03-002, API03-003, API03-004, API03-005, API03-012, API03-014, API03-015 | Wire ErrorBodyService and ErrorPresenter (EPIC-SEC-01), Wire AppSettings.require_secure_transport, Wire api_key_dependency.require_api_key (+40 more) | 76 named, e.g. TC-API02-012-P01, TC-API02-012-P02 | TC-API02-015-E03 | designed |
| 7 | Live person, not a photo or screen? | decision | - | FR-017.1 | API-02, API-03 | API02-003, API02-004, API02-005, API02-012, API02-016, API02-017, API03-012 | identify_router.identify, IdentifyResponse.from_result, IdentifyResponsePresenter.present (+17 more) | 31 named, e.g. TC-API02-003-J01, TC-API02-003-J02 | TC-API02-015-E03 | designed |
| 8 | Searches the group for the closest stored face | auto | - | FR-015.2 | API-02, API-03 | API02-003, API02-006, API02-012, API02-017, API03-012 | identify_router.identify, IdentifyResponse.from_result, IdentifyResponsePresenter.present (+13 more) | 31 named, e.g. TC-API02-003-J01, TC-API02-003-J02 | TC-API02-015-E03 | designed |
| 9 | reads M3 | data | - | FR-015.1, FR-015.4 | API-02, API-03 | API02-003, API02-006, API02-008, API02-012, API02-015, API03-012 | identify_router.identify, IdentifyResponse.from_result, IdentifyResponsePresenter.present (+18 more) | 40 named, e.g. TC-API02-003-J01, TC-API02-003-J02 | TC-API02-015-E03 | designed |
| 10 | Close enough to a stored face? | decision | - | FR-016.1 | API-02, API-03 | API02-007, API02-008, API02-012, API03-012 | ProcessingTimeMiddleware.dispatch, TestProcessingTime.test_header_and_field_present, Wire RequestIdMiddleware.dispatch (+13 more) | 13 named, e.g. TC-API02-007-J01, TC-API02-007-J02 | TC-API02-015-E03 | designed |
| 11 | Returns the matched user, score and timings | auto | - | FR-016.1 | API-02, API-03 | API02-007, API02-008, API02-012, API03-003, API03-008, API03-012 | ProcessingTimeMiddleware.dispatch, TestProcessingTime.test_header_and_field_present, Wire RequestIdMiddleware.dispatch (+23 more) | 29 named, e.g. TC-API02-007-J01, TC-API02-007-J02 | TC-API02-015-E03 | designed |
| 12 | writes T1 log · T2 usage | data | - | FR-015.1, FR-015.4 | API-02, API-03 | API02-003, API02-006, API02-007, API02-008, API02-012, API03-012 | identify_router.identify, IdentifyResponse.from_result, IdentifyResponsePresenter.present (+22 more) | 36 named, e.g. TC-API02-003-J01, TC-API02-003-J02 | TC-API02-015-E03 | designed |
| 13 | Returns the presence reason (too far, off-centre, turned away) | auto | - | FR-021.1 | API-02, API-03 | API02-012, API02-015, API03-008, API03-012 | Wire ErrorBodyService and ErrorPresenter (EPIC-SEC-01), Wire AppSettings.require_secure_transport, Wire api_key_dependency.require_api_key (+8 more) | 17 named, e.g. TC-API02-012-P01, TC-API02-012-P02 | TC-API02-015-E03 | designed |
| 14 | writes T1 · T2 | data | - | FR-015.1, FR-015.4 | API-02 | API02-008 | CallRow, LoggingUsageCounter.count, TestCheckRecordRows.test_one_row_and_one_count_per_outcome (+2 more) | 4 named, e.g. TC-API02-008-J01, TC-API02-008-P01 | TC-API02-015-E03 | designed |
| 15 | Returns the spoof reason, for example static replay | auto | - | FR-017.4 | API-03 | API03-003 | Pass codes enum, SpoofRejectedException, LivenessSettings (+3 more) | 12 named, e.g. TC-API03-003-J01, TC-API03-003-J02 | TC-API02-015-E03 | designed |
| 16 | writes T1 · T2 | data | - | FR-015.1, FR-015.4 | API-02 | API02-008 | CallRow, LoggingUsageCounter.count, TestCheckRecordRows.test_one_row_and_one_count_per_outcome (+2 more) | 4 named, e.g. TC-API02-008-J01, TC-API02-008-P01 | TC-API02-015-E03 | designed |
| 17 | Returns "not matched" with the score | auto | - | FR-016.4 | API-02 | API02-006 | RecognitionSettings, DecisionService.decide, TestDecision.test_default_threshold_042 (+1 more) | 9 named, e.g. TC-API02-006-J01, TC-API02-006-J02 | TC-API02-015-E03 | designed |
| 18 | writes T1 · T2 | data | - | FR-015.1, FR-015.4 | API-02 | API02-008 | CallRow, LoggingUsageCounter.count, TestCheckRecordRows.test_one_row_and_one_count_per_outcome (+2 more) | 4 named, e.g. TC-API02-008-J01, TC-API02-008-P01 | TC-API02-015-E03 | designed |
| 19 | Shows the result; passes it to attendance (W12) | end | - | FR-034.1 | - | - | - | - | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |

## W7 Verify a person against an employee ID (one-to-one)

Steps 15; home story US-API02-015; journey TC-API02-015-E04.

| Step | What happens | Type | Screen | FRD ID | Epic | Stories | LLD methods (sub-task cards) | Test cases | Workflow test | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Person taps a card or enters the employee number | start | - | FR-014.1, FR-014.2 | - | - | - | - | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |
| 2 | Sends the verify call with photos and employee ID | auto | - | FR-014.1 | API-02, API-03 | API02-001, API02-010, API02-012, API02-015, API03-006, API03-010, API03-012, API03-014 | __init__.py, UserNotEnrolledException.__init__, verify_router.verify (+32 more) | 47 named, e.g. TC-API02-001-J01, TC-API02-001-J02 | TC-API02-015-E04 | designed |
| 3 | Checks the key, tenant and request limit | auto | - | FR-044.1 | API-02, API-03 | API02-002, API02-009, API02-011, API02-012, API02-016, API03-007, API03-009, API03-011, API03-012, API03-016 | CheckPipelineService.verify, GateProfilePolicy.check_profile, TestCheckPipeline.test_gate_then_live_then_compare (+22 more) | 28 named, e.g. TC-API02-002-J01, TC-API02-002-J02 | TC-API02-015-E04 | designed |
| 4 | reads M4 · M2 | data | - | FR-014.1, FR-014.2 | API-02, API-03 | API02-002, API02-012, API02-013, API03-001, API03-002, API03-003, API03-004, API03-005, API03-012, API03-014, API03-015 | CheckPipelineService.verify, GateProfilePolicy.check_profile, TestCheckPipeline.test_gate_then_live_then_compare (+44 more) | 87 named, e.g. TC-API02-002-J01, TC-API02-002-J02 | TC-API02-015-E04 | designed |
| 5 | Presence and live-person checks passed? | decision | - | FR-014.4 | API-02, API-03 | API02-001, API02-005, API02-012, API02-016, API02-017, API03-012 | __init__.py, UserNotEnrolledException.__init__, verify_router.verify (+15 more) | 26 named, e.g. TC-API02-001-J01, TC-API02-001-J02 | TC-API02-015-E04 | designed |
| 6 | Compares with that employee's stored face | auto | - | FR-014.1 | API-02, API-03 | API02-001, API02-006, API02-012, API02-017, API03-012 | __init__.py, UserNotEnrolledException.__init__, verify_router.verify (+17 more) | 31 named, e.g. TC-API02-001-J01, TC-API02-001-J02 | TC-API02-015-E04 | designed |
| 7 | reads M3 | data | - | FR-014.1, FR-014.2 | API-02, API-03 | API02-001, API02-006, API02-008, API02-012, API02-015, API03-012 | __init__.py, UserNotEnrolledException.__init__, verify_router.verify (+22 more) | 40 named, e.g. TC-API02-001-J01, TC-API02-001-J02 | TC-API02-015-E04 | designed |
| 8 | Close enough? | decision | - | FR-014.2 | API-02, API-03 | API02-002, API02-007, API02-008, API02-012, API03-003, API03-008, API03-012 | CheckPipelineService.verify, GateProfilePolicy.check_profile, TestCheckPipeline.test_gate_then_live_then_compare (+27 more) | 40 named, e.g. TC-API02-002-J01, TC-API02-002-J02 | TC-API02-015-E04 | designed |
| 9 | Returns verified yes with the score | auto | - | FR-014.2 | API-02, API-03 | API02-001, API02-006, API02-008, API02-012, API03-012 | __init__.py, UserNotEnrolledException.__init__, verify_router.verify (+22 more) | 30 named, e.g. TC-API02-001-J01, TC-API02-001-J02 | TC-API02-015-E04 | designed |
| 10 | writes T1 · T2 | data | - | FR-014.1, FR-014.2 | API-02, API-03 | API02-008, API02-012, API02-015, API03-008, API03-012 | CallRow, LoggingUsageCounter.count, TestCheckRecordRows.test_one_row_and_one_count_per_outcome (+13 more) | 21 named, e.g. TC-API02-008-J01, TC-API02-008-P01 | TC-API02-015-E04 | designed |
| 11 | Returns the refusal reason | auto | - | FR-014.4 | API-03 | API03-003 | Pass codes enum, SpoofRejectedException, LivenessSettings (+3 more) | 12 named, e.g. TC-API03-003-J01, TC-API03-003-J02 | TC-API02-015-E04 | designed |
| 12 | writes T1 · T2 | data | - | FR-014.1, FR-014.2 | API-02 | API02-008 | CallRow, LoggingUsageCounter.count, TestCheckRecordRows.test_one_row_and_one_count_per_outcome (+2 more) | 4 named, e.g. TC-API02-008-J01, TC-API02-008-P01 | TC-API02-015-E04 | designed |
| 13 | Returns verified no with the score | auto | - | FR-014.2 | API-02 | API02-006 | RecognitionSettings, DecisionService.decide, TestDecision.test_default_threshold_042 (+1 more) | 9 named, e.g. TC-API02-006-J01, TC-API02-006-J02 | TC-API02-015-E04 | designed |
| 14 | writes T1 · T2 | data | - | FR-014.1, FR-014.2 | API-02 | API02-008 | CallRow, LoggingUsageCounter.count, TestCheckRecordRows.test_one_row_and_one_count_per_outcome (+2 more) | 4 named, e.g. TC-API02-008-J01, TC-API02-008-P01 | TC-API02-015-E04 | designed |
| 15 | Shows the result; passes it to attendance (W12) | end | - | FR-034.1 | - | - | - | - | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |

## W8 Guide the person and trigger the check (dwell)

Steps 6; home story US-API04-007; journey TC-API04-007-E06.

| Step | What happens | Type | Screen | FRD ID | Epic | Stories | LLD methods (sub-task cards) | Test cases | Workflow test | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Person approaches the terminal | start | - | FR-022.1, FR-022.2 | - | - | - | - | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |
| 2 | Sends a frame to the guidance call | auto | - | FR-022.1 | API-04 | API04-005 | Inspect-frame route, Router folder door, Inspect-frame request schema (+3 more) | 17 named, e.g. TC-API04-005-J01, TC-API04-005-J02 | TC-API04-007-E06 | designed |
| 3 | Returns position guidance in about 15 ms | auto | - | FR-022.1 | API-04 | API04-001, API04-002, API04-003, API04-005, API04-007 | GateLimits value class, FrameFaces value class, GateFigures and GateResult value classes (+28 more) | 58 named, e.g. TC-API04-001-J01, TC-API04-001-J02 | TC-API04-007-E06 | designed |
| 4 | Well placed for about 0.6 s? | decision | - | FR-022.2 | API-04 | API04-006 | - | 4 named, e.g. TC-API04-006-E01, TC-API04-006-P01 | TC-API04-007-E06 | designed |
| 5 | Starts the full check (W6 or W7) | auto | - | FR-022.2 | API-04 | API04-001, API04-002, API04-006, API04-007 | GateLimits value class, FrameFaces value class, GateFigures and GateResult value classes (+17 more) | 38 named, e.g. TC-API04-001-J01, TC-API04-001-J02 | TC-API04-007-E06 | designed |
| 6 | Full check fired | end | - | FR-022.1, FR-022.2 | - | - | - | - | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |

## W9 Delete an employee's data

Steps 7; home story US-API07-011; journey TC-API07-011-E02.

| Step | What happens | Type | Screen | FRD ID | Epic | Stories | LLD methods (sub-task cards) | Test cases | Workflow test | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Employee leaves or asks for deletion | start | - | FR-027.1, FR-027.2 | TEN-02 | TEN02-008 | - | 10 named, e.g. TC-TEN02-008-E01, TC-TEN02-008-E02 | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |
| 2 | Chooses Delete on the employee | human | Employee List | FR-027.1 | API-07, TEN-02 | API07-002, TEN02-004, TEN02-008 | EmployeesRouter (employees_router.py), DeleteEmployeeRequestSchema (delete_employee_request_schema.py), DeleteEmployeeResponsePresenter (delete_employee_response_presenter.py) (+10 more) | 27 named, e.g. TC-API07-002-J01, TC-API07-002-P01 | TC-API07-011-E02 | designed |
| 3 | Deletes the face record for this tenant only | auto | - | FR-027.1 | API-07, TEN-02 | API07-001, API07-002, API07-003, API07-011, TEN02-004, TEN02-011 | FacesRouter (faces_router.py), DeleteFaceRequestSchema (delete_face_request_schema.py), DeleteFaceResponseSchema (delete_face_response_schema.py) (+33 more) | 46 named, e.g. TC-API07-001-J01, TC-API07-001-J02 | TC-API07-011-E02 | designed |
| 4 | writes M3 deleted | data | - | FR-027.1, FR-027.2 | API-07, TEN-02 | API07-001, API07-002, API07-004, API07-011, TEN02-004, TEN02-011 | FacesRouter (faces_router.py), DeleteFaceRequestSchema (delete_face_request_schema.py), DeleteFaceResponseSchema (delete_face_response_schema.py) (+24 more) | 43 named, e.g. TC-API07-001-J01, TC-API07-001-J02 | TC-API07-011-E02 | designed |
| 5 | Records the deletion in the audit log | auto | - | FR-027.2 | API-07, TEN-02 | API07-001, API07-003, API07-011, TEN02-008, TEN02-011 | FacesRouter (faces_router.py), DeleteFaceRequestSchema (delete_face_request_schema.py), DeleteFaceResponseSchema (delete_face_response_schema.py) (+20 more) | 39 named, e.g. TC-API07-001-J01, TC-API07-001-J02 | TC-API07-011-E02 | designed |
| 6 | writes T3 | data | - | FR-027.1, FR-027.2 | TEN-02 | TEN02-011 | - | 4 named, e.g. TC-TEN02-011-E01, TC-TEN02-011-P01 | TC-API07-011-E02 | designed |
| 7 | Employee can no longer be recognised | end | - | FR-027.1, FR-027.2 | - | - | - | - | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |

## W12 Pass the result to ABC's attendance system

Steps 4; home story US-API05-014; journey TC-API05-014-E02.

| Step | What happens | Type | Screen | FRD ID | Epic | Stories | LLD methods (sub-task cards) | Test cases | Workflow test | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | FDAPI returns a matched result (W6 or W7) | start | - | FR-016.1 | - | - | - | - | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |
| 2 | Reads the employee ID and time from the reply | auto | - | FR-034.1 | API-05 | API05-001, API05-002, API05-003, API05-004, API05-005, API05-006, API05-012, API05-014, API05-015 | ReasonCode (enum, new), ReasonStatusPolicy (policy, new), InvalidImageException (exception, new) (+23 more) | 65 named, e.g. TC-API05-001-J01, TC-API05-001-J02 | TC-API05-014-E02 | designed |
| 3 | Records entry, shift and late mark in its own system | optional | - | FR-034.1 | API-05 | API05-001, API05-012, API05-013, API05-014 | ReasonCode (enum, new), ReasonStatusPolicy (policy, new), InvalidImageException (exception, new) (+31 more) | 28 named, e.g. TC-API05-001-J01, TC-API05-001-J02 | TC-API05-014-E02 | designed |
| 4 | Terminal opens the gate | end | - | FR-034.1, FR-034.2 | - | - | - | - | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |

## IBW2 A shift start with a refusal and a dispute

Steps 6; home story US-API02-015; journey TC-API02-015-E05.

| Step | What happens | Type | Screen | FRD ID | Epic | Stories | LLD methods (sub-task cards) | Test cases | Workflow test | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Shift starts; people queue at the gate | start | - | FR-015.1, FR-021.1 | - | - | - | - | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |
| 2 | Guides each person and waits for position | auto | - | FR-015.1, FR-021.1 | - | - | - | - | TC-API02-015-E05 | designed - runs W8 (all of its steps are designed) |
| 3 | Identifies each person | auto | - | FR-015.1, FR-021.1 | - | - | - | - | TC-API02-015-E05 | designed - runs W6 (all of its steps are designed) |
| 4 | Passes each result to attendance | auto | - | FR-015.1, FR-021.1 | - | - | - | - | TC-API02-015-E05 | designed - runs W12 (all of its steps are designed) |
| 5 | Reviews refusals and disputes in the log | human | W10 | FR-015.1, FR-021.1 | - | - | - | - | TC-API02-015-E05 | designed - runs W10 (all of its steps are designed) |
| 6 | Adjusts match strictness if needed | end | - | FR-015.1, FR-021.1 | - | - | - | - | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |

## IBW3 An employee joins through the API, enters with card and face, and leaves

Steps 6; home story US-API05-014; journey TC-API05-014-E03.

| Step | What happens | Type | Screen | FRD ID | Epic | Stories | LLD methods (sub-task cards) | Test cases | Workflow test | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | A new employee joins | start | - | FR-011.1, FR-014.1 | - | - | - | - | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |
| 2 | Enrolls the employee through the API | auto | - | FR-011.1, FR-014.1 | - | - | - | - | TC-API05-014-E03 | designed - runs W5 (all of its steps are designed) |
| 3 | Taps the card at the sensitive door | human | W7 | FR-011.1, FR-014.1 | - | - | - | - | TC-API05-014-E03 | designed - runs W7 (all of its steps are designed) |
| 4 | Verifies the face against that employee | auto | - | FR-011.1, FR-014.1 | - | - | - | - | TC-API05-014-E03 | designed - runs W7 (all of its steps are designed) |
| 5 | Deletes the data when the employee leaves | human | W9 | FR-011.1, FR-014.1 | - | - | - | - | TC-API05-014-E03 | designed - runs W9 (all of its steps are designed) |
| 6 | Employee can no longer be recognised | end | - | FR-011.1, FR-014.1 | - | - | - | - | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |

