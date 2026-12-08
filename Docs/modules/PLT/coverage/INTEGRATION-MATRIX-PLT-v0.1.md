# Integration matrix - module PLT (v0.1)

Version 0.1 | 6 December 2026 | made with check-workflow-coverage v1.0

[TOC]

## 1. Hand-overs between workflows

Each row is a step that runs another workflow. The integration test is the journey of the calling workflow (S22); the called workflow has its own.

| ID | From workflow step | To workflow | Interface | Status | Story that owns it | Integration test | Result |
|---|---|---|---|---|---|---|---|
| IM-PLT-01 | IBW1 step 2 IBW1 A new customer goes live and records its first attendance | W1 Onboard a new tenant | workflow hand-over (screen or API) | INTERNAL-CONFIRMED | PLT01-013 | TC-PLT01-013-E04 | not run |
| IM-PLT-02 | IBW1 step 3 IBW1 A new customer goes live and records its first attendance | W3 Set up the tenant workspace (sites and API key) | workflow hand-over (screen or API) | INTERNAL-CONFIRMED | TEN04-012 | TC-PLT01-013-E04 | not run |
| IM-PLT-03 | IBW1 step 4 IBW1 A new customer goes live and records its first attendance | W4 Upload employee photos in bulk | workflow hand-over (screen or API) | INTERNAL-CONFIRMED | TEN03-011 | TC-PLT01-013-E04 | not run |
| IM-PLT-04 | IBW1 step 5 IBW1 A new customer goes live and records its first attendance | W6 Identify a person at the gate (one-to-many) | workflow hand-over (screen or API) | INTERNAL-CONFIRMED | API02-015 | TC-PLT01-013-E04 | not run |
| IM-PLT-05 | IBW1 step 6 IBW1 A new customer goes live and records its first attendance | W6 Identify a person at the gate (one-to-many) | workflow hand-over (screen or API) | INTERNAL-CONFIRMED | API02-015 | TC-PLT01-013-E04 | not run |
| IM-PLT-06 | IBW1 step 7 IBW1 A new customer goes live and records its first attendance | W12 Pass the result to ABC's attendance system | workflow hand-over (screen or API) | INTERNAL-CONFIRMED | API05-014 | TC-PLT01-013-E04 | not run |
| IM-PLT-07 | IBW4 step 2 IBW4 A contract is paused, then ends | W2 Suspend or offboard a tenant | workflow hand-over (screen or API) | INTERNAL-CONFIRMED | PLT01-012 | TC-PLT01-012-E05 | not run |
| IM-PLT-08 | IBW4 step 3 IBW4 A contract is paused, then ends | W10 Review logs and usage | workflow hand-over (screen or API) | INTERNAL-CONFIRMED | TEN07-014 | TC-PLT01-012-E05 | not run |
| IM-PLT-09 | IBW4 step 4 IBW4 A contract is paused, then ends | W2 Suspend or offboard a tenant | workflow hand-over (screen or API) | INTERNAL-CONFIRMED | PLT01-012 | TC-PLT01-012-E05 | not run |
| IM-PLT-10 | IBW4 step 5 IBW4 A contract is paused, then ends | W2 Suspend or offboard a tenant | workflow hand-over (screen or API) | INTERNAL-CONFIRMED | PLT01-012 | TC-PLT01-012-E05 | not run |

## 2. Outside systems

No outside system is called by the workflows of this module.

