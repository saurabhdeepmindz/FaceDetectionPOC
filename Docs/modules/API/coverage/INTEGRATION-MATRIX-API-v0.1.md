# Integration matrix - module API (v0.1)

Version 0.1 | 6 December 2026 | made with check-workflow-coverage v1.0

[TOC]

## 1. Hand-overs between workflows

Each row is a step that runs another workflow. The integration test is the journey of the calling workflow (S22); the called workflow has its own.

| ID | From workflow step | To workflow | Interface | Status | Story that owns it | Integration test | Result |
|---|---|---|---|---|---|---|---|
| IM-API-01 | W6 step 2 W6 Identify a person at the gate (one-to-many) | W8 Guide the person and trigger the check (dwell) | workflow hand-over (screen or API) | INTERNAL-CONFIRMED | API02-015, API03-006, API03-014 | TC-API02-015-E03 | not run |
| IM-API-02 | W6 step 19 W6 Identify a person at the gate (one-to-many) | W12 Pass the result to ABC's attendance system | workflow hand-over (screen or API) | INTERNAL-CONFIRMED | API05-014 | TC-API02-015-E03 | not run |
| IM-API-03 | W7 step 15 W7 Verify a person against an employee ID (one-to-one) | W12 Pass the result to ABC's attendance system | workflow hand-over (screen or API) | INTERNAL-CONFIRMED | API05-014 | TC-API02-015-E04 | not run |
| IM-API-04 | W8 step 5 W8 Guide the person and trigger the check (dwell) | W6 Identify a person at the gate (one-to-many) | workflow hand-over (screen or API) | INTERNAL-CONFIRMED | API04-001, API04-002, API04-006, API04-007 | TC-API04-007-E06 | not run |
| IM-API-05 | W8 step 5 W8 Guide the person and trigger the check (dwell) | W7 Verify a person against an employee ID (one-to-one) | workflow hand-over (screen or API) | INTERNAL-CONFIRMED | API04-001, API04-002, API04-006, API04-007 | TC-API04-007-E06 | not run |
| IM-API-06 | W12 step 1 W12 Pass the result to ABC's attendance system | W6 Identify a person at the gate (one-to-many) | workflow hand-over (screen or API) | INTERNAL-CONFIRMED | API02-015 | TC-API05-014-E02 | not run |
| IM-API-07 | W12 step 1 W12 Pass the result to ABC's attendance system | W7 Verify a person against an employee ID (one-to-one) | workflow hand-over (screen or API) | INTERNAL-CONFIRMED | API02-015 | TC-API05-014-E02 | not run |
| IM-API-08 | IBW2 step 2 IBW2 A shift start with a refusal and a dispute | W8 Guide the person and trigger the check (dwell) | workflow hand-over (screen or API) | INTERNAL-CONFIRMED | API04-007 | TC-API02-015-E05 | not run |
| IM-API-09 | IBW2 step 3 IBW2 A shift start with a refusal and a dispute | W6 Identify a person at the gate (one-to-many) | workflow hand-over (screen or API) | INTERNAL-CONFIRMED | API02-015 | TC-API02-015-E05 | not run |
| IM-API-10 | IBW2 step 4 IBW2 A shift start with a refusal and a dispute | W12 Pass the result to ABC's attendance system | workflow hand-over (screen or API) | INTERNAL-CONFIRMED | API05-014 | TC-API02-015-E05 | not run |
| IM-API-11 | IBW2 step 5 IBW2 A shift start with a refusal and a dispute | W10 Review logs and usage | workflow hand-over (screen or API) | INTERNAL-CONFIRMED | TEN07-014 | TC-API02-015-E05 | not run |
| IM-API-12 | IBW2 step 6 IBW2 A shift start with a refusal and a dispute | W11 Adjust match strictness for a group | workflow hand-over (screen or API) | INTERNAL-CONFIRMED | TEN06-013 | TC-API02-015-E05 | not run |
| IM-API-13 | IBW3 step 2 IBW3 An employee joins through the API, enters with card and face, and leaves | W5 Enroll an employee through the API | workflow hand-over (screen or API) | INTERNAL-CONFIRMED | API01-013 | TC-API05-014-E03 | not run |
| IM-API-14 | IBW3 step 3 IBW3 An employee joins through the API, enters with card and face, and leaves | W7 Verify a person against an employee ID (one-to-one) | workflow hand-over (screen or API) | INTERNAL-CONFIRMED | API02-015 | TC-API05-014-E03 | not run |
| IM-API-15 | IBW3 step 4 IBW3 An employee joins through the API, enters with card and face, and leaves | W7 Verify a person against an employee ID (one-to-one) | workflow hand-over (screen or API) | INTERNAL-CONFIRMED | API02-015 | TC-API05-014-E03 | not run |
| IM-API-16 | IBW3 step 5 IBW3 An employee joins through the API, enters with card and face, and leaves | W9 Delete an employee's data | workflow hand-over (screen or API) | INTERNAL-CONFIRMED | API07-011 | TC-API05-014-E03 | not run |
| IM-API-17 | IBW3 step 6 IBW3 An employee joins through the API, enters with card and face, and leaves | W9 Delete an employee's data | workflow hand-over (screen or API) | INTERNAL-CONFIRMED | API07-011 | TC-API05-014-E03 | not run |

## 2. Outside systems

| ID | System | Direction | Status | Story that owns it | Integration test | Result |
|---|---|---|---|---|---|---|
| I01 | ABC's biometric terminal | Into FDAPI (photos) and back (result) | EXTERNAL, depends on open item OI-002 | US-API05-001 to 015 (contract and terminal link) | WF-W6, WF-W7, TC-API05 contract pack (US-API05-015) | not run |
| I02 | ABC's attendance system | Outside FDAPI (terminal passes the result on) | EXTERNAL-CONFIRMED | none: attendance stays in ABC's system (terminal passes the result on) | IBW1 step 7, IBW2 step 4 (the result is passed on; W12) | not run |

