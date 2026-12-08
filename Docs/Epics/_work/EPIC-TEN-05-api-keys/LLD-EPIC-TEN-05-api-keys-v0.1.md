# LLD EPIC-TEN-05 API keys

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Text in {blue}blue{/blue} is Suggested by Deepmindz for ABC to confirm; black is stated in the FRD, HLD or a workflow, or agreed.

## 1. Purpose, scope, status

This is the low-level design of EPIC-TEN-05: the one screen TEN-12 API Keys of the Tenant Admin console (IA 02, wireframe WF-12, workflow W3 step 3) and the server work behind it. The tenant administrator creates a key for each terminal or application, sees the secret once, lists the keys with their last use, and revokes a key. The same epic owns the key check on every device call (the interface EPIC-API-05 uses) and the key-management routes under `/v1/api-keys` for an administrator-scope key (FR-008.1 to FR-008.4).

| Item | Count or value |
|---|---|
| User stories | 14 (6 back end, 5 front end, 3 integration or test pack) |
| Contracts | 7: 6 routes (C-TEN05-01 to 06; C-TEN05-05 `POST /v1/api-keys` is settled here, see `contract-overlaps.md`) and 1 internal interface (C-TEN05-07); all owned here, none reference-only |
| Screens | 1 (TEN-12) with HF states: main, empty-list, create-key, secret-shown-once, copy-confirmation, revoke-confirmation, and the Viewer notice |
| Slices | 6 (A open and read, B create, C revoke, D check a presented key, E key management by API, F integration and security packs) over one thin foundation (6.0) |
| Files in the slice tables | 84 |
| Classes and components named | 62 |
| Reserved sub-task IDs | 84 |
| Acceptance criteria | 16 functional (AC-TEN-12-01 to 16) and 15 security (AC-SEC-TEN-12-01 to 15) |
| Sources and versions | EPIC-TEN-05 epic v0.1; stories v0.1; HLD v0.9 (and Annexes C, D, G v0.1); security baseline v0.1 (`SECURITY-BASELINE-v0.1.md`); project structure v0.2; high-fidelity page `HF-TEN-12-api-keys.html`; skill create-epic-lld v1.4 |
| Status | Draft v0.1, pass 1 (LLD only; pseudo-code files come after acceptance) |

**Test letters.** J means a unit test: pytest for the back end, Vitest for the front end (the letter is kept from the skill, although the stories' text says Jest). P is an API test (pytest), E is end-to-end (Playwright), C is a contract check, S is a security test.

**Platform security LLD.** The LLD of EPIC-SEC-01 is written in parallel. Platform classes are cited here by the names of its epic section 9c and its stories; a method name marked {blue}(suggested name){/blue} is fixed by that LLD, not here. Every security row keeps the `CR-baseline` mark of the epic: built ahead of the decision on formal security testing (G-2, Q-018).

## 2. Approach in plain words

| Rule | How this epic follows it |
|---|---|
| Reuse first | Guards, tenant scope, role rules, audit writer, repeat protection, rate limit and the standard error body are platform classes of EPIC-SEC-01. This epic names them and writes only the key rules. |
| Thin controllers | Both routers (`admin_api` and `recognition_api`) do route, guard, schema, one `KeyService` call. No repository and no database tool (rule B4). |
| One contract owner, one service | `KeyService` serves the console routes and the `/v1/api-keys` routes, so both give the same result (FR-008.4, B-09). The two apps only differ in how the caller is proved: session cookie or administrator-scope key. |
| Small classes | `KeyService` has three public methods (`list`, `create`, `revoke`); secret making, naming rules, limit rules, state rules, audit entry and last-used are separate classes, each under 250 lines with methods under 30. |
| The secret is never kept | The secret exists in the create reply and in the dialog while it is open. The table, the cache, the audit entry, the logs and the error body hold the hash or the prefix only. |
| Assume, never block | Tenant limit (PLT-02), tenant suspension (PLT-01), the alert owner and the device-API envelope (API-05) are reached through ports with stand-ins (section 8). |
| Format in one place | The key format is open (B-01). It is written only in `KeyFormatPolicy`; the page, the table and the check read it from there. |

## 3. Reuse and change register

Action words: keep (exists, unchanged), extend (exists as skeleton, add), new, reuse (platform class of EPIC-SEC-01 or another epic), add to platform (a class the platform LLD should hold).

| Item | Exists today? | Platform or domain | Action | Why |
|---|---|---|---|---|
| `backend/apps/admin_api/routers/workspace/keys_router.py` | Yes, skeleton with `APIRouter(prefix="/keys")` | Domain (M002) | Extend | The epic's 9c names it `api_keys_router.py`; the skeleton name is kept (starter code names it differently) and the prefix becomes `/api-keys` for `/admin/v1/api-keys` |
| `backend/apps/recognition_api/routers/keys/keys_router.py` | Yes, skeleton with `APIRouter(prefix="/keys")` | Domain (M002) | Extend | Same name as the epic; prefix becomes `/api-keys` for `/v1/api-keys` |
| `backend/apps/admin_api/main.py`, `backend/apps/recognition_api/main.py` | Yes, `create_app` raises NotImplementedError | Platform | Extend | One line each to mount the router |
| `backend/libs/api_keys/__init__.py` | Yes, empty `__all__` | Domain | Extend | Public door (rule B17) |
| `backend/libs/api_keys/` models, repositories, ports, policies, errors, services | No (only `__init__.py`) | Domain | New | Section 6 |
| `backend/libs/cache/__init__.py` | Yes, empty `__all__` | Platform | Extend | Export `KeyCacheService` |
| `backend/libs/cache/services/key_cache_service.py` | No | Platform | New (add to platform) | Listed in structure v0.2 (4.4) but not in the EPIC-SEC-01 9c list; needed by revoke and by the device check (section 11, D4) |
| `backend/libs/access/services/api_key_authentication_service.py` | No (`libs/access` has only `__init__.py`) | Platform (EPIC-SEC-01) | Reuse | Calls `KeyVerificationService.verify`; not built here |
| `backend/libs/cache/services/rate_limit_service.py` | No | Platform (EPIC-SEC-01) | Reuse | Counts calls per key per minute with the limit this epic returns |
| `backend/libs/audit/` (`AuditService.record`) | Door exists, empty | Platform (EPIC-SEC-01) | Reuse | Writes the audit entry; not built here. The epic's 9c says "existing"; it is an EPIC-SEC-01 deliverable |
| `TenantScopeService`, `RolePermissionPolicy`, `SessionAuthenticationService` | No | Platform (EPIC-SEC-01) | Reuse | Tenant from the session, roles 10001, 10002, 20001, 20002, session check |
| Secure token helper, repeat-protection and unit-of-work helpers, status-table helper, `BaseApiException`, no-store middleware, logging filter | No | Platform (EPIC-SEC-01) | Reuse | Names suggested by the platform epic; one owner each (section 11, D1) |
| `KeyService`, `KeyVerificationService` (named in EPIC-SEC-01 9c, US-SEC01-013) | No | Domain, shared by two epics | New here | Written once, in this epic. The platform epic supplies the secure token helper, not these files (section 11, D1) |
| `backend/config/api_keys.py` | No (`config/` has `.gitkeep`) | Domain | New | Settings (rule B12) |
| `source-code/.env.example` | Yes | Platform | Extend | Add the `API_KEYS_*` names |
| `backend/migrations/versions/0003_workspace_api_keys.py` | No (`versions/` has `.gitkeep`) | Domain | New | Table `api_keys`; shared revision 0003 with EPIC-TEN-04 and EPIC-TEN-06 |
| `backend/tests/data/seed_test_data.py`, `datasets.json` | Yes (skeleton, dry-run only) | Platform | Extend | Add the two-tenant key set |
| `backend/tests/api/`, `tests/e2e/`, `tests/security/` | Yes (`.gitkeep`) | Platform | Keep folders, new files | Slice F |
| `backend/scripts/check_structure.py`, `source-code/scripts/check.sh` | Yes | Platform | Keep | Run by `make check`; the dependency audit of EPIC-SEC-01 is the A06 control |
| `frontend/src/features/api-keys/` (folders and `index.ts`) | Yes, folders with `.gitkeep`; `index.ts` is `export {}` | Domain | Extend | Components, hooks, services, schemas, types |
| `frontend/src/app/(tenant)/sitesandkeys/apikeys/page.tsx` | No (`app/` has `.gitkeep`) | Domain | New | Route only (rule F1) |
| `frontend/src/constants/addressMap.ts`, `frontend/src/lib/time.ts` | No | Platform (shared) | New or reuse | First epic that needs them creates them |
| `frontend/src/components/console/SecretShownOnce/` | No (`console/` has `.gitkeep`) | Platform (shared) | New here | Named in structure v0.2 (1.2, 2.2); this is its first user |
| `TenantShell`, `components/ui` (Button, Input, Modal, Pill, Toast), `components/console/EmptyState`, `lib/api-client.ts`, session store, `features/auth` role | No (folders only) | Platform (shell and sign-in epics) | Assumed | Section 6.0 and 8 |

## 4. Architecture

### 4.1 Back end

```mermaid
flowchart TD
  subgraph apps
    A1[admin_api keys_router] --> D1[KeyAccessDependency]
    A2[recognition_api keys_router] --> D2[AdminScopeDependency]
    A3[recognition_api every device call] --> AUTH[ApiKeyAuthenticationService]
  end
  D1 --> KS[KeyService]
  D2 --> KS
  AUTH --> KV[KeyVerificationService]
  subgraph libs api_keys
    KS --> POL[policies: name, limit, state, revoke guard]
    KS --> SEC[KeySecretService]
    KS --> KA[KeyAuditService]
    KS --> REPO[ApiKeyRepository]
    KV --> PK[PresentedKeyService]
    KV --> REPO
    KV --> LU[LastUsedService]
    KV --> MON[KeyRefusalMonitorService]
    KS -.->|port| TL[TenantLimitPort]
    KV -.->|port| TS[TenantStatePort]
    MON -.->|port| AP[AlertPort]
  end
  KS --> KC[KeyCacheService]
  KV --> KC
  KA --> AUD[AuditService]
  REPO --> DB[(api_keys table)]
  KC --> R[(Redis 60 s)]
```

Layers (rule B3): apps use `access` (core), which uses `api_keys` (domain), which uses `cache`, `audit`, `database` (technical) and `common` (base). `api_keys` never imports `tenants`: the tenant limit and the tenant state come through ports that the app wiring fills. `tenants` (EPIC-PLT-01) may call `libs.cache.KeyCacheService.delete_for_tenant` directly because `cache` is a lower layer than both.

### 4.2 Status diagram: a key

A key has two states. Revoked is final: there is no way back (AC-SEC-TEN-12-08). A tenant that is suspended does not change the key state; its device calls are refused by `TenantStatePort` (P-D4).

```mermaid
stateDiagram-v2
  [*] --> Active: create (secret shown once)
  Active --> Active: used on a device call (last used updated, at most once a minute)
  Active --> Revoked: revoke (console or administrator-scope key)
  Revoked --> Revoked: revoke again (same reply, no change)
  Revoked --> [*]
```

### 4.3 Front-end folders

```text
frontend/src/
  app/(tenant)/sitesandkeys/apikeys/page.tsx      route only, renders ApiKeysPage
  constants/addressMap.ts                          ROUTES.apiKeys (shared)
  lib/time.ts                                      formatLastUsed, UTC to IST (shared)
  components/console/SecretShownOnce/              shared: read-only secret field with Copy
  features/api-keys/
    components/ApiKeysPage/  KeyTable/  CreateKeyDialog/  SecretShownOnceDialog/  RevokeKeyDialog/  ViewerNotice/
    hooks/     useApiKeys.ts  useCreateApiKey.ts  useRevokeApiKey.ts  useCanManageKeys.ts  api-keys.keys.ts
    services/  api-keys.service.ts
    schemas/   keySchema.ts
    types/     api-keys.types.ts
    index.ts
```

## 5. Data

The schema is in the foundation data model (HLD v0.9 Annex C and A.3); it is not repeated. This epic owns the table `api_keys` and writes `admin_audit_log` through `AuditService`.

| Story | Reads | Writes |
|---|---|---|
| US-TEN05-001 | `api_keys` (read: `key_prefix`, `name`, `scope`, `rate_limit_rpm`, `is_active`, `last_used_at`, `revoked_at`, `tenant_id`) | - |
| US-TEN05-002 | `api_keys` (insert) | `admin_audit_log` (insert, same transaction) |
| US-TEN05-003 | `api_keys` (read, update `is_active`, `revoked_at`) | `admin_audit_log` (insert); Redis key entry (delete) |
| US-TEN05-004 | `api_keys` (read by `key_id`; update `last_used_at`); Redis key entry (read, write) | Redis refusal counters; alert through `AlertPort` |
| US-TEN05-005 | `api_keys` (read, insert) | `admin_audit_log` (insert) |
| US-TEN05-006 | `api_keys` (update) | `admin_audit_log` (insert, also for the refused self-revoke); Redis key entry (delete) |
| US-TEN05-007 to 011 | None: the screen writes no table; it sends the contract calls | Browser memory only (the secret, while its dialog is open) |
| US-TEN05-012 to 014 | `api_keys`, `admin_audit_log` (test data of two tenants) | - |

{blue}Columns added to the HLD table (to confirm): `tenant_id`, `created_at`, `created_by`, and a unique name per tenant. The HLD column `is_active` is shown as `state` (`active` or `revoked`).{/blue} The audit entry uses {blue}suggested action codes `api_key.created`, `api_key.revoked`, `api_key.refused`{/blue}, the target `api_key:<key_id>` and a detail of name, prefix, scope, limit and result (section 8.3).

## 6. Slices

### 6.0 Thin shared foundation

What every slice stands on. Items marked Reuse are built by another epic and are not sub-tasks here. Each file below has its `test_*.py` or `*.test.tsx` beside it (rule G7); test files are listed as rows only when they are a story of their own (slice F).

| Item | Owner | Used by | Stand-in until it exists |
|---|---|---|---|
| `AuditService.record`, audit log model and repository | EPIC-SEC-01 (US-SEC01-018) | `KeyAuditService` | `FakeAuditService` in the tests |
| `TenantScopeService` (tenant from session), `SessionAuthenticationService` | EPIC-SEC-01 (US-SEC01-001, 002), EPIC-LGN-01 | `KeyAccessDependency` | Fake session with a tenant and a role |
| `RolePermissionPolicy` (roles 10001, 10002, 20001, 20002) | EPIC-SEC-01 (US-SEC01-001, 003) | `KeyAccessDependency` | Permission table in the test fake |
| `ApiKeyAuthenticationService`, `api_key_dependency`, `rate_limit_dependency`, `RateLimitService` | EPIC-SEC-01 (US-SEC01-001, 011) | `AdminScopeDependency`; the limit this epic returns | Fake caller and in-memory counter |
| Secure token helper (suggested name), repeat-protection and unit-of-work helpers, status-table helper | EPIC-SEC-01 (US-SEC01-009, 010, 013) | `KeySecretService`, `KeyService`, `KeyStatePolicy` | `secrets` of the standard library, an in-memory key store |
| `BaseApiException` and the exception handler, no-store middleware, logging filter | EPIC-SEC-01 (US-SEC01-017, 021, 026) | All exceptions of `libs/api_keys`, `ApiKeyPresenter` | One handler in the tests |
| Request-schema rules | EPIC-SEC-01 (US-SEC01-005) | `CreateKeyRequestSchema` | Plain Pydantic |
| Alert hook | EPIC-SEC-01 (US-SEC01-019) | `KeyRefusalMonitorService` | `LogAlertService` (this epic) |
| Front-end frame `TenantShell`, `components/ui` Button, Input, Modal, Pill, Toast, `components/console/EmptyState`, `lib/api-client.ts`, session store | Shell and sign-in epics (first to need them) | All components of `features/api-keys` | Vitest renders components with a test wrapper |
| Ported stylesheet: HF `hf-tokens.css` and `hf-ui.css` as `frontend/tokens/` and Tailwind classes (rule F11) | Shell epic | All TEN-12 blocks (card, table, badge, modal, alert, btn) | Tokens copied from `HF-Mockups/HighFidelityMockups/03-Tenant-Admin/assets` |

The back-end files that carry the table, the repository, the ports and the settings are rows of slice A. They are built first (section 9).

### 6.1 Slice A: open the page and read the key list (HF `main`, `empty-list`, Viewer notice)

Stories: US-TEN05-001, 007, 011. HF screen: TEN-12 `main` (picture `TEN-12-api-keys_main.png`) and `empty-list`; the Viewer state is the hidden `viewer-note` block of the same page.

**HF blocks and the component that draws each**

| HF block (page `HF-TEN-12-api-keys.html`) | Drawn by | Story |
|---|---|---|
| Read only note (`viewer-note`, alert info, hidden for the Tenant Admin) | `ViewerNotice` | US-TEN05-011 |
| Page head "API Keys", sub-line and breadcrumb | `TenantShell` (shared) + `ApiKeysPage` | US-TEN05-007 |
| Create key button (`adm-only`) | `ApiKeysPage` with `components/ui` Button, shown when `useCanManageKeys` is true | US-TEN05-007 |
| Table card: Key prefix (mono), Name, Limit "120 / min", State badge (green Active, red Revoked), Last used, Actions | `KeyTable` with `components/ui` Pill | US-TEN05-007 |
| Revoke text button per active row (`adm-only`, danger colour); "-" on a revoked row | `KeyTable.renderRow` | US-TEN05-007 |
| Empty list ("No API keys yet", Create key) | `KeyTable` with `components/console/EmptyState` | US-TEN05-007 |
| Failure of the list call (message and Retry) | `KeyTable` error state | US-TEN05-007 |

**Files**

| File | Keep / extend / new | Class and methods | Story | Contract | Sub-task | Note |
|---|---|---|---|---|---|---|
| `backend/libs/api_keys/models/api_key_model.py` | New | ApiKeyModel | US-TEN05-001 | C-TEN05-01 | `ST-TEN05-001-BE-01` | Table `api_keys` (HLD A.3): `key_id` (public part), `name`, `key_prefix`, `key_hash`, `scope`, `rate_limit_rpm`, `is_active`, `last_used_at`, `revoked_at`. {blue}Adds `tenant_id` (flat tenant model, FR-007.3), `created_at`, `created_by`; unique `key_hash` and `key_id`; unique `(tenant_id, lower(name))`; index `(tenant_id, is_active)` (Annex C).{/blue} |
| `backend/migrations/versions/0003_workspace_api_keys.py` | New | (Alembic revision): `upgrade`, `downgrade` | US-TEN05-001 | C-TEN05-01 | `ST-TEN05-001-BE-02` | Annex C.7 puts `sites`, `groups`, `site_policies` and `api_keys` in one revision 0003. The first of the three epics to build it creates the revision; the others add a later one (section 11, D3). Folder holds only `.gitkeep` today. |
| `backend/libs/api_keys/models/key_view_model.py` | New | KeyView, CreatedKey, VerifiedKey: `from_row` | US-TEN05-001 | C-TEN05-01 | `ST-TEN05-001-BE-03` | Plain dataclasses, not a table; named `_model.py` for the suffix rule. They carry a key between the library and both apps, so the two routers show the same result (B-09). No hash field. |
| `backend/libs/api_keys/repositories/api_key/contract.py` | New | ApiKeyRepository (Protocol): `list_for_tenant`, `get_for_tenant`, `find_by_key_id`, `add`, `count_active`, `name_exists`, `mark_revoked`, `touch_last_used` | US-TEN05-001 | C-TEN05-01 | `ST-TEN05-001-BE-04` | The promise the services depend on (rule B5). Every method but `find_by_key_id` takes `tenant_id` from the verified caller. `find_by_key_id` is the sign-in lookup that finds the tenant from the key; it is used only by `KeyVerificationService`. |
| `backend/libs/api_keys/repositories/api_key/database.py` | New | DatabaseApiKeyRepository: the same eight methods | US-TEN05-001 | C-TEN05-01 | `ST-TEN05-001-BE-05` | Parameterised SQLAlchemy only; tenant filter on every tenant query (platform repository rules, AC-SEC-PLT-02). Never selects `key_hash` into a `KeyView`; the hash is read only by `find_by_key_id` for `VerifiedKey` building. |
| `backend/libs/api_keys/repositories/api_key/__init__.py` | New | (exports) | US-TEN05-001 | C-TEN05-01 | `ST-TEN05-001-BE-06` | Folder per entity (rule B5). |
| `backend/libs/api_keys/ports/tenant_limit_port.py` | New | TenantLimitPort (Protocol): `get_max_rpm` | US-TEN05-001 | C-TEN05-01 | `ST-TEN05-001-BE-07` | The interface to EPIC-PLT-02 (the tenant's highest requests-per-minute limit). `api_keys` and `tenants` are domain peers, so the app wiring fills the port (rule B3). |
| `backend/libs/api_keys/services/default_tenant_limit_service.py` | New | DefaultTenantLimitService: `get_max_rpm` | US-TEN05-001 | C-TEN05-01 | `ST-TEN05-001-BE-08` | Stand-in until PLT-02 has the limit: returns `ApiKeySettings.default_tenant_max_rpm` (HLD A.3 default 600). |
| `backend/config/api_keys.py` | New | ApiKeySettings: `load` | US-TEN05-001 | C-TEN05-01 | `ST-TEN05-001-BE-09` | Default tenant maximum, default key limit, maximum keys, cache seconds (60), last-used interval (60), refusal alert threshold and window, secret length. Read from the environment (rule B12). `config/` holds only `.gitkeep` today. |
| `source-code/.env.example` | Extend | (settings list): add `API_KEYS_*` names | US-TEN05-001 | C-TEN05-01 | `ST-TEN05-001-BE-10` | File exists; names only, never values (rule G11). |
| `backend/libs/api_keys/services/key_service.py` | New | KeyService: `list` | US-TEN05-001 | C-TEN05-01 | `ST-TEN05-001-BE-11` | One class file for stories 001, 002, 003 and 006; split before 250 lines (section 6.6). |
| `backend/apps/admin_api/schemas/workspace/key_list_response_schema.py` | New | KeyItemSchema, KeyListResponseSchema: `from_view` | US-TEN05-001 | C-TEN05-01 | `ST-TEN05-001-BE-12` | Reply shape (rule B8): `keys[]`, `tenant_limit_rpm`, `next_cursor`. `id` carries the public `key_id`; the internal row id never leaves the server (section 11, D2). |
| `backend/apps/admin_api/presenters/api_key_presenter.py` | New | ApiKeyPresenter: `present_list` | US-TEN05-001 | C-TEN05-01 | `ST-TEN05-001-BE-13` | Shapes the reply; state `active` or `revoked` from `is_active`; leaves out the hash and `tenant_id`. Methods for create and revoke are added in slices B and C. |
| `backend/apps/admin_api/dependencies/key_access_dependency.py` | New | KeyAccessDependency: `require_read`; `build_key_service` | US-TEN05-001 | C-TEN05-01 | `ST-TEN05-001-BE-14` | Thin guard (rule B4): calls the session guard, `RolePermissionPolicy` and `TenantScopeService` of EPIC-SEC-01. Tenant Admin and Viewer may read; platform users 10001 and 10002 are refused. `build_key_service` wires the ports (stand-ins today). |
| `backend/apps/admin_api/routers/workspace/keys_router.py` | Extend | keys_router: `list_keys` | US-TEN05-001 | C-TEN05-01 | `ST-TEN05-001-BE-15` | Skeleton exists with `APIRouter(prefix="/keys")`. The epic's 9c calls the file `api_keys_router.py`; the skeleton name is kept and the prefix becomes `/api-keys` to give `/admin/v1/api-keys` (Annex D.4). Section 3 records the rename. |
| `backend/apps/admin_api/main.py` | Extend | create_app: `include keys router` | US-TEN05-001 | C-TEN05-01 | `ST-TEN05-001-BE-16` | Skeleton raises `NotImplementedError`. Only the one line that mounts the router is this epic's; the rest belongs to EPIC-SEC-01 and EPIC-LGN-01. |
| `backend/libs/api_keys/__init__.py` | Extend | (public door): `__all__` | US-TEN05-001 | C-TEN05-01..07 | `ST-TEN05-001-BE-17` | Skeleton has an empty `__all__`. Exports `KeyService`, `KeyVerificationService`, `KeyView`, `CreatedKey`, `VerifiedKey`, `TenantLimitPort`, `TenantStatePort`, `AlertPort`, `KeyRefusedException` (rule B17). |
| `frontend/src/app/(tenant)/sitesandkeys/apikeys/page.tsx` | New | page (thin): default export | US-TEN05-007 | C-TEN05-01 | `ST-TEN05-007-FE-01` | Renders `ApiKeysPage` (rules F1, F7 exception). `src/app/` holds only `.gitkeep` today. |
| `frontend/src/constants/addressMap.ts` | New or extend | ROUTES: `apiKeys` | US-TEN05-007 | C-TEN05-01 | `ST-TEN05-007-FE-02` | Shared file, rule F18: `/sitesandkeys/apikeys`. The first epic that needs it creates it; this epic adds one entry. |
| `frontend/src/features/api-keys/types/api-keys.types.ts` | New | ApiKey, ApiKeyList, CreateKeyInput, CreatedKeyReply | US-TEN05-007 | C-TEN05-01 | `ST-TEN05-007-FE-03` | Shapes of C-TEN05-01 and 02 as the screen reads them. |
| `frontend/src/features/api-keys/services/api-keys.service.ts` | New | api-keys.service: `listKeys` | US-TEN05-007 | C-TEN05-01 | `ST-TEN05-007-FE-04` | Calls `lib/api-client.ts`; the page never imports the client (rule F8). `createKey` and `revokeKey` are added in slices B and C. |
| `frontend/src/features/api-keys/hooks/api-keys.keys.ts` | New | apiKeysKeys (query keys) | US-TEN05-007 | C-TEN05-01 | `ST-TEN05-007-FE-05` | One place for the TanStack Query keys. |
| `frontend/src/features/api-keys/hooks/useApiKeys.ts` | New | useApiKeys | US-TEN05-007 | C-TEN05-01 | `ST-TEN05-007-FE-06` | TanStack Query hook over `listKeys`; returns loading, list, empty and error states. |
| `frontend/src/lib/time.ts` | New or reuse | formatIst: `formatLastUsed` | US-TEN05-007 | C-TEN05-01 | `ST-TEN05-007-FE-07` | Last used is stored in UTC and shown in IST (story 001 rule). Shared helper; reuse if another epic made it first. |
| `frontend/src/features/api-keys/components/KeyTable/KeyTable.tsx` | New | KeyTable: `render`, `renderRow` | US-TEN05-007 | C-TEN05-01 | `ST-TEN05-007-FE-08` | Draws the HF table card and the empty-list block. Names are text children only, never `dangerouslySetInnerHTML` (AC-SEC-TEN-12-10). Folder has `index.ts` (rule F2). |
| `frontend/src/features/api-keys/components/ApiKeysPage/ApiKeysPage.tsx` | New | ApiKeysPage: `render`, `handleOpenCreate`, `handleOpenRevoke` | US-TEN05-007 | C-TEN05-01 | `ST-TEN05-007-FE-09` | The screen: page head, Create key button, `KeyTable`, three dialogs. Holds only which dialog is open; never a copy of the list (rule F9). |
| `frontend/src/features/api-keys/index.ts` | Extend | (public door): export `ApiKeysPage` | US-TEN05-007 | C-TEN05-01 | `ST-TEN05-007-FE-10` | Skeleton is `export {}` (rule F7). |
| `frontend/tests/e2e/api-keys.spec.ts` | New | Playwright specs: main, empty list, create, secret, revoke, viewer | US-TEN05-007 | C-TEN05-01 | `ST-TEN05-007-FE-11` | One spec file for stories 007 to 011 (the E cases); the UX cases are in `tests/ux` and `tests/visual` (section 10). |
| `frontend/src/features/api-keys/hooks/useCanManageKeys.ts` | New | useCanManageKeys | US-TEN05-011 | C-TEN05-01 | `ST-TEN05-011-FE-01` | Reads the role from `features/auth` (EPIC-LGN-01): true for Tenant Admin 20001 only. Hides buttons; the server is the control (AC-SEC-TEN-12-01). |
| `frontend/src/features/api-keys/components/ViewerNotice/ViewerNotice.tsx` | New | ViewerNotice: `render` | US-TEN05-011 | C-TEN05-01 | `ST-TEN05-011-FE-02` | HF `viewer-note` block (alert info, "Read only"). {blue}A second feature (policy) draws the same notice: promote to `components/console/ReadOnlyNotice` when both are built (rule F5).{/blue} |

**Steps: `KeyService.list`** (US-TEN05-001, C-TEN05-01)

| Step | Detail | Depends on |
|---|---|---|
| 1 | Take the tenant from the verified caller (never from the request); the guard has already refused a platform user | `KeyAccessDependency.require_read`, `TenantScopeService.resolve_tenant` (suggested name) |
| 2 | Read the tenant's keys, newest first, page by cursor (default 50, maximum 200); tenant filter inside the repository | `DatabaseApiKeyRepository.list_for_tenant` |
| 3 | Read the tenant's highest limit | `TenantLimitPort.get_max_rpm` |
| 4 | Build `KeyView` rows without the hash and return them with `tenant_limit_rpm` | `KeyView.from_row`, `ApiKeyPresenter.present_list` |

**Steps: `ApiKeysPage.render`** (US-TEN05-007)

| State | What is drawn |
|---|---|
| Loading | Skeleton rows in the table card |
| List | `KeyTable` rows; Create key and Revoke shown only when `useCanManageKeys` is true |
| Empty | "No API keys yet" block with Create key (Tenant Admin) or the text only (Viewer) |
| Error | Message and Retry (`SERVICE_UNAVAILABLE`) |

```mermaid
sequenceDiagram
  participant B as Browser ApiKeysPage
  participant R as keys_router
  participant G as KeyAccessDependency
  participant S as KeyService
  participant P as ApiKeyRepository
  B->>R: GET /admin/v1/api-keys (session cookies)
  R->>G: require_read
  G-->>R: tenant and role, or UNAUTHORIZED or FORBIDDEN
  R->>S: list(tenant, cursor, limit)
  S->>P: list_for_tenant(tenant)
  P-->>S: rows without hash
  S-->>R: KeyView list and tenant limit
  R-->>B: data.keys and data.tenant_limit_rpm
```

### 6.2 Slice B: create a key and show the secret once (HF `create-key`, `secret-shown-once`, `copy-confirmation`)

Stories: US-TEN05-002, 008, 009. HF screens: TEN-12 `create-key` (`TEN-12-api-keys_create-key.png`), `secret-shown-once` (`..._secret-shown-once.png`) and `copy-confirmation`.

**HF blocks and the component that draws each**

| HF block | Drawn by | Story |
|---|---|---|
| Modal "Create an API key": Name field (required, help "For example the terminal or application that will use it.") | `CreateKeyDialog` with `components/ui` Modal and Input | US-TEN05-008 |
| Field "Requests per minute" (number, default 120, help "Up to the limit the platform administrator set for your tenant.") | `CreateKeyDialog`; the highest value comes from `tenant_limit_rpm` | US-TEN05-008 |
| Error line under a field (`err`, red) | `CreateKeyDialog.showFieldError` (message from the server, shown as text) | US-TEN05-008 |
| Cancel and Create key buttons | `CreateKeyDialog.handleSubmit` | US-TEN05-008 |
| Modal "Copy the secret now" with warning alert "Shown once" | `SecretShownOnceDialog` | US-TEN05-009 |
| Read-only mono secret field and Copy button; "Copied to the clipboard." (state `copy-confirmation`) | `SecretShownOnce` (shared) | US-TEN05-009 |
| Button "I have saved it" | `SecretShownOnceDialog.handleClose` | US-TEN05-009 |
| Toast after create | `components/ui` Toast (shared) | US-TEN05-008 |

**Files**

| File | Keep / extend / new | Class and methods | Story | Contract | Sub-task | Note |
|---|---|---|---|---|---|---|
| `backend/libs/api_keys/policies/key_format_policy.py` | New | KeyFormatPolicy: `new_key_id`, `compose`, `split` | US-TEN05-002 | C-TEN05-02 | `ST-TEN05-002-BE-01` | The only place that knows the key format (B-01 is open). Suggested: header value `<key_id>.<secret>`, `key_id` is a short public id with the `fdk_` prefix, `key_prefix` its first 8 characters. A different decision changes this file only. |
| `backend/libs/api_keys/services/key_secret_service.py` | New | KeySecretService: `generate`, `hash_secret`, `matches` | US-TEN05-002 | C-TEN05-02 | `ST-TEN05-002-BE-02` | Draws at least 32 random characters through the secure token helper of `libs/common` (EPIC-SEC-01, US-SEC01-013); SHA-256 of the full key; `matches` uses a constant-time compare. |
| `backend/libs/api_keys/policies/key_name_policy.py` | New | KeyNamePolicy: `validate` | US-TEN05-002 | C-TEN05-02 | `ST-TEN05-002-BE-03` | {blue}3 to 60 characters, plain text, no markup characters, unique in the tenant (B-04).{/blue} Names the field on refusal. |
| `backend/libs/api_keys/policies/key_limit_policy.py` | New | KeyLimitPolicy: `check` | US-TEN05-002 | C-TEN05-02 | `ST-TEN05-002-BE-04` | Whole number from 1 to the tenant's highest limit read at the moment of the call (never from the browser). |
| `backend/libs/api_keys/errors/invalid_key_field_exception.py` | New | InvalidKeyFieldException: `to_body` | US-TEN05-002 | C-TEN05-02 | `ST-TEN05-002-BE-05` | VALIDATION_ERROR naming the field (HTTP 400); extends `BaseApiException` of `libs/common` (EPIC-SEC-01). |
| `backend/libs/api_keys/errors/key_limit_reached_exception.py` | New | KeyLimitReachedException | US-TEN05-002 | C-TEN05-02 | `ST-TEN05-002-BE-06` | {blue}KEY_LIMIT_REACHED, suggested maximum 50 active keys per tenant (B-04).{/blue} |
| `backend/libs/api_keys/services/key_audit_service.py` | New | KeyAuditService: `record_created`, `record_revoked`, `record_refused` | US-TEN05-002 | C-TEN05-02, 03, 06 | `ST-TEN05-002-BE-07` | Builds the audit entry (who, what: name and prefix, when, result; never the secret) and calls `AuditService.record` of EPIC-SEC-01 inside the caller's transaction. |
| `backend/libs/api_keys/services/key_service.py` | New | KeyService: `create`, `_validate_new`, `_persist` | US-TEN05-002 | C-TEN05-02 | `ST-TEN05-002-BE-08` | Same file as ST-TEN05-001. Uses the repeat-protection and unit-of-work helpers of EPIC-SEC-01: key row and audit row in one transaction. |
| `backend/apps/admin_api/schemas/workspace/create_key_request_schema.py` | New | CreateKeyRequestSchema: `validate_fields` | US-TEN05-002 | C-TEN05-02 | `ST-TEN05-002-BE-09` | Type, length and range check at the door (rule B8; platform request-schema rules). Unknown fields refused. |
| `backend/apps/admin_api/schemas/workspace/created_key_response_schema.py` | New | CreatedKeyResponseSchema: `from_created` | US-TEN05-002 | C-TEN05-02 | `ST-TEN05-002-BE-10` | `data.key` plus `data.secret`; the secret is a field of this one schema only. |
| `backend/apps/admin_api/presenters/api_key_presenter.py` | Extend (new in slice A) | ApiKeyPresenter: `present_created` | US-TEN05-002 | C-TEN05-02 | `ST-TEN05-002-BE-11` | Shapes the 201 reply and sets `Cache-Control: no-store` (AC-SEC-TEN-12-06). |
| `backend/apps/admin_api/dependencies/key_access_dependency.py` | Extend (new in slice A) | KeyAccessDependency: `require_write` | US-TEN05-002 | C-TEN05-02 | `ST-TEN05-002-BE-12` | Tenant Admin 20001 only. A Viewer, a platform user or a refused session gets the standard error and `KeyAuditService.record_refused` writes the attempt. |
| `backend/apps/admin_api/routers/workspace/keys_router.py` | Extend | keys_router: `create_key` | US-TEN05-002 | C-TEN05-02 | `ST-TEN05-002-BE-13` | Reads the `Idempotency-Key` header, one `KeyService.create` call, returns 201. |
| `frontend/src/features/api-keys/schemas/keySchema.ts` | New | keySchema (zod): name, rate_limit_rpm | US-TEN05-008 | C-TEN05-02 | `ST-TEN05-008-FE-01` | Name 3 to 60 characters, no markup characters; limit whole number from 1 to `tenant_limit_rpm`. For comfort only; the server decides (rule F10). |
| `frontend/src/features/api-keys/hooks/useCreateApiKey.ts` | New | useCreateApiKey | US-TEN05-008 | C-TEN05-02 | `ST-TEN05-008-FE-02` | TanStack mutation; one new Idempotency-Key per press; `gcTime` 0 so the secret is not kept in the mutation cache; on success refreshes the list, never writes the secret into it. |
| `frontend/src/features/api-keys/services/api-keys.service.ts` | Extend (new in slice A) | api-keys.service: `createKey` | US-TEN05-008 | C-TEN05-02 | `ST-TEN05-008-FE-03` | Sends name, limit and the Idempotency-Key header. |
| `frontend/src/features/api-keys/components/CreateKeyDialog/CreateKeyDialog.tsx` | New | CreateKeyDialog: `render`, `handleSubmit`, `showFieldError` | US-TEN05-008 | C-TEN05-02 | `ST-TEN05-008-FE-04` | HF state `create-key` (name, requests per minute default 120 {blue}(default open, B-02){/blue}, help and `err` lines). Button disabled while sending. |
| `frontend/src/components/console/SecretShownOnce/SecretShownOnce.tsx` | New (shared) | SecretShownOnce: `render`, `handleCopy` | US-TEN05-009 | C-TEN05-02 | `ST-TEN05-009-FE-01` | The read-only mono field with Copy and "Copied to the clipboard." (HF `copy-confirmation`). Reachable by keyboard (HLD 15). Listed in the structure doc under `components/console`. |
| `frontend/src/features/api-keys/components/SecretShownOnceDialog/SecretShownOnceDialog.tsx` | New | SecretShownOnceDialog: `render`, `handleClose` | US-TEN05-009 | C-TEN05-02 | `ST-TEN05-009-FE-02` | HF state `secret-shown-once`: warning alert "Shown once", the shared field, button "I have saved it". `handleClose` clears the secret. |
| `frontend/src/features/api-keys/components/ApiKeysPage/ApiKeysPage.tsx` | Extend (new in slice A) | ApiKeysPage: `handleCreated`, `handleSecretClose` | US-TEN05-009 | C-TEN05-02 | `ST-TEN05-009-FE-03` | Holds the secret in one `useState` only while the dialog is open and sets it to `null` on close (AC-SEC-TEN-12-06). |

**Steps: `KeyService.create`** (US-TEN05-002, C-TEN05-02)

| Step | Detail | Depends on |
|---|---|---|
| 1 | Role and tenant already checked by the guard: Tenant Admin only; Viewer, platform user and device key refused and the refusal audited | `KeyAccessDependency.require_write`, `KeyAuditService.record_refused` |
| 2 | Look up the Idempotency-Key; if seen, return the first key without a secret (the secret is not stored) | repeat-protection helper (EPIC-SEC-01) |
| 3 | Validate name (length, plain text, unique) and limit (whole number, 1 to the tenant's highest, read now); count active keys against the maximum | `KeyNamePolicy.validate`, `KeyLimitPolicy.check`, `TenantLimitPort.get_max_rpm`, `ApiKeyRepository.count_active` |
| 4 | Draw the secret from the secure random source, compose the key, build the prefix, hash the full key (SHA-256) | `KeySecretService.generate`, `KeyFormatPolicy.compose`, `KeySecretService.hash_secret` |
| 5 | In one transaction store the row and the audit entry; roll both back on any failure | `ApiKeyRepository.add`, `KeyAuditService.record_created`, unit-of-work helper |
| 6 | Return `CreatedKey` (view and secret); the presenter adds `Cache-Control: no-store` and the router answers 201 | `ApiKeyPresenter.present_created` |

The method is split into `create`, `_validate_new` and `_persist`, each under 30 lines.

**Steps: `KeySecretService.generate`**

| Step | Detail | Depends on |
|---|---|---|
| 1 | Ask the secure token helper for at least 32 random characters {blue}(B-04){/blue} | secure token helper (EPIC-SEC-01) |
| 2 | Compose the presented key `<key_id>.<secret>` {blue}(B-01){/blue} | `KeyFormatPolicy.compose` |
| 3 | Hash the presented key with SHA-256 and return the hash with the secret; the caller stores only the hash | `KeySecretService.hash_secret` |

**Steps: `CreateKeyDialog.handleSubmit`** (US-TEN05-008)

| Step | Detail | Depends on |
|---|---|---|
| 1 | Check name and limit with the zod schema (comfort only) | `keySchema` |
| 2 | Disable the button; make one new Idempotency-Key for this press | `useCreateApiKey` |
| 3 | Send; on VALIDATION_ERROR show the message beside the named field as text and enable the button | `api-keys.service.createKey`, `CreateKeyDialog.showFieldError` |
| 4 | On success close the dialog, hand the secret to the page, refresh the list | `ApiKeysPage.handleCreated` |

**Steps: `SecretShownOnceDialog.handleClose`** (US-TEN05-009)

| Step | Detail | Depends on |
|---|---|---|
| 1 | Clear the secret held by the page and reset the mutation | `ApiKeysPage.handleSecretClose`, `useCreateApiKey` |
| 2 | Close the dialog; the secret is in no address, history, store or cache after this step | - |

```mermaid
sequenceDiagram
  participant B as CreateKeyDialog
  participant R as keys_router
  participant G as KeyAccessDependency
  participant S as KeyService
  participant K as KeySecretService
  participant P as ApiKeyRepository
  participant A as KeyAuditService
  B->>R: POST /admin/v1/api-keys name, limit, Idempotency-Key
  R->>G: require_write
  G-->>R: tenant, or FORBIDDEN and refusal audited
  R->>S: create(tenant, name, limit, idempotency key)
  S->>S: validate name and limit
  S->>K: generate()
  K-->>S: key, hash
  S->>P: add(tenant, hash, prefix, name, scope, limit)
  S->>A: record_created(name, prefix)
  S-->>R: CreatedKey
  R-->>B: 201 data.key and data.secret, Cache-Control no-store
  B->>B: SecretShownOnceDialog shows the secret once
```

### 6.3 Slice C: revoke a key at once (HF `revoke-confirmation`)

Stories: US-TEN05-003, 010. HF screen: TEN-12 `revoke-confirmation` (`TEN-12-api-keys_revoke-confirmation.png`).

**HF blocks and the component that draws each**

| HF block | Drawn by | Story |
|---|---|---|
| Modal "Revoke the key fdk_8f2a?" and the text "Revoking takes effect at once. ... can no longer send checks until you give it a new key." | `RevokeKeyDialog` (key name and prefix as text) | US-TEN05-010 |
| Cancel and Revoke key (danger) buttons | `RevokeKeyDialog.handleConfirm` | US-TEN05-010 |
| Row turns to the red Revoked badge, the Revoke button goes | `KeyTable.renderRow` after the list refresh | US-TEN05-010 |

**Files**

| File | Keep / extend / new | Class and methods | Story | Contract | Sub-task | Note |
|---|---|---|---|---|---|---|
| `backend/libs/api_keys/policies/key_state_policy.py` | New | KeyStatePolicy: `can_revoke` | US-TEN05-003 | C-TEN05-03 | `ST-TEN05-003-BE-01` | Transition table: Active to Revoked only; Revoked to Active is never allowed (reuses the status-table helper of EPIC-SEC-01, US-SEC01-009). |
| `backend/libs/api_keys/errors/key_not_found_exception.py` | New | KeyNotFoundException | US-TEN05-003 | C-TEN05-03 | `ST-TEN05-003-BE-02` | NOT_FOUND (HTTP 404); the same answer for an unknown id and a key of another tenant. |
| `backend/libs/cache/services/key_cache_service.py` | New (add to platform) | KeyCacheService: `get`, `put`, `delete`, `delete_for_tenant` | US-TEN05-003 | C-TEN05-03 | `ST-TEN05-003-BE-03` | Redis, 60 seconds, holds hash, tenant, scope, limit, state; never the secret. Listed in the structure doc, not in the EPIC-SEC-01 9c list (section 11, D4). |
| `backend/libs/cache/__init__.py` | Extend | (public door): export `KeyCacheService` | US-TEN05-003 | C-TEN05-03 | `ST-TEN05-003-BE-04` | Skeleton has an empty `__all__`. |
| `backend/libs/api_keys/services/key_service.py` | Extend (new in slice A) | KeyService: `revoke` | US-TEN05-003 | C-TEN05-03 | `ST-TEN05-003-BE-05` | Same file. State, `revoked_at`, audit row in one transaction; cache entry deleted after commit. |
| `backend/apps/admin_api/presenters/api_key_presenter.py` | Extend (new in slice A) | ApiKeyPresenter: `present_revoked` | US-TEN05-003 | C-TEN05-03 | `ST-TEN05-003-BE-06` | Same reply shape as list; state `revoked`. |
| `backend/apps/admin_api/routers/workspace/keys_router.py` | Extend | keys_router: `revoke_key` | US-TEN05-003 | C-TEN05-03 | `ST-TEN05-003-BE-07` | `DELETE /admin/v1/api-keys/{id}`; one service call; second revoke gives the same reply. |
| `frontend/src/features/api-keys/services/api-keys.service.ts` | Extend (new in slice A) | api-keys.service: `revokeKey` | US-TEN05-010 | C-TEN05-03 | `ST-TEN05-010-FE-01` | Sends the key id. |
| `frontend/src/features/api-keys/hooks/useRevokeApiKey.ts` | New | useRevokeApiKey | US-TEN05-010 | C-TEN05-03 | `ST-TEN05-010-FE-02` | TanStack mutation; refreshes the list so the row shows Revoked. |
| `frontend/src/features/api-keys/components/RevokeKeyDialog/RevokeKeyDialog.tsx` | New | RevokeKeyDialog: `render`, `handleConfirm` | US-TEN05-010 | C-TEN05-03 | `ST-TEN05-010-FE-03` | HF state `revoke-confirmation`: title "Revoke the key <prefix>?", text, Cancel and Revoke key (danger). Button disabled after the first press (AC-SEC-TEN-12-09). |

**Steps: `KeyService.revoke`** (US-TEN05-003, C-TEN05-03)

| Step | Detail | Depends on |
|---|---|---|
| 1 | Guard: session, Tenant Admin role, tenant of the key; a key of another tenant is NOT_FOUND | `KeyAccessDependency.require_write`, `ApiKeyRepository.get_for_tenant` |
| 2 | If the key is already revoked, return the same reply and change nothing | `KeyStatePolicy.can_revoke` |
| 3 | In one transaction set `is_active` false and `revoked_at`, and write the audit entry | `ApiKeyRepository.mark_revoked`, `KeyAuditService.record_revoked` |
| 4 | After the commit delete the cache entry of the key, so the next call is refused at once | `KeyCacheService.delete` |
| 5 | Return the revoked key | `ApiKeyPresenter.present_revoked` |

Two administrators revoking the same key at once: the second sees `is_active` false in step 2 and gets the same reply; one audit entry is written because step 3 is guarded by the state row lock.

**Steps: `RevokeKeyDialog.handleConfirm`**

| Step | Detail | Depends on |
|---|---|---|
| 1 | Disable the button; send the key id | `useRevokeApiKey` |
| 2 | On success close, refresh the list, show a toast; on NOT_FOUND refresh the list; on FORBIDDEN show the refusal text | `api-keys.service.revokeKey` |

```mermaid
sequenceDiagram
  participant B as RevokeKeyDialog
  participant R as keys_router
  participant S as KeyService
  participant P as ApiKeyRepository
  participant A as KeyAuditService
  participant C as KeyCacheService
  B->>R: DELETE /admin/v1/api-keys/id
  R->>S: revoke(tenant, id)
  S->>P: get_for_tenant(tenant, id)
  S->>P: mark_revoked(tenant, id)
  S->>A: record_revoked(name, prefix)
  S->>C: delete(key_id)
  S-->>R: revoked key
  R-->>B: 200 data.key state revoked
```

### 6.4 Slice D: check a presented key on a device call (no screen; interface C-TEN05-07)

Story: US-TEN05-004. No screen. The page shows its result in the Last used and State columns. EPIC-API-05 reaches this slice through `ApiKeyAuthenticationService` (EPIC-SEC-01) and consumes C-TEN05-07.

| File | Keep / extend / new | Class and methods | Story | Contract | Sub-task | Note |
|---|---|---|---|---|---|---|
| `backend/libs/api_keys/services/presented_key_service.py` | New | PresentedKeyService: `parse` | US-TEN05-004 | C-TEN05-07 | `ST-TEN05-004-BE-01` | Takes the key from the request header only; a key found in the address or query text is refused and never logged (AC-SEC-TEN-12-14). |
| `backend/libs/api_keys/ports/tenant_state_port.py` | New | TenantStatePort (Protocol): `is_active` | US-TEN05-004 | C-TEN05-07 | `ST-TEN05-004-BE-02` | The interface to EPIC-PLT-01 (a suspended tenant stops device calls, P-D4). |
| `backend/libs/api_keys/services/default_tenant_state_service.py` | New | DefaultTenantStateService: `is_active` | US-TEN05-004 | C-TEN05-07 | `ST-TEN05-004-BE-03` | Stand-in: every tenant is active until PLT-01 fills the port. |
| `backend/libs/api_keys/ports/alert_port.py` | New | AlertPort (Protocol): `raise_alert` | US-TEN05-004 | C-TEN05-07 | `ST-TEN05-004-BE-04` | The shared alert hook of EPIC-SEC-01 (AC-SEC-PLT-49), reached through a port because the alert owner is open. |
| `backend/libs/api_keys/services/log_alert_service.py` | New | LogAlertService: `raise_alert` | US-TEN05-004 | C-TEN05-07 | `ST-TEN05-004-BE-05` | Stand-in: one masked structured log line at warning level. |
| `backend/libs/api_keys/errors/key_refused_exception.py` | New | KeyRefusedException | US-TEN05-004 | C-TEN05-07 | `ST-TEN05-004-BE-06` | One refusal result for an unknown, a revoked, a wrong and a suspended-tenant key (UNAUTHORIZED, HTTP 401). |
| `backend/libs/api_keys/services/key_verification_service.py` | New | KeyVerificationService: `verify`, `_from_cache`, `_from_database`, `_refuse` | US-TEN05-004 | C-TEN05-07 | `ST-TEN05-004-BE-07` | The interface of C-TEN05-07: `verify(presented_key, required_scope)` returns `VerifiedKey` (tenant, scope, limit) or raises `KeyRefusedException`. Constant-time compare; cache first, table on a miss. |
| `backend/libs/api_keys/policies/last_used_policy.py` | New | LastUsedPolicy: `is_due` | US-TEN05-004 | C-TEN05-07 | `ST-TEN05-004-BE-08` | Write last used at most once a minute per key (value from settings). |
| `backend/libs/api_keys/services/last_used_service.py` | New | LastUsedService: `touch` | US-TEN05-004 | C-TEN05-07 | `ST-TEN05-004-BE-09` | Skips the write when the policy says not due; never blocks the call. |
| `backend/libs/api_keys/services/key_refusal_monitor_service.py` | New | KeyRefusalMonitorService: `count_refusal` | US-TEN05-004 | C-TEN05-07 | `ST-TEN05-004-BE-10` | Counts refusals per key id and per source address in Redis; above the threshold it calls `AlertPort.raise_alert` once per window. |

**Steps: `KeyVerificationService.verify`** (US-TEN05-004, C-TEN05-07)

| Step | Detail | Depends on |
|---|---|---|
| 1 | Take the presented key from the header; a key found in the address or query text is refused | `PresentedKeyService.parse` |
| 2 | Split into key id and secret; hash the presented key | `KeyFormatPolicy.split`, `KeySecretService.hash_secret` |
| 3 | Look in the cache by key id; on a miss read the table by key id and fill the cache (60 seconds) | `KeyCacheService.get`, `DatabaseApiKeyRepository.find_by_key_id`, `KeyCacheService.put` |
| 4 | Compare the hashes in constant time; refuse if they differ, the key is Revoked, the key is unknown or the tenant is suspended, always with the same result | `KeySecretService.matches`, `TenantStatePort.is_active`, `KeyRefusedException` |
| 5 | Check the scope against the route group the caller names (`device` or `admin`) | `required_scope` parameter |
| 6 | Update last used at most once a minute; the call is not delayed by it | `LastUsedService.touch` |
| 7 | On any refusal count it toward the alert; return `VerifiedKey` (tenant, scope, limit) on success | `KeyRefusalMonitorService.count_refusal` |

The limit per minute is counted by `RateLimitService` of the platform, called by `rate_limit_dependency` with `VerifiedKey.rate_limit_rpm`; the 121st call in a minute gets RATE_LIMITED and the key stays active (AC-SEC-TEN-12-11).

**Steps: `LastUsedService.touch`** and **`KeyRefusalMonitorService.count_refusal`**

| Method | Step | Detail |
|---|---|---|
| touch | 1 | Ask `LastUsedPolicy.is_due(last_used_at, now)`; if not due, return |
| touch | 2 | Write `last_used_at` through the repository and refresh the cache entry |
| count_refusal | 1 | Add 1 to the Redis counter of the key id and of the source address for the window |
| count_refusal | 2 | If the count passes the threshold and no alert was raised in this window, call `AlertPort.raise_alert` with key id and count (never the presented secret) |

```mermaid
sequenceDiagram
  participant T as Terminal
  participant X as ApiKeyAuthenticationService
  participant V as KeyVerificationService
  participant C as KeyCacheService
  participant P as ApiKeyRepository
  participant M as KeyRefusalMonitorService
  T->>X: call with X-API-Key header
  X->>V: verify(presented key, required scope)
  V->>C: get(key id)
  C-->>V: miss
  V->>P: find_by_key_id(key id)
  P-->>V: hash, tenant, scope, limit, state
  V->>C: put(key id, entry, 60 s)
  V->>V: constant-time compare, state, tenant, scope
  alt refused
    V->>M: count_refusal(key id, source)
    V-->>X: KeyRefusedException (one result)
  else accepted
    V-->>X: VerifiedKey tenant, scope, limit
  end
```

### 6.5 Slice E: manage keys with an administrator-scope key (no screen; routes under `/v1/api-keys`)

Stories: US-TEN05-005, 006. No screen. An integrator uses an administrator-scope key (FR-008.4); the result must equal the console's (B-09).

| File | Keep / extend / new | Class and methods | Story | Contract | Sub-task | Note |
|---|---|---|---|---|---|---|
| `backend/apps/recognition_api/dependencies/admin_scope_dependency.py` | New | AdminScopeDependency: `require_admin_scope` | US-TEN05-005 | C-TEN05-04, 05, 06 | `ST-TEN05-005-BE-01` | Calls `api_key_dependency` of EPIC-SEC-01 (which calls `ApiKeyAuthenticationService`) and requires scope `admin`; returns the caller (tenant, key id). A device-scope key gets FORBIDDEN. |
| `backend/apps/recognition_api/schemas/keys/create_key_request_schema.py` | New | CreateKeyRequestSchema: `validate_fields` | US-TEN05-005 | C-TEN05-05 | `ST-TEN05-005-BE-02` | Same rules as the console schema; a second file because an app never imports another app (rule B3). A contract test (story 012) keeps the two equal. |
| `backend/apps/recognition_api/schemas/keys/key_response_schema.py` | New | KeyResponseSchema, KeyListResponseSchema, CreatedKeyResponseSchema | US-TEN05-005 | C-TEN05-04, 05, 06 | `ST-TEN05-005-BE-03` | Reply shapes in the device-API envelope (EPIC-API-05). |
| `backend/apps/recognition_api/presenters/device_api_key_presenter.py` | New | DeviceApiKeyPresenter: `present_list`, `present_created`, `present_revoked` | US-TEN05-005 | C-TEN05-04, 05, 06 | `ST-TEN05-005-BE-04` | Same fields as the console presenter; `no-store` on create. |
| `backend/apps/recognition_api/routers/keys/keys_router.py` | Extend | keys_router: `list_keys`, `create_key` | US-TEN05-005 | C-TEN05-04, 05 | `ST-TEN05-005-BE-05` | Skeleton has `APIRouter(prefix="/keys")`; prefix becomes `/api-keys` to give `/v1/api-keys` (Annex D.3). Each route is one `KeyService` call. |
| `backend/apps/recognition_api/main.py` | Extend | create_app: `include keys router` | US-TEN05-005 | C-TEN05-04, 05, 06 | `ST-TEN05-005-BE-06` | Mounts the router; the rest belongs to EPIC-SEC-01 and EPIC-API-05. |
| `backend/libs/api_keys/policies/revoke_guard_policy.py` | New | RevokeGuardPolicy: `check_not_self` | US-TEN05-006 | C-TEN05-06 | `ST-TEN05-006-BE-01` | Refuses when the key to revoke is the key that signed the call. |
| `backend/libs/api_keys/errors/self_revoke_exception.py` | New | SelfRevokeException | US-TEN05-006 | C-TEN05-06 | `ST-TEN05-006-BE-02` | FORBIDDEN (HTTP 403); {blue}the code name `KEY_SELF_REVOKE` is suggested and not yet in the contract.{/blue} |
| `backend/libs/api_keys/services/key_service.py` | Extend (new in slice A) | KeyService: `revoke` (parameter `presented_key_id`) | US-TEN05-006 | C-TEN05-06 | `ST-TEN05-006-BE-03` | Same method as ST-TEN05-003; when the caller is a key, `RevokeGuardPolicy.check_not_self` runs first and the refusal is audited. |
| `backend/apps/recognition_api/routers/keys/keys_router.py` | Extend | keys_router: `revoke_key` | US-TEN05-006 | C-TEN05-06 | `ST-TEN05-006-BE-04` | `DELETE /v1/api-keys/{key_id}` with an administrator-scope key. |

**Steps: `AdminScopeDependency.require_admin_scope`** (US-TEN05-005)

| Step | Detail | Depends on |
|---|---|---|
| 1 | Verify the key through the platform dependency (header only) | `api_key_dependency` (EPIC-SEC-01) -> `KeyVerificationService.verify` |
| 2 | Require scope `admin`; a device-scope key gets FORBIDDEN and the attempt is audited | `KeyAuditService.record_refused` |
| 3 | Return the caller: tenant id and the id of the presented key | - |

**Steps: self-revoke check in `KeyService.revoke`** (US-TEN05-006, C-TEN05-06)

| Step | Detail | Depends on |
|---|---|---|
| 1 | Guard as above; scope `admin` | `AdminScopeDependency.require_admin_scope` |
| 2 | If the key to revoke equals the presented key, refuse with FORBIDDEN and write the audit entry | `RevokeGuardPolicy.check_not_self`, `KeyAuditService.record_refused` |
| 3 | Otherwise call the same revoke steps as the console | `KeyService.revoke` |

```mermaid
sequenceDiagram
  participant I as Integrator
  participant R as recognition_api keys_router
  participant D as AdminScopeDependency
  participant S as KeyService
  I->>R: DELETE /v1/api-keys/key_id with admin-scope key
  R->>D: require_admin_scope
  D-->>R: tenant and presented key id
  R->>S: revoke(tenant, key_id, presented key id)
  S->>S: RevokeGuardPolicy.check_not_self
  S-->>R: revoked key, or SelfRevokeException
  R-->>I: 200 data.key, or 403 with audit entry
```

### 6.6 Slice F: integration journeys and security test pack (no screen)

Stories: US-TEN05-012, 013, 014. These are test packs over the slices above; they add no production class.

| File | Keep / extend / new | Class and methods | Story | Contract | Sub-task | Note |
|---|---|---|---|---|---|---|
| `backend/tests/data/seed_test_data.py` | Extend | seed_test_data: set `two_tenants_with_keys` | US-TEN05-014 | C-TEN05-01..07 | `ST-TEN05-014-IN-01` | Skeleton script exists (guard on `ENVIRONMENT`, `--dry-run`). Adds the set the three packs need: two tenants, each with an active, a revoked and an admin-scope key. Set added to `datasets.json`. |
| `backend/tests/api/test_keys_console_vs_api.py` | New | test_same_result_console_and_api (create, list, revoke) | US-TEN05-012 | C-TEN05-01..06 | `ST-TEN05-012-IN-01` | Same inputs through both routes; compares replies, stored rows and audit entries; repeats with wrong scope and wrong tenant. |
| `backend/tests/e2e/test_key_terminal_handoff.py` | New | test_key_in_use_revoked_over_limit | US-TEN05-013 | C-TEN05-07 | `ST-TEN05-013-IN-01` | Create, accepted calls, Last used, 121st call RATE_LIMITED, revoke, refusal at once. Uses a stand-in device client until EPIC-API-05 exists. |
| `backend/tests/security/test_api_keys_security.py` | New | test_cross_tenant, test_hash_only, test_secret_not_in_logs, test_refusal_alert | US-TEN05-014 | C-TEN05-01..07 | `ST-TEN05-014-IN-02` | The one pack of story 014: tenant boundary, hash only, secret in no log, audit entry, alert. `tests/security/` has `.gitkeep` today. |

**Class size check.** `KeyService` carries `list`, `create`, `revoke` and three private helpers; estimated 180 lines, below the 250 limit. If `revoke` with the self-revoke check grows past 30 lines it is split into `_guard_revoke` and `_apply_revoke`. `KeyVerificationService` is estimated at 150 lines.

## 7. Contract ownership

Fields and codes are in the stories file (`stories.json`) and Annex D; they are not repeated. All seven contracts are owned here. None is reference-only.

| Contract | Route or interface | Owner story | Owner epic | Used by stories | Note |
|---|---|---|---|---|---|
| C-TEN05-01 | GET /admin/v1/api-keys | US-TEN05-001 | This epic | US-TEN05-007, 008, 012 | Annex D.4 |
| C-TEN05-02 | POST /admin/v1/api-keys | US-TEN05-002 | This epic | US-TEN05-008, 009, 012 | Annex D.4; Idempotency-Key {blue}(suggested){/blue} |
| C-TEN05-03 | DELETE /admin/v1/api-keys/{id} | US-TEN05-003 | This epic | US-TEN05-010, 012 | Annex D.4 |
| C-TEN05-04 | GET /v1/api-keys | US-TEN05-005 | This epic | US-TEN05-012 | Annex D.3; calls the same `KeyService.list` |
| C-TEN05-05 | POST /v1/api-keys | US-TEN05-005 | This epic (settled 5 Dec 2026; EPIC-API-05 keeps a reference, its C-API05-07) | US-TEN05-012 | Annex D.3; same `KeyService.create` |
| C-TEN05-06 | DELETE /v1/api-keys/{key_id} | US-TEN05-006 | This epic | US-TEN05-012 | Annex D.3; same `KeyService.revoke` |
| C-TEN05-07 | INTERNAL `key_verification(key_id, secret)` returning tenant, scope, limit | US-TEN05-004 | This epic; consumed by EPIC-API-05 and EPIC-API-02 {blue}(assumed interface; final form fixed by the EPIC-API-05 LLD){/blue} | US-TEN05-013 | Not an HTTP call; `KeyVerificationService.verify` |

## 7a. Security controls (OWASP control table)

Secure coding baseline of this epic. The code letters are an internal tag. All rows keep the CR-baseline mark of the epic: built ahead of the decision on formal security testing (G-2, Q-018). A control class is not "built" until the S test of its criterion (section 10) passes.

| Code | Control (plain words) | Story or contract | Class.method | Sub-task | Epic criterion | Reuse or new |
|---|---|---|---|---|---|---|
| A01 | Tenant taken from the session only; a key id or prefix of tenant B sent in a list or revoke call returns and changes nothing | US-TEN05-001, 003 | TenantScopeService.resolve_tenant | ST-TEN05-001-BE-14 | AC-SEC-TEN-12-02 | Reuse TenantScopeService (EPIC-SEC-01, US-SEC01-002), called by KeyAccessDependency {blue}(method name suggested){/blue} |
| A01 | Every query of a key carries the tenant filter; revoke of a key of another tenant is NOT_FOUND | US-TEN05-001, 003 | DatabaseApiKeyRepository.get_for_tenant | ST-TEN05-001-BE-05 | AC-SEC-TEN-12-02 | New (repository rule of AC-SEC-PLT-02 applied to `api_keys`) |
| A01 | Viewer cannot create or revoke even by calling the API; the refusal is recorded | US-TEN05-002, 003 | KeyAccessDependency.require_write | ST-TEN05-002-BE-12 | AC-SEC-TEN-12-01 | New (thin guard) over Reuse RolePermissionPolicy (EPIC-SEC-01, US-SEC01-003) |
| A01 | Buttons are hidden for a Viewer (comfort only; the server row above is the control) | US-TEN05-008, 011 | useCanManageKeys.canManage | ST-TEN05-011-FE-01 | AC-SEC-TEN-12-01 | New (UX only) |
| A01 | Device-scope key is refused on list, create and revoke of keys | US-TEN05-005, 006 | AdminScopeDependency.require_admin_scope | ST-TEN05-005-BE-01 | AC-SEC-TEN-12-03 | New (thin guard) over Reuse api_key_dependency (EPIC-SEC-01) |
| A01 | An administrator-scope key cannot revoke itself | US-TEN05-006 | RevokeGuardPolicy.check_not_self | ST-TEN05-006-BE-01 | AC-SEC-TEN-12-03 | New |
| A01 | No valid session or key: refused with the standard error; the same answer for an unknown, a revoked and a wrong key | US-TEN05-001, 004 | KeyVerificationService.verify | ST-TEN05-004-BE-07 | AC-SEC-TEN-12-04 | New (the key rules) over Reuse ApiKeyAuthenticationService (EPIC-SEC-01, US-SEC01-001) |
| A01 | Platform Super Admin and Platform Support are refused on the tenant key routes | US-TEN05-001 | RolePermissionPolicy.allows | ST-TEN05-001-BE-14 | AC-SEC-TEN-12-15 | Reuse RolePermissionPolicy (EPIC-SEC-01, US-SEC01-003), called by KeyAccessDependency {blue}(method name suggested; rule not stated, B-06){/blue} |
| A02 | Only the SHA-256 hash of the full key is stored; the secret is in no table, cache entry, log, audit entry or error body | US-TEN05-002 | KeySecretService.hash_secret | ST-TEN05-002-BE-02 | AC-SEC-TEN-12-05 | New |
| A02 | The audit entry holds name and prefix, never the secret | US-TEN05-002 | KeyAuditService.record_created | ST-TEN05-002-BE-07 | AC-SEC-TEN-12-05 | New over Reuse AuditService.record (EPIC-SEC-01, US-SEC01-018) |
| A02 | The reply that carries the secret is `no-store`; the secret is sent over secure transport only | US-TEN05-002 | ApiKeyPresenter.present_created | ST-TEN05-002-BE-11 | AC-SEC-TEN-12-06 | New over Reuse no-store middleware (EPIC-SEC-01, US-SEC01-021) |
| A02 | The secret leaves the page state when the dialog closes and is in no address or history | US-TEN05-009 | SecretShownOnceDialog.handleClose | ST-TEN05-009-FE-02 | AC-SEC-TEN-12-06 | New |
| A02 | Secret drawn from the secure random source, at least 32 characters, not guessable from name, time or prefix | US-TEN05-002 | KeySecretService.generate | ST-TEN05-002-BE-02 | AC-SEC-TEN-12-07 | New over Reuse secure token helper (EPIC-SEC-01, US-SEC01-013) {blue}(name suggested){/blue} |
| A02 | A key is accepted only in the request header, never in the address or query text, and is not written to any access log | US-TEN05-004 | PresentedKeyService.parse | ST-TEN05-004-BE-01 | AC-SEC-TEN-12-14 | New over Reuse logging filter (EPIC-SEC-01, US-SEC01-017) |
| A03 | Name too long, with markup or hostile text, or already used: refused naming the field, no key made | US-TEN05-002 | KeyNamePolicy.validate | ST-TEN05-002-BE-03 | AC-SEC-TEN-12-10 | New |
| A03 | Limit not a whole number, below 1 or above the tenant's highest: refused naming the field | US-TEN05-002 | KeyLimitPolicy.check | ST-TEN05-002-BE-04 | AC-SEC-TEN-12-10 | New |
| A03 | Request fields checked by type, length and range at the door; unknown fields refused | US-TEN05-002 | CreateKeyRequestSchema.validate_fields | ST-TEN05-002-BE-09 | AC-SEC-TEN-12-10 | New schema over Reuse request-schema rules (EPIC-SEC-01, US-SEC01-005); queries are parameterised in DatabaseApiKeyRepository |
| A03 | Key names are shown as plain text, never as markup | US-TEN05-007 | KeyTable.renderRow | ST-TEN05-007-FE-08 | AC-SEC-TEN-12-10 | New (front end; the server stays the control) |
| A03 | Server messages for name and limit are shown back as text beside the field | US-TEN05-008 | CreateKeyDialog.showFieldError | ST-TEN05-008-FE-04 | AC-SEC-TEN-12-10 | New |
| A04 | Revoke removes the cache entry so a revoked key is refused at once; Active to Revoked cannot be undone | US-TEN05-003 | KeyService.revoke | ST-TEN05-003-BE-05 | AC-SEC-TEN-12-08 | New |
| A04 | Only the allowed state change exists: Active to Revoked | US-TEN05-003 | KeyStatePolicy.can_revoke | ST-TEN05-003-BE-01 | AC-SEC-TEN-12-08 | New over Reuse status-table helper (EPIC-SEC-01, US-SEC01-009) |
| A04 | Create sent twice with the same Idempotency-Key makes one key and one secret | US-TEN05-002 | KeyService.create | ST-TEN05-002-BE-08 | AC-SEC-TEN-12-09 | Reuse repeat-protection and unit-of-work helpers (EPIC-SEC-01, US-SEC01-010), called by KeyService.create |
| A04 | Revoke sent twice: the second has no further effect | US-TEN05-003 | KeyStatePolicy.can_revoke | ST-TEN05-003-BE-01 | AC-SEC-TEN-12-09 | New |
| A04 | Create key button disabled while sending; one request with one key per press | US-TEN05-008 | CreateKeyDialog.handleSubmit | ST-TEN05-008-FE-04 | AC-SEC-TEN-12-09 | New |
| A04 | Revoke button disabled after the first press | US-TEN05-010 | RevokeKeyDialog.handleConfirm | ST-TEN05-010-FE-03 | AC-SEC-TEN-12-09 | New |
| A04 | The 121st call in a minute for a key of 120 gets RATE_LIMITED and the key is not revoked | US-TEN05-004 | RateLimitService.hit | ST-TEN05-004-BE-07 | AC-SEC-TEN-12-11 | Reuse RateLimitService (EPIC-SEC-01, US-SEC01-011), called with the limit that KeyVerificationService.verify returns {blue}(method name suggested){/blue} |
| A04 | A limit above the tenant's highest is refused when the key is made; the highest value is read at that moment | US-TEN05-002 | KeyLimitPolicy.check | ST-TEN05-002-BE-04 | AC-SEC-TEN-12-11 | New |
| A05 | - | - | N/A | - | - | Headers, cross-origin list, closed error body and debug-off are platform controls of EPIC-SEC-01; the epic's own reply header (no-store) is in the A02 rows and its exceptions extend the platform base exception |
| A06 | - | - | N/A | - | - | No library is added by this epic: secret and hash use the standard library (secrets, hashlib); the dependency audit is a platform gate (EPIC-SEC-01, US-SEC01-023) |
| A07 | Failure to sign in by key gives one result; the hash compare takes the same time for every key | US-TEN05-004 | KeySecretService.matches | ST-TEN05-002-BE-02 | AC-SEC-TEN-12-04 | New |
| A07 | Console session checked on every key route; no session is refused | US-TEN05-001 | SessionAuthenticationService.authenticate | ST-TEN05-001-BE-14 | AC-SEC-TEN-12-04 | Reuse SessionAuthenticationService (EPIC-SEC-01, US-SEC01-015) {blue}(method name suggested){/blue} |
| A08 | - | - | N/A | - | - | No upload, download, update package or queue job; the cache entry holds no secret and only hash, tenant, scope, limit and state; one JSON call over the platform transport rules |
| A09 | Key created or revoked, or a refused attempt (self-revoke, wrong scope, Viewer): an entry with who, what (name and prefix), when and result | US-TEN05-002, 003, 005, 006 | KeyAuditService.record_refused | ST-TEN05-002-BE-07 | AC-SEC-TEN-12-12 | New over Reuse AuditService.record (EPIC-SEC-01, US-SEC01-018) |
| A09 | Repeated calls with a revoked or unknown key above the threshold raise an alert to the named owner | US-TEN05-004 | KeyRefusalMonitorService.count_refusal | ST-TEN05-004-BE-10 | AC-SEC-TEN-12-13 | New over Reuse alert hook (EPIC-SEC-01, US-SEC01-019) through AlertPort |
| A10 | - | - | N/A | - | - | No call to an address given by a user; the only other calls are the internal ports (tenant limit, tenant state, alert) |

Refusals of tenant, role and scope are recorded through `KeyAuditService.record_refused` (A09 row).

## 8. Integration and Dependencies

### 8.1 What this epic needs from others

| Need | Status | Where used | How reached | Stand-in until it exists |
|---|---|---|---|---|
| Security baseline (EPIC-SEC-01) | INTERNAL-CONFIRMED | Every slice | Classes of section 6.0; LLD written in parallel, names as in its 9c | Fakes in the tests (section 6.0) |
| Sign-in and roles (EPIC-LGN-01, EPIC-TEN-09) | INTERNAL-CONFIRMED | `KeyAccessDependency`, `useCanManageKeys` | Session with tenant and role 20001 or 20002 | Fake session |
| Tenant limits (EPIC-PLT-02) | INTERNAL-CONFIRMED | `KeyService.list`, `create` | `TenantLimitPort.get_max_rpm` | `DefaultTenantLimitService` (setting, default 600) |
| Tenant suspension (EPIC-PLT-01, P-D4) | INTERNAL-CONFIRMED | `KeyVerificationService.verify` | `TenantStatePort.is_active` | `DefaultTenantStateService` (every tenant active) |
| Redis cache | INTERNAL-CONFIRMED | `KeyCacheService` | `libs/cache` Redis access | In-memory dictionary in the tests |
| Alert owner and channel | INTERNAL-TBD-Future | `KeyRefusalMonitorService` | `AlertPort.raise_alert` | `LogAlertService` |
| Device-API envelope and error codes (EPIC-API-05) | INTERNAL-TBD-Future | `DeviceApiKeyPresenter`, `recognition_api` schemas | Envelope helper of API-05 | Local schemas in the Annex D shape (`data`, `error`) |
| Console shell and shared pieces | INTERNAL-CONFIRMED | All front-end files | `TenantShell`, ui kit, `api-client` | Vitest test wrapper |
| ABC terminal | EXTERNAL-CONFIRMED | Slice D | Holds the key and sends it in the header; no call from FDAPI to the terminal | Stand-in device client in the tests |

### 8.2 Every TBD-Future of the stories: port and stand-in

| TBD-Future text of the story | Story | Port or interface | Stand-in and suggested value |
|---|---|---|---|
| TBD-Future: role rule for platform users (Appendix B point B-06) | US-TEN05-001 | `RolePermissionPolicy.allows` (EPIC-SEC-01) | Platform users refused on every tenant key route (suggested answer of B-06 is open); one permission row to change later |
| TBD-Future: secret format and length, key naming and maximum number of keys (Appendix B points B-01, B-04) | US-TEN05-002 | `KeyFormatPolicy`, `KeyNamePolicy`, `ApiKeySettings` | Suggested: `<key_id>.<secret>`, secret of 32 characters, name 3 to 60, maximum 50 keys; changing a decision changes one file or setting |
| Audit entries are read later by EPIC-TEN-07 (INTERNAL-TBD-Future, does not block). | US-TEN05-002 | `AuditService.record` (EPIC-SEC-01); action codes of section 5 | Entries are written now; TEN-07 reads them when its LLD exists |
| TBD-Future: EPIC-API-05 LLD fixes the final interface; alert owner and threshold (Appendix B) | US-TEN05-004 | `KeyVerificationService.verify` (C-TEN05-07), `AlertPort` | `LogAlertService`; threshold in `ApiKeySettings` ({blue}suggested 20 refusals in 5 minutes{/blue}) |
| Consumed by EPIC-API-05 and EPIC-API-02 (INTERNAL-TBD-Future, does not block). | US-TEN05-004 | `libs.api_keys` door: `KeyVerificationService`, `VerifiedKey` | Stand-in device client in the tests (slice F) |
| TBD-Future: B-09 (one KeyService for both routes) to be confirmed | US-TEN05-005 | `KeyService` in `libs/api_keys` | Designed as one service; the two apps only wrap it |
| REST envelope and error codes from EPIC-API-05 (INTERNAL-TBD-Future, does not block). | US-TEN05-005 | `DeviceApiKeyPresenter`, `KeyResponseSchema` | Annex D envelope written locally; replaced by the API-05 helper when it exists |
| TBD-Future: error code name for a self-revoke attempt (suggested) | US-TEN05-006 | `SelfRevokeException` | {blue}Code `KEY_SELF_REVOKE`, HTTP 403{/blue}; renamed in one file |
| TBD-Future: naming rules and default limit (Appendix B points B-02, B-04) | US-TEN05-008 | `keySchema`, `ApiKeySettings` | Page default 120; service default 600 (HLD A.3); {blue}suggested page default 120 and highest = tenant limit{/blue} |
| TBD-Future: EPIC-API-05 LLD (envelope) and B-09 | US-TEN05-012 | Test pack of slice F | Compares both routes against the local envelope |
| REST contract of EPIC-API-05 (INTERNAL-TBD-Future, does not block). | US-TEN05-012 | Test pack of slice F | Local Annex D contract |
| TBD-Future: EPIC-API-05 LLD | US-TEN05-013 | `KeyVerificationService.verify` | Stand-in device client |
| EPIC-API-05 (key check on every device call) and EPIC-API-02 (recognition): INTERNAL-TBD-Future, does not block; assumed interface C-TEN05-07. | US-TEN05-013 | C-TEN05-07 | Stand-in device client |

### 8.3 What other epics need from this one

| Epic | Needs | Provided by |
|---|---|---|
| EPIC-API-05, EPIC-API-02 | Check a presented key: tenant, scope, limit per minute, one refusal result | C-TEN05-07, `libs.api_keys` door: `KeyVerificationService.verify`, `VerifiedKey`, `KeyRefusedException` |
| EPIC-API-05 | The route list `/v1/api-keys` for its REST contract (C-API05-07 is a reference to C-TEN05-05) | C-TEN05-04, 05, 06 |
| EPIC-TEN-07 | Audit entries: {blue}action codes `api_key.created`, `api_key.revoked`, `api_key.refused`; target `api_key:<key_id>`; detail name, prefix, scope, limit, result; never a secret{/blue} | `KeyAuditService` through `AuditService.record` |
| EPIC-PLT-01 | Stop a suspended tenant's keys within the cache time | `KeyCacheService.delete_for_tenant(tenant_id)` of `libs/cache`, and the `TenantStatePort` |
| EPIC-PLT-02 | Fill the tenant limit | `TenantLimitPort.get_max_rpm`; the adapter is PLT-02's |
| EPIC-TEN-01 | Link from the dashboard no-data message | `ROUTES.apiKeys` in `addressMap.ts` |
| EPIC-API-08 | Sandbox (test) keys that never work on live data (Annex D.7) | `KeyFormatPolicy` {blue}(a test marker in the key id; format open, B-01){/blue} |
| EPIC-SEC-01 | Nothing new; this epic proves the key controls with the S tests of slice F | Slice F |

### 8.4 Risks

| Risk | Effect | Suggested handling |
|---|---|---|
| {blue}The key format differs between the page, the HLD and Annex D.7{/blue} | Terminals and tests built against the wrong format | {blue}One `KeyFormatPolicy`; decide B-01 before slice B starts{/blue} |
| {blue}A secret copied to a screen or chat by the administrator{/blue} | A working key is exposed | {blue}Show once, warn on the dialog, revoke at once; expiry or IP limit needs ABC's decision (B-05){/blue} |
| {blue}Revoke relies on the cache being cleared{/blue} | A revoked key may work for up to 60 seconds | {blue}Delete the cache entry on revoke after commit; S test TC-TEN05-003; the 60 seconds also bound a suspended tenant unless PLT-01 calls `delete_for_tenant`{/blue} |
| {blue}`KeyService` is named by two epics (this one and EPIC-SEC-01 9c){/blue} | Two writers, two versions | {blue}One owner: this epic (section 11, D1){/blue} |
| {blue}Last used written on every call{/blue} | Database write load on the hot path | {blue}At most once a minute per key (`LastUsedPolicy`), never in the call's critical path{/blue} |
| {blue}Workbook allowance of 55.0 h is small for 14 stories and 15 security criteria{/blue} | Schedule | {blue}Review the hours after B-01, B-03 and B-09 are decided (stories sizing note){/blue} |

## 9. Build order

By dependency, not by story number; sprint allocation comes at sprint planning.

| Step | What | Stories | Needs first | Stand-in |
|---|---|---|---|---|
| 1 | Platform items of section 6.0 (guards, audit, helpers, shell, api-client) | - | EPIC-SEC-01, EPIC-LGN-01, shell epic | Fakes |
| 2 | Data and ports: `ApiKeyModel`, migration, repository, `ApiKeySettings`, `TenantLimitPort`, `KeyView` | 001 | Step 1 (database lib) | - |
| 3 | Key rules: `KeyFormatPolicy`, `KeySecretService`, `KeyNamePolicy`, `KeyLimitPolicy`, `KeyStatePolicy`, exceptions | 002, 003 | Step 2 | - |
| 4 | `KeyCacheService`, `KeyAuditService`, `KeyService` (`list`, `create`, `revoke`), admin schemas, presenter, dependency, router | 001, 002, 003 | Steps 2, 3 | `FakeAuditService` |
| 5 | Key check: `PresentedKeyService`, `KeyVerificationService`, `LastUsedService`, `KeyRefusalMonitorService`, ports and stand-ins | 004 | Steps 2, 4 (cache) | `LogAlertService`, `DefaultTenantStateService` |
| 6 | Key management by API: `AdminScopeDependency`, v1 schemas, presenter, router, `RevokeGuardPolicy` | 005, 006 | Steps 4, 5 | Local envelope |
| 7 | Front-end data layer: types, service, query keys, `useApiKeys`, `keySchema`, create and revoke hooks (can start once C-TEN05-01 to 03 are frozen) | 007, 008, 010 | Contracts C-TEN05-01 to 03 | Mock server (MSW) from the contract |
| 8 | Front-end screens: `KeyTable`, `ApiKeysPage`, `ViewerNotice`, `CreateKeyDialog`, `SecretShownOnce`, `SecretShownOnceDialog`, `RevokeKeyDialog`, route | 007 to 011 | Step 7, shell | - |
| 9 | Integration journeys and security pack | 012, 013, 014 | Steps 4 to 8 | Device client stand-in |

## 10. Test plan

Counts are taken from the test plans of the stories (120 test cases). The S rows that come from the OWASP table are the same cases (every S case of a story tests one `AC-SEC-` of section 7a).

| Story | J unit | P API | E end-to-end | C contract | S security | All |
|---|---|---|---|---|---|---|
| US-TEN05-001 | 2 | 2 | 0 | 1 | 3 | 8 |
| US-TEN05-002 | 4 | 4 | 0 | 1 | 7 | 16 |
| US-TEN05-003 | 1 | 1 | 0 | 1 | 5 | 8 |
| US-TEN05-004 | 3 | 3 | 0 | 1 | 5 | 12 |
| US-TEN05-005 | 2 | 2 | 0 | 2 | 2 | 8 |
| US-TEN05-006 | 3 | 3 | 0 | 1 | 3 | 10 |
| US-TEN05-007 | 4 | 0 | 4 | 1 | 1 | 10 |
| US-TEN05-008 | 3 | 0 | 3 | 2 | 3 | 11 |
| US-TEN05-009 | 3 | 0 | 3 | 1 | 1 | 8 |
| US-TEN05-010 | 2 | 0 | 2 | 1 | 1 | 6 |
| US-TEN05-011 | 1 | 0 | 1 | 1 | 1 | 4 |
| US-TEN05-012 | 0 | 2 | 2 | 3 | 1 | 8 |
| US-TEN05-013 | 0 | 2 | 2 | 1 | 2 | 7 |
| US-TEN05-014 | 0 | 0 | 0 | 0 | 4 | 4 |
| **Total** | **28** | **19** | **17** | **17** | **39** | **120** |

| Test type | Tool | Count | Where | Result folder |
|---|---|---|---|---|
| J back-end unit | pytest, `test_*.py` beside the code | 15 | `libs/api_keys/services/`, `policies/`, `apps/*/schemas/` | `test-results/unit-backend/` |
| J front-end unit | Vitest, `*.test.tsx` beside the component | 13 | `features/api-keys/components/`, `hooks/`, `schemas/` | `test-results/unit-frontend-vitest/` |
| P API | pytest | 19 | `backend/tests/api/` | `test-results/api-pytest/` |
| E end-to-end | Playwright (browser) and pytest (stories 012, 013) | 17 | `frontend/tests/e2e/`, `backend/tests/e2e/` | `test-results/e2e-playwright/` |
| C contract | pytest contract test and Playwright contract check | 17 | against C-TEN05-01 to 07 | `test-results/api-pytest/` |
| S security | pytest API and Playwright | 39 | `backend/tests/security/`, `frontend/tests/e2e/` | `test-results/security/` |

The stories' test plans name the result folders as `docs/releases/R<n>/sprints/S<nn>/test-results/...`; the stories' text says Jest for the back end, which this project reads as pytest (section 1). Story 013's E cases need a device client; until EPIC-API-05 exists a stand-in client sends the header.

**UX cases, one per screen state** {blue}(suggested; counted here, not in the stories){/blue}

| Case | State | HF source | What is compared |
|---|---|---|---|
| UX-TEN12-01 | main | `TEN-12-api-keys_main.png` | Table columns, badges, Create key button, Revoke buttons (`tests/visual`, `tests/ux`) |
| UX-TEN12-02 | empty-list | `empty-list` block of the HF page | Centred "No API keys yet" and Create key |
| UX-TEN12-03 | create-key | `TEN-12-api-keys_create-key.png` | Fields, help lines, red error line by text and colour, keyboard order |
| UX-TEN12-04 | secret-shown-once | `TEN-12-api-keys_secret-shown-once.png` | Warning alert, mono secret field, no second view |
| UX-TEN12-05 | copy-confirmation | state `copy-confirmation` | "Copied to the clipboard." appears; Copy works by keyboard |
| UX-TEN12-06 | revoke-confirmation | `TEN-12-api-keys_revoke-confirmation.png` | Title with the key prefix, danger button |
| UX-TEN12-07 | viewer | hidden `viewer-note` block | Read only note; no Create key, no Revoke |

**Workflow and integration journeys**

| Journey | Takes part as | Cases |
|---|---|---|
| WF-12 and workflow W3 step 3 (create the key, copy the secret, use it) | The whole screen | E cases of stories 007 to 010, 013 |
| IT-TEN05-01 Console and key-management calls give the same result | Slices B, C, E | TC-TEN05-012-C, P, E cases |
| IT-TEN05-02 Terminal hand-off: key in use, revoked, over its limit | Slices B, C, D with EPIC-API-05 and EPIC-API-02 | TC-TEN05-013-P and E cases |
| IT-TEN05-03 Audit entries readable by the audit log viewer | Slice B, C with EPIC-TEN-07 | S cases of stories 002, 003; read test added when TEN-07 exists |

The dedicated OWASP, negative-case and performance suites (letters O, N, F) are listed by name once their skills exist; none is counted here.

## 11. Open points

Appendix B of the epic (points B-01 to B-12) stands. Answers below are {blue}Suggested{/blue}; the owner decides.

| No. | Open point | Suggested answer | Owner |
|---|---|---|---|
| B-01 | Key format: page `fdk_`, HLD `key_id.secret`, Annex D.7 `sk_live_` and `sk_test_` | {blue}One format in `KeyFormatPolicy`: `<key_id>.<secret>`, key id with a live or test marker; update the page{/blue} | Deepmindz architect with ABC |
| B-02 | Default limit: page 120, HLD 600 | {blue}Page default 120; 600 stays the service default; the tenant limit is the upper bound{/blue} | ABC |
| B-03 | Scope (device or admin) is not on the page | {blue}Add a scope choice, default device; only a Tenant Admin may pick admin; show a warning. Until then the console makes `device` keys only{/blue} | ABC / product owner |
| B-04 | Name rules, maximum keys, secret length | {blue}Name 3 to 60 characters unique per tenant, 50 keys, secret of 32 characters{/blue} | ABC |
| B-05 | Expiry, rotation, IP limit | {blue}Leave out of Phase 1; an optional expiry date later (column `expires_at` can be added without change to `KeyVerificationService` steps){/blue} | ABC |
| B-06 | Platform users on a tenant's keys | {blue}No access (tenant data stays with the tenant); one permission row if ABC decides otherwise{/blue} | ABC / product owner |
| B-07 | Fresh second factor before creating a key | {blue}Ask for the code again; the session platform epic (LGN-01) offers a step-up check; until then none{/blue} | ABC / Deepmindz |
| B-08 | Revoked keys stay in the list | {blue}Keep for audit; add a filter later{/blue} | Product owner |
| B-09 | Console and `/v1/api-keys` manage keys | {blue}Confirmed by design: one `KeyService`, one `KeyView`{/blue} | Deepmindz architect |
| B-10 | How the secret reaches the terminal | {blue}Copy by hand in Phase 1; ask ABC (Q-002){/blue} | ABC |
| B-11 | G-2: formal security testing is a change request | {blue}Controls stay as CR-baseline until the owner decides{/blue} | Project owner |
| B-12 | TLS 1.3 (FRD) against 1.2 or higher (HLD, baseline) | {blue}Align the FRD and HLD{/blue} | Deepmindz |
| D1 | `KeyService` and `KeyVerificationService` are named both in this epic and in EPIC-SEC-01 9c (US-SEC01-013) | {blue}This epic writes both files; EPIC-SEC-01 supplies the secure token helper and the hash rule; its LLD should say "reused from EPIC-TEN-05"{/blue} | Deepmindz architect |
| D2 | Which id does the reply show and the path take | {blue}The public `key_id` as `id` in both routes; the internal row id never leaves the server{/blue} | Deepmindz architect |
| D3 | Migration 0003 is shared by sites, groups, policy and keys (Annex C.7) | {blue}First epic built creates `0003_workspace`; the others add a later revision; agree before sprint 1{/blue} | Deepmindz architect |
| D4 | `KeyCacheService` is not in the EPIC-SEC-01 9c list | {blue}Add it to the platform list; this epic builds it in `libs/cache`{/blue} | Deepmindz architect |
| D5 | Replay of the same Idempotency-Key | {blue}Return the first key without the secret (the secret is not stored); the page tells the admin to revoke and create again if the secret was lost{/blue} | Product owner |
| D6 | Maximum keys: do revoked keys count | {blue}Only active keys count{/blue} | ABC |
| D7 | Suspended tenant within the 60-second cache | {blue}`TenantStatePort` is asked on every call and EPIC-PLT-01 calls `KeyCacheService.delete_for_tenant` on suspend{/blue} | Deepmindz architect |
| D8 | `KeyView` dataclasses live in `models/` to satisfy the suffix rule | {blue}Keep; or allow a `types/` folder in the structure rules{/blue} | Project lead |
| D9 | `ViewerNotice` is the same block as the policy page's `ReadOnlyNotice` | {blue}Promote to `components/console/ReadOnlyNotice` when the second feature is built{/blue} | Project lead |

## 12. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft of the epic LLD (pass 1: document only). | Deepmindz |

**Decision register (5 Dec 2026).** The cross-epic decisions DR-01 to DR-22 in `docs/foundation/DECISIONS-LLD-v0.1.md` bind the sub-tasks and the next version of this LLD (v0.2). Where this document differs from the register (migration numbers, owners of shared classes, routes, table columns, names), the register applies.
