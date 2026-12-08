# Workflow coverage matrix - module PLT platform administration (v0.1)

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
| W1 | Onboard a new tenant | module | 8 | 6 | 0 | 0 | 0 | 2 | TC-PLT01-013-E03 |
| W2 | Suspend or offboard a tenant | module | 10 | 8 | 0 | 0 | 0 | 2 | TC-PLT01-012-E04 |
| IBW1 | A new customer goes live and records its first attendance | integrated | 7 | 5 | 0 | 0 | 0 | 2 | TC-PLT01-013-E04 |
| IBW4 | A contract is paused, then ends | integrated | 5 | 3 | 0 | 0 | 0 | 2 | TC-PLT01-012-E05 |
| W14 | Review platform usage, limits and administrators | module | 8 | 6 | 0 | 0 | 0 | 2 | TC-PLT02-011-E04 |

## W1 Onboard a new tenant

Steps 8; home story US-PLT01-013; journey TC-PLT01-013-E03.

| Step | What happens | Type | Screen | FRD ID | Epic | Stories | LLD methods (sub-task cards) | Test cases | Workflow test | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Customer agreement is signed | start | - | FR-001.1, FR-001.2 | - | - | - | - | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |
| 2 | Enters company, contact, deployment type and region | human | Create Tenant | FR-001.1 | PLT-01 | PLT01-002, PLT01-010 | tenants_router: create_tenant, CreateTenantSchema: validate_short_code, validate_region_rule, validate_limits ..., OnboardingService: create_tenant, write_creation_audit (+9 more) | 38 named, e.g. TC-PLT01-002-J01, TC-PLT01-002-J02 | TC-PLT01-013-E03 | designed |
| 3 | Creates the tenant and issues its identifier | auto | - | FR-001.2 | PLT-01 | PLT01-002, PLT01-014 | tenants_router: create_tenant, CreateTenantSchema: validate_short_code, validate_region_rule, validate_limits ..., OnboardingService: create_tenant, write_creation_audit (+9 more) | 21 named, e.g. TC-PLT01-002-J01, TC-PLT01-002-J02 | TC-PLT01-013-E03 | designed |
| 4 | writes M1 tenant | data | - | FR-001.1, FR-001.2 | PLT-01 | PLT01-002, PLT01-014 | tenants_router: create_tenant, CreateTenantSchema: validate_short_code, validate_region_rule, validate_limits ..., OnboardingService: create_tenant, write_creation_audit (+9 more) | 21 named, e.g. TC-PLT01-002-J01, TC-PLT01-002-J02 | TC-PLT01-013-E03 | designed |
| 5 | Sets starting request limit and monthly allowance | human | Create Tenant | FR-001.4 | PLT-01 | PLT01-002, PLT01-010 | tenants_router: create_tenant, CreateTenantSchema: validate_short_code, validate_region_rule, validate_limits ..., OnboardingService: create_tenant, write_creation_audit (+9 more) | 38 named, e.g. TC-PLT01-002-J01, TC-PLT01-002-J02 | TC-PLT01-013-E03 | designed |
| 6 | writes M2 limits | data | - | FR-001.1, FR-001.2 | PLT-01 | PLT01-002 | tenants_router: create_tenant, CreateTenantSchema: validate_short_code, validate_region_rule, validate_limits ..., OnboardingService: create_tenant, write_creation_audit (+9 more) | 18 named, e.g. TC-PLT01-002-J01, TC-PLT01-002-J02 | TC-PLT01-013-E03 | designed |
| 7 | Sends the first administrator a one-time invitation | auto | - | FR-001.2 | PLT-01 | PLT01-003, PLT01-011 | InvitationService: send_first_admin_invitation, resend, tenants_router: resend_invitation, InvitationAlreadyAcceptedException (+3 more) | 16 named, e.g. TC-PLT01-003-J01, TC-PLT01-003-P01 | TC-PLT01-013-E03 | designed |
| 8 | First administrator can sign in and set up the tenant | end | - | FR-006.1 | PLT-01 | PLT01-011, PLT01-013 | - | 16 named, e.g. TC-PLT01-011-E01, TC-PLT01-011-E02 | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |

## W2 Suspend or offboard a tenant

Steps 10; home story US-PLT01-012; journey TC-PLT01-012-E04.

| Step | What happens | Type | Screen | FRD ID | Epic | Stories | LLD methods (sub-task cards) | Test cases | Workflow test | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Contract is paused or has ended | start | - | FR-002.2, FR-002.3 | - | - | - | - | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |
| 2 | Chooses Suspend or Offboard and gives the reason | human | Tenant List and Status | FR-002.2 | PLT-01 | PLT01-004, PLT01-005, PLT01-008, PLT01-009 | tenants_router: suspend_tenant, reactivate_tenant, LifecycleReasonSchema: validate_reason, test_suspend_reactivate_api.py (+7 more) | 53 named, e.g. TC-PLT01-004-J01, TC-PLT01-004-J02 | TC-PLT01-012-E04 | designed |
| 3 | Offboard (final)? | decision | - | FR-002.3 | PLT-01 | PLT01-005, PLT01-009 | tenants_router: offboard_tenant, OffboardRequestSchema: validate_reason, validate_confirm_code, OffboardService: offboard, keep_usage_record (+4 more) | 27 named, e.g. TC-PLT01-005-J01, TC-PLT01-005-J02 | TC-PLT01-012-E04 | designed |
| 4 | Deletes face records and keys after confirmation | auto | - | FR-002.3 | PLT-01 | PLT01-005 | tenants_router: offboard_tenant, OffboardRequestSchema: validate_reason, validate_confirm_code, OffboardService: offboard, keep_usage_record (+4 more) | 16 named, e.g. TC-PLT01-005-J01, TC-PLT01-005-J02 | TC-PLT01-012-E04 | designed |
| 5 | writes M3 · M4 deleted | data | - | FR-002.2, FR-002.3 | PLT-01 | PLT01-005 | tenants_router: offboard_tenant, OffboardRequestSchema: validate_reason, validate_confirm_code, OffboardService: offboard, keep_usage_record (+4 more) | 16 named, e.g. TC-PLT01-005-J01, TC-PLT01-005-J02 | TC-PLT01-012-E04 | designed |
| 6 | Suspends the tenant; API calls refused, data kept | auto | - | FR-002.2 | PLT-01 | PLT01-004, PLT01-008, PLT01-012 | tenants_router: suspend_tenant, reactivate_tenant, LifecycleReasonSchema: validate_reason, test_suspend_reactivate_api.py | 37 named, e.g. TC-PLT01-004-J01, TC-PLT01-004-J02 | TC-PLT01-012-E04 | designed |
| 7 | writes M1 status | data | - | FR-002.2, FR-002.3 | PLT-01 | PLT01-004, PLT01-005, PLT01-006, PLT01-012 | tenants_router: suspend_tenant, reactivate_tenant, LifecycleReasonSchema: validate_reason, test_suspend_reactivate_api.py (+18 more) | 47 named, e.g. TC-PLT01-004-J01, TC-PLT01-004-J02 | TC-PLT01-012-E04 | designed |
| 8 | Records who, when and why | auto | - | FR-002.4 | PLT-01 | PLT01-006 | TenantStatusPolicy: is_allowed, allowed_steps, writes_allowed, LifecycleService: apply_step, load_tenant, write_status_audit, TenantStatusService: status_of, require_serving, require_writable (+8 more) | 6 named, e.g. TC-PLT01-006-J01, TC-PLT01-006-P01 | TC-PLT01-012-E04 | designed |
| 9 | writes T3 | data | - | FR-002.2, FR-002.3 | PLT-01 | PLT01-006 | TenantStatusPolicy: is_allowed, allowed_steps, writes_allowed, LifecycleService: apply_step, load_tenant, write_status_audit, TenantStatusService: status_of, require_serving, require_writable (+8 more) | 6 named, e.g. TC-PLT01-006-J01, TC-PLT01-006-P01 | TC-PLT01-012-E04 | designed |
| 10 | Tenant status updated | end | - | FR-002.2, FR-002.3 | PLT-01 | PLT01-013 | - | 8 named, e.g. TC-PLT01-013-E01, TC-PLT01-013-E02 | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |

## IBW1 A new customer goes live and records its first attendance

Steps 7; home story US-PLT01-013; journey TC-PLT01-013-E04.

| Step | What happens | Type | Screen | FRD ID | Epic | Stories | LLD methods (sub-task cards) | Test cases | Workflow test | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Customer agreement is signed | start | - | FR-001.1, FR-012.1 | - | - | - | - | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |
| 2 | Onboards the tenant | human | W1 | FR-001.1, FR-012.1 | - | - | - | - | TC-PLT01-013-E04 | designed - runs W1 (all of its steps are designed) |
| 3 | Sets up sites and the API key | human | W3 | FR-001.1, FR-012.1 | - | - | - | - | TC-PLT01-013-E04 | designed - runs W3 (all of its steps are designed) |
| 4 | Uploads the employee photos | human | W4 | FR-001.1, FR-012.1 | - | - | - | - | TC-PLT01-013-E04 | designed - runs W4 (all of its steps are designed) |
| 5 | Terminal sends the first check | auto | - | FR-001.1, FR-012.1 | - | - | - | - | TC-PLT01-013-E04 | designed - runs W6 (all of its steps are designed) |
| 6 | Identifies the person and replies | auto | - | FR-001.1, FR-012.1 | - | - | - | - | TC-PLT01-013-E04 | designed - runs W6 (all of its steps are designed) |
| 7 | Result passed to the attendance system | end | - | FR-001.1, FR-012.1 | - | - | - | - | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |

## IBW4 A contract is paused, then ends

Steps 5; home story US-PLT01-012; journey TC-PLT01-012-E05.

| Step | What happens | Type | Screen | FRD ID | Epic | Stories | LLD methods (sub-task cards) | Test cases | Workflow test | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Contract is paused | start | - | FR-002.2, FR-002.3 | - | - | - | - | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |
| 2 | Suspends the tenant | human | W2 | FR-002.2, FR-002.3 | - | - | - | - | TC-PLT01-012-E05 | designed - runs W2 (all of its steps are designed) |
| 3 | Reviews the logs and usage before the end | human | W10 | FR-002.2, FR-002.3 | - | - | - | - | TC-PLT01-012-E05 | designed - runs W10 (all of its steps are designed) |
| 4 | Offboards the tenant after confirmation | human | W2 | FR-002.2, FR-002.3 | - | - | - | - | TC-PLT01-012-E05 | designed - runs W2 (all of its steps are designed) |
| 5 | Face records and keys deleted | end | - | FR-002.2, FR-002.3 | - | - | - | - | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |

## W14 Review platform usage, limits and administrators

Steps 8; home story US-PLT02-011; journey TC-PLT02-011-E04.

| Step | What happens | Type | Screen | FRD ID | Epic | Stories | LLD methods (sub-task cards) | Test cases | Workflow test | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | A review is due or a tenant is near its allowance | start | - | FR-003.1, FR-004.2 | - | - | - | - | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |
| 2 | Opens the platform overview | human | Platform Overview | FR-004.1 | PLT-03 | PLT03-005, PLT03-006, PLT03-007, PLT03-008, PLT03-013, PLT03-014 | TenantDirectoryPort, AllowanceRulePort, OverviewResponseSchema (+3 more) | 52 named, e.g. TC-PLT03-005-J01, TC-PLT03-005-J02 | TC-PLT02-011-E04 | designed |
| 3 | Reads checks per tenant and exports them | human | Platform Usage Report | FR-004.2 | PLT-03 | PLT03-003, PLT03-004, PLT03-009, PLT03-010, PLT03-011, PLT03-013, PLT03-014 | UsageLimitsSettings, InvalidPeriodException, PeriodTooLongException (+11 more) | 77 named, e.g. TC-PLT03-003-J01, TC-PLT03-003-J02 | TC-PLT02-011-E04 | designed |
| 4 | Changes the limits of a tenant | human | Tenant Limits and Features | FR-003.1 | PLT-02, PLT-03, PLT-04 | PLT02-001, PLT02-002, PLT02-003, PLT02-009, PLT02-010, PLT02-011, PLT03-003, PLT04-007 | limits_router: get_tenant_limits, LimitsResponseSchema: model_validate, LimitsPresenter: present (+38 more) | 99 named, e.g. TC-PLT02-001-J01, TC-PLT02-001-J02 | TC-PLT02-011-E04 | designed |
| 5 | Saves the limits and applies them at once | auto | - | FR-003.1 | PLT-02 | PLT02-004, PLT02-011 | LimitsChangeService: record_change, refresh_after_commit, LimitsCachePort: invalidate, limits_wiring_dependency: build_limits_service, LimitsCacheAdapter.invalidate (+2 more) | 11 named, e.g. TC-PLT02-004-P01, TC-PLT02-004-P02 | TC-PLT02-011-E04 | designed |
| 6 | Adds a platform administrator with a role | human | Platform Administrator Users | FR-005.2 | PLT-04 | PLT04-001, PLT04-002, PLT04-005, PLT04-006, PLT04-008, PLT04-009, PLT04-012, PLT04-013, PLT04-014, PLT04-015, PLT04-016 | PlatformRole, PlatformUserState, __all__ (+22 more) | 112 named, e.g. TC-PLT04-001-J01, TC-PLT04-001-J02 | TC-PLT02-011-E04 | designed |
| 7 | Sends the invitation and records the action | auto | - | FR-005.4 | PLT-04 | PLT04-002, PLT04-003, PLT04-007, PLT04-009, PLT04-010, PLT04-015, PLT04-016 | InvitationIssuerPort, InvitationMailPort, EmailInUseException (+13 more) | 66 named, e.g. TC-PLT04-002-J01, TC-PLT04-002-J02 | TC-PLT02-011-E04 | designed |
| 8 | Usage, limits and access are up to date | end | - | FR-003.1, FR-004.2 | - | - | - | - | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |

