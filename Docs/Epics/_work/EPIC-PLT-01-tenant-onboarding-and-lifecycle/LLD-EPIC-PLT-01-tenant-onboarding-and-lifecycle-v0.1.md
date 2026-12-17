# LLD EPIC-PLT-01 Tenant onboarding and lifecycle (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed.

## 1. Purpose, scope, status

**Purpose.** Design the back end, the front end and the tests for creating a tenant (screen PLT-05) and for listing, suspending, reactivating and offboarding tenants (screen PLT-04): FR-001.1 to FR-001.4 and FR-002.1 to FR-002.4.

| Item | Count or value |
|---|---|
| Stories | 14 (6 BE, 5 FE, 3 INT) |
| Contracts | 6, all owned here (C-PLT01-01 to 06); none reference-only |
| Screens | 2 screens, 8 HF states: PLT-04 (main, empty-list, suspend-dialog, offboard-confirmation) and PLT-05 (main, validation-errors, duplicate-short-code, tenant-created) |
| Slices | 9 (S1 to S9) |
| File rows / classes / sub-tasks | 107 file rows, 69 named classes or modules, 107 reserved sub-tasks (52 BE, 48 FE, 7 IN) |
| Sources and versions | Epic v0.1, stories v0.1 (5 Dec 2026), HLD v0.9 with Annexes C, D and G, secure coding baseline v0.1, project structure v0.2, HF pages of 5 Dec 2026 |
| Status | Draft for review. Pass 1 only: no pseudo-code files yet. |

**Scope.** In: the tenant record, create with limits and first administrator in one unit of work, invitation request and resend, the tenant list, the three status steps with reason, offboarding with typed code and all-or-nothing deletion through a port, the two screens, the test packs. Out: setting limits after creation (EPIC-PLT-02), the platform audit view (EPIC-PLT-04), the invitation link and its e-mail (EPIC-LGN-01), the deletion of templates and keys themselves (EPIC-API-07, EPIC-TEN-05), the suspended banner (EPIC-TEN-01), device-side refusal (EPIC-API-05), invoicing.

**Letters used in section 10.** J is kept for back-end unit tests (pytest); the skill names Jest, which this project does not use.

## 2. Approach in plain words

| Rule | How it shows here |
|---|---|
| Reuse first | Guards, tenant scope, idempotency helper, unit of work, audit writer, key cache, exception handler, `ConfirmWithReason` come from EPIC-SEC-01. The invitation link and mail come from EPIC-LGN-01. This epic writes the tenant record and the status rules. |
| Thin routers | `tenants_router.py` (skeleton exists) gets six routes, each a guard, a schema and one service call (B4). |
| Small classes | Services are split by job: `TenantListService`, `OnboardingService`, `InvitationService`, `LifecycleService`, `OffboardService`, `TenantStatusService`. No class passes 250 lines; no method passes 30. |
| One contract owner | Six contracts, six owners in stories 001 to 005; none is shared (section 7). |
| Never block | Deletion of templates and keys, the device-side refusal, the last-activity source and the first-administrator account are reached through named ports with stand-ins (section 8). |
| All or nothing | Create and offboard use one unit of work; a failure leaves nothing half-done. |
| Applied at once | Every status change clears the key cache after commit, so the device API refuses the next call. |

## 3. Reuse and change register

Names of EPIC-SEC-01 and EPIC-LGN-01 classes follow their epic section 9c; their LLDs are written in parallel, so method names of those classes are suggested and checked when the LLDs exist. Existing files were checked on disk (`source-code/`).

| Item | Layer | Exists now | Action | Owner epic | Note |
|---|---|---|---|---|---|
| `backend/apps/admin_api/routers/tenants/tenants_router.py` | domain (app) | Yes, skeleton with `router = APIRouter(prefix="/tenants")` | Extend | EPIC-PLT-01 | Six routes added; EPIC-PLT-02 adds its own file `limits_router.py`. |
| `backend/apps/admin_api/main.py` | app | Yes, `create_app` raises NotImplementedError | Extend | EPIC-PLT-01 first (or LGN-01) | Includes the router and the standard handler. |
| `backend/libs/tenants/__init__.py` | domain | Yes, empty `__all__` | Extend | EPIC-PLT-01 | Export services, `TenantStatusService`, ports, exceptions (B17). |
| `libs/tenants` folders services, repositories, models, errors, policies, ports, enums | domain | No (only `__init__.py`) | New | EPIC-PLT-01 | Names follow structure 4.3. |
| `platform_role_dependency.py` | platform guard (app) | No (`dependencies/` has `.gitkeep`) | New | EPIC-PLT-01 over RolePermissionPolicy (EPIC-SEC-01) | Reused by EPIC-PLT-02, PLT-03, PLT-04. May be renamed by the SEC-01 LLD. |
| RolePermissionPolicy, TenantScopeService, AuditService, IdempotencyGuard, UnitOfWork, KeyCacheService, ExceptionHandler, Logging filter | platform | No | Reuse | EPIC-SEC-01 | Never redesigned here. |
| `UserService.create_invited_user`, `CredentialLinkService`, `InvitationMailService` | domain (accounts) | No | Reuse | EPIC-LGN-01 | Reached through `FirstAdminPort`. |
| `backend/apps/admin_api/schemas/tenants/`, `presenters/tenants/`, `utils/` | app | No (folders have `.gitkeep` or are missing) | New | EPIC-PLT-01 | One schema per file (B8). |
| `backend/config/tenants.py` | config | No (`config/` has `.gitkeep`) | New | EPIC-PLT-01 | Settings read from the environment (B12). |
| Alembic revision `plt01_tenants` | migration | No (`versions/` has `.gitkeep`) | New | EPIC-PLT-01 | Additive to base revision 0001 of Annex C. |
| `libs/usage`, `libs/employees`, `libs/api_keys` | domain | Empty `__init__.py` | Reuse | EPIC-PLT-03, API-07, TEN-05 | Only through `TenantDataRemovalPort` and `LastActivityPort`. |
| Front end `features/tenants` (`index.ts`, empty folders) | feature | Yes, skeleton | Extend | EPIC-PLT-01 | First epic to add files to it. |
| `ui` Pill, Modal, Textarea, Toast, Select; `console` FilterBar, EmptyState | shared | No (`.gitkeep` only) | New (shared) | EPIC-PLT-01 | First needed here; later screens reuse. |
| `console/ConfirmWithReason` | shared | No | Reuse | EPIC-SEC-01 | Stand-in: a minimal version made here and handed over. |
| `PlatformShell`, `Card`, `Alert`, `Button`, `Input`, HF stylesheet port | shared | No | Reuse | EPIC-PLT-03, EPIC-LGN-01 | See 6.0. |
| `frontend/src/constants/addressMap.ts`, `frontend/src/lib/idempotency.ts` | shared | No | Extend / New | EPIC-LGN-01 makes the map; here adds two entries and the key helper | F18 keeps all addresses in one file. |

## 4. Architecture

```mermaid
flowchart LR
  subgraph Apps
    ADM[admin_api: tenants_router, platform_role_dependency, adapters]
  end
  subgraph Domain
    TEN[tenants: OnboardingService, InvitationService, LifecycleService, OffboardService, TenantStatusService]
    ACC[accounts: UserService, CredentialLinkService]
    API[api_keys, employees - removal]
    USG[usage - last activity]
  end
  subgraph Technical
    AUD[audit: AuditService]
    CAC[cache: KeyCacheService]
    DB[(PostgreSQL: tenants, tenant_limits, admin_users)]
  end
  ADM --> TEN
  ADM -. FirstAdminPort adapter .-> ACC
  ADM -. TenantDataRemovalPort adapter .-> API
  ADM -. LastActivityPort adapter .-> USG
  ADM -. KeyCacheAdapter .-> CAC
  TEN --> AUD
  TEN --> DB
```

Layer rule (B3): `tenants`, `accounts`, `api_keys`, `employees`, `usage` are domain peers and do not import each other; the app wires them through four ports. `tenants` does not import `access` or `cache`.

**Status diagrams** are in slices S1 (tenant status), S2 (invitation) and S8 (create page states). **Front-end folders** (feature `tenants`, route group `(platform)`):

```text
frontend/src/
  app/(platform)/tenants/tenantlist/page.tsx  createtenant/page.tsx
  features/tenants/
    components/ TenantListRoute TenantListPage TenantTable TenantRowActions TenantListBanners TenantStatusDialog
                ConfirmOffboardDialog CreateTenantRoute CreateTenantPage TenantCreatedResult
    hooks/      useTenants.ts useTenantStatusChange.ts useCreateTenant.ts useResendInvitation.ts tenants.keys.ts
    services/   tenants.service.ts
    schemas/    tenantSchema.ts statusReasonSchema.ts offboardConfirmSchema.ts
    types/      tenant.types.ts
    constants/  tenants.constants.ts
  components/ui/ Pill Modal Textarea Toast Select      components/console/ FilterBar EmptyState (ConfirmWithReason: EPIC-SEC-01)
  lib/idempotency.ts
```

## 5. Data

Tables are described in HLD v0.9 Appendix A and Annex C: `tenants`, `tenant_limits`, `admin_users`, `admin_audit_log`, `usage_monthly`, `face_templates`, `api_keys`. They are not repeated here. Changes by this epic (one additive Alembic revision):

| Change | Table | Why | Slice |
|---|---|---|---|
| Add `short_code` text not null, unique on lower-case value, never reused | tenants | Duplicate check without letter case; Offboarded codes stay taken (Suggested, point 15) | S1 |
| Add `display_no` (TEN-nnn from a sequence); the internal `tenant_id` stays non-guessable | tenants | {blue}Display number apart from the id (Suggested, point 3){/blue} | S1 |
| Add `delivery_type`, `primary_contact`, `offboarded_at`, `usage_retain_until`; make `region` nullable | tenants | On-premise has no region (P-D3); 12-month usage record (Suggested, P-D5) | S1 |
| Table `tenant_limits` is created or confirmed by base revision 0001 (Annex C) | tenant_limits | Rows are written at creation (FR-001.4) | S2 |
| The first administrator is a row of `admin_users` with status invited and no password | admin_users | Made through `FirstAdminPort` by EPIC-LGN-01 code | S2 |

**Read and write per story** (from the stories):

| Story | Layer | Tables and data touched (from the story) |
|---|---|---|
| US-PLT01-001 | BE | tenants: read (status, delivery type, display code); usage and check logs: read for last activity |
| US-PLT01-002 | BE | tenants: write (status Active); tenant_limits: write; admin_users: write (first administrator, invited); admin_audit_log: write |
| US-PLT01-003 | BE | auth_links (EPIC-LGN-01): one-time link; admin_audit_log: write |
| US-PLT01-004 | BE | tenants: status updated; admin_audit_log: write (who, when, reason, old and new status) |
| US-PLT01-005 | BE | face_templates, api_keys: deleted; tenants: status Offboarded; usage_monthly: kept for the agreed period; admin_audit_log: write; deletion_records: write (Phase 3 table; assumed interface) |
| US-PLT01-006 | BE | tenants: status; admin_audit_log: append-only entry per change or refusal; key cache: cleared |
| US-PLT01-007 | FE | No direct database access; the page works through C-PLT01-01 |
| US-PLT01-008 | FE | No direct database access; the dialog works through C-PLT01-03 and C-PLT01-04 |
| US-PLT01-009 | FE | No direct database access; the dialog works through C-PLT01-05 |
| US-PLT01-010 | FE | No direct database access; the page works through C-PLT01-02 |
| US-PLT01-011 | FE | No direct database access; the page shows the answer of C-PLT01-02 and calls C-PLT01-06 |
| US-PLT01-012 | INT | Test data only: tenants, api_keys, key cache, check log of a test tenant |
| US-PLT01-013 | INT | Test data only: tenants, admin_users of a test tenant |
| US-PLT01-014 | INT | Test data only; row-level security checked on every tenant table |

## 6. Slices

### 6.0 Foundation (thin, shared)

Every file row below has its test beside the code (`test_*.py`, `Name.test.tsx`, G7) under the same sub-task; those files are not listed again. The first four are not built by this epic.

| Foundation item | Owner | Used by slice | Stand-in until it exists |
|---|---|---|---|
| Session guard `session_dependency.py` | EPIC-LGN-01 over SessionAuthenticationService (EPIC-SEC-01) | S1 to S4 | Test fixture signing a fake platform session |
| Standard failure body, exception handler, AuditService, IdempotencyGuard, UnitOfWork, KeyCacheService, TenantScopeService | EPIC-SEC-01 | S1 to S4, S9 | In-memory fakes in `tests/` only |
| `UserService.create_invited_user`, `CredentialLinkService.create_invitation`, `InvitationMailService.send_link` | EPIC-LGN-01 | S2 | `FakeFirstAdmin` in tests; the port keeps the rest unchanged |
| Console shell `PlatformShell` (side menu, top bar, crumbs), breadcrumb 'Platform Overview / Tenant List and Status' | EPIC-PLT-03 | S5 to S8 | Minimal placeholder shell |
| Ported HF stylesheet `frontend/src/styles/hf-tokens.css`, `hf-ui.css` (blocks used here: card, field, input, select, btn, badge, alert, modal, scrim, toolbar, tbl, toasts) | EPIC-LGN-01 (first front-end epic) | S5 to S8 | Copy from `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/assets/` |
| `ui` Card, Alert, Button, Input; `lib/api-client.ts`; session store with the role | EPIC-LGN-01 | S5 to S8 | Plain markup with the HF classes |

### 6.1 Slice S1 - Tenant model and the tenant list (BE, story 001)

The first slice makes the tenant record and the guard, then the read-only list with search and a status filter. The router file already exists as a skeleton and is extended, never replaced.

| File (repo path under source-code/) | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/apps/admin_api/routers/tenants/tenants_router.py` | Extend (skeleton exists, no route yet) | tenants_router: list_tenants | US-PLT01-001 | C-PLT01-01 | ST-PLT01-001-BE-01 |
| `backend/apps/admin_api/dependencies/platform_role_dependency.py` | New (reuses libs/access) | platform_role_dependency: require_platform_read, require_super_admin (thin: calls RolePermissionPolicy.authorize (EPIC-SEC-01) and writes the refusal audit entry) | US-PLT01-001 | C-PLT01-01 | ST-PLT01-001-BE-02 |
| `backend/apps/admin_api/schemas/tenants/tenant_list_query_schema.py` | New | TenantListQuerySchema: validate_q, validate_status | US-PLT01-001 | C-PLT01-01 | ST-PLT01-001-BE-03 |
| `backend/apps/admin_api/schemas/tenants/tenant_list_response_schema.py` | New | TenantListItemSchema: model_validate | US-PLT01-001 | C-PLT01-01 | ST-PLT01-001-BE-04 |
| `backend/apps/admin_api/presenters/tenants/tenant_presenter.py` | New | TenantPresenter: present_list_item, present_created (no internal id, no hash; present_created is used by story 002) | US-PLT01-001 | C-PLT01-01 | ST-PLT01-001-BE-05 |
| `backend/libs/tenants/services/tenant_list_service.py` | New | TenantListService: list_tenants | US-PLT01-001 | C-PLT01-01 | ST-PLT01-001-BE-06 |
| `backend/libs/tenants/repositories/tenant/` | New (named in structure) | TenantRepository: list_page, get_by_id, get_by_short_code_ci, insert, update_status (contract.py, database.py, __init__.py; bound parameters only) | US-PLT01-001 | C-PLT01-01 | ST-PLT01-001-BE-07 |
| `backend/libs/tenants/models/tenant_model.py` | New (named in structure) | TenantModel | US-PLT01-001 | C-PLT01-01 | ST-PLT01-001-BE-08 |
| `backend/libs/tenants/enums/tenant_status_enum.py` | New | TenantStatus: ACTIVE, SUSPENDED, OFFBOARDED; DeliveryType: CLOUD_HOSTED, ON_PREMISE | US-PLT01-001 | C-PLT01-01 | ST-PLT01-001-BE-09 |
| `backend/libs/tenants/ports/last_activity_port.py` | New | LastActivityPort: last_activity_for (Protocol; adapter reads usage and logs) | US-PLT01-001 | C-PLT01-01 | ST-PLT01-001-BE-10 |
| `backend/apps/admin_api/utils/tenant_data_adapters_util.py` | New | LastActivityAdapter: last_activity_for; KeyCacheAdapter: clear_tenant; TenantDataRemovalAdapter: delete_all_for_tenant (adapters of the ports; the app may import several libs) | US-PLT01-001 | C-PLT01-01 | ST-PLT01-001-BE-11 |
| `backend/migrations/versions/{rev}_plt01_tenants.py` | New (Alembic, additive) | upgrade: tenants short_code (unique, lower-case index), display_no, delivery_type, primary_contact, offboarded_at, usage_retain_until; region nullable | US-PLT01-001 | C-PLT01-01 | ST-PLT01-001-BE-12 |
| `backend/tests/api/test_tenant_list_api.py` | New | test_list_all, test_search_plain_text, test_status_filter, test_bad_status_400, test_support_may_read, test_tenant_role_refused | US-PLT01-001 | C-PLT01-01 | ST-PLT01-001-BE-13 |

**Steps: TenantListService.list_tenants (US-PLT01-001)**

| Step | What happens | Depends on (Class.method) |
|---|---|---|
| 1 | Guard has checked a platform session; Super Administrator and View-only Support may read. | platform_role_dependency.require_platform_read |
| 2 | Check q (0 to 100 characters, plain text) and status (one of three); refuse naming the field (control step for AC-SEC-PLT-04-09). | TenantListQuerySchema.validate_q, TenantListQuerySchema.validate_status |
| 3 | Read one page with bound parameters: q matches name, display code and short code; the cursor is opaque. | TenantRepository.list_page |
| 4 | Join the last activity of each tenant; a missing value is shown as empty until the source exists. | LastActivityPort.last_activity_for |
| 5 | Shape each item; an Offboarded tenant carries `data_deleted`; internal values are left out. | TenantPresenter.present_list_item |

**Tenant status (the only three steps; see slice S3)**

```mermaid
stateDiagram-v2
    [*] --> Active: created (S2)
    Active --> Suspended: suspend with reason
    Suspended --> Active: reactivate with reason
    Active --> Offboarded: offboard with reason and code
    Suspended --> Offboarded: offboard with reason and code
    Offboarded --> [*]
```

### 6.2 Slice S2 - Create a tenant and send the first invitation (BE, stories 002 and 003)

One call creates the tenant, its starting limits and its first administrator together, or nothing. `tenants` and `accounts` are domain peers (B3), so the first administrator is made through `FirstAdminPort`; the adapter sits in the app. The invitation link and the e-mail belong to EPIC-LGN-01; this epic only asks for them and records whether they were sent.

| File (repo path under source-code/) | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/apps/admin_api/routers/tenants/tenants_router.py` | Extend | tenants_router: create_tenant | US-PLT01-002 | C-PLT01-02 | ST-PLT01-002-BE-01 |
| `backend/apps/admin_api/schemas/tenants/create_tenant_schema.py` | New | CreateTenantSchema: validate_short_code, validate_region_rule, validate_limits, validate_admin_email, validate_text | US-PLT01-002 | C-PLT01-02 | ST-PLT01-002-BE-02 |
| `backend/libs/tenants/services/onboarding_service.py` | New (named in structure) | OnboardingService: create_tenant, write_creation_audit | US-PLT01-002 | C-PLT01-02 | ST-PLT01-002-BE-03 |
| `backend/libs/tenants/models/tenant_limits_model.py` | New | TenantLimitsModel (EPIC-PLT-02 adds the version column) | US-PLT01-002 | C-PLT01-02 | ST-PLT01-002-BE-04 |
| `backend/libs/tenants/repositories/tenant_limits/` | New | TenantLimitsRepository: create (contract.py, database.py, __init__.py; EPIC-PLT-02 extends) | US-PLT01-002 | C-PLT01-02 | ST-PLT01-002-BE-05 |
| `backend/libs/tenants/ports/first_admin_port.py` | New | FirstAdminPort: create_first_admin, issue_invitation, cancel_open_invitations, invitation_state | US-PLT01-002 | C-PLT01-02 | ST-PLT01-002-BE-06 |
| `backend/apps/admin_api/utils/first_admin_adapter_util.py` | New | FirstAdminAdapter: create_first_admin, issue_invitation, cancel_open_invitations, invitation_state (calls UserService.create_invited_user and CredentialLinkService.create_invitation (EPIC-LGN-01)) | US-PLT01-002 | C-PLT01-02 | ST-PLT01-002-BE-07 |
| `backend/libs/tenants/errors/short_code_in_use_exception.py` | New | ShortCodeInUseException (409 names the other tenant) | US-PLT01-002 | C-PLT01-02 | ST-PLT01-002-BE-08 |
| `backend/config/tenants.py` | New (structure 2.3 names config/) | TenantSettings: reason_min, reason_max, short_code_max, usage_retention_months, region_values (usage_retention_months 12 is Suggested (P-D5, Q-016)) | US-PLT01-002 | C-PLT01-02 | ST-PLT01-002-BE-09 |
| `backend/libs/common/services/idempotency_service.py` | Reuse (EPIC-SEC-01) - call and test | IdempotencyGuard: run_once (Idempotency-Key header; same key returns the first result) | US-PLT01-002 | C-PLT01-02 | ST-PLT01-002-BE-10 |
| `backend/libs/database/services/unit_of_work_service.py` | Reuse (EPIC-SEC-01) - call and test | UnitOfWork: run (one commit or one rollback) | US-PLT01-002 | C-PLT01-02 | ST-PLT01-002-BE-11 |
| `backend/tests/api/test_create_tenant_api.py` | New | test_create_ok, test_validation_names_every_field, test_duplicate_short_code_409, test_double_send_one_tenant, test_two_same_code_race, test_rollback_when_first_admin_fails, test_view_only_refused, test_hostile_text_is_plain | US-PLT01-002 | C-PLT01-02 | ST-PLT01-002-BE-12 |
| `backend/libs/tenants/services/invitation_service.py` | New | InvitationService: send_first_admin_invitation, resend | US-PLT01-003 | C-PLT01-06 | ST-PLT01-003-BE-01 |
| `backend/apps/admin_api/routers/tenants/tenants_router.py` | Extend | tenants_router: resend_invitation | US-PLT01-003 | C-PLT01-06 | ST-PLT01-003-BE-02 |
| `backend/libs/tenants/errors/invitation_already_accepted_exception.py` | New | InvitationAlreadyAcceptedException (409 ALREADY_ACCEPTED (suggested)) | US-PLT01-003 | C-PLT01-06 | ST-PLT01-003-BE-03 |
| `backend/libs/accounts/services/credential_link_service.py` | Reuse (EPIC-LGN-01) - call and test | CredentialLinkService: create_invitation (one-time, unguessable, 7 days, newer cancels older; the Super Administrator never sees it) | US-PLT01-003 | C-PLT01-06 | ST-PLT01-003-BE-04 |
| `backend/libs/accounts/services/invitation_mail_service.py` | Reuse (EPIC-LGN-01) - call and test | InvitationMailService: send_link (goes only to the address on the account, through the shared outside-call client) | US-PLT01-003 | C-PLT01-06 | ST-PLT01-003-BE-05 |
| `backend/tests/api/test_invitation_api.py` | New | test_invitation_sent_flag, test_not_sent_still_201, test_resend_cancels_old_link, test_resend_after_accept_409, test_mail_down_clear_result | US-PLT01-003 | C-PLT01-06 | ST-PLT01-003-BE-06 |

**Steps: OnboardingService.create_tenant (US-PLT01-002)**

| Step | What happens | Depends on (Class.method) |
|---|---|---|
| 1 | Guard: Super Administrator only; any other caller is refused and logged (control step for AC-SEC-PLT-05-01). | platform_role_dependency.require_super_admin |
| 2 | Look up the Idempotency-Key; a seen key returns the first result (control step for AC-SEC-PLT-05-04). | IdempotencyGuard.run_once |
| 3 | Validate every field and return all wrong fields together; region required for cloud-hosted and absent for on-premise; strip line breaks from the e-mail (control steps for AC-SEC-PLT-05-02, 05-03). | CreateTenantSchema.validate_short_code, CreateTenantSchema.validate_region_rule, CreateTenantSchema.validate_limits, CreateTenantSchema.validate_admin_email, CreateTenantSchema.validate_text |
| 4 | Check the short code case-insensitively against every tenant, Offboarded ones included; the unique index closes the race of two calls at once (control step for AC-SEC-PLT-05-04). | TenantRepository.get_by_short_code_ci, ShortCodeInUseException |
| 5 | In one unit of work: insert the tenant (Active) and its limits, create the first administrator without a password, store the key; any failure undoes all (control step for AC-SEC-PLT-05-05). | UnitOfWork.run, TenantRepository.insert, TenantLimitsRepository.create, FirstAdminPort.create_first_admin |
| 6 | After the commit ask for the invitation; a mail failure does not undo the tenant, `invitation_sent` is false. | InvitationService.send_first_admin_invitation |
| 7 | Write the audit entry: who, when, tenant, delivery type, starting limits, invitation result (control step for AC-SEC-PLT-05-10). Answer 201 with the presenter shape. | OnboardingService.write_creation_audit, AuditService.record_event, TenantPresenter.present_created |

**Steps: InvitationService.send_first_admin_invitation and resend (US-PLT01-003)**

| Step | What happens | Depends on (Class.method) |
|---|---|---|
| 1 | Ask the account side to cancel open links and make one new one-time link for the first administrator (control step for AC-SEC-PLT-05-06). | FirstAdminPort.cancel_open_invitations, FirstAdminPort.issue_invitation, CredentialLinkService.create_invitation |
| 2 | The mail goes to the address held on the account, line breaks removed, through the shared sender with a time limit and a limited number of growing retries (control step for AC-SEC-PLT-05-08). | InvitationMailService.send_link |
| 3 | Record `invitation_sent`; on failure answer with a clear result without internal detail. | InvitationService.send_first_admin_invitation |
| 4 | Resend: refuse with ALREADY_ACCEPTED when the password was already set. | FirstAdminPort.invitation_state, InvitationAlreadyAcceptedException |

**Create tenant (key flow)**

```mermaid
sequenceDiagram
    participant UI as CreateTenantPage
    participant R as tenants_router
    participant O as OnboardingService
    participant U as UnitOfWork
    participant F as FirstAdminPort
    participant I as InvitationService
    UI->>R: POST tenants (Idempotency-Key)
    R->>O: create_tenant
    O->>U: run
    U->>U: insert tenant, limits
    U->>F: create_first_admin (no password)
    U-->>O: commit or rollback
    O->>I: send_first_admin_invitation
    I-->>O: invitation_sent true or false
    O-->>R: identifier, invitation_sent, 7 days
    R-->>UI: 201 or 400, 403, 409, 503
```

**Invitation of the first administrator**

```mermaid
stateDiagram-v2
    [*] --> Created: tenant created
    Created --> Sent: mail accepted
    Created --> NotSent: mail failed
    NotSent --> Sent: Send again (old link cancelled)
    Sent --> Used: password set (EPIC-LGN-01)
    Sent --> Cancelled: newer link made
    Sent --> Expired: 7 days
```

### 6.3 Slice S3 - Suspend, reactivate and the lifecycle rules (BE, stories 004 and 006)

One rule service holds the three allowed steps, treats a repeat as the first call, clears the key cache and writes the record. Suspend and reactivate are thin calls on top of it.

| File (repo path under source-code/) | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/libs/tenants/policies/tenant_status_policy.py` | New | TenantStatusPolicy: is_allowed, allowed_steps, writes_allowed (three steps as data; follows Status tables and transition checks (EPIC-SEC-01)) | US-PLT01-006 | - | ST-PLT01-006-BE-01 |
| `backend/libs/tenants/services/lifecycle_service.py` | New (named in structure) | LifecycleService: apply_step, load_tenant, write_status_audit | US-PLT01-006 | - | ST-PLT01-006-BE-02 |
| `backend/libs/tenants/services/tenant_status_service.py` | New | TenantStatusService: status_of, require_serving, require_writable (the one reader of status for the key check and the write routes) | US-PLT01-006 | - | ST-PLT01-006-BE-03 |
| `backend/libs/tenants/ports/tenant_status_port.py` | New | TenantStatusPort: status_of, require_serving (Protocol for EPIC-SEC-01 and EPIC-API-05) | US-PLT01-006 | - | ST-PLT01-006-BE-04 |
| `backend/libs/tenants/errors/invalid_status_change_exception.py` | New | InvalidStatusChangeException (409 INVALID_STATUS_CHANGE (suggested)) | US-PLT01-006 | - | ST-PLT01-006-BE-05 |
| `backend/libs/tenants/errors/tenant_not_found_exception.py` | New | TenantNotFoundException | US-PLT01-006 | - | ST-PLT01-006-BE-06 |
| `backend/libs/tenants/errors/tenant_suspended_exception.py` | New | TenantSuspendedException (code TENANT_SUSPENDED (Annex D.5)) | US-PLT01-006 | - | ST-PLT01-006-BE-07 |
| `backend/apps/admin_api/main.py` | Extend (skeleton) | main: create_app (include tenants router, register standard exception handler) (reuses ExceptionHandler.handle (EPIC-SEC-01): no stack, query or path in a failure body) | US-PLT01-006 | - | ST-PLT01-006-BE-08 |
| `backend/libs/cache/services/key_cache_service.py` | Reuse (EPIC-SEC-01, EPIC-API-05) - call and test | KeyCacheService: invalidate_tenant (called through KeyCacheAdapter.clear_tenant) | US-PLT01-006 | - | ST-PLT01-006-BE-09 |
| `backend/libs/audit/services/audit_service.py` | Reuse (EPIC-SEC-01) - call and test | AuditService: record_event | US-PLT01-006 | - | ST-PLT01-006-BE-10 |
| `backend/tests/api/test_lifecycle_rules_api.py` | New | test_every_pair_of_steps, test_repeat_is_one_change, test_unknown_tenant_404, test_failure_body_has_no_stack, test_refusal_is_audited | US-PLT01-006 | - | ST-PLT01-006-BE-11 |
| `backend/apps/admin_api/routers/tenants/tenants_router.py` | Extend | tenants_router: suspend_tenant, reactivate_tenant | US-PLT01-004 | C-PLT01-03, C-PLT01-04 | ST-PLT01-004-BE-01 |
| `backend/apps/admin_api/schemas/tenants/lifecycle_reason_schema.py` | New | LifecycleReasonSchema: validate_reason (5 to 500 characters, plain text) | US-PLT01-004 | C-PLT01-03, C-PLT01-04 | ST-PLT01-004-BE-02 |
| `backend/tests/api/test_suspend_reactivate_api.py` | New | test_suspend_ok, test_reactivate_ok, test_empty_reason_400, test_already_suspended_409, test_view_only_refused, test_double_click_one_record | US-PLT01-004 | C-PLT01-03, C-PLT01-04 | ST-PLT01-004-BE-03 |

**Steps: LifecycleService.apply_step (US-PLT01-004, 006)**

| Step | What happens | Depends on (Class.method) |
|---|---|---|
| 1 | Look up the Idempotency-Key; a seen key returns the first result (control step for AC-SEC-PLT-04-03). | IdempotencyGuard.run_once |
| 2 | Load the tenant; an unknown identifier is NotFound and no status changes (control step for AC-SEC-PLT-04-11). | LifecycleService.load_tenant, TenantNotFoundException |
| 3 | Check the step against the table; refuse every other step, an Offboarded tenant included, and write a refusal record (control step for AC-SEC-PLT-04-02). | TenantStatusPolicy.is_allowed, InvalidStatusChangeException |
| 4 | Validate the reason (5 to 500, plain text) before any change (control step for AC-SEC-PLT-04-08). | LifecycleReasonSchema.validate_reason |
| 5 | In one unit of work change the status and write the entry with who, what, when, tenant, old and new status, reason and result (control step for AC-SEC-PLT-04-10). | UnitOfWork.run, TenantRepository.update_status, LifecycleService.write_status_audit |
| 6 | After the commit clear the key cache for every key of the tenant; calls with any key are refused from the next request (control step for AC-SEC-PLT-04-06). | KeyCacheAdapter.clear_tenant, KeyCacheService.invalidate_tenant |
| 7 | Every failure becomes the standard failure body, never a stack, query or path (control step for AC-SEC-PLT-04-12). | ExceptionHandler.handle |

**Steps: TenantStatusService.require_serving (used by the key check and by write routes, TBD-PLT01-08, 09)**

| Step | What happens | Depends on (Class.method) |
|---|---|---|
| 1 | The key check (EPIC-SEC-01, API-05) or a tenant write route asks with the tenant from the credential. | ApiKeyAuthenticationService.authenticate |
| 2 | Read the status; Active is served; Suspended is read-only; Offboarded is refused. | TenantStatusService.status_of, TenantStatusPolicy.writes_allowed |
| 3 | A refusal raises TenantSuspendedException (code TENANT_SUSPENDED). | TenantStatusService.require_serving, TenantStatusService.require_writable |

### 6.4 Slice S4 - Offboard (BE, story 005)

Irreversible, so all or nothing. The deletion of templates and keys belongs to other epics; this epic calls one port and rolls everything back if it fails.

| File (repo path under source-code/) | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/apps/admin_api/routers/tenants/tenants_router.py` | Extend | tenants_router: offboard_tenant | US-PLT01-005 | C-PLT01-05 | ST-PLT01-005-BE-01 |
| `backend/apps/admin_api/schemas/tenants/offboard_request_schema.py` | New | OffboardRequestSchema: validate_reason, validate_confirm_code (confirm_code compared with the tenant code on the server) | US-PLT01-005 | C-PLT01-05 | ST-PLT01-005-BE-02 |
| `backend/libs/tenants/services/offboard_service.py` | New | OffboardService: offboard, keep_usage_record (split from LifecycleService to stay under 250 lines) | US-PLT01-005 | C-PLT01-05 | ST-PLT01-005-BE-03 |
| `backend/libs/tenants/ports/tenant_data_removal_port.py` | New | TenantDataRemovalPort: delete_all_for_tenant (all or nothing inside the caller's unit of work) | US-PLT01-005 | C-PLT01-05 | ST-PLT01-005-BE-04 |
| `backend/libs/tenants/errors/deletion_failed_exception.py` | New | DeletionFailedException | US-PLT01-005 | C-PLT01-05 | ST-PLT01-005-BE-05 |
| `backend/libs/employees/services/` | Reuse (EPIC-API-07, EPIC-TEN-05) - not yet built; stand-in below | FaceTemplateRemoval: delete_for_tenant; ApiKeyRemoval: delete_for_tenant (behind TenantDataRemovalAdapter.delete_all_for_tenant) | US-PLT01-005 | C-PLT01-05 | ST-PLT01-005-BE-06 |
| `backend/tests/api/test_offboard_api.py` | New | test_offboard_ok, test_wrong_code_nothing_deleted, test_no_reason_400, test_forced_failure_rolls_back, test_twice_one_run, test_offboarded_refused_again, test_usage_retained | US-PLT01-005 | C-PLT01-05 | ST-PLT01-005-BE-07 |

**Steps: OffboardService.offboard (US-PLT01-005)**

| Step | What happens | Depends on (Class.method) |
|---|---|---|
| 1 | Role, identifier format, Idempotency-Key (as in apply_step). | platform_role_dependency.require_super_admin, IdempotencyGuard.run_once |
| 2 | Reason present and confirm_code equal to the tenant's code, checked on the server whatever the screen did (control step for AC-SEC-PLT-04-04). | OffboardRequestSchema.validate_reason, OffboardRequestSchema.validate_confirm_code |
| 3 | The step must be allowed (Active or Suspended to Offboarded). | TenantStatusPolicy.is_allowed |
| 4 | In one unit of work: delete templates, delete keys, set status Offboarded with `offboarded_at`, set `usage_retain_until` (12 months, Suggested), write the audit entry; any failure undoes every earlier deletion (control step for AC-SEC-PLT-04-05). | UnitOfWork.run, TenantDataRemovalPort.delete_all_for_tenant, OffboardService.keep_usage_record, LifecycleService.write_status_audit |
| 5 | After the commit clear the key cache; templates and keys no longer exist for any role (control step for AC-SEC-PLT-04-07). | KeyCacheAdapter.clear_tenant |

**Offboard (key flow, all or nothing)**

```mermaid
sequenceDiagram
    participant UI as ConfirmOffboardDialog
    participant R as tenants_router
    participant S as OffboardService
    participant U as UnitOfWork
    participant P as TenantDataRemovalPort
    UI->>R: POST offboard (reason, confirm_code, key)
    R->>S: offboard
    S->>S: check reason and code
    S->>U: run
    U->>P: delete_all_for_tenant
    P-->>U: ok or DeletionFailedException
    U->>U: status Offboarded, usage kept, audit entry
    U-->>S: commit or rollback everything
    S-->>R: 200 Offboarded or standard error, status unchanged
```

### 6.5 Slice S5 - Screen PLT-04 Tenant List and Status: the list (FE, story 007)

HF page `HF-PLT-04-tenant-list-and-status.html`, states `main` and `empty-list`. Blocks and the component that draws each: page-head and crumbs - PlatformShell (EPIC-PLT-03); toolbar (search and select) - FilterBar; table-wrap and tbl - TenantTable; badge b-success, b-warning, b-neutral - Pill; row actions (btn sm) - TenantRowActions; alert warning 'A suspended tenant' - TenantListBanners; empty card - EmptyState.

| File (repo path under source-code/) | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `frontend/src/app/(platform)/tenants/tenantlist/page.tsx` | New (named in structure 2.2) | page: default export renders TenantListRoute | US-PLT01-007 | C-PLT01-01 | ST-PLT01-007-FE-01 |
| `frontend/src/constants/addressMap.ts` | Extend (file made by the first front-end epic, EPIC-LGN-01) | ROUTES: tenantList, createTenant | US-PLT01-007 | - | ST-PLT01-007-FE-02 |
| `frontend/src/features/tenants/components/TenantListRoute/TenantListRoute.tsx` | New | TenantListRoute: render | US-PLT01-007 | C-PLT01-01 | ST-PLT01-007-FE-03 |
| `frontend/src/features/tenants/components/TenantListPage/TenantListPage.tsx` | New (named in structure 4.3) | TenantListPage: render, onSearch, onFilter, onClear | US-PLT01-007 | C-PLT01-01 | ST-PLT01-007-FE-04 |
| `frontend/src/features/tenants/components/TenantTable/TenantTable.tsx` | New | TenantTable: render, renderCell (text is escaped; no raw HTML) | US-PLT01-007 | C-PLT01-01 | ST-PLT01-007-FE-05 |
| `frontend/src/features/tenants/components/TenantRowActions/TenantRowActions.tsx` | New | TenantRowActions: render, canAct (hidden for View-only Support; the server refuses anyway) | US-PLT01-007 | C-PLT01-03, C-PLT01-04, C-PLT01-05 | ST-PLT01-007-FE-06 |
| `frontend/src/features/tenants/components/TenantListBanners/TenantListBanners.tsx` | New | TenantListBanners: renderSuspendedNote, renderReadOnlyNote, renderError | US-PLT01-007 | - | ST-PLT01-007-FE-07 |
| `frontend/src/components/ui/Pill/Pill.tsx` | New (shared ui, first needed here) | Pill: render | US-PLT01-007 | - | ST-PLT01-007-FE-08 |
| `frontend/src/components/console/FilterBar/FilterBar.tsx` | New (shared console piece) | FilterBar: render, onChange | US-PLT01-007 | - | ST-PLT01-007-FE-09 |
| `frontend/src/components/console/EmptyState/EmptyState.tsx` | New (shared console piece) | EmptyState: render | US-PLT01-007 | - | ST-PLT01-007-FE-10 |
| `frontend/src/features/tenants/hooks/useTenants.ts` | New | useTenants: query | US-PLT01-007 | C-PLT01-01 | ST-PLT01-007-FE-11 |
| `frontend/src/features/tenants/hooks/tenants.keys.ts` | New | tenantKeys: list, detail | US-PLT01-007 | - | ST-PLT01-007-FE-12 |
| `frontend/src/features/tenants/services/tenants.service.ts` | New | tenantsService: listTenants | US-PLT01-007 | C-PLT01-01 | ST-PLT01-007-FE-13 |
| `frontend/src/features/tenants/types/tenant.types.ts` | New | TenantListItem, TenantStatus | US-PLT01-007 | - | ST-PLT01-007-FE-14 |
| `frontend/src/features/tenants/constants/tenants.constants.ts` | New | TENANT_TEXT: HF wording (titles, hints, empty state, read-only note) | US-PLT01-007 | - | ST-PLT01-007-FE-15 |
| `frontend/tests/e2e/tenant-list.spec.ts` | New | list, search, filter, empty state, view-only | US-PLT01-007 | C-PLT01-01 | ST-PLT01-007-FE-16 |
| `frontend/tests/ux/tenant-list.ux.spec.ts` | New | UX-PLT-04-main, UX-PLT-04-empty-list | US-PLT01-007 | - | ST-PLT01-007-FE-17 |

### 6.6 Slice S6 - PLT-04 suspend and reactivate dialog (FE, story 008)

HF state `suspend-dialog` (the Reactivate dialog has no separate picture and uses the same frame). Blocks: scrim and modal - Modal; modal-head and modal-foot - TenantStatusDialog; reason field - Textarea; confirm button - Button; toast - Toast.

| File (repo path under source-code/) | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `frontend/src/features/tenants/components/TenantStatusDialog/TenantStatusDialog.tsx` | New | TenantStatusDialog: render, onConfirm (wraps ConfirmWithReason with the HF wording; Confirm disabled while the call runs) | US-PLT01-008 | C-PLT01-03, C-PLT01-04 | ST-PLT01-008-FE-01 |
| `frontend/src/components/console/ConfirmWithReason/ConfirmWithReason.tsx` | Reuse (EPIC-SEC-01) - stand-in below | ConfirmWithReason: render (if not yet built, a minimal version is made here and handed to SEC-01) | US-PLT01-008 | - | ST-PLT01-008-FE-02 |
| `frontend/src/components/ui/Modal/Modal.tsx` | New (shared ui, first needed here) | Modal: render | US-PLT01-008 | - | ST-PLT01-008-FE-03 |
| `frontend/src/components/ui/Textarea/Textarea.tsx` | New (shared ui) | Textarea: render | US-PLT01-008 | - | ST-PLT01-008-FE-04 |
| `frontend/src/components/ui/Toast/Toast.tsx` | New (shared ui) | Toast: show | US-PLT01-008 | - | ST-PLT01-008-FE-05 |
| `frontend/src/features/tenants/schemas/statusReasonSchema.ts` | New | statusReasonSchema: parse | US-PLT01-008 | C-PLT01-03, C-PLT01-04 | ST-PLT01-008-FE-06 |
| `frontend/src/features/tenants/hooks/useTenantStatusChange.ts` | New | useTenantStatusChange: suspend, reactivate | US-PLT01-008 | C-PLT01-03, C-PLT01-04 | ST-PLT01-008-FE-07 |
| `frontend/src/lib/idempotency.ts` | New (shared lib) | newIdempotencyKey (a fresh key per confirmation) | US-PLT01-008 | - | ST-PLT01-008-FE-08 |
| `frontend/src/features/tenants/services/tenants.service.ts` | Extend (same file) | tenantsService: suspendTenant, reactivateTenant | US-PLT01-008 | C-PLT01-03, C-PLT01-04 | ST-PLT01-008-FE-09 |
| `frontend/tests/e2e/tenant-suspend.spec.ts` | New | suspend, reactivate, empty reason, double click, 409 reload | US-PLT01-008 | C-PLT01-03, C-PLT01-04 | ST-PLT01-008-FE-10 |
| `frontend/tests/ux/tenant-suspend.ux.spec.ts` | New | UX-PLT-04-suspend-dialog | US-PLT01-008 | - | ST-PLT01-008-FE-11 |

### 6.7 Slice S7 - PLT-04 offboard confirmation (FE, story 009)

HF state `offboard-confirmation`. The dialog says it cannot be undone, asks for the reason and the typed tenant code; the button stays off until both are right, and the server checks again.

| File (repo path under source-code/) | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `frontend/src/features/tenants/components/ConfirmOffboardDialog/ConfirmOffboardDialog.tsx` | New (named in structure) | ConfirmOffboardDialog: render, canConfirm, onConfirm | US-PLT01-009 | C-PLT01-05 | ST-PLT01-009-FE-01 |
| `frontend/src/features/tenants/schemas/offboardConfirmSchema.ts` | New | offboardConfirmSchema: parse | US-PLT01-009 | C-PLT01-05 | ST-PLT01-009-FE-02 |
| `frontend/src/features/tenants/hooks/useTenantStatusChange.ts` | Extend (same file) | useTenantStatusChange: offboard | US-PLT01-009 | C-PLT01-05 | ST-PLT01-009-FE-03 |
| `frontend/src/features/tenants/services/tenants.service.ts` | Extend (same file) | tenantsService: offboardTenant | US-PLT01-009 | C-PLT01-05 | ST-PLT01-009-FE-04 |
| `frontend/tests/e2e/tenant-offboard.spec.ts` | New | code mismatch keeps button off, cancel deletes nothing, success shows Data deleted, failure shows standard error | US-PLT01-009 | C-PLT01-05 | ST-PLT01-009-FE-05 |
| `frontend/tests/ux/tenant-offboard.ux.spec.ts` | New | UX-PLT-04-offboard-confirmation | US-PLT01-009 | - | ST-PLT01-009-FE-06 |

### 6.8 Slice S8 - Screen PLT-05 Create Tenant and the result page (FE, stories 010 and 011)

HF page `HF-PLT-05-create-tenant.html`, states `main`, `validation-errors`, `duplicate-short-code`, `tenant-created`. Blocks: card with card-head and card-body (one per section: Company, Delivery, Starting limits, First administrator) - FormSection inside CreateTenantPage; field, input, select, help, err - Input and Select with field messages; alert danger - the two error banners; alert success and the step list (dot done, dot cur) - TenantCreatedResult.

| File (repo path under source-code/) | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `frontend/src/app/(platform)/tenants/createtenant/page.tsx` | New (named in structure 2.2) | page: default export renders CreateTenantRoute | US-PLT01-010 | C-PLT01-02 | ST-PLT01-010-FE-01 |
| `frontend/src/features/tenants/components/CreateTenantRoute/CreateTenantRoute.tsx` | New | CreateTenantRoute: render | US-PLT01-010 | C-PLT01-02 | ST-PLT01-010-FE-02 |
| `frontend/src/features/tenants/components/CreateTenantPage/CreateTenantPage.tsx` | New | CreateTenantPage: render, onSubmit, onCancel (form states only; the result moves to TenantCreatedResult) | US-PLT01-010 | C-PLT01-02 | ST-PLT01-010-FE-03 |
| `frontend/src/features/tenants/schemas/tenantSchema.ts` | New | tenantSchema: parse | US-PLT01-010 | C-PLT01-02 | ST-PLT01-010-FE-04 |
| `frontend/src/features/tenants/hooks/useCreateTenant.ts` | New | useCreateTenant: mutate (one request per submit; fresh Idempotency-Key) | US-PLT01-010 | C-PLT01-02 | ST-PLT01-010-FE-05 |
| `frontend/src/components/ui/Select/Select.tsx` | New (shared ui) | Select: render | US-PLT01-010 | - | ST-PLT01-010-FE-06 |
| `frontend/src/features/tenants/services/tenants.service.ts` | Extend (same file) | tenantsService: createTenant | US-PLT01-010 | C-PLT01-02 | ST-PLT01-010-FE-07 |
| `frontend/tests/e2e/tenant-create.spec.ts` | New | valid create, validation errors, duplicate code, on-premise disables region, view-only has no form | US-PLT01-010 | C-PLT01-02 | ST-PLT01-010-FE-08 |
| `frontend/tests/ux/tenant-create.ux.spec.ts` | New | UX-PLT-05-main, UX-PLT-05-validation-errors, UX-PLT-05-duplicate-short-code | US-PLT01-010 | - | ST-PLT01-010-FE-09 |
| `frontend/src/features/tenants/components/TenantCreatedResult/TenantCreatedResult.tsx` | New | TenantCreatedResult: render, renderNotSent (HF tenant-created; the not-sent state is not drawn (Suggested)) | US-PLT01-011 | C-PLT01-02, C-PLT01-06 | ST-PLT01-011-FE-01 |
| `frontend/src/features/tenants/hooks/useResendInvitation.ts` | New | useResendInvitation: mutate | US-PLT01-011 | C-PLT01-06 | ST-PLT01-011-FE-02 |
| `frontend/src/features/tenants/services/tenants.service.ts` | Extend (same file) | tenantsService: resendInvitation | US-PLT01-011 | C-PLT01-06 | ST-PLT01-011-FE-03 |
| `frontend/tests/e2e/tenant-created.spec.ts` | New | result page, review limits, back to list, send again | US-PLT01-011 | C-PLT01-06 | ST-PLT01-011-FE-04 |
| `frontend/tests/ux/tenant-created.ux.spec.ts` | New | UX-PLT-05-tenant-created (and the not-sent variant) | US-PLT01-011 | - | ST-PLT01-011-FE-05 |

**Steps: Front-end handling of the HF states (stories 007 to 011)**

| Step | What happens | Depends on (Class.method) |
|---|---|---|
| 1 | List: load with `useTenants`; typing or choosing a status reloads; no match shows 'No tenants found' with Clear filter; a View-only Support user sees no action button. | useTenants.query, TenantListPage.onSearch, TenantRowActions.canAct, EmptyState.render |
| 2 | Suspend or Reactivate: open the dialog, reason required, send once with a fresh key; show the new status and a toast. | TenantStatusDialog.onConfirm, useTenantStatusChange.suspend, newIdempotencyKey |
| 3 | Offboard: button stays off until the reason is given and the typed code equals the code shown; the server checks again. | ConfirmOffboardDialog.canConfirm, offboardConfirmSchema.parse |
| 4 | Create: check with `tenantSchema`; on 400 mark each field with the server message; on 409 show the other tenant; on 201 show the result page. | tenantSchema.parse, CreateTenantPage.onSubmit, TenantCreatedResult.render |
| 5 | If `invitation_sent` is false show 'not sent' and Send again. | TenantCreatedResult.renderNotSent, useResendInvitation.mutate |

**Page states of PLT-05**

```mermaid
stateDiagram-v2
    [*] --> Form
    Form --> Submitting: Create tenant
    Submitting --> ValidationErrors: 400
    Submitting --> DuplicateCode: 409
    Submitting --> Result: 201
    ValidationErrors --> Form: corrected
    DuplicateCode --> Form: other code
    Result --> ResultNotSent: invitation_sent false
    ResultNotSent --> Result: Send again ok
```

### 6.9 Slice S9 - End to end and test packs (INT, stories 012, 013, 014)

No product code. The chain runs on stand-ins for EPIC-API-05, EPIC-API-07, EPIC-TEN-05, EPIC-TEN-01 until they exist, and repeats on the real parts. The packs carry no build hours.

| File (repo path under source-code/) | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/tests/api/tenant_chain_fakes.py` | New | FakeKeyCheck, FakeTemplateStore, FakeKeyStore (stand-ins; TENANT_SUSPENDED read from one place) | US-PLT01-012 | - | ST-PLT01-012-IN-01 |
| `backend/tests/api/test_suspended_calls_api.py` | New | test_suspend_refuses_every_key_incl_cached, test_reactivate_allows, test_offboard_refuses_and_removes, test_cache_not_cleared_fails | US-PLT01-012 | - | ST-PLT01-012-IN-02 |
| `frontend/tests/e2e/tenant-lifecycle-chain.spec.ts` | New | create, accept invitation, suspend, banner and read-only, reactivate | US-PLT01-013 | - | ST-PLT01-013-IN-01 |
| `backend/tests/api/test_suspended_writes_api.py` | New | test_suspended_tenant_writes_refused_on_existing_routes | US-PLT01-013 | - | ST-PLT01-013-IN-02 |
| `backend/libs/access/services/tenant_scope_service.py` | Reuse (EPIC-SEC-01) - call and test | TenantScopeService: resolve_tenant (tenant from the credential only) | US-PLT01-014 | - | ST-PLT01-014-IN-01 |
| `backend/tests/security/test_tenant_boundary_create.py` | New | test_b_cannot_reach_a_by_path, test_body_tenant_ignored, test_attempt_logged, test_tenant_id_gives_no_access | US-PLT01-014 | - | ST-PLT01-014-IN-02 |
| `backend/tests/security/test_tenant_controls.py` | New | one test per AC-SEC-PLT-04-nn and AC-SEC-PLT-05-nn (see section 10) | US-PLT01-014 | - | ST-PLT01-014-IN-03 |

## 7. Contract ownership

Contract tables are in the stories and are not repeated. Each contract has one owner; reference-only contracts are marked.

| Contract | Method and path | Owner story | Used by | Owner epic |
|---|---|---|---|---|
| C-PLT01-01 | GET /admin/v1/tenants | US-PLT01-001 | US-PLT01-007 | EPIC-PLT-01 (owned here) |
| C-PLT01-02 | POST /admin/v1/tenants | US-PLT01-002 | US-PLT01-010, 011 | EPIC-PLT-01 (owned here) |
| C-PLT01-03 | POST /admin/v1/tenants/{tenant_id}/suspend | US-PLT01-004 | US-PLT01-008 | EPIC-PLT-01 (owned here) |
| C-PLT01-04 | POST /admin/v1/tenants/{tenant_id}/reactivate | US-PLT01-004 | US-PLT01-008 | EPIC-PLT-01 (owned here) |
| C-PLT01-05 | POST /admin/v1/tenants/{tenant_id}/offboard | US-PLT01-005 | US-PLT01-009 | EPIC-PLT-01 (owned here) |
| C-PLT01-06 | POST /admin/v1/tenants/{tenant_id}/invitation/resend (path suggested) | US-PLT01-003 | US-PLT01-011 | EPIC-PLT-01 (owned here) |

Reference-only items: the device-side reply TENANT_SUSPENDED (Annex D.5) is owned by EPIC-API-05 (no C- id yet); the stand-in is `FakeKeyCheck`. The Limits row action opens a screen owned by EPIC-PLT-02. The invitation link routes are owned by EPIC-LGN-01 (C-LGN01-06 and following); this epic only calls them through `FirstAdminPort`.

## 7a. Security controls (OWASP control table)

The secure coding baseline. Codes are an internal tag; this is not a compliance claim. Reuse rows name the platform class and EPIC-SEC-01 (or the owner epic) as its source.

| Code | Control (plain words) | Story or contract | Class.method | Sub-task | Epic criterion | Reuse or new |
|---|---|---|---|---|---|---|
| A01 | Only a Platform Super Administrator may create, suspend, reactivate or offboard; any other caller is refused on the server and the refusal is written to the audit log | US-PLT01-002, 004, 005 | platform_role_dependency.require_super_admin | ST-PLT01-001-BE-02 | AC-SEC-PLT-05-01 | New - thin guard over RolePermissionPolicy (EPIC-SEC-01) |
| A01 | The same guard on suspend and reactivate; hiding the buttons is not the control | US-PLT01-004 | platform_role_dependency.require_super_admin | ST-PLT01-001-BE-02 | AC-SEC-PLT-04-01 | New - same guard, see the row above |
| A01 | A suspended or offboarded tenant's keys are refused from the next request, including a cached key, because the cache is cleared on every status change | US-PLT01-006 | KeyCacheAdapter.clear_tenant | ST-PLT01-001-BE-11 | AC-SEC-PLT-04-06 | New adapter over KeyCacheService (EPIC-SEC-01, EPIC-API-05) |
| A01 | An unknown tenant identifier gives the standard not-found and changes nothing | US-PLT01-006 | LifecycleService.load_tenant | ST-PLT01-006-BE-02 | AC-SEC-PLT-04-11 | New |
| A01 | A user of tenant B cannot read or change anything of tenant A by path, body or changed identifier; the attempt is logged; the tenant comes from the credential only | US-PLT01-014 | TenantScopeService.resolve_tenant | ST-PLT01-014-IN-01 | AC-SEC-PLT-05-09 | Reuse TenantScopeService (EPIC-SEC-01) |
| A01 | Knowing a tenant identifier gives no access; a key or a signed-in user of that tenant is still needed | US-PLT01-014 | TenantScopeService.resolve_tenant | ST-PLT01-014-IN-01 | AC-SEC-PLT-05-11 | Reuse TenantScopeService (EPIC-SEC-01) |
| A02 | The first administrator's name and e-mail are shown only on the platform pages, masked or left out of logs, and the invitation holds no password | US-PLT01-002, 011 | TenantPresenter.present_created | ST-PLT01-001-BE-05 | AC-SEC-PLT-05-07 | New - masking by Logging filter (EPIC-SEC-01) |
| A02 | The page shows the administrator's e-mail as text only on the result page and holds no password, link or secret | US-PLT01-011 | TenantCreatedResult.render | ST-PLT01-011-FE-01 | AC-SEC-PLT-05-07 | New |
| A02 | The Super Administrator never sees the invitation link; the account side keeps only its hash | US-PLT01-003 | FirstAdminAdapter.issue_invitation | ST-PLT01-002-BE-07 | AC-SEC-PLT-05-06 | New adapter over CredentialLinkService (EPIC-LGN-01) |
| A02 | After offboarding the face templates and API keys no longer exist; no role can read them | US-PLT01-005 | TenantDataRemovalAdapter.delete_all_for_tenant | ST-PLT01-001-BE-11 | AC-SEC-PLT-04-07 | New adapter over the removal of EPIC-API-07 and EPIC-TEN-05 |
| A03 | Search text and status are checked; search text is plain text and bound as a parameter | US-PLT01-001 | TenantListQuerySchema.validate_q | ST-PLT01-001-BE-03 | AC-SEC-PLT-04-09 | New - follows Request schemas (EPIC-SEC-01) |
| A03 | The search box sends plain text and the table shows tenant names as text | US-PLT01-007 | TenantTable.renderCell | ST-PLT01-007-FE-05 | AC-SEC-PLT-04-08 | New |
| A03 | Every field of create tenant is checked for type, length, format and range; all wrong fields are named; nothing is saved | US-PLT01-002 | CreateTenantSchema.validate_short_code | ST-PLT01-002-BE-02 | AC-SEC-PLT-05-02 | New - follows Request schemas (EPIC-SEC-01) |
| A03 | Hostile strings are kept as plain text and no query is altered | US-PLT01-002 | TenantRepository.insert | ST-PLT01-001-BE-07 | AC-SEC-PLT-05-03 | New - parameterised repository (EPIC-SEC-01 pattern) |
| A03 | The form checks the same rules before sending and shows the server's field messages | US-PLT01-010 | tenantSchema.parse | ST-PLT01-010-FE-04 | AC-SEC-PLT-05-02 | New |
| A03 | Hostile text typed in the form is sent as plain text and shown as text in the list, the result page and the invitation | US-PLT01-010 | CreateTenantPage.onSubmit | ST-PLT01-010-FE-03 | AC-SEC-PLT-05-03 | New |
| A03 | A reason with markup, quotes or a very long text is refused when empty or over-long and is shown only as text | US-PLT01-006 | LifecycleReasonSchema.validate_reason | ST-PLT01-004-BE-02 | AC-SEC-PLT-04-08 | New - follows Request schemas (EPIC-SEC-01) |
| A03 | Line breaks are removed from the administrator e-mail before it is used in a header, subject or log line | US-PLT01-003 | CreateTenantSchema.validate_admin_email | ST-PLT01-002-BE-02 | AC-SEC-PLT-05-08 | New |
| A04 | A repeated create, suspend or offboard has no second effect: one tenant, one status change, one record, one deletion run | US-PLT01-002, 006 | IdempotencyGuard.run_once | ST-PLT01-002-BE-10 | AC-SEC-PLT-05-04 | Reuse IdempotencyGuard (EPIC-SEC-01) |
| A04 | Two creates with the same short code arrive together and only one succeeds, because of a unique case-insensitive index | US-PLT01-002 | TenantRepository.get_by_short_code_ci | ST-PLT01-001-BE-07 | AC-SEC-PLT-05-04 | New |
| A04 | Tenant, limits and first administrator are saved in one unit of work; a failed step leaves nothing behind | US-PLT01-002 | OnboardingService.create_tenant | ST-PLT01-002-BE-03 | AC-SEC-PLT-05-05 | New - uses UnitOfWork (EPIC-SEC-01) |
| A04 | Only the three allowed status steps are possible; an Offboarded tenant cannot be changed | US-PLT01-006 | TenantStatusPolicy.is_allowed | ST-PLT01-006-BE-01 | AC-SEC-PLT-04-02 | New - follows Status tables and transition checks (EPIC-SEC-01) |
| A04 | A suspend or offboard sent twice is one change and one record; the dialog also sends one request | US-PLT01-006, 008 | IdempotencyGuard.run_once | ST-PLT01-002-BE-10 | AC-SEC-PLT-04-03 | Reuse IdempotencyGuard (EPIC-SEC-01) |
| A04 | The suspend dialog disables Confirm while the call runs | US-PLT01-008 | TenantStatusDialog.onConfirm | ST-PLT01-008-FE-01 | AC-SEC-PLT-04-03 | New |
| A04 | Offboarding needs a reason and the typed tenant code, checked on the server | US-PLT01-005 | OffboardRequestSchema.validate_confirm_code | ST-PLT01-005-BE-02 | AC-SEC-PLT-04-04 | New |
| A04 | The dialog keeps the confirm button off until reason and code are right | US-PLT01-009 | ConfirmOffboardDialog.canConfirm | ST-PLT01-009-FE-01 | AC-SEC-PLT-04-04 | New |
| A04 | A failed deletion undoes every earlier deletion of the action and leaves the status unchanged | US-PLT01-005 | OffboardService.offboard | ST-PLT01-005-BE-03 | AC-SEC-PLT-04-05 | New - uses UnitOfWork (EPIC-SEC-01) |
| A04 | The dialog shows the standard error and no Data deleted mark when a step fails | US-PLT01-009 | ConfirmOffboardDialog.onConfirm | ST-PLT01-009-FE-01 | AC-SEC-PLT-04-05 | New |
| A05 | Every failure is the standard failure body without stack, query or path | US-PLT01-006 | ExceptionHandler.handle | ST-PLT01-006-BE-08 | AC-SEC-PLT-04-12 | Reuse ExceptionHandler (EPIC-SEC-01) |
| A05 | A slow or failing mail service ends in a clear result without internal detail | US-PLT01-003 | InvitationService.send_first_admin_invitation | ST-PLT01-003-BE-01 | AC-SEC-PLT-05-08 | New |
| A06 | N/A | - | N/A | - | - | No library is added by this epic; dependency audit and lock files are EPIC-SEC-01 (AC-SEC-PLT-31 to 33) |
| A07 | The invitation link is one-time, cannot be guessed, expires after 7 days, works for the invited account only, and a newer link cancels the older one | US-PLT01-003 | CredentialLinkService.create_invitation | ST-PLT01-003-BE-04 | AC-SEC-PLT-05-06 | Reuse CredentialLinkService (EPIC-LGN-01) |
| A08 | N/A | - | N/A | - | - | No file, update or outside data enters; the append-only audit chain is EPIC-SEC-01 (AC-SEC-PLT-45) and deletion records are Phase 3 |
| A09 | Creation is recorded with who, when, tenant, delivery type, starting limits and invitation result | US-PLT01-002 | OnboardingService.write_creation_audit | ST-PLT01-002-BE-03 | AC-SEC-PLT-05-10 | New - writes through AuditService (EPIC-SEC-01) |
| A09 | Every status change or refusal is recorded with who, what, when, tenant, old and new status, reason and result; the entry cannot be changed unseen | US-PLT01-006 | LifecycleService.write_status_audit | ST-PLT01-006-BE-02 | AC-SEC-PLT-04-10 | New - writes through AuditService (EPIC-SEC-01) |
| A10 | The invitation e-mail goes only to the address held on the account, with a time limit and a limited number of retries | US-PLT01-003 | InvitationMailService.send_link | ST-PLT01-003-BE-05 | AC-SEC-PLT-05-08 | Reuse InvitationMailService (EPIC-LGN-01) over the outside-call client (EPIC-SEC-01) |

Wording note: every row is a control of the secure coding baseline built into the code. Controls built ahead of a change request keep the CR-baseline mark of the epic.

## 8. Integration and Dependencies

### 8.1 What this epic needs from others

| Needs | From | Status | Where used | How reached (port) | Stand-in until it exists |
|---|---|---|---|---|---|
| Platform guards, tenant scope, audit writer, idempotency, unit of work, key cache, standard error body | EPIC-SEC-01, EPIC-LGN-01 | INTERNAL-CONFIRMED | S1 to S4 | Direct reuse through each library door | Fakes in tests; no product stand-in |
| First administrator account and invitation (US-LGN01-007, 012) | EPIC-LGN-01 | INTERNAL-CONFIRMED | S2 | `FirstAdminPort` (create_first_admin, issue_invitation, cancel_open_invitations, invitation_state) | `FakeFirstAdmin` in tests |
| Device API refuses a suspended or offboarded tenant (TBD-PLT01-08) | EPIC-API-05 | INTERNAL-TBD-Future | S3, S9 | `TenantStatusPort.require_serving` and `TenantSuspendedException` (TENANT_SUSPENDED) | `FakeKeyCheck` in `tenant_chain_fakes.py` |
| Delete all templates and keys of a tenant, all or nothing (TBD-PLT01-01) | EPIC-API-07, EPIC-TEN-05 | INTERNAL-TBD-Future | S4 | `TenantDataRemovalPort.delete_all_for_tenant` | `FakeTemplateStore`, `FakeKeyStore`; production profile refuses offboard until wired |
| Status check on every tenant write route, suspended banner (TBD-PLT01-09) | EPIC-SEC-01, EPIC-TEN-01 | INTERNAL-TBD-Future | S3, S9 | `TenantStatusService.require_writable` via `TenantStatusPort` | Check on the tenant routes that exist; test `test_suspended_writes_api.py` |
| Last activity of a tenant (TBD-PLT01-20) | EPIC-PLT-03, logs | INTERNAL-CONFIRMED | S1 | `LastActivityPort.last_activity_for` | Returns empty; the table shows a dash |
| Usage record kept after offboarding | EPIC-PLT-03 | INTERNAL-CONFIRMED | S4 | `tenants.usage_retain_until` column read by the usage owner | None needed |
| E-mail service INT-04 (invitation) | EPIC-LGN-01 mail sender, EPIC-SEC-01 outside-call client | EXTERNAL-CONFIRMED | S2 | `InvitationMailService.send_link` | Mail trap in tests; on-premise relay not contracted (HLD 7.8) |
| Idempotency on create tenant (TBD-PLT01-18) | EPIC-SEC-01 helper; Annex D | INTERNAL-TBD-Future | S2 | `IdempotencyGuard.run_once` | Header is required by this epic; Annex D to be updated |

### 8.2 What other epics need from this one

| Epic | Needs | Provided by |
|---|---|---|
| EPIC-PLT-02 | The tenant, its limits record, the guard and the Limits row action | `TenantRepository`, `TenantLimitsRepository.create`, `platform_role_dependency`, route `ROUTES.tenantLimitsFor` |
| EPIC-SEC-01, EPIC-API-05 | Tenant status for the key check and for write routes | `TenantStatusService.status_of`, `require_serving`, `require_writable`; `TenantStatusPort` |
| EPIC-TEN-01 | Suspended status to show the banner | `TenantStatusService.status_of` |
| EPIC-PLT-03 | Tenant list data, status, offboarded date for the usage report | `tenants` columns and `TenantRepository` |
| EPIC-PLT-04 | Lifecycle entries in the platform audit record | Entries from `LifecycleService.write_status_audit` |
| EPIC-LGN-01 | Who is the first administrator and when to send the invitation | `FirstAdminPort` calls |

### 8.3 Risks

| Risk | Effect | Handling in this design |
|---|---|---|
| Offboarding rule not settled (Q-016, P-D5, Annex G.6) | Data deleted too early or kept too long | Retention months and deletion scope are settings and a port; decide before build (TBD-PLT01-01, 02) |
| Irreversible deletion by a wrong click | Customer data lost | Reason, typed code checked on the server, all-or-nothing, audit entry, Idempotency-Key |
| Suspension applies late because of the key cache | A suspended tenant keeps making checks | Cache cleared after every status change; test `test_cache_not_cleared_fails` |
| Effort of shared controls may exceed the estimate (baseline G-1) | Change request | Criteria tagged CR-baseline stay marked |

### 8.4 References to open decisions (TBD) and what the design does meanwhile

| Reference | Decision pending | Design meanwhile |
|---|---|---|
| TBD-PLT01-01 | Retention and what is deleted at offboarding; delete-all call of other epics | `TenantDataRemovalPort`; `usage_retention_months` = 12 setting |
| TBD-PLT01-02 | Fate of employee records, logs, sites, tenant users, sessions | Only templates and keys are deleted; tenant users' access ends because the tenant is not served |
| TBD-PLT01-03 | TEN-nnn display number against internal id | `display_no` column; internal id non-guessable |
| TBD-PLT01-04 | Meaning of an on-premise entry | Record only; no region; decide with EPIC-API-08 |
| TBD-PLT01-05 | Form of primary contact | One text field, as the HF page |
| TBD-PLT01-07 | Defaults and range of starting limits | Range from `TenantSettings`; default 600 |
| TBD-PLT01-08 | 'At once' and the device reply | Cache cleared on every change; TENANT_SUSPENDED through `TenantStatusPort` |
| TBD-PLT01-09 | Write refusal for a suspended tenant's administrators | `TenantStatusService.require_writable` |
| TBD-PLT01-11 | Reason length | 5 to 500 in `TenantSettings` |
| TBD-PLT01-12 | Allowed status steps | Three steps in `TenantStatusPolicy` |
| TBD-PLT01-13 | 'No tenants yet' state | `EmptyState` with two wordings; second one Suggested |
| TBD-PLT01-16 | Duplicate first administrator e-mail | Refused by `FirstAdminPort`; unit of work undoes the tenant |
| TBD-PLT01-17 | Tests of FR-001.3 sit in other epics | Pack 014 here; cross-tests in EPIC-SEC-01 and API-08 |
| TBD-PLT01-18 | Idempotency-Key on create tenant | Required header; Annex D to change |
| TBD-PLT01-20 | Meaning of Last activity | Time of the last check or sign-in; empty until the source exists |

## 9. Build order

By dependency, not by story number. Sprint allocation comes at sprint planning.

| Step | What | Needs first |
|---|---|---|
| 1 | Migration `plt01_tenants`; enums, `TenantModel`, `TenantRepository`, `TenantLimitsModel`, `TenantLimitsRepository` | Base revision 0001; EPIC-SEC-01 repository pattern |
| 2 | `platform_role_dependency`, schemas, presenter, S1 list route (001) | Step 1; EPIC-LGN-01 session guard; RolePermissionPolicy |
| 3 | `TenantStatusPolicy`, `LifecycleService`, `TenantStatusService`, errors, `main.create_app` (006) | Step 2; AuditService, IdempotencyGuard, UnitOfWork, KeyCacheService |
| 4 | S3 suspend and reactivate routes (004) | Step 3 |
| 5 | S2 create tenant and invitation (002, 003) | Step 3; `FirstAdminPort` adapter over EPIC-LGN-01 classes (or `FakeFirstAdmin`) |
| 6 | S4 offboard (005) | Steps 3 and 4; `TenantDataRemovalPort` adapter (or `FakeTemplateStore`) |
| 7 | S5 to S8 screens (007 to 011): shared ui first, then list, dialogs, create form and result | Steps 2 to 6 for the routes; shell, HF port, `ConfirmWithReason` |
| 8 | S9 chain tests and packs (012 to 014) | Steps 1 to 7; repeat on the real EPIC-API-05, API-07, TEN-05, TEN-01 when they exist |

## 10. Test plan summary

The stories carry no separate test-plan field. Counts are taken from the stories' acceptance criteria and from the file tables of section 6; the formula is in the table.

| Type | Tool | How counted | Count | Result folder |
|---|---|---|---|---|
| J | pytest unit (J = back-end unit tests; the letter is kept from the skill, which names Jest) | one test per new or extended method in the file tables (min. 1 each) | 133 | beside the code, test_*.py (G7) |
| P | pytest API (httpx against the app) | one test per functional criterion of a BE story | 20 | backend/tests/api |
| C | contract test against the committed OpenAPI | one per contract this epic owns (reference-only: none here) | 6 | backend/tests/api, docs/openapi |
| S | security (pytest, tests/security) | one per distinct AC-SEC criterion served by a BE or INT story; rows of the OWASP table | 23 | backend/tests/security |
| S-FE | security in the browser (Playwright) | one per AC-SEC criterion row of an FE story | 8 | frontend/tests/e2e |
| V | Vitest unit (front end) | one per new component, hook, schema or service file | 27 | beside the code, Name.test.tsx |
| E | Playwright journey | one per FE story | 5 | frontend/tests/e2e |
| UX | UX state test per HF screen state | one per screen state of stories.json (screens list) | 8 | frontend/tests/ux (+ tests/visual against the HF page) |
| WF/IT | workflow or integration journey | one per INT story (the test packs count here too) | 3 | backend/tests/api, tests/security, tests/load, frontend/tests/e2e |
| O, N, F | dedicated OWASP, negative-case and performance suites | named in the skill; not written yet | 0 | - |

**Security tests by criterion (S).** One test per row of section 7a; pack file(s): `backend/tests/security/test_tenant_controls.py` (sub-task ST-PLT01-014-IN-03) and `test_tenant_boundary_create.py` (ST-PLT01-014-IN-02).

| Criterion | Stories | Test name |
|---|---|---|
| AC-SEC-PLT-04-01 | US-PLT01-004 | test_ac_sec_plt_04_01 |
| AC-SEC-PLT-04-02 | US-PLT01-006 | test_ac_sec_plt_04_02 |
| AC-SEC-PLT-04-03 | US-PLT01-006, US-PLT01-008 | test_ac_sec_plt_04_03 |
| AC-SEC-PLT-04-04 | US-PLT01-005, US-PLT01-009 | test_ac_sec_plt_04_04 |
| AC-SEC-PLT-04-05 | US-PLT01-005, US-PLT01-009 | test_ac_sec_plt_04_05 |
| AC-SEC-PLT-04-06 | US-PLT01-006, US-PLT01-012 | test_ac_sec_plt_04_06 |
| AC-SEC-PLT-04-07 | US-PLT01-005, US-PLT01-012 | test_ac_sec_plt_04_07 |
| AC-SEC-PLT-04-08 | US-PLT01-006, US-PLT01-007 | test_ac_sec_plt_04_08 |
| AC-SEC-PLT-04-09 | US-PLT01-001, US-PLT01-007 | test_ac_sec_plt_04_09 |
| AC-SEC-PLT-04-10 | US-PLT01-006 | test_ac_sec_plt_04_10 |
| AC-SEC-PLT-04-11 | US-PLT01-006 | test_ac_sec_plt_04_11 |
| AC-SEC-PLT-04-12 | US-PLT01-006 | test_ac_sec_plt_04_12 |
| AC-SEC-PLT-05-01 | US-PLT01-002 | test_ac_sec_plt_05_01 |
| AC-SEC-PLT-05-02 | US-PLT01-002, US-PLT01-010 | test_ac_sec_plt_05_02 |
| AC-SEC-PLT-05-03 | US-PLT01-002, US-PLT01-010 | test_ac_sec_plt_05_03 |
| AC-SEC-PLT-05-04 | US-PLT01-002 | test_ac_sec_plt_05_04 |
| AC-SEC-PLT-05-05 | US-PLT01-002 | test_ac_sec_plt_05_05 |
| AC-SEC-PLT-05-06 | US-PLT01-003 | test_ac_sec_plt_05_06 |
| AC-SEC-PLT-05-07 | US-PLT01-002, US-PLT01-011 | test_ac_sec_plt_05_07 |
| AC-SEC-PLT-05-08 | US-PLT01-003 | test_ac_sec_plt_05_08 |
| AC-SEC-PLT-05-09 | US-PLT01-014 | test_ac_sec_plt_05_09 |
| AC-SEC-PLT-05-10 | US-PLT01-002 | test_ac_sec_plt_05_10 |
| AC-SEC-PLT-05-11 | US-PLT01-014 | test_ac_sec_plt_05_11 |

**UX tests (one per screen state).** UX-PLT-04-main, UX-PLT-04-empty-list, UX-PLT-04-suspend-dialog, UX-PLT-04-offboard-confirmation, UX-PLT-05-main, UX-PLT-05-validation-errors, UX-PLT-05-duplicate-short-code, UX-PLT-05-tenant-created, plus the View-only variants of the two main states.

**Journeys.** IT-PLT01-01 suspended and offboarded calls refused (US-PLT01-012); IT-PLT01-02 suspended administrators read but cannot change, first administrator completes the invitation (US-PLT01-013, with EPIC-LGN-01 WF journeys); IT-PLT01-03 tenant separation (US-PLT01-014). The forced-failure rollback tests of create and offboard sit in the API tests of stories 002 and 005.

## 11. Open points

From Appendix B of the epic (suggested answers in blue) and the design questions met while writing this LLD.

| # | Point (epic Appendix B) | Suggested answer |
|---|---|---|
| 1 | Retention after offboarding differs (FR-002.3, P-D5, HLD 19.8, Annex G.6) | {blue}Decide one rule; the build uses `usage_retention_months` = 12 as a setting{/blue} |
| 2 | What happens to employee records, logs, sites, tenant users and sessions at offboarding | {blue}List every data class; end tenant users' access at once{/blue} |
| 3 | Tenant identifier TEN-nnn against a non-guessable id | {blue}TEN-nnn is a display number; the internal id is separate{/blue} |
| 4 | On-premise tenant in a cloud console | {blue}Decide with EPIC-API-08 and FR-040; the record only until then{/blue} |
| 5 | Primary contact: one field, form open; Q-013 | {blue}Contact = name and e-mail, separate from the first administrator{/blue} |
| 6 | Region: one region in Phase 1 | {blue}Keep P-D3; answer Q-011{/blue} |
| 7 | Starting limits: no default or range | {blue}Default 600; range as in EPIC-PLT-02 (setting){/blue} |
| 8 | 'At once' against the 60-second key cache | {blue}Clear the cache on every status change (built){/blue} |
| 9 | Suspended tenant's administrators read only: write refusal on every tenant write route | {blue}`TenantStatusService.require_writable` called by SEC-01 for every write route; banner in EPIC-TEN-01{/blue} |
| 10 | No screen reads the lifecycle record | {blue}Decide with EPIC-PLT-04 (FR-005.4){/blue} |
| 11 | Reason length | {blue}Required, 5 to 500 characters (built as settings){/blue} |
| 12 | Allowed status steps | {blue}The three steps of AC-SEC-PLT-04-02{/blue} |
| 13 | Empty-list state when no tenant exists | {blue}Show 'No tenants yet' with Create tenant{/blue} |
| 14 | View-only Support role missing in HLD 11 and Annex D | {blue}Add the role and its read-only scope{/blue} |
| 15 | Short code rules | {blue}Case-insensitive and never reused (built){/blue} |
| 16 | Invitation not sent; first administrator e-mail already used on another tenant | {blue}Show 'not sent' with Send again; e-mail unique per tenant as in Annex C{/blue} |
| 17 | FR-001.3 has no screen; tests belong to EPIC-SEC-01 and EPIC-API-08 | {blue}Keep as the effect of creation; cross-test in the other two epics (pack 014){/blue} |
| 18 | Idempotency-Key on create tenant is not in Annex D | {blue}Add create tenant to Annex D{/blue} |
| 19 | Bulk actions and export of the list | {blue}Out of Phase 1 unless ABC asks{/blue} |
| 20 | Meaning of Last activity | {blue}Time of the last check or sign-in of the tenant{/blue} |
| 21 | Id format AC-SEC-PLT-04-nn and 05-nn next to AC-SEC-PLT-04 | {blue}Confirm four blocks; the checker script needs a one-line change to accept them{/blue} |
| 22 | Baseline gaps G-1 and G-2 | {blue}Project owner decides as in the baseline{/blue} |
| 23 | TLS 1.3 (FR-029.2) against TLS 1.2 or higher (HLD) | {blue}Align the documents{/blue} |

**Design questions found while writing this LLD**

| # | Question | Suggested answer |
|---|---|---|
| D1 | Epic names `lifecycle_schema.py` and a single `tenants_router` file; B8 asks one schema per file | {blue}Two schema files (`lifecycle_reason_schema.py`, `offboard_request_schema.py`); one router file with six routes{/blue} |
| D2 | `tenants` cannot import `accounts`, `api_keys`, `employees`, `usage`, `cache` (domain peers and lower layer, B3) | {blue}Four ports in `libs/tenants/ports` with adapters in `apps/admin_api/utils`; confirm{/blue} |
| D3 | Offboarding while EPIC-API-07 and TEN-05 do not exist: the stand-in must never claim data was deleted | {blue}Production profile refuses offboard until the real adapter is wired; test profile uses fakes. Confirm{/blue} |
| D4 | Who builds `platform_role_dependency.py`, `session_dependency.py` and the shared ui pieces (SEC-01, LGN-01 and PLT-01 all name them) | {blue}Build order decides: LGN-01 makes the session guard, HF port and basic ui; PLT-01 makes the platform role guard and the pieces named in 6.0; adjust when the SEC-01 LLD exists{/blue} |
| D5 | The first administrator is created inside the tenant unit of work but the invitation is sent after commit | {blue}Keep: a mail failure must not undo the tenant; `invitation_sent` false and Send again cover it{/blue} |
| D6 | `TenantStatusService` is the one reader of status for the key check and the write routes | {blue}Export it from `libs/tenants`; EPIC-SEC-01 and API-05 call it; confirm names with their LLDs{/blue} |

## 12. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the epic LLD, pass 1 (no pseudo-code) | Deepmindz |
| change record R129 | 17 Dec 2026 | State change of a tenant: the written reason is 10 to 500 characters (was 3 to 300) with the characters left shown; the offboard confirmation names the short code and says when the typed text does not match (FR-002.4). | Deepmindz |

**Decision register (5 Dec 2026).** The cross-epic decisions DR-01 to DR-22 in `docs/foundation/DECISIONS-LLD-v0.1.md` bind the sub-tasks and the next version of this LLD (v0.2). Where this document differs from the register (migration numbers, owners of shared classes, routes, table columns, names), the register applies.
