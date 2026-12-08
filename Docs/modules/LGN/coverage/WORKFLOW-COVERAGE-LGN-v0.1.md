# Workflow coverage matrix - module LGN administrator sign-in (v0.1)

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
| W13 | Sign in to the administrator console | module | 6 | 4 | 0 | 0 | 0 | 2 | TC-LGN01-022-E03 |

## W13 Sign in to the administrator console

Steps 6; home story US-LGN01-022; journey TC-LGN01-022-E03.

| Step | What happens | Type | Screen | FRD ID | Epic | Stories | LLD methods (sub-task cards) | Test cases | Workflow test | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Administrator opens the console | start | - | FR-005.1, FR-005.3 | LGN-01 | LGN01-007, LGN01-008, LGN01-009, LGN01-012, LGN01-014, LGN01-015, LGN01-018, LGN01-019, LGN01-022 | credential_links_router.check_link, LinkCheckRequestSchema.validate_token, CredentialLinkService.create_invitation ... (+36 more) | 68 named, e.g. TC-LGN01-007-J01, TC-LGN01-007-J02 | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |
| 2 | Enters username and password | human | Admin Login | FR-005.1 | LGN-01 | LGN01-001, LGN01-015, LGN01-022 | auth_router.login, LoginRequestSchema.validate_username ..., AuthPresenter.present_step_one ... (+10 more) | 30 named, e.g. TC-LGN01-001-J01, TC-LGN01-001-P01 | TC-LGN01-022-E03 | designed |
| 3 | Checks the password and asks for the second code | auto | - | FR-005.1 | LGN-01 | LGN01-001, LGN01-003, LGN01-005, LGN01-006, LGN01-015, LGN01-022 | auth_router.login, LoginRequestSchema.validate_username ..., AuthPresenter.present_step_one ... (+30 more) | 49 named, e.g. TC-LGN01-001-J01, TC-LGN01-001-P01 | TC-LGN01-022-E03 | designed |
| 4 | Enters the code from the phone app | human | Admin Login | FR-006.1 | LGN-01 | LGN01-002, LGN01-006, LGN01-016, LGN01-022 | auth_router.submit_code, CodeRequestSchema.validate_code ..., CodeStepService.verify_and_sign_in ... (+20 more) | 37 named, e.g. TC-LGN01-002-J01, TC-LGN01-002-J02 | TC-LGN01-022-E03 | designed |
| 5 | Opens the menu of the role and records the sign-in | auto | - | FR-005.4 | LGN-01 | LGN01-002, LGN01-006, LGN01-016, LGN01-022 | auth_router.submit_code, CodeRequestSchema.validate_code ..., CodeStepService.verify_and_sign_in ... (+20 more) | 37 named, e.g. TC-LGN01-002-J01, TC-LGN01-002-J02 | TC-LGN01-022-E03 | designed |
| 6 | Signed in and on the landing page | end | - | FR-005.1, FR-005.3 | LGN-01 | LGN01-002, LGN01-004, LGN01-006, LGN01-013, LGN01-016, LGN01-021, LGN01-022 | auth_router.submit_code, CodeRequestSchema.validate_code ..., CodeStepService.verify_and_sign_in ... (+28 more) | 55 named, e.g. TC-LGN01-002-J01, TC-LGN01-002-J02 | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |

