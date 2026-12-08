# LLD EPIC-TEN-06 Match strictness and policy

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Text in {blue}blue{/blue} is Suggested by Deepmindz for ABC to confirm; black is stated in the FRD, HLD or a workflow, or agreed.

## 1. Purpose, scope, status

This is the low-level design of EPIC-TEN-06: the one screen TEN-13 Match Strictness and Policy of the Tenant Admin console (IA 02, wireframe WF-13, workflow W11) and the server work behind it. The tenant administrator reads and changes four numbers for the whole tenant: match strictness, minimum face size, largest head angle and live-person pass mark, inside a range set by the platform administrator. Every change is recorded. The check pipeline reads the saved values on every check (FR-009.1 to FR-009.4).

| Item | Count or value |
|---|---|
| User stories | 14 (8 front end, 4 back end, 2 integration/test pack) |
| Contracts | 5: 2 public routes (C-TEN06-01, C-TEN06-02), 3 internal (C-TEN06-03 to 05); all owned here, none reference-only |
| Screens | 1 (TEN-13) with 4 states: main, saved, value-outside-allowed-range, viewer (read-only notice) |
| Slices | 4 (A open and read, B save and refuse, C checks read saved values, D security test pack) over one thin foundation (6.0) |
| Files in the slice tables | 53 |
| Classes and components named | 40 |
| Reserved sub-task IDs | 53 |
| Acceptance criteria | 12 functional (AC-TEN-13-01 to 12) and 11 security (AC-SEC-TEN-13-01 to 11) |
| Sources and versions | EPIC-TEN-06 epic v0.1; stories v0.1; HLD v0.9 (and Annexes C, D, G v0.1); security baseline v0.1 (`SECURITY-BASELINE-v0.1.md`); project structure v0.2; high-fidelity page `HF-TEN-13-match-strictness-and-policy.html`; skill create-epic-lld v1.4 |
| Status | Draft v0.1, pass 1 (LLD only; pseudo-code files come after acceptance) |

**Test letters.** J means a unit test: pytest for the back end, Vitest for the front end (the letter is kept from the skill). P is an API test (pytest), E is end-to-end (Playwright), C is a contract check, S is a security test.

**Platform security LLD.** The LLD of EPIC-SEC-01 is written in parallel. Platform classes are cited here by the names of its epic section 9c; a method name marked {blue}(suggested name){/blue} is fixed by that LLD, not here.

## 2. Approach in plain words

- **Reuse first.** The back end and front end are skeletons: the router `policy_router.py`, the library door `libs/policy/__init__.py` and the feature door `features/policy/index.ts` exist and are extended. Everything else is new. The guards, tenant filter, audit writer, standard failure body and repeat-protection helper are platform classes (EPIC-SEC-01); this epic names them and builds no second copy.
- **Thin router, small classes.** `policy_router.py` has two routes and one service call each. Rules sit in `PolicyService`, `PlatformLimitsPolicy` and `PolicyChangeService`; each stays under 250 lines and each method under 30.
- **The server is the control.** The browser checks the same limits as a convenience; the server takes the tenant from the session, applies the range current at the moment of saving and refuses a Viewer or a platform user.
- **One value for the whole tenant** (decision T-D5). The table is `site_policies`; the tenant value is held as one tenant-level row. {blue}Suggested: a tenant-level row in the same table, so a per-group value can be added later without a new table (Appendix B point 2).{/blue}
- **One owner per contract.** C-TEN06-01 to 05 are owned here. The range source (EPIC-PLT-02) and the group list (EPIC-TEN-04) are reached through named ports with stand-ins, so this epic never blocks on them.
- **Assume, never block.** Where the range, units or role rules are open (Appendix B points 1, 3, 4, 5), the design uses the stand-in and the open point is listed in section 11.

## 3. Reuse and change register

Action words: keep (exists, unchanged), extend (exists as skeleton, add), new, reuse (platform class of EPIC-SEC-01), add to platform (a method the platform LLD should hold).

| Item | Exists today? | Platform or domain | Action | Why |
|---|---|---|---|---|
| `backend/apps/admin_api/routers/workspace/policy_router.py` | Yes, skeleton with `APIRouter(prefix="/policy")` | Domain (M002) | Extend | Add `get_policy` and `put_policy`; no database import (rule B4) |
| `backend/apps/admin_api/main.py` | Yes, `create_app` raises NotImplementedError | Platform | Extend | One line to mount the router |
| `backend/libs/policy/__init__.py` | Yes, empty `__all__` | Domain | Extend | Public door (rule B17) |
| `backend/libs/policy/` services, repositories, models, policies, errors, ports | No (only `__init__.py`) | Domain | New | Section 6 |
| `backend/libs/audit/` | Yes, empty door | Platform (EPIC-SEC-01) | Reuse | `AuditService.record` writes the change record; not built here |
| `backend/libs/access/` guards, `TenantScopeService`, `RolePermissionPolicy` | Only a skeleton door | Platform (EPIC-SEC-01) | Reuse | Tenant from session; Tenant Admin may save, Viewer may not, platform users refused |
| `AuditService.latest_for_target` {blue}(suggested name){/blue} | No | Platform | Add to platform (or avoided, section 11 D2) | Needed to show `last_change` (C-TEN06-01) |
| Repeat-protection and unit-of-work helpers | No | Platform (EPIC-SEC-01) | Reuse | One save and one record per Idempotency-Key; both rolled back on failure |
| `BaseApiException` and the exception handler | No | Platform (EPIC-SEC-01) | Reuse | One standard failure body |
| `backend/config/policy.py` | No (`config/` has `.gitkeep`) | Domain | New | Defaults, fallback ranges, cache seconds |
| `source-code/.env.example` | Yes | Platform | Extend | Add the POLICY_ setting names |
| `backend/migrations/versions/0003_workspace_policy.py` | No (`versions/` has `.gitkeep`) | Domain | New | Table `site_policies`; shared revision with EPIC-TEN-04 if it comes first |
| `backend/libs/cache/` | Yes, empty door | Platform | Reuse | Redis access for `PolicyCacheService` |
| `backend/tests/security/`, `tests/api/` | Yes (`.gitkeep`) | Platform | Keep folders, new files | Section 6 slice C and D |
| `frontend/src/features/policy/` (folders and `index.ts`) | Yes, folders with `.gitkeep`; `index.ts` is `export {}` | Domain | Extend | Components, hooks, services, schemas, types, utils |
| `frontend/src/app/(tenant)/policy/matchpolicy/page.tsx` | No (`app/` has `.gitkeep`) | Domain | New | Route only (rule F1) |
| `frontend/src/constants/addressMap.ts` | No | Platform (shared) | New or extend | First epic that needs it builds it |
| `TenantShell`, `Button`, `Input`, `Select`, `Alert`, `lib/api-client.ts`, session store | No | Platform (shared) | Assumed, built by the shell and sign-in epics | Section 6.0 and 8 |
| `features/auth` session (`useSession`) | Folder yes, empty | Platform (EPIC-LGN-01) | Reuse | Role for the Viewer notice |

## 4. Architecture

### 4.1 Back end

```mermaid
flowchart LR
  UI[Console: MatchPolicyPage] -->|GET and PUT /admin/v1/policy| R[policy_router]
  R --> G[PolicyAccessDependency: session, role, tenant]
  R --> V[PolicyUpdateSchema]
  R --> S[PolicyService]
  S --> LP[PlatformLimitsPolicy]
  S --> RP[(LimitsRangePort)]
  RP -.stand-in.-> DR[DefaultRangeService]
  RP -.later.-> PLT[EPIC-PLT-02 limits_service]
  S --> RE[PolicyValueRepository]
  RE --> DB[(site_policies)]
  S --> CH[PolicyChangeService]
  CH --> AU[AuditService: platform]
  AU --> AL[(admin_audit_log)]
  S --> RD[PolicyReaderService.invalidate]
  PIPE[libs/pipeline: checks] --> RD2[PolicyReaderService.read]
  RD2 --> C[(Redis cache)]
  RD2 --> RE
```

Layers (rule B3): `apps/admin_api` uses `libs/policy` (domain). `libs/policy` uses `libs/audit`, `libs/cache`, `libs/database` (technical) and `libs/common` (base). `libs/pipeline` (application core) reads `PolicyReaderService`. `libs/presence_gate` and `libs/liveness` never import `libs/policy`: the pipeline passes them the values.

### 4.2 Status diagram: the page and the stored value

```mermaid
stateDiagram-v2
  [*] --> Loading
  Loading --> Editing: policy loaded
  Loading --> LoadError: server error
  Editing --> Saving: Save changes
  Saving --> Saved: 200 changed
  Saving --> Unchanged: 200 not changed
  Saving --> OutOfRange: 400 VALUE_OUT_OF_RANGE
  Saving --> FieldError: 400 VALIDATION_ERROR
  Saving --> SignIn: 401
  OutOfRange --> Editing: edit
  FieldError --> Editing: edit
  Saved --> Editing: edit
  Editing --> Editing: Cancel (saved values shown)
  Loading --> ReadOnly: Viewer
```

The stored value goes from A to B only on a successful save; any refusal leaves A. Each change writes one record per changed field.

### 4.3 Front-end folders

```text
frontend/src/
  app/(tenant)/policy/matchpolicy/page.tsx        route only
  constants/addressMap.ts                         ROUTES (shared)
  features/policy/
    components/MatchPolicyPage/  StrictnessSlider/  PresenceLimitsForm/  PolicyMessages/  ReadOnlyNotice/
    hooks/    usePolicy.ts  useSavePolicy.ts  policy.keys.ts
    services/ policy.service.ts
    schemas/  policySchema.ts
    types/    policy.types.ts
    utils/    parseNumberInput.ts
    index.ts                                      public door
```

## 5. Data

The tables are in the foundation data model (HLD Appendix A.3 `site_policies` and the `admin_audit_log` table; Annex C.2 and C.5). The schema is not repeated here.

| Story | Reads | Writes |
|---|---|---|
| US-TEN06-001 read | `site_policies` (tenant row, or defaults); latest change from `admin_audit_log` | none |
| US-TEN06-002 save | `site_policies` | `site_policies` (upsert of the tenant row) |
| US-TEN06-003 range rule | ranges from `limits_service` (stand-in: `PolicySettings`) | none |
| US-TEN06-004 change record | `site_policies` (old values) | `admin_audit_log` (one row per changed field and one per refusal; append-only) |
| US-TEN06-005 to 012 screen | none (calls C-TEN06-01 and 02) | none |
| US-TEN06-013 checks read | `site_policies`, Redis cache | Redis cache (set on read, deleted on save) |
| US-TEN06-014 security pack | `site_policies`, `admin_audit_log` | test rows only |

{blue}Suggested columns of the tenant row: `tenant_id`, `match_threshold` (0.42), `liveness_threshold`, `min_face_px`, `max_head_angle_deg`, plus the HLD columns `min_face_ratio` and `max_yaw/pitch/roll_deg` kept for the pipeline until Appendix B point 3 is decided. `updated_by`, `updated_at` on the row.{/blue}

## 6. Slices

### 6.0 Thin shared foundation

What every slice below stands on. Items marked Reuse are built by another epic and are not sub-tasks here.

| Item | Owner | Used by | Stand-in until it exists |
|---|---|---|---|
| `AuditService` (record), audit log model and repository | EPIC-SEC-01 (US-SEC01-018) | `PolicyChangeService` | `FakeAuditService` in the policy tests |
| `TenantScopeService` (tenant from session), `SessionAuthenticationService` | EPIC-SEC-01 (US-SEC01-001, 002), EPIC-LGN-01 | `PolicyAccessDependency` | Fake session with a tenant and a role in tests |
| `RolePermissionPolicy` (roles 10001, 10002, 20001, 20002) | EPIC-SEC-01 (US-SEC01-001, 003) | `PolicyAccessDependency` | Permission table in the test fake |
| Request schema rules, `BaseApiException`, exception handler | EPIC-SEC-01 (US-SEC01-005, 026) | `PolicyUpdateSchema`, `ValueOutOfRangeException` | Plain Pydantic and one handler in tests |
| Repeat-protection and unit-of-work helpers | EPIC-SEC-01 (US-SEC01-010) | `PolicyService.save` | In-memory key store in tests |
| `libs/cache` Redis access | EPIC-SEC-01 (US-SEC01-011) / platform | `PolicyCacheService` | In-memory dict cache in tests |
| Front-end frame `TenantShell`, `components/ui` Button, Input, Select, Alert, `lib/api-client.ts`, session store | Shell and sign-in epics (first one to need them) | All five components of `features/policy` | None needed for tests: Vitest renders components with a test wrapper |
| Ported stylesheet: HF tokens `hf-tokens.css`, `hf-ui.css` as `frontend/tokens/` and Tailwind classes (rule F11) | Shell epic | All TEN-13 blocks (card, field, alert, note-box, btn) | Tokens copied from the HF assets |

The back-end files that carry the table, the repository, the service skeleton, the ranges and the settings are rows of slices A and B; they are built first (section 9).

### 6.1 Slice A: open the page and read (HF `main` and viewer notice)

Stories: US-TEN06-001, 003 (range rule and ports, needed by the read), 005, 006, 009, 010, 011. HF screen: TEN-13 `main` (picture `TEN-13-match-strictness-and-policy_main.png`); Viewer state is the hidden `viewer-note` block of the same page.

**HF blocks and the component that draws each**

| HF block (page `HF-TEN-13-...`) | Drawn by | Story |
|---|---|---|
| Page head and breadcrumb "Match Strictness and Policy" | `TenantShell` (shared) + `MatchPolicyPage` | US-TEN06-005 |
| Scope select ("Whole tenant - ABC Industries") | `MatchPolicyPage` with `components/ui/Select` | US-TEN06-005 |
| Match strictness: range input and number box, help text with range | `StrictnessSlider` | US-TEN06-006 |
| Minimum face size and largest head angle (form grid with `err` lines) | `PresenceLimitsForm` | US-TEN06-009 |
| Live-person pass mark: range input and number box | `StrictnessSlider` (second use) | US-TEN06-009 |
| Change record note (`note-box`) | `MatchPolicyPage` | US-TEN06-005 |
| Save changes and Cancel (`adm-only`) | `MatchPolicyPage` (`handleSave`, `handleCancel`) | US-TEN06-007, 010 |
| Read only notice (`viewer-note`, `alert info`) | `ReadOnlyNotice` | US-TEN06-011 |

**Files**

| File | Keep / extend / new | Class and methods | Story | Contract | Sub-task | Note |
|---|---|---|---|---|---|---|
| `backend/libs/policy/models/policy_value_model.py` | New | PolicyValueModel | US-TEN06-001 | C-TEN06-01 | `ST-TEN06-001-BE-01` | Table `site_policies` (HLD A.3). {blue}Adds `tenant_id` (flat tenant model, FR-007.3) and the two screen columns `min_face_px`, `max_head_angle_deg` next to the HLD columns (Appendix B points 2 and 3).{/blue} |
| `backend/migrations/versions/0003_workspace_policy.py` | New | (Alembic revision): `upgrade`, `downgrade` | US-TEN06-001 | C-TEN06-01 | `ST-TEN06-001-BE-02` | Creates or extends `site_policies` with a tenant-level row. If EPIC-TEN-04 writes revision 0003 first, this becomes the next revision. |
| `backend/libs/policy/repositories/policy_value/contract.py` | New | PolicyValueRepository (Protocol): `get_by_tenant`, `upsert` | US-TEN06-001 | C-TEN06-01 | `ST-TEN06-001-BE-03` | The promise the service depends on; every method takes `tenant_id` from the verified caller. |
| `backend/libs/policy/repositories/policy_value/database.py` | New | DatabasePolicyValueRepository: `get_by_tenant`, `upsert` | US-TEN06-001 | C-TEN06-01 | `ST-TEN06-001-BE-04` | Parameterised SQLAlchemy only; tenant filter on every query (reuses the platform repository rules). |
| `backend/libs/policy/repositories/policy_value/__init__.py` | New | (exports) | US-TEN06-001 | C-TEN06-01 | `ST-TEN06-001-BE-05` |  |
| `backend/libs/policy/services/policy_service.py` | New | PolicyService: `read` | US-TEN06-001 | C-TEN06-01 | `ST-TEN06-001-BE-06` | Class file is shared with `save` (story 002); limit 250 lines. |
| `backend/apps/admin_api/schemas/workspace/policy_response_schema.py` | New | PolicyResponseSchema: `from_values` | US-TEN06-001 | C-TEN06-01 | `ST-TEN06-001-BE-07` | Reply shape: policy, scope, defaults, ranges, last_change. |
| `backend/apps/admin_api/presenters/policy_presenter.py` | New | PolicyPresenter: `present_read` | US-TEN06-001 | C-TEN06-01 | `ST-TEN06-001-BE-08` | Shapes the reply; leaves out internal ids and the `tenant_id`. |
| `backend/apps/admin_api/dependencies/policy_dependency.py` | New | PolicyAccessDependency: `read`, `write` | US-TEN06-001 | C-TEN06-01, C-TEN06-02 | `ST-TEN06-001-BE-09` | Thin guard: calls the platform session guard, `RolePermissionPolicy` and `TenantScopeService`; also holds the function `build_policy_service` that wires the ports. |
| `backend/apps/admin_api/routers/workspace/policy_router.py` | Extend (skeleton, `APIRouter(prefix="/policy")` exists) | policy_router: `get_policy` | US-TEN06-001 | C-TEN06-01 | `ST-TEN06-001-BE-10` | One service call. Mounted as `/admin/v1/policy`. |
| `backend/apps/admin_api/main.py` | Extend (skeleton, `create_app` raises NotImplementedError) | create_app: `include policy router` | US-TEN06-001 | C-TEN06-01 | `ST-TEN06-001-BE-11` | Only the one line that mounts the router; the rest belongs to EPIC-SEC-01 and EPIC-LGN-01. |
| `backend/libs/policy/__init__.py` | Extend (skeleton, empty `__all__`) | (public door): `__all__` | US-TEN06-001 | C-TEN06-01..05 | `ST-TEN06-001-BE-12` | Exports PolicyService, PolicyReaderService, PolicyReadPort, LimitsRangePort, PolicyValues, PolicyRanges, ValueOutOfRangeException. |
| `backend/libs/policy/ports/limits_range_port.py` | New | LimitsRangePort (Protocol), PolicyRanges: `get_ranges` | US-TEN06-003 | C-TEN06-04 | `ST-TEN06-003-BE-01` | The interface to EPIC-PLT-02. `libs/policy` and `libs/tenants` are domain peers, so the link is a port filled by the app wiring (rule B3). |
| `backend/libs/policy/services/default_range_service.py` | New | DefaultRangeService: `get_ranges` | US-TEN06-003 | C-TEN06-04 | `ST-TEN06-003-BE-02` | Stand-in until PLT-06 has range fields: returns the ranges of `PolicySettings`. |
| `backend/config/policy.py` | New (folder has only `.gitkeep`) | PolicySettings: `load` | US-TEN06-003 | C-TEN06-04 | `ST-TEN06-003-BE-03` | Defaults (0.42 and others), fallback ranges, cache seconds; read from the environment (rule B12). |
| `.env.example` | Extend (file exists) | (settings list): `add POLICY_* names` | US-TEN06-003 | C-TEN06-04 | `ST-TEN06-003-BE-04` | Root of `source-code`; values empty. |
| `backend/libs/policy/policies/platform_limits_policy.py` | New | PlatformLimitsPolicy: `check` | US-TEN06-003 | C-TEN06-04 | `ST-TEN06-003-BE-05` | Decision rule: each value inside min and max; returns the list of violations. |
| `backend/libs/policy/errors/value_out_of_range_exception.py` | New | ValueOutOfRangeException: `__init__`, `to_body` | US-TEN06-003 | C-TEN06-02 | `ST-TEN06-003-BE-06` | Extends `BaseApiException` of `libs/common` (EPIC-SEC-01); body carries field, min, max and the value sent, never internal detail. |
| `frontend/src/app/(tenant)/policy/matchpolicy/page.tsx` | New (`src/app/` has only `.gitkeep`) | page (thin): `default export` | US-TEN06-005 | C-TEN06-01 | `ST-TEN06-005-FE-01` | Renders `MatchPolicyPage` (rule F1, F7 exception). |
| `frontend/src/constants/addressMap.ts` | New (shared; extend if another epic made it first) | ROUTES: `policy.matchpolicy` | US-TEN06-005 | - | `ST-TEN06-005-FE-02` | Address written once (rule F18); also holds `LEGACY_ADDRESSES`. |
| `frontend/src/features/policy/components/MatchPolicyPage/MatchPolicyPage.tsx + index.ts` | New | MatchPolicyPage: `render`, `handleSave`, `handleCancel`, `showFieldErrors`, `renderViewerMode` | US-TEN06-005 | C-TEN06-01 | `ST-TEN06-005-FE-03` | Whole screen TEN-13. One file; each handler is added by the story named in its own row below. |
| `frontend/src/features/policy/hooks/usePolicy.ts` | New | usePolicy: `usePolicy` | US-TEN06-005 | C-TEN06-01 | `ST-TEN06-005-FE-04` | TanStack Query hook; calls the service. |
| `frontend/src/features/policy/hooks/policy.keys.ts` | New | policyKeys: `detail` | US-TEN06-005 | C-TEN06-01 | `ST-TEN06-005-FE-05` | Query keys. |
| `frontend/src/features/policy/services/policy.service.ts` | New | policyService: `getPolicy`, `savePolicy` | US-TEN06-005 | C-TEN06-01, C-TEN06-02 | `ST-TEN06-005-FE-06` | The only caller of `lib/api-client.ts`; `savePolicy` is filled in story 007. |
| `frontend/src/features/policy/types/policy.types.ts` | New | PolicyValues, PolicyRanges, PolicyChange | US-TEN06-005 | C-TEN06-01 | `ST-TEN06-005-FE-07` |  |
| `frontend/src/features/policy/index.ts` | Extend (skeleton, `export {}`) | (public door): `export MatchPolicyPage` | US-TEN06-005 | - | `ST-TEN06-005-FE-08` |  |
| `frontend/src/features/policy/components/StrictnessSlider/StrictnessSlider.tsx + index.ts` | New | StrictnessSlider: `render`, `handleSlide`, `handleType` | US-TEN06-006 | C-TEN06-01 | `ST-TEN06-006-FE-01` | Range input and number box kept in step. Used twice: match strictness and live-person pass mark. |
| `frontend/src/features/policy/utils/parseNumberInput.ts` | New | parseNumberInput: `parse` | US-TEN06-006 | - | `ST-TEN06-006-FE-02` | Returns a number or an error code; text is refused. |
| `frontend/src/features/policy/components/PresenceLimitsForm/PresenceLimitsForm.tsx + index.ts` | New | PresenceLimitsForm: `render`, `handleChange` | US-TEN06-009 | C-TEN06-01, C-TEN06-02 | `ST-TEN06-009-FE-01` | Minimum face size and largest head angle, whole numbers, with field messages. |
| `frontend/src/features/policy/components/MatchPolicyPage/MatchPolicyPage.tsx (method handleCancel)` | Extend (same file as 005) | MatchPolicyPage: `handleCancel` | US-TEN06-010 | C-TEN06-01 | `ST-TEN06-010-FE-01` | Resets the form to the last loaded values; sends nothing. |
| `frontend/src/features/policy/components/ReadOnlyNotice/ReadOnlyNotice.tsx + index.ts` | New | ReadOnlyNotice: `render` | US-TEN06-011 | C-TEN06-01, C-TEN06-02 | `ST-TEN06-011-FE-01` | HF block `alert info` (Read only). Shown to a Viewer; Save changes and Cancel are not drawn. |
| `frontend/src/features/policy/components/MatchPolicyPage/MatchPolicyPage.tsx (method renderViewerMode)` | Extend (same file as 005) | MatchPolicyPage: `renderViewerMode` | US-TEN06-011 | C-TEN06-01 | `ST-TEN06-011-FE-02` | Role comes from the console session (`features/auth`, EPIC-LGN-01). Not a control: the server refuses a Viewer save. |

**Platform classes reused in this slice** (not sub-tasks here): `SessionAuthenticationService` and `TenantScopeService` (EPIC-SEC-01 US-SEC01-001, 002), `RolePermissionPolicy` (US-SEC01-003), `AuditService` (US-SEC01-018), `BaseApiException` (US-SEC01-026).

**Steps of the non-trivial methods**

| Method | Steps | Depends on |
|---|---|---|
| `policy_router.get_policy` | 1 Guard runs (`PolicyAccessDependency.read`: session valid, role Tenant Admin or Viewer, tenant from session; any identifier in path, query or body is refused and the attempt is recorded). 2 One call `PolicyService.read`. 3 Return `PolicyPresenter.present_read`. | `PolicyAccessDependency.read`, `PolicyService.read`, `PolicyPresenter.present_read` |
| `PolicyAccessDependency.read` | 1 `SessionAuthenticationService` checks the cookie and the 15-minute idle limit (refuse, 401). 2 `TenantScopeService` returns the tenant id. 3 `RolePermissionPolicy` allows `policy:read` to 20001 and, {blue}suggested{/blue}, 20002; platform roles 10001 and 10002 get 403 and a refusal record (AC-SEC-TEN-13-03). 4 Return the verified caller (tenant id, role, user id). | `SessionAuthenticationService`, `TenantScopeService`, `RolePermissionPolicy`, `AuditService.record` |
| `PolicyService.read` | 1 `PolicyValueRepository.get_by_tenant(tenant_id)`. 2 If no row, take `PolicySettings` defaults (0.42 and others). 3 `LimitsRangePort.get_ranges(tenant_id)`; on missing range use the platform default ranges and set `ranges_are_default` {blue}(suggested){/blue}. 4 Ask for the latest change (`AuditService.latest_for_target`). 5 Return values, defaults, ranges, last change. | `PolicyValueRepository`, `LimitsRangePort`, `AuditService` |
| `StrictnessSlider.handleSlide` / `handleType` | 1 Slide: write the number into the box. 2 Type: `parseNumberInput` returns a number or an error; on error show the message beside the box and keep the last good value on the slider. 3 Call `onChange` with the number. | `parseNumberInput` |
| `MatchPolicyPage.render` | 1 `usePolicy` loads. 2 While loading show the skeleton; on error show the error alert. 3 If role is Viewer call `renderViewerMode`. 4 Else draw scope, slider, presence form, pass mark, note, buttons. | `usePolicy`, `StrictnessSlider`, `PresenceLimitsForm` |
| `MatchPolicyPage.handleCancel` | 1 Reset the form values to the last loaded policy. 2 Clear messages. 3 Send nothing. | `usePolicy` data |
| `MatchPolicyPage.renderViewerMode` | 1 Draw every field disabled. 2 Draw `ReadOnlyNotice`. 3 Do not draw Save changes and Cancel. The server refuses a Viewer save anyway. | `ReadOnlyNotice` |
| `PlatformLimitsPolicy.check` (story 003) | See slice B. |  |

**Sequence: open the page**

```mermaid
sequenceDiagram
  participant B as MatchPolicyPage
  participant R as policy_router
  participant G as PolicyAccessDependency
  participant S as PolicyService
  participant DB as PolicyValueRepository
  participant L as LimitsRangePort
  participant A as AuditService
  B->>R: GET /admin/v1/policy (cookies)
  R->>G: read()
  G-->>R: tenant_id, role
  R->>S: read(tenant_id)
  S->>DB: get_by_tenant(tenant_id)
  S->>L: get_ranges(tenant_id)
  S->>A: latest_for_target(tenant_id, policy)
  S-->>R: values, defaults, ranges, last_change
  R-->>B: 200 data.policy, data.ranges
```

### 6.2 Slice B: save changes and refuse (HF `saved`, `value-outside-allowed-range`)

Stories: US-TEN06-002, 004, 007, 008, 012 (US-TEN06-003 files are in slice A and used here). HF screens: `TEN-13-match-strictness-and-policy_saved.png` and `..._value-outside-allowed-range.png`.

**HF blocks and the component that draws each**

| HF block | Drawn by | Story |
|---|---|---|
| `alert success`: "Saved, change recorded" with user, old and new value, date and time | `PolicyMessages.showSaved` | US-TEN06-007 |
| `alert danger` "Value outside the allowed range" with the range, input border in danger colour | `PolicyMessages.showOutOfRange` + `StrictnessSlider` border | US-TEN06-008 |
| `err` line under a number field | `PresenceLimitsForm` through `MatchPolicyPage.showFieldErrors` | US-TEN06-008 |
| Toast "Saved" | shared toast of the shell | US-TEN06-007 |
| Sign-in redirect on a ended session | shared `api-client` guard, called by `useSavePolicy.handleError` | US-TEN06-012 |

**Files**

| File | Keep / extend / new | Class and methods | Story | Contract | Sub-task | Note |
|---|---|---|---|---|---|---|
| `backend/apps/admin_api/schemas/workspace/policy_update_schema.py` | New | PolicyUpdateSchema: `validate_fields` | US-TEN06-002 | C-TEN06-02 | `ST-TEN06-002-BE-01` | Strict model: four required fields, finite numbers, whole numbers where stated, absolute sanity bounds, no extra field (a tenant or site id is refused). |
| `backend/apps/admin_api/schemas/workspace/policy_save_response_schema.py` | New | PolicySaveResponseSchema: `from_result` | US-TEN06-002 | C-TEN06-02 | `ST-TEN06-002-BE-02` | Reply: policy, changed, changes[], changed_by, changed_at. |
| `backend/apps/admin_api/presenters/policy_presenter.py (method present_save)` | Extend (same file as 001) | PolicyPresenter: `present_save` | US-TEN06-002 | C-TEN06-02 | `ST-TEN06-002-BE-03` |  |
| `backend/apps/admin_api/routers/workspace/policy_router.py (method put_policy)` | Extend (same file as 001) | policy_router: `put_policy` | US-TEN06-002 | C-TEN06-02 | `ST-TEN06-002-BE-04` | Reads the `Idempotency-Key` header; one service call. |
| `backend/libs/policy/services/policy_service.py (method save)` | Extend (same file as 001) | PolicyService: `save`, `_check_ranges`, `_store` | US-TEN06-002 | C-TEN06-02, C-TEN06-03, C-TEN06-04 | `ST-TEN06-002-BE-05` | Orchestrates; each helper under 30 lines. |
| `backend/libs/policy/services/policy_change_service.py` | New | PolicyChangeService: `diff`, `build_records`, `record`, `record_refusal` | US-TEN06-004 | C-TEN06-03 | `ST-TEN06-004-BE-01` | Builds one record per changed field and writes through the shared `AuditService`. |
| `frontend/src/features/policy/schemas/policySchema.ts` | New | policySchema: `parse` | US-TEN06-007 | C-TEN06-02 | `ST-TEN06-007-FE-01` | Same checks as the server for convenience (not the control). |
| `frontend/src/features/policy/hooks/useSavePolicy.ts` | New | useSavePolicy: `mutate`, `newIdempotencyKey` | US-TEN06-007 | C-TEN06-02 | `ST-TEN06-007-FE-02` | TanStack mutation; one key per press. |
| `frontend/src/features/policy/components/MatchPolicyPage/MatchPolicyPage.tsx (method handleSave)` | Extend (same file as 005) | MatchPolicyPage: `handleSave` | US-TEN06-007 | C-TEN06-02 | `ST-TEN06-007-FE-03` | Disables the button while saving; sends one request with one key. |
| `frontend/src/features/policy/components/PolicyMessages/PolicyMessages.tsx + index.ts` | New | PolicyMessages: `render`, `showSaved` | US-TEN06-007 | C-TEN06-02 | `ST-TEN06-007-FE-04` | HF blocks `alert success` (Saved, change recorded) and `alert danger` (Value outside the allowed range). Text from the server is drawn as text. |
| `frontend/src/features/policy/components/PolicyMessages/PolicyMessages.tsx (method showOutOfRange)` | Extend (same file as 007) | PolicyMessages: `showOutOfRange` | US-TEN06-008 | C-TEN06-02 | `ST-TEN06-008-FE-01` | Shows field, value, min and max from the VALUE_OUT_OF_RANGE reply. |
| `frontend/src/features/policy/components/MatchPolicyPage/MatchPolicyPage.tsx (method showFieldErrors)` | Extend (same file as 005) | MatchPolicyPage: `showFieldErrors` | US-TEN06-008 | C-TEN06-02 | `ST-TEN06-008-FE-02` | Maps VALIDATION_ERROR and VALUE_OUT_OF_RANGE to the field messages (`err` blocks of the HF page). |
| `frontend/src/features/policy/hooks/useSavePolicy.ts (method handleError)` | Extend (same file as 007) | useSavePolicy: `handleError` | US-TEN06-012 | C-TEN06-02 | `ST-TEN06-012-FE-01` | On 401 the edits are dropped and the console goes to sign-in through the shared `api-client` guard. |

**Steps of the non-trivial methods**

| Method | Steps (control step in bold) | Depends on |
|---|---|---|
| `policy_router.put_policy` | 1 Guard `PolicyAccessDependency.write` (**refuse Viewer and platform users; tenant from session**). 2 Schema `PolicyUpdateSchema` (**refuse bad shape, extra fields**). 3 Read header `Idempotency-Key` (refuse if missing). 4 One call `PolicyService.save`. 5 `PolicyPresenter.present_save`. | `PolicyAccessDependency.write`, `PolicyUpdateSchema`, `PolicyService.save` |
| `PolicyAccessDependency.write` | 1 As `read` steps 1 and 2. 2 `RolePermissionPolicy` allows `policy:write` to 20001 only; **otherwise 403, write a refusal record, store nothing** (AC-SEC-TEN-13-02, 03). | as `read` |
| `PolicyUpdateSchema.validate_fields` | 1 Four fields required. 2 Numbers must be finite, not negative, whole where stated. 3 Absolute sanity bound and length of the raw text. 4 **Unknown field (tenant_id, site_id) is refused.** 5 Markup or quote characters fail the type check. | Pydantic, platform request-schema rules |
| `PolicyService.save` | 1 `_idempotent_lookup`: **if the key was seen, return the first result** (repeat-protection helper). 2 Read stored values. 3 `_check_ranges`: **range now current from `LimitsRangePort`, never from the request**; `PlatformLimitsPolicy.check`; on violation write a refusal record and raise `ValueOutOfRangeException`. 4 `PolicyChangeService.diff`; if empty return `changed=false`, write nothing. 5 `_store`: in one unit of work upsert the row and write the records; roll both back on failure. 6 `PolicyReaderService.invalidate(tenant_id)`. 7 Return result. | `PolicyValueRepository`, `LimitsRangePort`, `PlatformLimitsPolicy`, `PolicyChangeService`, `PolicyReaderService` |
| `PlatformLimitsPolicy.check` | 1 For each of the four values test min <= value <= max. 2 Collect violations (field, value, min, max). 3 Return inside, or the list. | `PolicyRanges` |
| `PolicyChangeService.diff` | 1 Compare each new value to the stored one. 2 Return the list of (field, old, new). Empty list means no change. |  |
| `PolicyChangeService.record` | 1 Build one record per change: actor, tenant, action `policy.change`, target `policy:<field>`, detail old and new, source address (C-TEN06-03). 2 `AuditService.record` in the same unit of work. 3 Return who and when for the reply. | `AuditService` |
| `PolicyChangeService.record_refusal` | 1 Build one record with action `policy.change.refused`, reason code, the value sent. 2 Write it (own transaction, so the refusal is kept after the rollback). | `AuditService` |
| `MatchPolicyPage.handleSave` | 1 `policySchema.parse` (field messages, send nothing on error). 2 Disable the button. 3 `useSavePolicy.mutate` with a fresh Idempotency-Key. 4 On 200 `changed` show `showSaved`; `changed=false` show the unchanged note; on 400 call `showFieldErrors`; on 401 `handleError`. | `useSavePolicy`, `policySchema`, `PolicyMessages` |
| `useSavePolicy.handleError` | 1 On 401 drop the edits. 2 Call the shared `api-client` sign-in redirect. | `lib/api-client.ts` |

**Sequence: save inside the range**

```mermaid
sequenceDiagram
  participant B as MatchPolicyPage
  participant R as policy_router
  participant S as PolicyService
  participant P as PlatformLimitsPolicy
  participant L as LimitsRangePort
  participant DB as PolicyValueRepository
  participant C as PolicyChangeService
  participant A as AuditService
  participant RD as PolicyReaderService
  B->>R: PUT /admin/v1/policy + Idempotency-Key
  R->>S: save(tenant_id, user, values, key)
  S->>L: get_ranges(tenant_id)
  S->>P: check(values, ranges)
  P-->>S: inside
  S->>C: diff(old, new)
  S->>DB: upsert(tenant_id, values)
  S->>C: record(changes)
  C->>A: record(policy.change)
  S->>RD: invalidate(tenant_id)
  S-->>R: changed, changes, who, when
  R-->>B: 200
```

**Sequence: value outside the range**

```mermaid
sequenceDiagram
  participant B as MatchPolicyPage
  participant R as policy_router
  participant S as PolicyService
  participant P as PlatformLimitsPolicy
  participant C as PolicyChangeService
  B->>R: PUT match_threshold 0.72
  R->>S: save()
  S->>P: check()
  P-->>S: violation (0.72, 0.30 to 0.60)
  S->>C: record_refusal()
  S-->>R: ValueOutOfRangeException
  R-->>B: 400 VALUE_OUT_OF_RANGE (field, min, max)
  B->>B: showOutOfRange, saved value stays
```

### 6.3 Slice C: checks read the saved values (integration, no screen)

Story: US-TEN06-013. The check pipeline of EPIC-API-02, 03 and 04 reads the tenant's four values on every check through `PolicyReadPort`.

| File | Keep / extend / new | Class and methods | Story | Contract | Sub-task | Note |
|---|---|---|---|---|---|---|
| `backend/libs/policy/ports/policy_read_port.py` | New | PolicyReadPort (Protocol), PolicyValues: `read` | US-TEN06-013 | C-TEN06-05 | `ST-TEN06-013-IN-01` | What the check pipeline needs; built first (build order). |
| `backend/libs/policy/services/policy_cache_service.py` | New | PolicyCacheService: `get`, `set`, `delete` | US-TEN06-013 | C-TEN06-05 | `ST-TEN06-013-IN-02` | Short Redis cache through `libs.cache`; key is the tenant id. |
| `backend/libs/policy/services/policy_reader_service.py` | New | PolicyReaderService: `read`, `invalidate` | US-TEN06-013 | C-TEN06-05 | `ST-TEN06-013-IN-03` | Implements `PolicyReadPort`: cache, then repository, else defaults. `invalidate` is called after every save. |
| `backend/libs/policy/services/policy_fakes.py` | New | FakePolicyReadPort: `read`, `set` | US-TEN06-013 | C-TEN06-05 | `ST-TEN06-013-IN-04` | Test stand-in for the pipeline, presence gate and live-person tests of EPIC-API-02 to API-04. |
| `backend/tests/api/test_policy_checks_read.py` | New | PolicyChecksReadTest: `test_new_strictness_used`, `test_presence_limits_used`, `test_pass_mark_used`, `test_delay_measured` | US-TEN06-013 | C-TEN06-05, C-TEN06-02 | `ST-TEN06-013-IN-05` | pytest API tests (P). |
| `frontend/tests/e2e/policy-save-then-check.spec.ts` | New | policySaveThenCheck: `spec` | US-TEN06-013 | C-TEN06-02, C-TEN06-05 | `ST-TEN06-013-IN-06` | Playwright (E): save in the console, run a check, compare. |

**Steps**

| Method | Steps | Depends on |
|---|---|---|
| `PolicyReaderService.read` | 1 `PolicyCacheService.get(tenant_id)`; hit returns. 2 Miss: `PolicyValueRepository.get_by_tenant`. 3 No row: defaults of `PolicySettings`. 4 `PolicyCacheService.set` with the cache seconds. 5 Return `PolicyValues`. | `PolicyCacheService`, `PolicyValueRepository` |
| `PolicyReaderService.invalidate` | 1 `PolicyCacheService.delete(tenant_id)`. Called by `PolicyService.save` after the commit. | `PolicyCacheService` |
| `test_delay_measured` | 1 Save through the console call. 2 Poll `PolicyReaderService.read` until the new value appears. 3 Record the delay; the run fails if it passes the agreed maximum. |  |

{blue}Suggested: the cache lasts at most 30 seconds and is deleted on save, so on one server the next check uses the new value; with several servers the delay is at most the cache time (Appendix B point 9).{/blue}

**Port and stand-in.** The consumers (EPIC-API-02 to 04) are not built yet. They call `PolicyReadPort.read(tenant_id)`; until they exist, `FakePolicyReadPort` serves their tests.

### 6.4 Slice D: security test pack

Story: US-TEN06-014. Test code only.

| File | Keep / extend / new | Class and methods | Story | Contract | Sub-task | Note |
|---|---|---|---|---|---|---|
| `backend/tests/security/test_policy_security.py` | New (folder has only `.gitkeep`) | PolicySecurityTests: `test_cross_tenant_refused`, `test_platform_user_refused`, `test_audit_entry_and_refusal` | US-TEN06-014 | C-TEN06-01, C-TEN06-02 | `ST-TEN06-014-IN-01` | Two tenants, all four roles (S). |
| `backend/tests/security/test_policy_dependencies.py` | New | PolicyDependencyAuditTest: `test_no_new_library` | US-TEN06-014 | - | `ST-TEN06-014-IN-02` | Checks that `pyproject.toml` and the front-end lock file gain no library from this epic. |


## 7. Contract ownership

| Contract | Method and path | Kind | Owner story | Built in | Used by |
|---|---|---|---|---|---|
| C-TEN06-01 | GET /admin/v1/policy | public route | **US-TEN06-001** (this epic) | `policy_router.get_policy` | US-TEN06-005, US-TEN06-006, US-TEN06-009, US-TEN06-010, US-TEN06-011 |
| C-TEN06-02 | PUT /admin/v1/policy | public route | **US-TEN06-002** (this epic) | `policy_router.put_policy` | US-TEN06-007, US-TEN06-008, US-TEN06-009, US-TEN06-011, US-TEN06-012, US-TEN06-013 |
| C-TEN06-03 | INTERNAL audit_service.record(policy_change) | internal | **US-TEN06-004** (this epic) | `PolicyChangeService.record` (payload only; writer is `AuditService`) | US-TEN06-002 |
| C-TEN06-04 | INTERNAL limits_service.get_ranges(tenant_id) -> ranges | internal | **US-TEN06-003** (this epic) | `LimitsRangePort.get_ranges` (interface owned here; adapter built by EPIC-PLT-02) | US-TEN06-001, US-TEN06-002 |
| C-TEN06-05 | INTERNAL policy_port.read(tenant_id) -> policy values | internal | **US-TEN06-013** (this epic) | `PolicyReadPort.read` | - |

No contract of this epic has an `owned_by` note: none is reference-only. The route paths are {blue}suggested{/blue} (Annex D.4 shows `/admin/v1/sites/{id}/policy`; Appendix B point 2). The shared route list `contract-overlaps.md` has no entry for this epic.

## 7a. Security controls (OWASP control table)

Secure coding baseline of this epic. The code letters are an internal tag. All rows keep the CR-baseline mark of the epic: built ahead of the decision on formal security testing (G-2, Q-018).

| Code | Control (plain words) | Story or contract | Class.method | Sub-task | Epic criterion | Reuse or new |
|---|---|---|---|---|---|---|
| A01 | Tenant taken from the session only; identifier in path, query or body refused; nothing of tenant B returned | US-TEN06-001, 002 | TenantScopeService.resolve_tenant | ST-TEN06-001-BE-09 | AC-SEC-TEN-13-01 | Reuse TenantScopeService (EPIC-SEC-01, US-SEC01-002), called by PolicyAccessDependency {blue}(method name suggested){/blue} |
| A01 | Viewer cannot save even by calling the API; refusal recorded | US-TEN06-002, 011 | PolicyAccessDependency.write | ST-TEN06-001-BE-09 | AC-SEC-TEN-13-02 | New (thin guard) over Reuse RolePermissionPolicy (EPIC-SEC-01) |
| A01 | Viewer page is read-only in the browser (comfort only, server decides) | US-TEN06-011 | ReadOnlyNotice.render | ST-TEN06-011-FE-01 | AC-SEC-TEN-13-02 | New (UX only; the control is the server row above) |
| A01 | Platform Super Admin and Platform Support are refused on read and save | US-TEN06-001, 002 | RolePermissionPolicy.allows | ST-TEN06-001-BE-09 | AC-SEC-TEN-13-03 | Reuse RolePermissionPolicy (EPIC-SEC-01, US-SEC01-003) {blue}(method name suggested){/blue} |
| A01 | No valid session or 15-minute idle: refused, nothing returned or saved | US-TEN06-001, 012 | SessionAuthenticationService.authenticate | ST-TEN06-001-BE-09 | AC-SEC-TEN-13-04 | Reuse SessionAuthenticationService (EPIC-SEC-01, US-SEC01-015) {blue}(method name suggested){/blue} |
| A01 | Ended session while editing: save refused, back to sign-in | US-TEN06-012 | useSavePolicy.handleError | ST-TEN06-012-FE-01 | AC-SEC-TEN-13-04 | New (calls the shared api-client sign-in redirect) |
| A02 | - | - | N/A | - | - | No secret, photo, face data or personal data in this epic: four numbers and a user name; transport and storage rules are platform controls |
| A03 | Every field checked on the server: required, finite number, whole where stated, range, length; browser check bypassed | US-TEN06-002, 008 | PolicyUpdateSchema.validate_fields | ST-TEN06-002-BE-01 | AC-SEC-TEN-13-05 | New schema over Reuse platform request-schema rules (EPIC-SEC-01, US-SEC01-005) |
| A03 | Quote, comment or markup characters refused by the type check, never shown as markup | US-TEN06-002 | PolicyUpdateSchema.validate_fields | ST-TEN06-002-BE-01 | AC-SEC-TEN-13-06 | New schema over Reuse platform request-schema rules (EPIC-SEC-01, US-SEC01-005); queries are parameterised in DatabasePolicyValueRepository |
| A03 | Number inputs refuse text; messages drawn as text | US-TEN06-009 | PresenceLimitsForm.handleChange | ST-TEN06-009-FE-01 | AC-SEC-TEN-13-06 | New (front end; server stays the control) |
| A03 | Server messages (field, range) shown back as plain text | US-TEN06-008 | PolicyMessages.showOutOfRange | ST-TEN06-008-FE-01 | AC-SEC-TEN-13-05 | New (uses Reuse console output rules of EPIC-SEC-01, US-SEC01-007) |
| A04 | Range applied is the one current at the moment of saving, read by the server; none accepted from the browser | US-TEN06-003 | PlatformLimitsPolicy.check | ST-TEN06-003-BE-05 | AC-SEC-TEN-13-08 | New |
| A04 | Save pressed twice or replayed: one change and one record (Idempotency-Key) | US-TEN06-002, 004 | PolicyService.save | ST-TEN06-002-BE-05 | AC-SEC-TEN-13-07 | Reuse repeat-protection and unit-of-work helpers (EPIC-SEC-01, US-SEC01-010), called by PolicyService.save |
| A04 | Button disabled while saving; one request with one key per press | US-TEN06-007 | MatchPolicyPage.handleSave | ST-TEN06-007-FE-03 | AC-SEC-TEN-13-07 | New |
| A05 | Any failure answers with the standard failure body: no stack, query or library names | US-TEN06-001, 002 | BaseApiException.to_body | ST-TEN06-003-BE-06 | AC-SEC-TEN-13-10 | Reuse BaseApiException and exception handler (EPIC-SEC-01, US-SEC01-026); ValueOutOfRangeException extends it {blue}(method name suggested){/blue} |
| A06 | No library added by this epic; dependency audit stops the build on a critical finding with a fix | US-TEN06-014 | PolicyDependencyAuditTest.test_no_new_library | ST-TEN06-014-IN-02 | AC-SEC-TEN-13-11 | Reuse Pipeline gates (EPIC-SEC-01, US-SEC01-023); test only |
| A07 | - | - | N/A | - | - | Sign-in, second factor, session and lock-out are the platform and EPIC-LGN-01 controls; this epic adds none (it only calls the session check, row A01) |
| A08 | - | - | N/A | - | - | No upload, download, update package or queue job; one JSON call over the platform transport rules |
| A09 | Saved change: who, when, source address, old and new value written; no edit or delete by a tenant user or the application | US-TEN06-004 | PolicyChangeService.record | ST-TEN06-004-BE-01 | AC-SEC-TEN-13-09 | Reuse AuditService.record (EPIC-SEC-01, US-SEC01-018), called by PolicyChangeService |
| A09 | Refused change (out of range, Viewer, platform user, other tenant) also logged | US-TEN06-004 | PolicyChangeService.record_refusal | ST-TEN06-004-BE-01 | AC-SEC-TEN-13-09 | Reuse AuditService.record (EPIC-SEC-01, US-SEC01-018), called by PolicyChangeService |
| A10 | - | - | N/A | - | - | No call to an address given by a user; the only other call is the internal LimitsRangePort |

A01 refusals of tenant, role and platform user are recorded through `PolicyChangeService.record_refusal` (A09 row). Each control class is not "built" until its S test (section 10) passes.

## 8. Integration and Dependencies

### 8.1 What this epic needs from others

| Needs | Epic | Status | Where used | How reached (port) | Stand-in until it exists |
|---|---|---|---|---|---|
| Allowed range of each value per tenant | EPIC-PLT-02 (screen PLT-06) | INTERNAL-TBD-Future | `PolicyService.read`, `save` | `LimitsRangePort.get_ranges(tenant_id)` (C-TEN06-04) | `DefaultRangeService`: `PolicySettings` ranges, match strictness 0.30 to 0.60, pass mark 0.50 to 0.99, others {blue}suggested{/blue}; `ranges_are_default` flag |
| Group list for a later per-group value | EPIC-TEN-04 | INTERNAL-TBD-Future | Scope dropdown (later) | `GroupListPort.list(tenant_id)` {blue}(suggested, not built now){/blue} | Dropdown fixed to Whole tenant (T-D5); nothing built |
| Change records on a screen | EPIC-TEN-07 | INTERNAL-TBD-Future | Policy-change section of the Audit Log Viewer | Rows are in `admin_audit_log`, action `policy.change` | No screen; the record is stored and read by `AuditService` only |
| Sign-in, session, role | EPIC-LGN-01, EPIC-SEC-01 | INTERNAL-CONFIRMED | `PolicyAccessDependency`, `MatchPolicyPage` | Session guard and `useSession` | Fake session in tests |
| Audit writer | EPIC-SEC-01 | INTERNAL-CONFIRMED | `PolicyChangeService` | `AuditService.record` | `FakeAuditService` |
| Viewer role definition | EPIC-TEN-09 | INTERNAL-CONFIRMED | `RolePermissionPolicy` | Role code 20002 | Permission table in tests |
| Tenant dashboard (navigation only) | EPIC-TEN-01 | INTERNAL-CONFIRMED | Effect review (W11 step 6) | Menu link | None |

**TBD-Future items of the stories, each with its port and stand-in**

| Stories | TBD-Future item (as written in the stories) | Port | Stand-in |
|---|---|---|---|
| US-TEN06-001 | EPIC-PLT-02 range fields (Appendix B point 1); Viewer reading (point 4); platform user rule (point 5); path and scope model (point 2) | `LimitsRangePort` (C-TEN06-04); `RolePermissionPolicy` permissions `policy:read` and `policy:write` (points 4, 5); path set only in `policy_router` (point 2) | `DefaultRangeService` with fixed ranges; Viewer may read, platform users refused, path `/admin/v1/policy` |
| US-TEN06-002 | units and ranges of face size, head angle and pass mark (Appendix B points 1 and 3) | `PolicyUpdateSchema` field names `min_face_px`, `max_head_angle_deg`; mapping to the HLD columns inside `PolicyValueRepository` | Pixels and one angle as on the page; HLD columns kept in the table |
| US-TEN06-003 | EPIC-PLT-02 PLT-06 range fields (Appendix B point 1) | `LimitsRangePort` (C-TEN06-04) | `DefaultRangeService` with fixed ranges |
| US-TEN06-004 | retention and reading of change records (Appendix B point 6) | `AuditService` (EPIC-SEC-01) | Records stored; no screen |
| US-TEN06-005 | range source (Appendix B point 1); per-group scope (point 8) | `LimitsRangePort` (C-TEN06-04); `GroupListPort` {blue}(suggested){/blue} | `DefaultRangeService` with fixed ranges; dropdown fixed to Whole tenant |
| US-TEN06-008 | ranges of face size, head angle and pass mark (Appendix B point 3) | `LimitsRangePort` (C-TEN06-04) | `DefaultRangeService` with fixed ranges |
| US-TEN06-009 | units, ranges and the meaning of 0.85 against HLD default 0.58 (Appendix B point 3) | `PolicyUpdateSchema` field names `min_face_px`, `max_head_angle_deg`; mapping to the HLD columns inside `PolicyValueRepository` | Pixels and one angle as on the page; HLD columns kept in the table |
| US-TEN06-011 | whether a Viewer may open the page (Appendix B point 4) | `RolePermissionPolicy` permission `policy:read` for 20002 | Viewer may read, server refuses save; one switch |
| US-TEN06-013 | maximum delay of the policy cache (Appendix B point 9) | `PolicyCacheService` with a configurable time | 30 seconds and delete on save {blue}(suggested){/blue} |

### 8.2 What other epics need from this one

| Epic | Needs | Interface | Available from |
|---|---|---|---|
| EPIC-API-02 (recognition), EPIC-API-03 (live-person), EPIC-API-04 (presence gate) | The four saved values on every check | `PolicyReadPort.read(tenant_id)` -> `PolicyValues` (C-TEN06-05) | Slice C; `FakePolicyReadPort` for their tests |
| EPIC-TEN-10 (accuracy dashboard) | The match strictness that the curve marks (0.42) | Same value; read through `PolicyReadPort` | Slice C |
| EPIC-TEN-07 (audit log) | Policy-change rows to show if decided | Rows in `admin_audit_log`, action `policy.change`, target `policy:<field>` | Slice B (C-TEN06-03 payload) |
| EPIC-PLT-02 (tenant limits) | To build the adapter of `LimitsRangePort` and the range fields on PLT-06 | `LimitsRangePort.get_ranges`, returns `PolicyRanges` (min and max of four values) | Slice A (interface) |

### 8.3 Risks

| Risk | Handling in this design |
|---|---|
| Range source not defined (Appendix B point 1) | Port and stand-in; the page shows the stand-in range and the server still enforces it |
| Units differ from the HLD (point 3) | The route uses the screen units; the repository maps; one place to change |
| Cache delay unknown (point 9) | Cache seconds is a setting; delete on save; test `test_delay_measured` |
| Another epic builds the shared front-end frame later | Components are tested with a plain wrapper; no import of `TenantShell` inside `features/policy` |

## 9. Build order

| Step | What | Why first | Stories |
|---|---|---|---|
| 1 | Settings (`PolicySettings`), `PolicyRanges`, `LimitsRangePort`, `DefaultRangeService`, `PolicyReadPort`, `PolicyValues` | Everything else imports them | 003, 013 |
| 2 | Model, migration, repository (contract, database) | Data layer | 001 |
| 3 | `PlatformLimitsPolicy`, `ValueOutOfRangeException`, `PolicyChangeService` | Rules before the service | 003, 004 |
| 4 | `PolicyService.read`, schemas, presenter, guard, router `get_policy`, mount in `create_app` | First working route | 001 |
| 5 | `PolicyService.save`, `PolicyUpdateSchema`, router `put_policy` | Second route | 002 |
| 6 | `PolicyCacheService`, `PolicyReaderService`, `FakePolicyReadPort` | Lets the API epics integrate | 013 |
| 7 | Front end: types, service, hooks, `parseNumberInput`, `StrictnessSlider`, `PresenceLimitsForm`, `PolicyMessages`, `ReadOnlyNotice`, `MatchPolicyPage`, route, address map | Needs the two routes (or the contract stub) | 005 to 012 |
| 8 | Integration and security tests | Last; need everything | 013, 014 |

The shell and sign-in epics (EPIC-LGN-01, EPIC-SEC-01) must have the guard and frame stand-ins before step 4 and step 7. Sprint allocation comes at sprint planning.

## 10. Test plan

Counts are taken from the test plans of the stories (91 test cases). The S rows that come from the OWASP table are the same cases (every S case of a story tests one `AC-SEC-` of section 7a).

| Story | J unit | P API | E end-to-end | C contract | S security | All |
|---|---|---|---|---|---|---|
| US-TEN06-001 | 3 | 3 | 0 | 2 | 4 | 12 |
| US-TEN06-002 | 3 | 3 | 0 | 3 | 6 | 15 |
| US-TEN06-003 | 2 | 2 | 0 | 1 | 1 | 6 |
| US-TEN06-004 | 2 | 2 | 0 | 1 | 2 | 7 |
| US-TEN06-005 | 2 | 0 | 2 | 1 | 0 | 5 |
| US-TEN06-006 | 1 | 0 | 1 | 1 | 0 | 3 |
| US-TEN06-007 | 3 | 0 | 3 | 1 | 1 | 8 |
| US-TEN06-008 | 2 | 0 | 2 | 1 | 1 | 6 |
| US-TEN06-009 | 2 | 0 | 2 | 2 | 1 | 7 |
| US-TEN06-010 | 1 | 0 | 1 | 1 | 0 | 3 |
| US-TEN06-011 | 1 | 0 | 1 | 2 | 1 | 5 |
| US-TEN06-012 | 0 | 0 | 0 | 1 | 1 | 2 |
| US-TEN06-013 | 0 | 3 | 3 | 2 | 0 | 8 |
| US-TEN06-014 | 0 | 0 | 0 | 0 | 4 | 4 |
| **Total** | **22** | **13** | **15** | **19** | **22** | **91** |

| Test type | Tool | Count | Where | Result folder |
|---|---|---|---|---|
| J back-end unit | pytest, `test_*.py` beside the code | 10 | `libs/policy/services/`, `policies/`, `apps/admin_api/schemas/` | `test-results/unit-backend/` |
| J front-end unit | Vitest, `*.test.tsx` beside the component | 12 | `features/policy/components/`, `hooks/`, `schemas/`, `utils/` | `test-results/unit-frontend-vitest/` |
| P API | pytest | 13 | `backend/tests/api/` | `test-results/api-pytest/` |
| E end-to-end | Playwright | 15 | `frontend/tests/e2e/` | `test-results/e2e-playwright/` |
| C contract | Playwright contract check | 19 | `frontend/tests/e2e/` against C-TEN06-01 and 02 | `test-results/e2e-playwright/` |
| S security | pytest API and Playwright | 22 | `backend/tests/security/`, `frontend/tests/e2e/` | `test-results/security/` |

The stories' test plans name the result folders as `docs/releases/R<n>/sprints/S<nn>/test-results/...`; the stories' text says Jest for the back end, which this project reads as pytest (section 1).

**UX cases, one per screen state** {blue}(suggested; counted here, not in the stories){/blue}

| Case | State | HF source | What is compared |
|---|---|---|---|
| UX-TEN13-01 | main | `TEN-13-...main.png` | Layout, fields, change-record note, buttons (`tests/visual`, `tests/ux`) |
| UX-TEN13-02 | saved | `TEN-13-...saved.png` | Green alert with user, old and new value, time |
| UX-TEN13-03 | value-outside-allowed-range | `TEN-13-...value-outside-allowed-range.png` | Red alert, red border, range text; keyboard reach and message not by colour alone (HLD 20.5, suggested) |
| UX-TEN13-04 | viewer | hidden `viewer-note` block of the HF page | Read only notice, no buttons, fields disabled |

**Workflow and integration journeys**

| Journey | Takes part as | Cases |
|---|---|---|
| WF-W11 Adjust match strictness for a group | Steps 2 to 5 (open, change, check limits, save and record) | E cases of stories 005, 007, 008, 013 |
| WF-W3 Set up the tenant workspace | Not part (policy is not a W3 step) | - |
| IT-TEN06-01 Save in the console, then a check uses the new value | Slice C with EPIC-API-02 to 04 | TC-TEN06-013-P01 to P03, E01 to E03 |
| IT-TEN06-02 Policy change record readable by the audit log | Slice B with EPIC-SEC-01 `AuditService` | TC-TEN06-004-P01, P02, S cases |

The dedicated OWASP, negative-case and performance suites (letters O, N, F) are listed by name once their skills exist; none is counted here.

## 11. Open points

Appendix B of the epic (points 1 to 11) stands. Answers below are {blue}Suggested{/blue}; the owner decides.

| No. | Open point | Suggested answer | Owner |
|---|---|---|---|
| B1 | Range fields are not on PLT-06 | {blue}Add lowest and highest of the four values to PLT-06 and EPIC-PLT-02; until then `DefaultRangeService` serves fixed ranges{/blue} | ABC / product owner |
| B2 | One tenant value against a per-site table and path | {blue}Tenant-level row in `site_policies`; path `/admin/v1/policy`; fix Annex D.4{/blue} | Deepmindz architect |
| B3 | Units and ranges (pixels or percent, one angle or three, pass mark 0.85 or 0.58) | {blue}Keep pixels and one angle on the screen; store the HLD columns too; state the three ranges{/blue} | Deepmindz with ABC |
| B4 | May a Viewer open TEN-13 | {blue}No: server refuses read and write; remove the notice. The design has one switch (`policy:read` for 20002){/blue} | ABC / product owner |
| B5 | Platform users on tenant policy | {blue}No access (tenant data stays with the tenant){/blue} | ABC / product owner |
| B6 | No screen for administrator audit entries; retention | {blue}Add a policy-change section to the Audit Log Viewer (EPIC-TEN-07), 12 months{/blue} | ABC / product owner |
| B7 | Reset to default | {blue}Leave out of Phase 1{/blue} | Product owner |
| B8 | Q-004 one value per company or per site | {blue}Confirm T-D5 before build{/blue} | ABC |
| B9 | Delay from save to use | {blue}30 seconds cache, deleted on save; test it{/blue} | Deepmindz architect |
| D1 | Where is the tenant value stored (design question) | {blue}One row per tenant in `site_policies` with `tenant_id`; a per-group value later adds rows keyed by group{/blue} | Deepmindz architect |
| D2 | `last_change` source: new read method on `AuditService`, or store `updated_by` and `updated_at` on the row | {blue}Store `updated_by`, `updated_at` and a short `last_changes` text on the row so the page does not depend on a platform read method; the audit log stays the record{/blue} | Deepmindz architect |
| D3 | Idempotency-Key on a PUT: required header or optional | {blue}Required; keys kept 24 hours by the platform helper{/blue} | Deepmindz architect |
| D4 | Value narrowed below what the tenant holds after the platform narrows the range | {blue}Keep the stored value, show `ranges_are_default` and a warning on the page; the next save must be inside the range{/blue} | ABC / product owner |
| D5 | Who builds the shared front-end frame, ui kit and api-client first | {blue}The sign-in epic builds `api-client` and session; the first console screen builds the frame{/blue} | Project lead |
| D6 | A change record for a save that changes four values: four rows or one | {blue}One row per field (AC-TEN-13-09 names old and new of a value){/blue} | Deepmindz architect |

## 12. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft, pass 1: LLD only | Deepmindz |

**Decision register (5 Dec 2026).** The cross-epic decisions DR-01 to DR-22 in `docs/foundation/DECISIONS-LLD-v0.1.md` bind the sub-tasks and the next version of this LLD (v0.2). Where this document differs from the register (migration numbers, owners of shared classes, routes, table columns, names), the register applies.
