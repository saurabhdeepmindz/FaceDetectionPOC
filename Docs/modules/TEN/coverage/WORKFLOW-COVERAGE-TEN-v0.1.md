# Workflow coverage matrix - module TEN tenant administration (v0.1)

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
| W3 | Set up the tenant workspace (sites and API key) | module | 8 | 6 | 0 | 0 | 0 | 2 | TC-TEN04-012-E03 |
| W4 | Upload employee photos in bulk | module | 11 | 9 | 0 | 0 | 0 | 2 | TC-TEN03-011-E03 |
| W10 | Review logs and usage | module | 8 | 6 | 0 | 0 | 0 | 2 | TC-TEN07-014-E04 |
| W11 | Adjust match strictness for a group | module | 8 | 6 | 0 | 0 | 0 | 2 | TC-TEN06-013-E04 |
| W15 | Find and look after enrolled employees | module | 5 | 3 | 0 | 0 | 0 | 2 | TC-TEN02-012-E02 |
| W16 | Invite colleagues and read the dashboard | module | 5 | 3 | 0 | 0 | 0 | 2 | TC-TEN09-008-E03 |

## W3 Set up the tenant workspace (sites and API key)

Steps 8; home story US-TEN04-012; journey TC-TEN04-012-E03.

| Step | What happens | Type | Screen | FRD ID | Epic | Stories | LLD methods (sub-task cards) | Test cases | Workflow test | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Invitation received | start | - | FR-006.1, FR-007.1 | - | - | - | - | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |
| 2 | Sets a password and registers the second factor | human | Admin Login (first sign-in) | FR-006.1 | TEN-09 | TEN09-006, TEN09-008 | invitation_router: redeem_invitation, RedeemInvitationSchema: check_token, redeem_limit_dependency: limit_redeem_by_address (+7 more) | 14 named, e.g. TC-TEN09-006-J01, TC-TEN09-006-P01 | TC-TEN04-012-E03 | designed |
| 3 | Creates sites and groups, for example HQ-Gate-1 | human | Sites and Groups | FR-007.1 | TEN-05 | TEN05-001, TEN05-002, TEN05-007, TEN05-008, TEN05-009 | ApiKeyModel, Alembic revision for the table, KeyView, CreatedKey, VerifiedKey (+23 more) | 59 named, e.g. TC-TEN05-001-J01, TC-TEN05-001-J02 | TC-TEN04-012-E03 | designed |
| 4 | writes M2 groups | data | - | FR-006.1, FR-007.1 | TEN-04, TEN-05 | TEN04-001, TEN04-002, TEN04-003, TEN04-006, TEN04-007, TEN04-008, TEN04-010, TEN05-004, TEN05-013 | public door: SiteService, SiteStateService, GroupStateService, GroupDirectorySer, SiteModel: site_id, tenant_id, name, name_key, status (active, deactivated), cre, GroupState: active, deactivated, unknown (+41 more) | 76 named, e.g. TC-TEN04-001-J01, TC-TEN04-001-J02 | TC-TEN04-012-E03 | designed |
| 5 | Creates an API key and copies the secret | human | API Keys | FR-008.1 | TEN-04 | TEN04-005, TEN04-011 | GroupStateService: get_group_state(tenant_id, group_id) returns GroupState; any , GroupInactiveException (GROUP_INACTIVE, suggested code, B-04); raised by the cal, GroupStateServiceTests: active, deactivated, unknown, foreign tenant, read error | 15 named, e.g. TC-TEN04-005-J01, TC-TEN04-005-J02 | TC-TEN04-012-E03 | designed |
| 6 | Stores only the key hash; shows the secret once | auto | - | FR-008.1 | TEN-04, TEN-05 | TEN04-011, TEN05-002 | KeyFormatPolicy, KeySecretService, KeyNamePolicy (+10 more) | 22 named, e.g. TC-TEN04-011-E01, TC-TEN04-011-E02 | TC-TEN04-012-E03 | designed |
| 7 | writes M4 key hash | data | - | FR-006.1, FR-007.1 | TEN-05 | TEN05-002 | KeyFormatPolicy, KeySecretService, KeyNamePolicy (+10 more) | 15 named, e.g. TC-TEN05-002-J01, TC-TEN05-002-J02 | TC-TEN04-012-E03 | designed |
| 8 | Terminals can call FDAPI with the key | end | - | FR-006.1, FR-007.1 | - | - | - | - | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |

## W4 Upload employee photos in bulk

Steps 11; home story US-TEN03-011; journey TC-TEN03-011-E03.

| Step | What happens | Type | Screen | FRD ID | Epic | Stories | LLD methods (sub-task cards) | Test cases | Workflow test | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | HR provides photos and the employee list | start | - | FR-012.2, FR-012.3 | TEN-03 | TEN03-006 | - | 10 named, e.g. TC-TEN03-006-E01, TC-TEN03-006-E02 | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |
| 2 | Uploads the photos with the list of IDs, names and groups | human | Employee Photo Upload | FR-012.2 | TEN-03 | TEN03-001, TEN03-003, TEN03-005, TEN03-006 | public door: add EnrollmentService, BulkUploadService, BulkJobService, QualityGa, UploadLimits: max_photos 500, max_picture_bytes 12 MB, max_bulk_body_bytes 50 MB, FaceTemplateModel: embedding vector(512), embed_model_version, quality_metrics,  (+34 more) | 68 named, e.g. TC-TEN03-001-J01, TC-TEN03-001-J02 | TC-TEN03-011-E03 | designed |
| 3 | Checks quality and live person for each photo | auto | - | FR-012.3 | TEN-03 | TEN03-003 | photo_upload_router: start_bulk_upload (POST /admin/v1/employees/bulk, multipart, BulkUploadForm: list file, photo files, validate_counts (500, sizes), BulkListRow: employee_id, name, group_id; validate_cells (uses CsvCellPolicy) (+14 more) | 18 named, e.g. TC-TEN03-003-J01, TC-TEN03-003-J02 | TC-TEN03-011-E03 | designed |
| 4 | reads M2 policy | data | - | FR-012.2, FR-012.3 | TEN-03 | TEN03-001, TEN03-004, TEN03-009 | public door: add EnrollmentService, BulkUploadService, BulkJobService, QualityGa, UploadLimits: max_photos 500, max_picture_bytes 12 MB, max_bulk_body_bytes 50 MB, FaceTemplateModel: embedding vector(512), embed_model_version, quality_metrics,  (+26 more) | 41 named, e.g. TC-TEN03-001-J01, TC-TEN03-001-J02 | TC-TEN03-011-E03 | designed |
| 5 | Photo good enough? | decision | - | FR-012.3 | TEN-03 | TEN03-001, TEN03-004, TEN03-009 | public door: add EnrollmentService, BulkUploadService, BulkJobService, QualityGa, UploadLimits: max_photos 500, max_picture_bytes 12 MB, max_bulk_body_bytes 50 MB, FaceTemplateModel: embedding vector(512), embed_model_version, quality_metrics,  (+26 more) | 41 named, e.g. TC-TEN03-001-J01, TC-TEN03-001-J02 | TC-TEN03-011-E03 | designed |
| 6 | Stores the face record; the photo is discarded | auto | - | FR-012.4 | TEN-03 | TEN03-004, TEN03-009 | BulkEnrolTask: run (bounded pool, one row at a time per slot), worker main: register BulkEnrolTask for job name bulk_enrol, BulkRowService: process_row (gate, one transaction per row, drop the photo) (+6 more) | 19 named, e.g. TC-TEN03-004-J01, TC-TEN03-004-J02 | TC-TEN03-011-E03 | designed |
| 7 | writes M3 employee | data | - | FR-012.2, FR-012.3 | TEN-03 | TEN03-004, TEN03-007 | BulkEnrolTask: run (bounded pool, one row at a time per slot), worker main: register BulkEnrolTask for job name bulk_enrol, BulkRowService: process_row (gate, one transaction per row, drop the photo) (+6 more) | 24 named, e.g. TC-TEN03-004-J01, TC-TEN03-004-J02 | TC-TEN03-011-E03 | designed |
| 8 | Marks the photo refused with the reason | auto | - | FR-012.3 | TEN-03 | TEN03-004, TEN03-007 | BulkEnrolTask: run (bounded pool, one row at a time per slot), worker main: register BulkEnrolTask for job name bulk_enrol, BulkRowService: process_row (gate, one transaction per row, drop the photo) (+6 more) | 24 named, e.g. TC-TEN03-004-J01, TC-TEN03-004-J02 | TC-TEN03-011-E03 | designed |
| 9 | Builds the accepted and refused report | auto | - | FR-012.3 | TEN-03 | TEN03-007 | - | 10 named, e.g. TC-TEN03-007-E01, TC-TEN03-007-E02 | TC-TEN03-011-E03 | designed |
| 10 | Reads the report; refused staff are re-photographed and re-uploaded | human | Employee Photo Upload | FR-012.3 | TEN-03 | TEN03-007 | - | 10 named, e.g. TC-TEN03-007-E01, TC-TEN03-007-E02 | TC-TEN03-011-E03 | designed |
| 11 | Employees can be recognised at the gates | end | - | FR-012.2, FR-012.3 | - | - | - | - | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |

## W10 Review logs and usage

Steps 8; home story US-TEN07-014; journey TC-TEN07-014-E04.

| Step | What happens | Type | Screen | FRD ID | Epic | Stories | LLD methods (sub-task cards) | Test cases | Workflow test | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | A refusal is disputed or a month-end review is due | start | - | FR-023.2, FR-010.1 | - | - | - | - | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |
| 2 | Filters checks by employee, gate and time | human | Audit Log Viewer | FR-023.2 | TEN-07 | TEN07-002, TEN07-005, TEN07-007, TEN07-008, TEN07-009, TEN07-014 | AuditSettings, LogFilterPolicy.validate(raw, now), LogOutcomePolicy (+14 more) | 58 named, e.g. TC-TEN07-002-J01, TC-TEN07-002-J02 | TC-TEN07-014-E04 | designed |
| 3 | reads T1 | data | - | FR-023.2, FR-010.1 | TEN-07 | TEN07-003, TEN07-010, TEN07-014 | CheckLogService.read_one(tenant_id, check_id, group_names), CheckNotFoundException, LogDetailSchema (+2 more) | 24 named, e.g. TC-TEN07-003-J01, TC-TEN07-003-J02 | TC-TEN07-014-E04 | designed |
| 4 | Reads the outcome and the reason code | human | Audit Log Viewer | FR-023.1 | TEN-07 | TEN07-003, TEN07-010 | CheckLogService.read_one(tenant_id, check_id, group_names), CheckNotFoundException, LogDetailSchema (+2 more) | 15 named, e.g. TC-TEN07-003-J01, TC-TEN07-003-J02 | TC-TEN07-014-E04 | designed |
| 5 | Checks usage against the monthly allowance | human | Tenant Usage | FR-010.1 | TEN-08 | TEN08-001, TEN08-002, TEN08-003, TEN08-004, TEN08-005, TEN08-007 | usage_router, tenant_usage_scope_dependency, usage_query_dependency (+30 more) | 72 named, e.g. TC-TEN08-001-J01, TC-TEN08-001-J02 | TC-TEN07-014-E04 | designed |
| 6 | reads T2 | data | - | FR-023.2, FR-010.1 | TEN-08 | TEN08-001, TEN08-002, TEN08-003, TEN08-004, TEN08-005, TEN08-007 | usage_router, tenant_usage_scope_dependency, usage_query_dependency (+30 more) | 72 named, e.g. TC-TEN08-001-J01, TC-TEN08-001-J02 | TC-TEN07-014-E04 | designed |
| 7 | Compares accuracy and speed with the targets | human | Accuracy and Speed Dashboard | FR-024.4 | TEN-10 | TEN10-001, TEN10-002, TEN10-003, TEN10-004, TEN10-007, TEN10-009, TEN10-010, TEN10-011, TEN10-012, TEN10-013 | kpi_parameters_router: get_parameters, kpi_write_refusal_router: refuse_write, tenant_kpi_scope_dependency: require_kpi_reader (+60 more) | 129 named, e.g. TC-TEN10-001-J01, TC-TEN10-001-J02 | TC-TEN07-014-E04 | designed |
| 8 | Dispute settled; usage known | end | - | FR-023.2, FR-010.1 | - | - | - | - | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |

## W11 Adjust match strictness for a group

Steps 8; home story US-TEN06-013; journey TC-TEN06-013-E04.

| Step | What happens | Type | Screen | FRD ID | Epic | Stories | LLD methods (sub-task cards) | Test cases | Workflow test | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Genuine employees are refused too often | start | - | FR-009.1, FR-009.2 | TEN-06 | TEN06-005 | - | 8 named, e.g. TC-TEN06-005-E01, TC-TEN06-005-E02 | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |
| 2 | Selects the group and changes the match strictness | human | Match Strictness and Policy | FR-009.2 | TEN-06 | TEN06-001, TEN06-005, TEN06-006, TEN06-009, TEN06-010 | PolicyValueModel, Alembic revision for the table, PolicyValueRepository (+9 more) | 37 named, e.g. TC-TEN06-001-J01, TC-TEN06-001-J02 | TC-TEN06-013-E04 | designed |
| 3 | Within the limits set by the platform? | decision | - | FR-009.1 | TEN-06 | TEN06-002, TEN06-003, TEN06-008 | PolicyUpdateSchema, PolicySaveResponseSchema, PolicyPresenter (+8 more) | 31 named, e.g. TC-TEN06-002-J01, TC-TEN06-002-J02 | TC-TEN06-013-E04 | designed |
| 4 | reads M2 limits | data | - | FR-009.1, FR-009.2 | TEN-06 | TEN06-002, TEN06-013 | PolicyUpdateSchema, PolicySaveResponseSchema, PolicyPresenter (+2 more) | 22 named, e.g. TC-TEN06-002-J01, TC-TEN06-002-J02 | TC-TEN06-013-E04 | designed |
| 5 | Saves the value; records old and new | auto | - | FR-009.4 | TEN-06 | TEN06-003, TEN06-004, TEN06-007 | LimitsRangePort, PolicyRanges, DefaultRangeService, PolicySettings (+4 more) | 30 named, e.g. TC-TEN06-003-J01, TC-TEN06-003-J02 | TC-TEN06-013-E04 | designed |
| 6 | writes M2 · T3 | data | - | FR-009.1, FR-009.2 | TEN-01, TEN-06 | TEN01-003, TEN01-008, TEN01-009, TEN06-004, TEN06-007, TEN06-013 | OutcomeGroup (enum), TelemetryPeriodPolicy.check (policy), TelemetryLimitsSettings (settings) (+12 more) | 78 named, e.g. TC-TEN01-003-J01, TC-TEN01-003-J02 | TC-TEN06-013-E04 | designed |
| 7 | Refuses the change and shows the limit | auto | - | FR-009.1 | TEN-06 | TEN06-008 | - | 9 named, e.g. TC-TEN06-008-E01, TC-TEN06-008-E02 | TC-TEN06-013-E04 | designed |
| 8 | Effect reviewed on the KPI Dashboard | end | - | FR-024.1 | - | - | - | - | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |

## W15 Find and look after enrolled employees

Steps 5; home story US-TEN02-012; journey TC-TEN02-012-E02.

| Step | What happens | Type | Screen | FRD ID | Epic | Stories | LLD methods (sub-task cards) | Test cases | Workflow test | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | An employee changes group or leaves for a while | start | - | FR-013.1, FR-013.2 | TEN-02 | TEN02-005 | - | 19 named, e.g. TC-TEN02-005-E01, TC-TEN02-005-E02 | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |
| 2 | Searches for the employee | human | Employee List | FR-013.1 | TEN-02 | TEN02-001, TEN02-005, TEN02-009 | __init__.py (public door), EmployeeModel (model), GroupDirectoryPort (port) (+13 more) | 42 named, e.g. TC-TEN02-001-J01, TC-TEN02-001-J02 | TC-TEN02-012-E02 | designed |
| 3 | Edits the details or deactivates / reactivates | human | Employee List | FR-013.3 | TEN-02 | TEN02-001, TEN02-002, TEN02-003, TEN02-006, TEN02-007 | __init__.py (public door), EmployeeModel (model), GroupDirectoryPort (port) (+25 more) | 66 named, e.g. TC-TEN02-001-J01, TC-TEN02-001-J02 | TC-TEN02-012-E02 | designed |
| 4 | Saves the change and records it | auto | - | FR-013.2 | TEN-02 | TEN02-002, TEN02-003, TEN02-006, TEN02-007 | 0014_employee_edit_columns.py (migration), employees_router (router), EmployeeUpdateRequest (schema) (+11 more) | 47 named, e.g. TC-TEN02-002-J01, TC-TEN02-002-J02 | TC-TEN02-012-E02 | designed |
| 5 | Record correct and in the right state | end | - | FR-013.1, FR-013.2 | TEN-02 | TEN02-010 | - | 4 named, e.g. TC-TEN02-010-E01, TC-TEN02-010-P01 | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |

## W16 Invite colleagues and read the dashboard

Steps 5; home story US-TEN09-008; journey TC-TEN09-008-E03.

| Step | What happens | Type | Screen | FRD ID | Epic | Stories | LLD methods (sub-task cards) | Test cases | Workflow test | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | A new colleague needs access, or a new day starts | start | - | FR-006.2, FR-024.2 | - | - | - | - | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |
| 2 | Reads checks, refusals and response time | human | Tenant Dashboard | FR-024.2 | TEN-01 | TEN01-001, TEN01-002, TEN01-003, TEN01-004, TEN01-005, TEN01-007, TEN01-008, TEN01-009, TEN01-010, TEN01-011, TEN01-012, TEN01-013, TEN01-014, TEN01-015, TEN01-016, TEN01-017, TEN01-018 | GateNotFoundException (exception), GateDirectoryPort.list_gates (port), __init__.py (public door) (+34 more) | 123 named, e.g. TC-TEN01-001-J01, TC-TEN01-001-P01 | TC-TEN09-008-E03 | designed |
| 3 | Invites a colleague as Administrator or Viewer | human | Tenant Users and Roles | FR-006.2 | TEN-09 | TEN09-001, TEN09-002, TEN09-010, TEN09-011 | users_router: list_users, tenant_users_scope_dependency: require_user_reader, require_user_admin, UserListQuerySchema: check_limit, check_cursor (+36 more) | 53 named, e.g. TC-TEN09-001-J01, TC-TEN09-001-J02 | TC-TEN09-008-E03 | designed |
| 4 | Sends the invitation and records it | auto | - | FR-006.2 | TEN-09 | TEN09-002, TEN09-003, TEN09-004, TEN09-007, TEN09-011, TEN09-012 | users_router: invite_user ; same file as S1, user_action_limit_dependency: limit_user_actions for invite, resend, ..., InviteUserSchema: check_email, check_role (+27 more) | 61 named, e.g. TC-TEN09-002-J01, TC-TEN09-002-J02 | TC-TEN09-008-E03 | designed |
| 5 | Colleague can sign in | end | - | FR-006.2, FR-024.2 | TEN-09 | TEN09-008 | - | 7 named, e.g. TC-TEN09-008-E01, TC-TEN09-008-E02 | - | not applicable - start or end marker; the outcome it states is checked by the steps before it |

