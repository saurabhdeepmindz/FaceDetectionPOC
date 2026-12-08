# LLD EPIC-LGN-01 Administrator sign-in and recovery (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed.

## 1. Purpose, scope, status

**Purpose.** Design the back end, the front end and the tests for the shared administrator sign-in page LGN-01 (eight HF states): password step, code step, lock and unlock, session end, invitation link, set password, first-time second factor, forgot password and the approved reset (FR-005.1, FR-005.3, FR-006.1, FR-006.4; workflow W13).

| Item | Count or value |
|---|---|
| Stories | 23 (14 BE, 7 FE, 2 INT) |
| Contracts | 11, all owned here (C-LGN01-01 to 11); C-LGN01-03, 05 and 11 are called by other epics and have no story of their own here that calls them |
| Screens | 1 screen, 8 HF states: main, code-step, sign-in-error, account-locked, set-password, first-time-second-factor-set-up, forgot-password, session-expired |
| Slices | 11 (S1 to S11) |
| File rows / classes / sub-tasks | 182 file rows, 120 named classes or modules, 182 reserved sub-tasks (109 BE, 67 FE, 6 IN) |
| Sources and versions | Epic v0.1, stories v0.1 (5 Dec 2026), HLD v0.9 with Annexes C, D and G, secure coding baseline v0.1, project structure v0.2, HF pages of 5 Dec 2026 |
| Status | Draft for review. Pass 1 only: no pseudo-code files yet. |

**Scope.** In: the two-step sign-in, one shared wrong-attempt counter and the lock, unlock by the named approver, session refresh, idle end and sign-out, the guard and its written public list, one-time invitation and reset links, set password, registration of the authenticator app, the reset request and its approval, the mail to the account address, the audit events and the failed-sign-in alert, the command for the first Super Administrator, the eight screen states and the shared front-end base (stylesheet port, ui pieces, api client, address map, proxy). Out: the Unlock and Approve buttons and the user lists (EPIC-PLT-04, EPIC-TEN-09), creating the first tenant administrator (EPIC-PLT-01), the landing pages (EPIC-PLT-03, EPIC-TEN-01), the shared security classes (EPIC-SEC-01), single sign-on, text-message codes and recovery codes, self-service change of password.

**Letters used in section 10.** J is kept for back-end unit tests (pytest); the skill names Jest, which this project does not use.

## 2. Approach in plain words

| Rule | How it shows here |
|---|---|
| Reuse first | Password check, code check, lock rule, password rule, session reading, rate limit, audit, idempotency, unit of work, outside-call client and the exception handler are EPIC-SEC-01 classes and are called. This epic writes the flow around them, the routes, the repositories of `libs/accounts` and the screens. |
| Thin routers | Three new route files in `routers/auth/` and one route added to the existing `accounts_router.py` skeleton. Each route is a guard or limit, a schema and one service call (B4). |
| Small classes | One service per job: `LoginFlowService`, `CodeStepService`, `FailedAttemptService`, `UnlockService`, `SessionLifecycleService`, `CredentialLinkService`, `LinkCheckService`, `SetPasswordService`, `MfaEnrolmentService`, `ResetRequestService`, `ResetApprovalService`, `InvitationMailService`. No class passes 250 lines; no method passes 30. |
| One contract owner | Eleven contracts, each owned by one story of this epic (section 7). Other epics call C-LGN01-03 and C-LGN01-11; they do not copy them. |
| Never block | The Unlock and Approve buttons, the landing pages, the on-premise mail relay and single sign-on are reached through the calls of this epic, a port or a test stand-in (section 8). |
| Fail closed | A failed session lookup, permission lookup or audit write refuses the request. Nothing is allowed because a check could not decide. |
| All or nothing | Password and link use-up, and app registration and session issue, are each one unit of work. |

## 3. Reuse and change register

Names of EPIC-SEC-01 classes follow its section 9c; its LLD is written in parallel, so method names of those classes are suggested and checked when it exists. Existing files were checked on disk (`source-code/`).

| Item | Layer | Exists now | Action | Owner epic | Note |
|---|---|---|---|---|---|
| `backend/apps/admin_api/routers/accounts/accounts_router.py` | app | Yes, skeleton with `router = APIRouter(prefix="/accounts")` | Extend | EPIC-LGN-01 | Gets the unlock route. |
| `backend/apps/admin_api/routers/auth/` (three files) | app | No (folder missing) | New | EPIC-LGN-01 | `auth_router.py`, `credential_links_router.py`, `reset_requests_router.py`. |
| `backend/apps/admin_api/main.py` | app | Yes, `create_app` raises NotImplementedError | Extend | EPIC-LGN-01 first (PLT-01 adds its router) | Includes the routers under `/admin/v1`, the default session guard and the standard handler. |
| `backend/apps/admin_api/dependencies/`, `schemas/`, `presenters/`, `utils/` | app | No (`.gitkeep` or missing) | New | EPIC-LGN-01 | One schema per file (B8). |
| `backend/libs/accounts/__init__.py` | domain | Yes, empty `__all__` | Extend | EPIC-LGN-01 | Exports the services, `ResetRequestRepository` reader and exceptions (B17). |
| `libs/accounts` folders services, policies, repositories, models, enums, errors, ports, utils | domain | No (only `__init__.py`) | New | EPIC-LGN-01 | Names follow structure 4.3. |
| `libs/access/__init__.py` and its services | domain | Yes, empty `__all__` | Reuse | EPIC-SEC-01 | SessionAuthenticationService, TenantScopeService, RolePermissionPolicy. |
| SignInService, MfaService, UserService, AccountLockPolicy, PasswordPolicy | platform | No | Reuse | EPIC-SEC-01 | Same file names as in the LGN-01 epic section 9c; point D1. |
| RateLimitService, AuditService, MetricsService, IdempotencyGuard, UnitOfWork, SecureTokenService, OutsideCallService, ExceptionHandler, header middleware | platform | No | Reuse | EPIC-SEC-01 | Never redesigned here. |
| `backend/apps/control_panel/main.py` | app | Yes, `create_app` raises NotImplementedError | Extend | EPIC-LGN-01 | Registers the command entry point. |
| `backend/apps/control_panel/commands/` (two files) | app | No (`.gitkeep`) | New | EPIC-LGN-01 | Create and (Suggested) unlock Super Administrator. |
| `backend/config/auth.py`, `mail.py`, `console_routes.py` | config | No (`config/` is empty) | New | EPIC-LGN-01 | Settings read from the environment (B12). |
| Alembic revision `lgn01_auth_tables` | migration | No (`versions/` has `.gitkeep`) | New | EPIC-LGN-01 | Additive to base revision 0001 of Annex C. |
| `frontend/src/features/auth/index.ts` and empty folders | feature | Yes, `export {}` | Extend | EPIC-LGN-01 | First epic to add files to it. |
| `frontend/src/proxy.ts` | front end | No | New | EPIC-LGN-01 | Planned in the structure. |
| `frontend/src/app/(public)/` routes | front end | No (`app/` is empty) | New | EPIC-LGN-01 | Login, set-password, second-factor-setup, forgot-password; the last three addresses are Suggested. |
| `frontend/src/constants/addressMap.ts`, `lib/api-client.ts`, `store/sessionStore.ts` | shared | No (folders empty) | New (shared) | EPIC-LGN-01 (first front-end epic) | Extended by the later epics. |
| `ui` Button, Input, Card, Alert; `layout/PublicShell` | shared | No (`.gitkeep` only) | New (shared) | EPIC-LGN-01 | Later screens reuse them. |
| `console/SecretShownOnce` | shared | No | Reuse | EPIC-SEC-01 | Stand-in: a minimal version made here and handed over. |
| HF stylesheets `hf-tokens.css`, `hf-ui.css` | shared | Yes, in `docs/HF-Mockups/HighFidelityMockups/01-Login/assets/` | New (copy into `frontend/src/styles/`) | EPIC-LGN-01 | `hf-shell.js` and `hf-config.js` carry the demo accounts and are not copied. |
| `CredentialLinkService.create_invitation`, `InvitationMailService.send_link`, `UserService.create_invited_user` | domain | No | New (here) | EPIC-LGN-01 | Called by EPIC-PLT-01 through its `FirstAdminPort` adapter. |

## 4. Architecture

```mermaid
flowchart LR
  subgraph Apps
    ADM[admin_api: auth routers, accounts_router, session_dependency]
    CP[control_panel: create_super_admin_command]
  end
  subgraph Domain
    ACC[accounts: flow services, repositories, policies]
    ACS[access: SessionAuthenticationService, TenantScopeService]
  end
  subgraph Technical
    AUD[audit: AuditService]
    CAC[cache: RateLimitService, flow and step-1 state]
    DB[(PostgreSQL: admin_users, mfa_factors, admin_sessions, auth_links, reset_requests, password_history)]
    COM[common: SecureTokenService, OutsideCallService, IdempotencyGuard]
  end
  ADM --> ACC
  ADM --> ACS
  CP --> ACC
  ACC --> AUD
  ACC --> CAC
  ACC --> DB
  ACC --> COM
```

Layer rule (B3): `accounts` may use the technical libraries (database, cache, audit, common) and does not import another domain library. `tenants` (EPIC-PLT-01) reaches `accounts` only through its `FirstAdminPort`. The guard and the routers sit in the app and call `access` and `accounts`.

**Status diagrams** are in slices S2 (account), S4 (link), S1 (sign-in flow) and S10 (page states). **Front-end folders** (feature `auth`, route group `(public)`):

```text
frontend/src/
  app/(public)/ layout.tsx  login/page.tsx  set-password/page.tsx  second-factor-setup/page.tsx  forgot-password/page.tsx
  proxy.ts  constants/addressMap.ts  lib/api-client.ts  store/sessionStore.ts  styles/hf-tokens.css hf-ui.css
  components/ui/ Button Input Card Alert   components/layout/PublicShell
  features/auth/
    components/ LoginRoute SignInPage CodeStep AccountLockedNotice SetPasswordPage SecondFactorSetupPage
                ForgotPasswordPage SessionExpiredNotice AttemptsLeftNotice SixDigitInput PasswordRuleHint
                LinkInvalidNotice QrCodeImage
    hooks/      useSignIn useCodeSignIn useLinkCheck useSetPassword useMfaSetup useResetRequest useSessionRefresh useSignOut
    services/   auth.service.ts
    schemas/    signInSchema codeSchema setPasswordSchema resetRequestSchema
    types/ constants/  index.ts
```

## 5. Data

Tables are described in HLD v0.9 Appendix A and Annex C: `admin_users`, `mfa_factors`, `admin_sessions`, `audit_log`, `tenants`. They are not repeated here. Changes by this epic (one additive Alembic revision; column names checked against Annex C when the revision is written):

| Change | Table | Why | Slice |
|---|---|---|---|
| Add `failed_attempts`, `locked_at`, `password_changed_at` if Annex C does not hold them | admin_users | {blue}Counter and lock in one write (AC-SEC-LGN-01-01){/blue} | S1 |
| Create `auth_links`: hash of value, purpose, user, expiry, state | auth_links | {blue}One-time invitation and reset links; the value is never stored (name Suggested){/blue} | S4 |
| Create `reset_requests`: user, kind, state, time, approver | reset_requests | {blue}Request and approval of a reset (name Suggested){/blue} | S5 |
| Create `password_history`: user, hash, time | password_history | {blue}No reuse of the last five (name Suggested){/blue} | S4 |
| `mfa_factors.secret` holds encrypted text; `admin_sessions` holds the hash of the refresh value, last action time and end time | mfa_factors, admin_sessions | Secret never in plain text; rotating refresh value | S1 |
| Step-1 value, flow value and accepted-code entries live in the cache with a time limit, not in a table | cache | Short-lived state without a table | S1, S4 |

**Read and write per story** (from the stories):

| Story | Layer | Tables and data touched (from the story) |
|---|---|---|
| US-LGN01-001 | BE | admin_users: read; failed-attempt count updated; audit_log: write, one entry per attempt |
| US-LGN01-002 | BE | admin_users, mfa_factors: read; admin_sessions: write (new session; earlier value ended); audit_log: write |
| US-LGN01-003 | BE | admin_users: failed_attempts and locked state updated; audit_log: write on lock and unlock |
| US-LGN01-004 | BE | admin_sessions: read and write (last action, refresh value, end time); audit_log: write on sign-out |
| US-LGN01-005 | BE | Platform settings: lock limit (default 5), idle minutes (default 15), read at use |
| US-LGN01-006 | BE | audit_log: append-only write; Alert rule: failed sign-ins over a threshold (Prometheus alert to the operations list) |
| US-LGN01-007 | BE | auth_links (name suggested): hash of value, purpose, user, expiry, state; audit_log: write |
| US-LGN01-008 | BE | admin_users: password hash and history updated; auth_links: marked used; audit_log: write |
| US-LGN01-009 | BE | mfa_factors: secret stored encrypted; earlier factor ended; admin_sessions: write on success; audit_log: write |
| US-LGN01-010 | BE | reset_requests (name suggested): user, kind, state, time; audit_log: write |
| US-LGN01-011 | BE | reset_requests: state updated; auth_links: new link; audit_log: write |
| US-LGN01-012 | BE | No table of its own; reads admin_users; audit_log: write (sent or failed) |
| US-LGN01-013 | BE | admin_sessions: read |
| US-LGN01-014 | BE | admin_users: one row created; auth_links: one invitation |
| US-LGN01-015 | FE | No direct database access; the page works through C-LGN01-01 |
| US-LGN01-016 | FE | No direct database access; the page works through C-LGN01-02 |
| US-LGN01-017 | FE | No direct database access; the page reacts to the answers of C-LGN01-01 and C-LGN01-02 |
| US-LGN01-018 | FE | No direct database access; the page works through C-LGN01-06 and C-LGN01-07 |
| US-LGN01-019 | FE | No direct database access; the page works through C-LGN01-08 and C-LGN01-09 |
| US-LGN01-020 | FE | No direct database access; the page works through C-LGN01-10 |
| US-LGN01-021 | FE | No direct database access; the page works through C-LGN01-04 and C-LGN01-02 |
| US-LGN01-022 | INT | Test data only: admin_users, tenants, audit_log of a test tenant |
| US-LGN01-023 | INT | Test data only |

## 6. Slices

### 6.0 Foundation (thin, shared)

Every file row below has its test beside the code (`test_*.py`, `Name.test.tsx`, G7) under the same sub-task; those files are not listed again. The first four rows are not built by this epic.

| Foundation item | Owner | Used by slice | Stand-in until it exists |
|---|---|---|---|
| SessionAuthenticationService, TenantScopeService, RolePermissionPolicy | EPIC-SEC-01 | S2 to S5 | In-memory fake in `tests/` only |
| SignInService, MfaService, UserService, AccountLockPolicy, PasswordPolicy | EPIC-SEC-01 | S1 to S4 | Plain fakes in `tests/` with the same method names; the flow code stays unchanged |
| RateLimitService, AuditService, MetricsService, IdempotencyGuard, UnitOfWork, SecureTokenService, OutsideCallService, ExceptionHandler, header and cookie middleware | EPIC-SEC-01 | S1 to S6 | In-memory fakes in `tests/` only |
| Landing pages Platform Overview and Tenant Dashboard | EPIC-PLT-03, EPIC-TEN-01 | S8, S11 | Two placeholder pages at the landing addresses of `ConsoleRoutes` |
| Cache (Redis) for step-1 value, flow value, accepted codes, rate limits | EPIC-SEC-01 settings | S1, S4 | Test double with expiry |
| Front-end base: HF stylesheet port, `ui` pieces, `PublicShell`, `api-client`, `addressMap`, session store, `proxy.ts` | This epic (S7) | S7 to S10 | None; built in the first front-end slice |
| `console/SecretShownOnce` | EPIC-SEC-01 | S9 | Minimal version made in S9 and handed over |

### 6.1 Slice S1 - Sign-in: password step and code step (BE, stories 001 and 002)

Two calls make one sign-in. Step 1 checks the pair and gives a one-time step-1 value. Step 2 checks the code and only then issues the session. The rules (password check, code check, lock rule, rate limit, audit) are EPIC-SEC-01 classes and are called, not rebuilt. This epic writes the flow around them, the routes and the repositories of the accounts library.

| File (repo path under source-code/) | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/apps/admin_api/routers/auth/auth_router.py` | New (folder `routers/auth/` named in the epic; no file yet) | auth_router: login (thin: rate limit, schema, one service call) | US-LGN01-001 | C-LGN01-01 | ST-LGN01-001-BE-01 |
| `backend/apps/admin_api/schemas/auth/login_request_schema.py` | New | LoginRequestSchema: validate_username, validate_password (type and length; plain text) | US-LGN01-001 | C-LGN01-01 | ST-LGN01-001-BE-02 |
| `backend/apps/admin_api/presenters/auth/auth_presenter.py` | New | AuthPresenter: present_step_one, present_failure (one shape for wrong username and wrong password) | US-LGN01-001 | C-LGN01-01 | ST-LGN01-001-BE-03 |
| `backend/libs/accounts/services/login_flow_service.py` | New | LoginFlowService: start_sign_in, dummy_check, attempts_left | US-LGN01-001 | C-LGN01-01 | ST-LGN01-001-BE-04 |
| `backend/libs/accounts/services/step_one_token_service.py` | New | StepOneTokenService: issue, consume (random id in an HTTP-only cookie; the state is held on the server, 5 minutes (Suggested)) | US-LGN01-001 | C-LGN01-01, C-LGN01-02 | ST-LGN01-001-BE-05 |
| `backend/libs/accounts/errors/invalid_credentials_exception.py` | New | InvalidCredentialsException (401 INVALID_CREDENTIALS (name Suggested)) | US-LGN01-001 | C-LGN01-01 | ST-LGN01-001-BE-06 |
| `backend/libs/accounts/errors/account_locked_exception.py` | New | AccountLockedException (internal signal only: the service turns it into the generic 401 invalid-credentials reply; no 423 and no ACCOUNT_LOCKED answer, DR-15) | US-LGN01-001 | C-LGN01-01, C-LGN01-02 | ST-LGN01-001-BE-07 |
| `backend/libs/accounts/repositories/admin_user/` | New (named in structure) | AdminUserRepository: get_by_username, get_by_id, bump_failed_attempts, set_locked, clear_attempts (contract.py, database.py, __init__.py; bound parameters only) | US-LGN01-001 | C-LGN01-01 | ST-LGN01-001-BE-08 |
| `backend/libs/accounts/models/admin_user_model.py` | New (table from Annex C base revision) | AdminUserModel (failed_attempts, locked_at, password_changed_at are Suggested columns if Annex C lacks them) | US-LGN01-001 | C-LGN01-01 | ST-LGN01-001-BE-09 |
| `backend/libs/accounts/enums/admin_role_enum.py` | New | AdminRole: PLATFORM_SUPER_ADMIN, PLATFORM_SUPPORT, TENANT_ADMIN, TENANT_VIEWER; AccountState: INVITED, ACTIVE, LOCKED (role ids 10001, 10002, 20001, 20002) | US-LGN01-001 | C-LGN01-01 | ST-LGN01-001-BE-10 |
| `backend/libs/accounts/services/sign_in_service.py` | Reuse (EPIC-SEC-01) - call and test | SignInService: verify_password (Argon2id compare; method name Suggested until the SEC-01 LLD exists) | US-LGN01-001 | C-LGN01-01 | ST-LGN01-001-BE-11 |
| `backend/libs/cache/services/rate_limit_service.py` | Reuse (EPIC-SEC-01) - call and test | RateLimitService: check (by source and by username; 429 never says if the account exists) | US-LGN01-001 | C-LGN01-01, C-LGN01-02, C-LGN01-06, C-LGN01-07, C-LGN01-08, C-LGN01-09, C-LGN01-10 | ST-LGN01-001-BE-12 |
| `backend/tests/api/test_login_api.py` | New | test_right_pair_gives_step_one_only, test_wrong_pair_one_answer, test_unknown_user_same_answer, test_rate_limit_429, test_bad_type_400, test_hostile_text_plain, test_no_session_after_step_one | US-LGN01-001 | C-LGN01-01 | ST-LGN01-001-BE-13 |
| `backend/apps/admin_api/routers/auth/auth_router.py` | Extend (same file) | auth_router: submit_code | US-LGN01-002 | C-LGN01-02 | ST-LGN01-002-BE-01 |
| `backend/apps/admin_api/schemas/auth/code_request_schema.py` | New | CodeRequestSchema: validate_code, validate_return_to (exactly six digits; return_to at most 200 characters) | US-LGN01-002 | C-LGN01-02 | ST-LGN01-002-BE-02 |
| `backend/libs/accounts/services/code_step_service.py` | New | CodeStepService: verify_and_sign_in, fail_code | US-LGN01-002 | C-LGN01-02 | ST-LGN01-002-BE-03 |
| `backend/libs/accounts/services/accepted_code_service.py` | New | AcceptedCodeService: was_used, remember (cache entry that lives as long as the time window; a code works once) | US-LGN01-002 | C-LGN01-02 | ST-LGN01-002-BE-04 |
| `backend/libs/accounts/services/session_issue_service.py` | New | SessionIssueService: issue_session (the only door that makes a session; a later single sign-on route would call it too (TBD-LGN01-16)) | US-LGN01-002 | C-LGN01-02, C-LGN01-09 | ST-LGN01-002-BE-05 |
| `backend/libs/accounts/policies/return_path_policy.py` | New | ReturnPathPolicy: choose_redirect, is_console_path (landing page of the role unless return_to is a console page the role may open) | US-LGN01-002 | C-LGN01-02 | ST-LGN01-002-BE-06 |
| `backend/config/console_routes.py` | New | ConsoleRoutes: landing_for, pages_for (a test compares it with the front-end address map) | US-LGN01-002 | C-LGN01-02 | ST-LGN01-002-BE-07 |
| `backend/libs/accounts/errors/invalid_code_exception.py` | New | InvalidCodeException (401 INVALID_CODE (Suggested)) | US-LGN01-002 | C-LGN01-02, C-LGN01-09 | ST-LGN01-002-BE-08 |
| `backend/libs/accounts/repositories/admin_session/` | New (named in structure) | AdminSessionRepository: create, end_all_for_user, find_by_refresh_hash, rotate_refresh, mark_ended, touch_last_action (contract.py, database.py, __init__.py) | US-LGN01-002 | C-LGN01-02, C-LGN01-04 | ST-LGN01-002-BE-09 |
| `backend/libs/accounts/models/admin_session_model.py` | New (table from Annex C) | AdminSessionModel | US-LGN01-002 | C-LGN01-02, C-LGN01-04 | ST-LGN01-002-BE-10 |
| `backend/libs/accounts/repositories/mfa_factor/` | New | MfaFactorRepository: get_active, replace_factor (contract.py, database.py, __init__.py) | US-LGN01-002 | C-LGN01-02, C-LGN01-09 | ST-LGN01-002-BE-11 |
| `backend/libs/accounts/models/mfa_factor_model.py` | New (table from Annex C) | MfaFactorModel (secret column is encrypted text) | US-LGN01-002 | C-LGN01-02, C-LGN01-09 | ST-LGN01-002-BE-12 |
| `backend/apps/admin_api/utils/auth_cookie_util.py` | New | AuthCookieUtil: set_step_one, set_session, set_flow, clear_session (HTTP-only, secure, same-site; attributes read from settings) | US-LGN01-002 | C-LGN01-01, C-LGN01-02, C-LGN01-04 | ST-LGN01-002-BE-13 |
| `backend/apps/admin_api/presenters/auth/auth_presenter.py` | Extend (same file) | AuthPresenter: present_signed_in | US-LGN01-002 | C-LGN01-02 | ST-LGN01-002-BE-14 |
| `backend/libs/accounts/services/mfa_service.py` | Reuse (EPIC-SEC-01) - call and test | MfaService: verify_code (one time step either side; method name Suggested) | US-LGN01-002 | C-LGN01-02, C-LGN01-09 | ST-LGN01-002-BE-15 |
| `backend/tests/api/test_code_step_api.py` | New | test_right_code_issues_session, test_wrong_code_own_message, test_no_step_one_401, test_used_code_refused, test_locked_refused_with_right_code, test_new_session_replaces_old, test_return_to_outside_console_ignored, test_cookie_flags, test_bad_code_400 | US-LGN01-002 | C-LGN01-02 | ST-LGN01-002-BE-16 |

**Steps: LoginFlowService.start_sign_in (US-LGN01-001)**

| Step | What happens | Depends on (Class.method) |
|---|---|---|
| 1 | Limit the call by source and by username; a passed limit is 429 with the standard body (control step for AC-SEC-LGN-01-03). | RateLimitService.check |
| 2 | Check type and length of both fields; markup and quotes stay plain text; name the wrong field (control step for AC-SEC-LGN-01-13). | LoginRequestSchema.validate_username, LoginRequestSchema.validate_password |
| 3 | Find the account; if none, run a dummy hash check so the time is alike (control step for AC-SEC-LGN-01-02). | AdminUserRepository.get_by_username, LoginFlowService.dummy_check |
| 4 | Compare the password with the stored hash. On a mismatch add one to the shared counter, lock at the limit and answer with the one wrong-pair body and the attempts left. | SignInService.verify_password, FailedAttemptService.register_failure, InvalidCredentialsException |
| 5 | On a match issue the one-time step-1 value bound to the account and answer `mfa_required`; no session yet (control step for AC-SEC-LGN-01-04). | StepOneTokenService.issue, AuthPresenter.present_step_one, AuthCookieUtil.set_step_one |
| 6 | Write the audit entry for success or failure, without the password. | AuthAuditService.record_sign_in |

**Steps: CodeStepService.verify_and_sign_in (US-LGN01-002)**

| Step | What happens | Depends on (Class.method) |
|---|---|---|
| 1 | Limit the call; check the step-1 value is present, open and unused, then mark it used; otherwise 401 UNAUTHORIZED. | RateLimitService.check, StepOneTokenService.consume |
| 2 | Check the code is six digits and the return page has a sane type and length (control step for AC-SEC-LGN-01-13). | CodeRequestSchema.validate_code, CodeRequestSchema.validate_return_to |
| 3 | If the account is locked, refuse with the generic invalid-credentials reply (401, same as a wrong code or password) even for the right code. | AdminUserRepository.get_by_id, AccountLockedException |
| 4 | Refuse a code accepted once already, then verify with one step of tolerance; a wrong code adds one to the shared counter and answers with attempts left (control step for AC-SEC-LGN-01-05). | AcceptedCodeService.was_used, MfaService.verify_code, FailedAttemptService.register_failure, InvalidCodeException |
| 5 | On success remember the code, make a new session (any earlier one ends) and set the cookies (control step for AC-SEC-LGN-01-08). | AcceptedCodeService.remember, SessionIssueService.issue_session, AuthCookieUtil.set_session |
| 6 | Read the role from the account; the return page is accepted only if the role may open it (control step for AC-SEC-LGN-01-12). | ReturnPathPolicy.choose_redirect, ConsoleRoutes.pages_for, ConsoleRoutes.landing_for |
| 7 | Write the audit entry and answer with role and `redirect_to`. | AuthAuditService.record_sign_in, AuthPresenter.present_signed_in |

**Sign-in, two steps (key flow)**

```mermaid
sequenceDiagram
    participant UI as SignInPage and CodeStep
    participant R as auth_router
    participant L as LoginFlowService
    participant C as CodeStepService
    participant S as SessionIssueService
    UI->>R: POST auth/login (username, password)
    R->>L: start_sign_in
    L-->>R: mfa_required and step-1 cookie, or 401 with attempts_left (a locked account gets the same 401), 429
    UI->>R: POST auth/mfa (code, return_to)
    R->>C: verify_and_sign_in
    C->>S: issue_session (earlier session ends)
    S-->>C: session cookies
    C-->>R: role and redirect_to, or 401 INVALID_CODE (a locked account gets the same generic 401)
    R-->>UI: 200 or error
```

### 6.2 Slice S2 - Lock after five wrong attempts, unlock, and the two settings (BE, stories 003 and 005)

One shared counter counts wrong passwords and wrong codes. The lock rule itself is `AccountLockPolicy` (EPIC-SEC-01). This slice writes the counter service, the unlock call and the rule of who may act for whom (L-D3). The unlock route goes into the existing `accounts_router.py` skeleton, which already has the prefix `/accounts`.

| File (repo path under source-code/) | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/libs/accounts/services/failed_attempt_service.py` | New | FailedAttemptService: register_failure, register_success (counter and lock in one write; returns attempts left) | US-LGN01-003 | C-LGN01-01, C-LGN01-02, C-LGN01-03 | ST-LGN01-003-BE-01 |
| `backend/libs/accounts/policies/account_lock_policy.py` | Reuse (EPIC-SEC-01) - call and test | AccountLockPolicy: limit_reached, is_locked (limit read from AuthSettingsService; no timed release) | US-LGN01-003 | C-LGN01-03 | ST-LGN01-003-BE-02 |
| `backend/libs/accounts/policies/approver_rule_policy.py` | New | ApproverRulePolicy: may_manage, approver_kind_for (rule L-D3 as data: same-tenant Administrator for tenant users, Super Administrator for tenant Administrators, another Super Administrator for platform users) | US-LGN01-003 | C-LGN01-03, C-LGN01-11 | ST-LGN01-003-BE-03 |
| `backend/apps/admin_api/routers/accounts/accounts_router.py` | Extend (skeleton exists, no route yet) | accounts_router: unlock_account (`router = APIRouter(prefix="/accounts")` is already there) | US-LGN01-003 | C-LGN01-03 | ST-LGN01-003-BE-04 |
| `backend/apps/admin_api/schemas/accounts/unlock_request_schema.py` | New | UnlockRequestSchema: validate_user_id, validate_reason (reason 5 to 500, optional (Suggested)) | US-LGN01-003 | C-LGN01-03 | ST-LGN01-003-BE-05 |
| `backend/apps/admin_api/presenters/accounts/account_presenter.py` | New | AccountPresenter: present_state | US-LGN01-003 | C-LGN01-03 | ST-LGN01-003-BE-06 |
| `backend/libs/accounts/services/unlock_service.py` | New | UnlockService: unlock, load_target (a repeat call changes nothing) | US-LGN01-003 | C-LGN01-03 | ST-LGN01-003-BE-07 |
| `backend/libs/accounts/errors/forbidden_unlock_exception.py` | New | ForbiddenUnlockException (403; refusal is audited) | US-LGN01-003 | C-LGN01-03 | ST-LGN01-003-BE-08 |
| `backend/libs/access/services/tenant_scope_service.py` | Reuse (EPIC-SEC-01) - call and test | TenantScopeService: resolve_tenant (tenant of the caller from the session only) | US-LGN01-003 | C-LGN01-03, C-LGN01-11 | ST-LGN01-003-BE-09 |
| `backend/tests/api/test_lock_unlock_api.py` | New | test_fifth_wrong_attempt_locks, test_passwords_and_codes_count_together, test_right_pair_refused_while_locked, test_unlock_by_named_approver, test_unlock_by_other_tenant_403, test_support_and_viewer_403, test_second_unlock_no_change, test_success_resets_counter, test_rollback_counter_and_state | US-LGN01-003 | C-LGN01-03 | ST-LGN01-003-BE-10 |
| `backend/config/auth.py` | New (structure 2.3 names config/) | AuthSettings: lock_limit, idle_minutes, access_minutes, refresh_hours, step_one_minutes, flow_minutes, link_days, totp_window; validate_ranges (defaults 5 and 15 (T-D2, CQ-02); an out-of-range value stops the start) | US-LGN01-005 | - | ST-LGN01-005-BE-01 |
| `backend/libs/accounts/services/auth_settings_service.py` | New | AuthSettingsService: current, record_if_changed (read at use, not only at start-up; a changed value is written to the audit log) | US-LGN01-005 | - | ST-LGN01-005-BE-02 |
| `backend/tests/api/test_auth_settings_api.py` | New | test_new_lock_limit_next_attempt, test_new_idle_next_refresh, test_zero_refused_at_start, test_change_is_audited | US-LGN01-005 | - | ST-LGN01-005-BE-03 |

**Steps: FailedAttemptService.register_failure and UnlockService.unlock (US-LGN01-003)**

| Step | What happens | Depends on (Class.method) |
|---|---|---|
| 1 | On a wrong password or a wrong code add one to the counter in the same write that records the attempt (control step for AC-SEC-LGN-01-01). | AdminUserRepository.bump_failed_attempts, FailedAttemptService.register_failure |
| 2 | If the count reaches the limit read from settings, set the state locked and write the audit entry. | AuthSettingsService.current, AccountLockPolicy.limit_reached, AdminUserRepository.set_locked, AuthAuditService.record_lock |
| 3 | On every sign-in and code call check the state first; a locked account gets the same generic invalid-credentials reply as a wrong password (401), even with the right values; the lock is audited and alerted and the owner is sent a mailed recovery notice. | AccountLockPolicy.is_locked, AccountLockedException |
| 4 | Unlock: load the target inside the caller's tenant scope; unknown or other-tenant is 404. | TenantScopeService.resolve_tenant, UnlockService.load_target |
| 5 | Check the caller against rule L-D3; refuse and log otherwise (control step for AC-SEC-LGN-01-10). | ApproverRulePolicy.may_manage, ForbiddenUnlockException |
| 6 | Set the state active and the counter to zero in one write; write the audit entry; a repeat call changes nothing. | AdminUserRepository.clear_attempts, AuthAuditService.record_unlock |
| 7 | A successful sign-in sets the counter to zero. | FailedAttemptService.register_success |

**Account state**

```mermaid
stateDiagram-v2
    [*] --> Invited: invitation created
    Invited --> Active: password and app set
    Active --> Locked: fifth wrong attempt
    Locked --> Active: unlock by the named approver
    Active --> Active: right sign-in resets the counter
```

### 6.3 Slice S3 - Session refresh, idle end, sign-out and the guard (BE, stories 004 and 013)

A refresh value works once and is replaced on every use. The guard refuses every route that is not on the written public list, and refuses when a check itself fails. `SessionAuthenticationService` (EPIC-SEC-01) reads the session; the files here are thin.

| File (repo path under source-code/) | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/apps/admin_api/routers/auth/auth_router.py` | Extend (same file) | auth_router: refresh_session, logout | US-LGN01-004 | C-LGN01-04, C-LGN01-05 | ST-LGN01-004-BE-01 |
| `backend/libs/accounts/services/session_lifecycle_service.py` | New | SessionLifecycleService: refresh, sign_out, check_idle, check_account_valid (idle limit from AuthSettingsService; idle answer carries `idle_minutes`) | US-LGN01-004 | C-LGN01-04, C-LGN01-05 | ST-LGN01-004-BE-02 |
| `backend/libs/access/services/session_authentication_service.py` | Reuse (EPIC-SEC-01) - call and test | SessionAuthenticationService: authenticate (where the last action time is written is point D14) | US-LGN01-004 | C-LGN01-04, C-LGN01-05 | ST-LGN01-004-BE-03 |
| `backend/tests/api/test_refresh_logout_api.py` | New | test_refresh_replaces_value, test_old_refresh_value_ends_session, test_idle_401_with_minutes, test_logout_ends_server_side, test_call_after_logout_refused, test_locked_meanwhile_401, test_offboarded_tenant_403, test_store_down_refused | US-LGN01-004 | C-LGN01-04, C-LGN01-05 | ST-LGN01-004-BE-04 |
| `backend/apps/admin_api/dependencies/session_dependency.py` | New (reuses libs/access) | session_dependency: require_session (thin: calls SessionAuthenticationService.authenticate; any error is a refusal) | US-LGN01-013 | - | ST-LGN01-013-BE-01 |
| `backend/apps/admin_api/dependencies/public_routes.py` | New | PublicRouteList: paths, is_public (the written list: login, mfa, links/check, set-password, mfa/setup, mfa/register, reset-requests, health) | US-LGN01-013 | - | ST-LGN01-013-BE-02 |
| `backend/apps/admin_api/main.py` | Extend (skeleton) | main: create_app (include auth and accounts routers under /admin/v1, session guard as default, standard exception handler) (PLT-01 adds the tenants router to the same function) | US-LGN01-013 | - | ST-LGN01-013-BE-03 |
| `backend/tests/security/test_route_inventory_admin_api.py` | New | test_every_route_guarded_or_listed, test_unlisted_route_fails_build, test_step_one_only_refused, test_session_store_down_refused, test_permission_error_refused | US-LGN01-013 | - | ST-LGN01-013-BE-04 |

**Steps: SessionLifecycleService.refresh (US-LGN01-004)**

| Step | What happens | Depends on (Class.method) |
|---|---|---|
| 1 | Read the refresh value from the cookie and find the session; unknown or ended is 401. | AdminSessionRepository.find_by_refresh_hash, SessionAuthenticationService.authenticate |
| 2 | Compare now with the last action time; past the idle limit the session ends and the answer carries the idle time (control step for AC-SEC-LGN-01-09). | SessionLifecycleService.check_idle, AdminSessionRepository.mark_ended |
| 3 | Check the account is active, not locked, the user not removed and the tenant not offboarded. | SessionLifecycleService.check_account_valid |
| 4 | Issue new access and refresh values and mark the old refresh value used; a second use of an old value ends the session. | AdminSessionRepository.rotate_refresh, AuthCookieUtil.set_session |
| 5 | Sign-out: mark the session ended, clear the cookies, write the audit entry. | SessionLifecycleService.sign_out, AuthCookieUtil.clear_session, AuthAuditService.record_sign_in |

**Steps: session_dependency.require_session (US-LGN01-013)**

| Step | What happens | Depends on (Class.method) |
|---|---|---|
| 1 | A route on the written list passes without a session; every other route needs one. | PublicRouteList.is_public |
| 2 | Read the session from the cookies; a person with step 1 only has none and is refused (control step for AC-SEC-LGN-01-04). | SessionAuthenticationService.authenticate |
| 3 | Any error in the session store or a permission lookup is a refusal with the standard body, never an allow (control step for AC-SEC-LGN-01-19). | session_dependency.require_session, ExceptionHandler.handle |

### 6.4 Slice S4 - One-time links, set password, register the app (BE, stories 007, 008 and 009)

A link is one-time and stored as a hash. Opening its page checks it and gives a short flow value; the flow value carries the person through set password and app registration. Password and app writes use one unit of work, so a failure leaves nothing half-written.

| File (repo path under source-code/) | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/apps/admin_api/routers/auth/credential_links_router.py` | New | credential_links_router: check_link | US-LGN01-007 | C-LGN01-06 | ST-LGN01-007-BE-01 |
| `backend/apps/admin_api/schemas/auth/link_check_request_schema.py` | New | LinkCheckRequestSchema: validate_token | US-LGN01-007 | C-LGN01-06 | ST-LGN01-007-BE-02 |
| `backend/libs/accounts/services/credential_link_service.py` | New | CredentialLinkService: create_invitation, create_reset_link, cancel_open_links, mark_used (names create_invitation and the e-mail call are the ones EPIC-PLT-01 uses; link value only as a hash) | US-LGN01-007 | C-LGN01-06 | ST-LGN01-007-BE-03 |
| `backend/libs/accounts/services/link_check_service.py` | New | LinkCheckService: check_link, next_step_for | US-LGN01-007 | C-LGN01-06 | ST-LGN01-007-BE-04 |
| `backend/libs/accounts/services/flow_value_service.py` | New | FlowValueService: issue, read, end, hold_pending_secret (random id in an HTTP-only cookie; state in the cache; 15 minutes (Suggested)) | US-LGN01-007 | C-LGN01-06, C-LGN01-07, C-LGN01-08, C-LGN01-09 | ST-LGN01-007-BE-05 |
| `backend/libs/common/services/secure_token_service.py` | Reuse (EPIC-SEC-01) - call and test | SecureTokenService: new_token, hash_token (the one helper over the secure random source; name Suggested) | US-LGN01-007 | C-LGN01-06, C-LGN01-08 | ST-LGN01-007-BE-06 |
| `backend/libs/accounts/repositories/auth_link/` | New | AuthLinkRepository: insert, find_by_hash, cancel_open_for_user, mark_used (contract.py, database.py, __init__.py) | US-LGN01-007 | C-LGN01-06 | ST-LGN01-007-BE-07 |
| `backend/libs/accounts/models/auth_link_model.py` | New (table name Suggested) | AuthLinkModel | US-LGN01-007 | C-LGN01-06 | ST-LGN01-007-BE-08 |
| `backend/libs/accounts/enums/auth_link_enum.py` | New | AuthLinkPurpose: INVITATION, PASSWORD_RESET, SECOND_FACTOR_RESET, BOTH; AuthLinkState: OPEN, USED, CANCELLED, EXPIRED | US-LGN01-007 | C-LGN01-06 | ST-LGN01-007-BE-09 |
| `backend/libs/accounts/errors/link_invalid_exception.py` | New | LinkInvalidException (410 LINK_INVALID; one plain message) | US-LGN01-007 | C-LGN01-06, C-LGN01-07, C-LGN01-08, C-LGN01-09 | ST-LGN01-007-BE-10 |
| `backend/tests/api/test_link_check_api.py` | New | test_open_link_gives_purpose, test_used_expired_cancelled_same_answer, test_newer_link_cancels_older, test_value_stored_as_hash, test_guessing_rate_limited, test_removed_user_refused, test_bad_token_400 | US-LGN01-007 | C-LGN01-06 | ST-LGN01-007-BE-11 |
| `backend/apps/admin_api/routers/auth/credential_links_router.py` | Extend (same file) | credential_links_router: set_password | US-LGN01-008 | C-LGN01-07 | ST-LGN01-008-BE-01 |
| `backend/apps/admin_api/schemas/auth/set_password_request_schema.py` | New | SetPasswordRequestSchema: validate_lengths, validate_match (12 to 128; both fields equal; server checks again) | US-LGN01-008 | C-LGN01-07 | ST-LGN01-008-BE-02 |
| `backend/libs/accounts/services/set_password_service.py` | New | SetPasswordService: set_password, next_step | US-LGN01-008 | C-LGN01-07 | ST-LGN01-008-BE-03 |
| `backend/libs/accounts/policies/password_policy.py` | Reuse (EPIC-SEC-01) - call and test | PasswordPolicy: check_rule, is_reused, is_common (12 characters, a letter and a digit, not the last five, not on the common list; list source Suggested) | US-LGN01-008 | C-LGN01-07 | ST-LGN01-008-BE-04 |
| `backend/libs/accounts/services/user_service.py` | Reuse (EPIC-SEC-01) - call and test | UserService: create_invited_user, store_password_hash (create_invited_user is called by EPIC-PLT-01; store_password_hash name Suggested) | US-LGN01-008 | C-LGN01-07 | ST-LGN01-008-BE-05 |
| `backend/libs/accounts/repositories/password_history/` | New | PasswordHistoryRepository: last_five, add (contract.py, database.py, __init__.py) | US-LGN01-008 | C-LGN01-07 | ST-LGN01-008-BE-06 |
| `backend/libs/accounts/models/password_history_model.py` | New (table Suggested) | PasswordHistoryModel (hash only) | US-LGN01-008 | C-LGN01-07 | ST-LGN01-008-BE-07 |
| `backend/libs/accounts/errors/password_rejected_exception.py` | New | PasswordRejectedException (422 PASSWORD_REJECTED names the rule) | US-LGN01-008 | C-LGN01-07 | ST-LGN01-008-BE-08 |
| `backend/apps/admin_api/utils/no_store_response_util.py` | New | NoStoreResponseUtil: apply (no-store on set-password, mfa/setup and mfa/register replies; the shared header middleware is EPIC-SEC-01) | US-LGN01-008 | C-LGN01-07, C-LGN01-08 | ST-LGN01-008-BE-09 |
| `backend/libs/database/services/unit_of_work_service.py` | Reuse (EPIC-SEC-01) - call and test | UnitOfWork: run (one commit or one rollback) | US-LGN01-008 | C-LGN01-07, C-LGN01-09, C-LGN01-11 | ST-LGN01-008-BE-10 |
| `backend/tests/api/test_set_password_api.py` | New | test_set_password_ok, test_short_password_422, test_no_digit_422, test_last_five_422, test_common_password_422, test_old_password_stays_on_refusal, test_reset_ends_old_password, test_response_no_store_and_no_value, test_rollback_hash_history_link, test_bad_length_400 | US-LGN01-008 | C-LGN01-07 | ST-LGN01-008-BE-11 |
| `backend/apps/admin_api/routers/auth/credential_links_router.py` | Extend (same file) | credential_links_router: start_mfa_setup, register_mfa | US-LGN01-009 | C-LGN01-08, C-LGN01-09 | ST-LGN01-009-BE-01 |
| `backend/apps/admin_api/schemas/auth/mfa_register_request_schema.py` | New | MfaRegisterRequestSchema: validate_code | US-LGN01-009 | C-LGN01-09 | ST-LGN01-009-BE-02 |
| `backend/libs/accounts/services/mfa_enrolment_service.py` | New | MfaEnrolmentService: start_setup, register_factor, build_otpauth_uri (secret held pending for the flow; shown once) | US-LGN01-009 | C-LGN01-08, C-LGN01-09 | ST-LGN01-009-BE-03 |
| `backend/libs/accounts/services/mfa_secret_cipher_service.py` | New | MfaSecretCipher: encrypt, decrypt (key from settings, never in code (Suggested class)) | US-LGN01-009 | C-LGN01-09 | ST-LGN01-009-BE-04 |
| `backend/apps/admin_api/presenters/auth/auth_presenter.py` | Extend (same file) | AuthPresenter: present_mfa_setup (secret and otpauth address in the body only) | US-LGN01-009 | C-LGN01-08 | ST-LGN01-009-BE-05 |
| `backend/tests/api/test_mfa_enrolment_api.py` | New | test_setup_gives_secret_once, test_reload_makes_new_secret, test_right_first_code_signs_in, test_wrong_code_stays, test_old_app_ends, test_secret_not_in_log_or_address, test_flow_expired_410, test_rollback_factor_and_session | US-LGN01-009 | C-LGN01-08, C-LGN01-09 | ST-LGN01-009-BE-06 |

**Steps: LinkCheckService.check_link (US-LGN01-007)**

| Step | What happens | Depends on (Class.method) |
|---|---|---|
| 1 | Limit the call by source; check the token type and length. | RateLimitService.check, LinkCheckRequestSchema.validate_token |
| 2 | Hash the posted value and find the link; unknown, used, cancelled or past expiry is the one LINK_INVALID answer (control step for AC-SEC-LGN-01-07). | SecureTokenService.hash_token, AuthLinkRepository.find_by_hash, LinkInvalidException |
| 3 | Check the person is still there and the tenant is not offboarded. | AdminUserRepository.get_by_id |
| 4 | Set the short flow value and answer with the purpose and next step; change nothing else. | FlowValueService.issue, LinkCheckService.next_step_for |

**Steps: SetPasswordService.set_password and MfaEnrolmentService (US-LGN01-008, 009)**

| Step | What happens | Depends on (Class.method) |
|---|---|---|
| 1 | Read the flow value; an ended flow is LINK_INVALID. | FlowValueService.read |
| 2 | Check both fields and the rule; name the broken rule and keep the old password (control step for AC-SEC-LGN-01-06). | SetPasswordRequestSchema.validate_lengths, SetPasswordRequestSchema.validate_match, PasswordPolicy.check_rule, PasswordPolicy.is_reused, PasswordPolicy.is_common, PasswordHistoryRepository.last_five |
| 3 | In one unit of work store the new hash, add it to the history and mark the link used (or leave it open until the app is registered, for a combined reset). | UnitOfWork.run, UserService.store_password_hash, PasswordHistoryRepository.add, CredentialLinkService.mark_used |
| 4 | Answer with no-store headers; the password is in no log, address or reply (control step for AC-SEC-LGN-01-14). | NoStoreResponseUtil.apply, SetPasswordService.next_step |
| 5 | Set-up: make a secret from the secure random source, hold it pending in the flow, answer once with the text and the otpauth address. | MfaEnrolmentService.start_setup, SecureTokenService.new_token, FlowValueService.hold_pending_secret, MfaEnrolmentService.build_otpauth_uri |
| 6 | Register: check six digits; verify against the pending secret; a wrong code adds one to the counter. | MfaRegisterRequestSchema.validate_code, MfaService.verify_code, FailedAttemptService.register_failure |
| 7 | In one unit of work store the encrypted secret, end earlier factors, create the session and end the flow. | UnitOfWork.run, MfaSecretCipher.encrypt, MfaFactorRepository.replace_factor, SessionIssueService.issue_session, FlowValueService.end |
| 8 | Write the audit entries for password set and registration. | AuthAuditService.record_password_set, AuthAuditService.record_registration |

**One-time link**

```mermaid
stateDiagram-v2
    [*] --> Open: invitation or approved reset
    Open --> Checked: page opens, flow value given
    Checked --> Used: password or app set
    Open --> Cancelled: newer link made
    Open --> Expired: 7 days
    Checked --> Expired: flow value ends
```

### 6.5 Slice S5 - Ask for a reset, approve it, send the link (BE, stories 010 and 011)

The request answers the same for every username. Approval is checked against rule L-D3 on the server and is safe to repeat. The list the approver sees and the Approve and Unlock buttons belong to EPIC-PLT-04 and EPIC-TEN-09; this slice gives them the calls and the data reader.

| File (repo path under source-code/) | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/apps/admin_api/routers/auth/reset_requests_router.py` | New | reset_requests_router: request_reset | US-LGN01-010 | C-LGN01-10 | ST-LGN01-010-BE-01 |
| `backend/apps/admin_api/schemas/auth/reset_request_schema.py` | New | ResetRequestSchema: validate_username, validate_kind (kind password, second_factor or both; default password) | US-LGN01-010 | C-LGN01-10 | ST-LGN01-010-BE-02 |
| `backend/libs/accounts/services/reset_request_service.py` | New | ResetRequestService: request_reset (same 202 answer for known and unknown username) | US-LGN01-010 | C-LGN01-10 | ST-LGN01-010-BE-03 |
| `backend/libs/accounts/repositories/reset_request/` | New | ResetRequestRepository: insert, cancel_open_for_user, get_in_scope, mark_approved, list_open_for_approver (contract.py, database.py, __init__.py; list_open_for_approver is read by EPIC-PLT-04 and EPIC-TEN-09) | US-LGN01-010 | C-LGN01-10, C-LGN01-11 | ST-LGN01-010-BE-04 |
| `backend/libs/accounts/models/reset_request_model.py` | New (table name Suggested) | ResetRequestModel | US-LGN01-010 | C-LGN01-10 | ST-LGN01-010-BE-05 |
| `backend/libs/accounts/enums/reset_request_enum.py` | New | ResetKind: PASSWORD, SECOND_FACTOR, BOTH; ResetState: PENDING, APPROVED, REPLACED, EXPIRED | US-LGN01-010 | C-LGN01-10 | ST-LGN01-010-BE-06 |
| `backend/tests/api/test_reset_request_api.py` | New | test_known_and_unknown_same_202, test_newer_request_replaces_older, test_locked_person_may_ask, test_rate_limit_429, test_bad_username_400, test_kind_recorded, test_no_mail_to_typed_address | US-LGN01-010 | C-LGN01-10 | ST-LGN01-010-BE-07 |
| `backend/apps/admin_api/routers/auth/reset_requests_router.py` | Extend (same file) | reset_requests_router: approve_reset | US-LGN01-011 | C-LGN01-11 | ST-LGN01-011-BE-01 |
| `backend/apps/admin_api/schemas/auth/approve_reset_schema.py` | New | ApproveResetSchema: validate_request_id, validate_idempotency_key | US-LGN01-011 | C-LGN01-11 | ST-LGN01-011-BE-02 |
| `backend/libs/accounts/services/reset_approval_service.py` | New | ResetApprovalService: approve, require_approver, send_link_mail | US-LGN01-011 | C-LGN01-11 | ST-LGN01-011-BE-03 |
| `backend/libs/accounts/errors/already_decided_exception.py` | New | AlreadyDecidedException (409 CONFLICT) | US-LGN01-011 | C-LGN01-11 | ST-LGN01-011-BE-04 |
| `backend/libs/common/services/idempotency_service.py` | Reuse (EPIC-SEC-01) - call and test | IdempotencyGuard: run_once (Idempotency-Key header; same key returns the first result) | US-LGN01-011 | C-LGN01-11 | ST-LGN01-011-BE-05 |
| `backend/tests/api/test_reset_approve_api.py` | New | test_named_approver_ok, test_other_tenant_admin_403_and_logged, test_support_and_viewer_403, test_double_send_one_link, test_replaced_request_409, test_unknown_request_404, test_mail_down_503_request_stays_open, test_rollback_link_and_state | US-LGN01-011 | C-LGN01-11 | ST-LGN01-011-BE-06 |

**Steps: ResetRequestService.request_reset (US-LGN01-010)**

| Step | What happens | Depends on (Class.method) |
|---|---|---|
| 1 | Limit by source and username; check username and kind (control step for AC-SEC-LGN-01-03 and 13). | RateLimitService.check, ResetRequestSchema.validate_username, ResetRequestSchema.validate_kind |
| 2 | Find the account; if found cancel earlier open requests and record the new one with its kind. | AdminUserRepository.get_by_username, ResetRequestRepository.cancel_open_for_user, ResetRequestRepository.insert |
| 3 | Answer 202 with the same text whether or not an account was found; audit only when found. | AuthAuditService.record_reset_request |

**Steps: ResetApprovalService.approve (US-LGN01-011)**

| Step | What happens | Depends on (Class.method) |
|---|---|---|
| 1 | Check the identifier format and load the request inside the caller's tenant scope. | ApproveResetSchema.validate_request_id, TenantScopeService.resolve_tenant, ResetRequestRepository.get_in_scope |
| 2 | Check the caller against rule L-D3 for the request's user; refuse and log otherwise (control step for AC-SEC-LGN-01-10). | ResetApprovalService.require_approver, ApproverRulePolicy.may_manage |
| 3 | Look up the Idempotency-Key; a seen key returns the first result (control step for AC-SEC-LGN-01-11). | IdempotencyGuard.run_once, ApproveResetSchema.validate_idempotency_key |
| 4 | In one unit of work create the link, mark the request approved and store the key. | UnitOfWork.run, CredentialLinkService.create_reset_link, ResetRequestRepository.mark_approved |
| 5 | After the commit send the e-mail through the shared sender; a mail failure leaves the request open and gives the standard 503. | ResetApprovalService.send_link_mail, InvitationMailService.send_link |
| 6 | Write the audit entry; the approver never sees the link. | AuthAuditService.record_approval |

### 6.6 Slice S6 - Mail to the account address, audit and alert, first Super Administrator command (BE, stories 012, 006 and 014)

Internal pieces with no screen. The mail goes through one port so that the on-premise relay (not contracted, HLD 7.8) can be swapped in. The audit entries go through `AuditService` (EPIC-SEC-01).

| File (repo path under source-code/) | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/libs/accounts/services/invitation_mail_service.py` | New | InvitationMailService: send_link, build_message (address read from the account, never from a request) | US-LGN01-012 | C-LGN01-07, C-LGN01-11 | ST-LGN01-012-BE-01 |
| `backend/libs/accounts/ports/mail_sender_port.py` | New | MailSenderPort: send (Protocol; adapters below) | US-LGN01-012 | - | ST-LGN01-012-BE-02 |
| `backend/libs/accounts/services/host_mail_adapter_service.py` | New | HostMailAdapter: send (calls the outside-call client; cloud e-mail service INT-04) | US-LGN01-012 | - | ST-LGN01-012-BE-03 |
| `backend/libs/common/services/outside_call_service.py` | Reuse (EPIC-SEC-01) - call and test | OutsideCallService: call (timeout, growing retries, breaker; name Suggested) | US-LGN01-012 | - | ST-LGN01-012-BE-04 |
| `backend/libs/accounts/utils/mail_header_util.py` | New | MailHeaderUtil: strip_line_breaks (applied to every value placed in a header or subject) | US-LGN01-012 | - | ST-LGN01-012-BE-05 |
| `backend/config/mail.py` | New | MailSettings: timeout_seconds, max_retries, first_wait_seconds, link_base_url (link_base_url from the environment) | US-LGN01-012 | - | ST-LGN01-012-BE-06 |
| `backend/tests/api/test_invitation_mail_api.py` | New | test_goes_only_to_account_address, test_typed_address_never_used, test_no_secret_in_body, test_line_breaks_removed, test_slow_mail_standard_answer, test_retries_stop, test_dev_adapter_refused_in_production | US-LGN01-012 | - | ST-LGN01-012-BE-07 |
| `backend/libs/accounts/services/auth_audit_service.py` | New | AuthAuditService: record_sign_in, record_lock, record_unlock, record_reset_request, record_approval, record_password_set, record_registration, count_failed_sign_ins (one door for the event names; a failed write refuses the request (Suggested, point D11)) | US-LGN01-006 | - | ST-LGN01-006-BE-01 |
| `backend/libs/accounts/enums/auth_event_enum.py` | New | AuthEvent: SIGN_IN_OK, SIGN_IN_FAILED, LOCKED, UNLOCKED, RESET_REQUESTED, RESET_APPROVED, PASSWORD_SET, FACTOR_REGISTERED, SIGNED_OUT | US-LGN01-006 | - | ST-LGN01-006-BE-02 |
| `backend/libs/accounts/utils/audit_field_filter_util.py` | New | AuditFieldFilter: strip_secrets (password, code, link value and secret never reach an entry) | US-LGN01-006 | - | ST-LGN01-006-BE-03 |
| `backend/libs/audit/services/audit_service.py` | Reuse (EPIC-SEC-01) - call and test | AuditService: record_event (append-only, hash-chained) | US-LGN01-006 | - | ST-LGN01-006-BE-04 |
| `backend/libs/observability/services/metrics_service.py` | Reuse (EPIC-SEC-01) - call and test | MetricsService: increment (counter `failed_sign_ins_total`) | US-LGN01-006 | - | ST-LGN01-006-BE-05 |
| `infra/monitoring/failed_sign_in_alert.rules.yml` | New (location Suggested; SEC-01 owns the monitoring tree) | FailedSignInAlertRule: threshold, window, receiver ({blue}threshold is a suggestion (baseline AC-SEC-PLT-49){/blue}) | US-LGN01-006 | - | ST-LGN01-006-BE-06 |
| `backend/tests/security/test_auth_audit.py` | New | test_each_event_has_who_what_when_result, test_no_secret_in_entry, test_past_entry_cannot_change, test_audit_failure_refuses, test_alert_fires_over_threshold | US-LGN01-006 | - | ST-LGN01-006-BE-07 |
| `backend/apps/control_panel/commands/create_super_admin_command.py` | New (planned in structure) | CreateSuperAdminCommand: run, parse_args, validate_email (no password set or printed; a second run for the same e-mail is refused) | US-LGN01-014 | - | ST-LGN01-014-BE-01 |
| `backend/apps/control_panel/main.py` | Extend (skeleton, `create_app` raises NotImplementedError) | main: register_commands (adds the command entry point) | US-LGN01-014 | - | ST-LGN01-014-BE-02 |
| `backend/apps/control_panel/commands/unlock_super_admin_command.py` | New (Suggested, TBD-LGN01-08) | UnlockSuperAdminCommand: run (recovery when the only Super Administrator is locked; who may run it is open) | US-LGN01-014 | - | ST-LGN01-014-BE-03 |
| `backend/tests/security/test_create_super_admin_command.py` | New | test_creates_without_password, test_invitation_sent, test_second_run_refused, test_audit_entry, test_no_default_credential_in_production_profile | US-LGN01-014 | - | ST-LGN01-014-BE-04 |

**Steps: InvitationMailService.send_link (US-LGN01-012)**

| Step | What happens | Depends on (Class.method) |
|---|---|---|
| 1 | Load the address from the account record; a request never supplies it (control step for AC-SEC-LGN-01-15). | AdminUserRepository.get_by_id |
| 2 | Build the message with the link and nothing else secret; strip line breaks from every header value. | InvitationMailService.build_message, MailHeaderUtil.strip_line_breaks |
| 3 | Send with a timeout; retries wait longer each time and stop after the stated number. | MailSenderPort.send, HostMailAdapter.send, OutsideCallService.call, MailSettings.max_retries |
| 4 | A slow or failed service gives the standard answer without internal detail; the outcome is logged without secrets. | ExceptionHandler.handle, AuthAuditService.record_approval |

**Steps: AuthAuditService and the alert (US-LGN01-006)**

| Step | What happens | Depends on (Class.method) |
|---|---|---|
| 1 | Each sign-in, lock, unlock, reset request, approval, password set and registration calls one method with who, what, when and result. | AuthAuditService.record_sign_in, AuthAuditService.record_lock, AuthAuditService.record_unlock |
| 2 | Strip every secret field before the write (control step for AC-SEC-LGN-01-16). | AuditFieldFilter.strip_secrets, AuditService.record_event |
| 3 | Count each failed sign-in; the alert rule fires over the threshold in the window and goes to the operations list (control step for AC-SEC-LGN-01-17). | MetricsService.increment, FailedSignInAlertRule.threshold |

### 6.7 Slice S7 - Screen LGN-01 states main and sign-in-error: foundation and the sign-in page (FE, story 015)

HF page `HF-LGN-01-admin-login.html`, states `main` and `sign-in-error`. This is the first front-end epic, so it also makes the shared front-end base (stylesheet port, ui pieces, api client, address map, proxy). Blocks and the component that draws each: logo and card - PublicShell; steps '1 Username and password / 2 Code' - SignInSteps; field, input - Input; alert danger - AttemptsLeftNotice; btn primary - Button; link Forgot password - a link in SignInPage. The demo accounts panel and the demo scripts `hf-shell.js`, `hf-config.js` are not ported (AC-LGN-01-20).

| File (repo path under source-code/) | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `frontend/src/app/(public)/login/page.tsx` | New (named in structure 2.2) | page: default export renders LoginRoute | US-LGN01-015 | C-LGN01-01 | ST-LGN01-015-FE-01 |
| `frontend/src/app/(public)/layout.tsx` | New | PublicLayout: render (route group `(public)` wraps the pages in PublicShell) | US-LGN01-015 | - | ST-LGN01-015-FE-02 |
| `frontend/src/constants/addressMap.ts` | New (first front-end epic; PLT-01 and others extend) | ROUTES: login, setPassword, secondFactorSetup, forgotPassword, platformOverview, tenantDashboard (F18: every address in one file) | US-LGN01-015 | - | ST-LGN01-015-FE-03 |
| `frontend/src/styles/hf-tokens.css` | New (copy of the HF file) | design tokens of the HF pages (source `docs/HF-Mockups/HighFidelityMockups/01-Login/assets/hf-tokens.css`; the matching `hf-ui.css` is copied the same way) | US-LGN01-015 | - | ST-LGN01-015-FE-04 |
| `frontend/src/styles/hf-ui.css` | New (copy of the HF file) | blocks used here: card, field, input, btn, alert, step | US-LGN01-015 | - | ST-LGN01-015-FE-05 |
| `frontend/src/components/ui/Button/Button.tsx` | New (shared ui) | Button: render | US-LGN01-015 | - | ST-LGN01-015-FE-06 |
| `frontend/src/components/ui/Input/Input.tsx` | New (shared ui) | Input: render | US-LGN01-015 | - | ST-LGN01-015-FE-07 |
| `frontend/src/components/ui/Card/Card.tsx` | New (shared ui) | Card: render | US-LGN01-015 | - | ST-LGN01-015-FE-08 |
| `frontend/src/components/ui/Alert/Alert.tsx` | New (shared ui) | Alert: render | US-LGN01-015 | - | ST-LGN01-015-FE-09 |
| `frontend/src/components/layout/PublicShell/PublicShell.tsx` | New (shared layout) | PublicShell: render | US-LGN01-015 | - | ST-LGN01-015-FE-10 |
| `frontend/src/lib/api-client.ts` | New (shared lib) | apiClient: request, handleUnauthorized (cookies only; no token in script; 401 handling is extended in slice S10) | US-LGN01-015 | - | ST-LGN01-015-FE-11 |
| `frontend/src/store/sessionStore.ts` | New (shared store) | sessionStore: setRole, clear (holds the role and the landing page only; no token) | US-LGN01-015 | - | ST-LGN01-015-FE-12 |
| `frontend/src/proxy.ts` | New (planned in structure) | proxy: proxy, isPublicPath (sends a signed-out person to /login; the server still refuses) | US-LGN01-015 | C-LGN01-02 | ST-LGN01-015-FE-13 |
| `frontend/src/features/auth/components/LoginRoute/LoginRoute.tsx` | New | LoginRoute: render, selectState (chooses sign-in, code, recovery notice (from the mailed link), session-ended or forgot state) | US-LGN01-015 | C-LGN01-01, C-LGN01-02 | ST-LGN01-015-FE-14 |
| `frontend/src/features/auth/components/SignInPage/SignInPage.tsx` | New (named in the epic) | SignInPage: render, onSubmit, onForgot | US-LGN01-015 | C-LGN01-01 | ST-LGN01-015-FE-15 |
| `frontend/src/features/auth/components/AttemptsLeftNotice/AttemptsLeftNotice.tsx` | New | AttemptsLeftNotice: render (used by the code step as well) | US-LGN01-015 | - | ST-LGN01-015-FE-16 |
| `frontend/src/features/auth/schemas/signInSchema.ts` | New | signInSchema: parse (the epic names one `authSchema.ts`; split here, one schema per file) | US-LGN01-015 | C-LGN01-01 | ST-LGN01-015-FE-17 |
| `frontend/src/features/auth/hooks/useSignIn.ts` | New | useSignIn: submit | US-LGN01-015 | C-LGN01-01 | ST-LGN01-015-FE-18 |
| `frontend/src/features/auth/services/auth.service.ts` | New | authService: login | US-LGN01-015 | C-LGN01-01 | ST-LGN01-015-FE-19 |
| `frontend/src/features/auth/types/auth.types.ts` | New | SignInAnswer, AuthRole | US-LGN01-015 | - | ST-LGN01-015-FE-20 |
| `frontend/src/features/auth/constants/auth.constants.ts` | New | AUTH_TEXT: HF wording of all eight states | US-LGN01-015 | - | ST-LGN01-015-FE-21 |
| `frontend/src/features/auth/index.ts` | Extend (skeleton, `export {}`) | exports: LoginRoute, useSessionRefresh, useSignOut | US-LGN01-015 | - | ST-LGN01-015-FE-22 |
| `frontend/tests/e2e/sign-in.spec.ts` | New | empty fields, wrong pair, same text for unknown user, rate limit, markup stays text, no demo panel | US-LGN01-015 | C-LGN01-01 | ST-LGN01-015-FE-23 |
| `frontend/tests/ux/sign-in.ux.spec.ts` | New | UX-LGN-01-main, UX-LGN-01-sign-in-error | US-LGN01-015 | - | ST-LGN01-015-FE-24 |

**Steps: Front-end handling of SignInPage (US-LGN01-015)**

| Step | What happens | Depends on (Class.method) |
|---|---|---|
| 1 | Empty username or password: mark the field required and do not leave step 1 (control step for AC-SEC-LGN-01-13). | signInSchema.parse, SignInPage.onSubmit |
| 2 | Send both values in the POST body; the password is cleared after every answer. | useSignIn.submit, authService.login |
| 3 | mfa_required: show the code step. 401: show one message with the attempts left (a locked account gets the same message; no locked page is reached from this form). 429: show the standard message and keep the username. | LoginRoute.selectState, AttemptsLeftNotice.render |
| 4 | Forgot password opens the request page. | SignInPage.onForgot |

### 6.8 Slice S8 - Screen LGN-01 states code-step and account-locked (FE, stories 016 and 017)

HF states `code-step` and `account-locked`. Blocks: step header - SignInSteps; six-digit field - SixDigitInput; links Back and I cannot use my app - CodeStep; alert danger - AttemptsLeftNotice; recovery notice card (opened from the mailed link, not from the sign-in form) and the L-D3 list - AccountLockedNotice.

| File (repo path under source-code/) | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `frontend/src/features/auth/components/CodeStep/CodeStep.tsx` | New (named in the epic) | CodeStep: render, onSubmit, onBack, onCannotUseApp | US-LGN01-016 | C-LGN01-02 | ST-LGN01-016-FE-01 |
| `frontend/src/features/auth/components/SixDigitInput/SixDigitInput.tsx` | New | SixDigitInput: render, onChange (digits only; shared by the set-up page) | US-LGN01-016 | - | ST-LGN01-016-FE-02 |
| `frontend/src/features/auth/schemas/codeSchema.ts` | New | codeSchema: parse | US-LGN01-016 | C-LGN01-02 | ST-LGN01-016-FE-03 |
| `frontend/src/features/auth/hooks/useCodeSignIn.ts` | New | useCodeSignIn: submit (on success goes to `redirect_to` of the answer) | US-LGN01-016 | C-LGN01-02 | ST-LGN01-016-FE-04 |
| `frontend/src/features/auth/services/auth.service.ts` | Extend (same file) | authService: submitCode | US-LGN01-016 | C-LGN01-02 | ST-LGN01-016-FE-05 |
| `frontend/tests/e2e/code-step.spec.ts` | New | right code lands on role menu, wrong code message, back to step 1, direct page open after step 1 only | US-LGN01-016 | C-LGN01-02 | ST-LGN01-016-FE-06 |
| `frontend/tests/ux/code-step.ux.spec.ts` | New | UX-LGN-01-code-step | US-LGN01-016 | - | ST-LGN01-016-FE-07 |
| `frontend/src/features/auth/components/AccountLockedNotice/AccountLockedNotice.tsx` | New (named in the epic) | AccountLockedNotice: render, onBack (the recovery notice page opened from the mailed link; fixed HF wording incl. who unlocks (L-D3); no unlock action) | US-LGN01-017 | C-LGN01-01, C-LGN01-02 | ST-LGN01-017-FE-01 |
| `frontend/tests/e2e/account-locked.spec.ts` | New | fifth wrong attempt and right values while locked both show the same generic wrong-pair message, the page opened from the mailed link names who unlocks | US-LGN01-017 | C-LGN01-01, C-LGN01-02 | ST-LGN01-017-FE-02 |
| `frontend/tests/ux/account-locked.ux.spec.ts` | New | UX-LGN-01-account-locked | US-LGN01-017 | - | ST-LGN01-017-FE-03 |

**Steps: Front-end handling of CodeStep and AccountLockedNotice (US-LGN01-016, 017)**

| Step | What happens | Depends on (Class.method) |
|---|---|---|
| 1 | Show the code step only after `mfa_required`; Back returns to step 1 and drops the password and the step-1 value. | LoginRoute.selectState, CodeStep.onBack |
| 2 | Send six digits with the return page; on success go to `redirect_to` and store the role. | codeSchema.parse, useCodeSignIn.submit, sessionStore.setRole |
| 3 | Wrong code: 'That code is not right' with attempts left; says nothing about the password. | AttemptsLeftNotice.render |
| 4 | The recovery notice page is shown only when opened from the mailed link; a locked account at sign-in gets the same 401 message as a wrong pair; a 401 at step 2 with an unusable step-1 value returns to step 1 with a message. | AccountLockedNotice.render, LoginRoute.selectState |
| 5 | A person with step 1 only who opens a console page is sent to sign-in, because the server refuses (control step for AC-SEC-LGN-01-04). | proxy.proxy |

### 6.9 Slice S9 - Screen LGN-01 states set-password and first-time-second-factor-set-up (FE, stories 018 and 019)

HF states `set-password` and `first-time-second-factor-set-up`. The link in the e-mail opens `/set-password`; the page moves the link value out of the address at once and posts it. {blue}Suggested: the link carries the value after `#`, so it never reaches a server log or a Referer header.{/blue} Blocks: card, two password fields, hint - SetPasswordPage with PasswordRuleHint; secret text and QR - SecondFactorSetupPage with SecretShownOnce and QrCodeImage.

| File (repo path under source-code/) | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `frontend/src/app/(public)/set-password/page.tsx` | New (address Suggested) | page: default export renders SetPasswordPage | US-LGN01-018 | C-LGN01-06, C-LGN01-07 | ST-LGN01-018-FE-01 |
| `frontend/src/features/auth/components/SetPasswordPage/SetPasswordPage.tsx` | New (named in the epic) | SetPasswordPage: render, onSubmit | US-LGN01-018 | C-LGN01-06, C-LGN01-07 | ST-LGN01-018-FE-02 |
| `frontend/src/features/auth/components/PasswordRuleHint/PasswordRuleHint.tsx` | New | PasswordRuleHint: render (shows the full rule when the server refuses) | US-LGN01-018 | - | ST-LGN01-018-FE-03 |
| `frontend/src/features/auth/components/LinkInvalidNotice/LinkInvalidNotice.tsx` | New | LinkInvalidNotice: render (wording not drawn yet (Suggested text in the criterion)) | US-LGN01-018 | C-LGN01-06 | ST-LGN01-018-FE-04 |
| `frontend/src/features/auth/schemas/setPasswordSchema.ts` | New | setPasswordSchema: parse | US-LGN01-018 | C-LGN01-07 | ST-LGN01-018-FE-05 |
| `frontend/src/features/auth/hooks/useLinkCheck.ts` | New | useLinkCheck: check (reads the value, removes it from the address, posts it) | US-LGN01-018 | C-LGN01-06 | ST-LGN01-018-FE-06 |
| `frontend/src/features/auth/hooks/useSetPassword.ts` | New | useSetPassword: submit | US-LGN01-018 | C-LGN01-07 | ST-LGN01-018-FE-07 |
| `frontend/src/features/auth/services/auth.service.ts` | Extend (same file) | authService: checkLink, setPassword | US-LGN01-018 | C-LGN01-06, C-LGN01-07 | ST-LGN01-018-FE-08 |
| `frontend/tests/e2e/set-password.spec.ts` | New | valid link, rule refusals, used link message, value removed from address, reset path | US-LGN01-018 | C-LGN01-06, C-LGN01-07 | ST-LGN01-018-FE-09 |
| `frontend/tests/ux/set-password.ux.spec.ts` | New | UX-LGN-01-set-password (and the link-invalid variant) | US-LGN01-018 | - | ST-LGN01-018-FE-10 |
| `frontend/src/app/(public)/second-factor-setup/page.tsx` | New (address Suggested) | page: default export renders SecondFactorSetupPage | US-LGN01-019 | C-LGN01-08, C-LGN01-09 | ST-LGN01-019-FE-01 |
| `frontend/src/features/auth/components/SecondFactorSetupPage/SecondFactorSetupPage.tsx` | New (named in the epic) | SecondFactorSetupPage: render, onConfirm | US-LGN01-019 | C-LGN01-08, C-LGN01-09 | ST-LGN01-019-FE-02 |
| `frontend/src/components/console/SecretShownOnce/SecretShownOnce.tsx` | Reuse (EPIC-SEC-01) - stand-in below | SecretShownOnce: render (if not yet built, a minimal version is made here and handed to SEC-01) | US-LGN01-019 | - | ST-LGN01-019-FE-03 |
| `frontend/src/features/auth/components/QrCodeImage/QrCodeImage.tsx` | New (Suggested) | QrCodeImage: render (drawn in the browser from the otpauth address; no outside QR service) | US-LGN01-019 | C-LGN01-08 | ST-LGN01-019-FE-04 |
| `frontend/src/features/auth/hooks/useMfaSetup.ts` | New | useMfaSetup: start, confirm (secret kept in component state only, never in storage or address) | US-LGN01-019 | C-LGN01-08, C-LGN01-09 | ST-LGN01-019-FE-05 |
| `frontend/src/features/auth/services/auth.service.ts` | Extend (same file) | authService: startMfaSetup, registerMfa | US-LGN01-019 | C-LGN01-08, C-LGN01-09 | ST-LGN01-019-FE-06 |
| `frontend/tests/e2e/second-factor-setup.spec.ts` | New | secret shown once, right first code signs in, wrong code stays, reload gives a new secret | US-LGN01-019 | C-LGN01-08, C-LGN01-09 | ST-LGN01-019-FE-07 |
| `frontend/tests/ux/second-factor-setup.ux.spec.ts` | New | UX-LGN-01-first-time-second-factor-set-up | US-LGN01-019 | - | ST-LGN01-019-FE-08 |

**Steps: Front-end handling of set-password and set-up (US-LGN01-018, 019)**

| Step | What happens | Depends on (Class.method) |
|---|---|---|
| 1 | Open: read the link value, remove it from the address, post it; invalid link shows the plain message and nothing else. | useLinkCheck.check, LinkInvalidNotice.render |
| 2 | Check length, a letter and a digit, and equal fields before sending; show the server's rule on refusal. | setPasswordSchema.parse, PasswordRuleHint.render, useSetPassword.submit |
| 3 | Next step from the answer: set-up of the app, or sign-in when only the password was reset. | SetPasswordPage.onSubmit |
| 4 | Set-up: fetch the secret once and show it as text and as a QR code; keep it only in the page. | useMfaSetup.start, SecretShownOnce.render, QrCodeImage.render |
| 5 | Confirm with the first code; a wrong code keeps the person on the page; success goes to the landing page. | SixDigitInput.onChange, SecondFactorSetupPage.onConfirm, useMfaSetup.confirm |

### 6.10 Slice S10 - Screen LGN-01 states forgot-password and session-expired (FE, stories 020 and 021)

HF states `forgot-password` and `session-expired`. The reset request page has the password wording only; a choice of password, app or both is Suggested (point 5). The session-ended page needs the idle time from the server and the page the person was on.

| File (repo path under source-code/) | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `frontend/src/app/(public)/forgot-password/page.tsx` | New (address Suggested) | page: default export renders ForgotPasswordPage | US-LGN01-020 | C-LGN01-10 | ST-LGN01-020-FE-01 |
| `frontend/src/features/auth/components/ForgotPasswordPage/ForgotPasswordPage.tsx` | New (named in the epic) | ForgotPasswordPage: render, onSubmit, onBack | US-LGN01-020 | C-LGN01-10 | ST-LGN01-020-FE-02 |
| `frontend/src/features/auth/schemas/resetRequestSchema.ts` | New | resetRequestSchema: parse | US-LGN01-020 | C-LGN01-10 | ST-LGN01-020-FE-03 |
| `frontend/src/features/auth/hooks/useResetRequest.ts` | New | useResetRequest: submit (same confirmation for every username) | US-LGN01-020 | C-LGN01-10 | ST-LGN01-020-FE-04 |
| `frontend/src/features/auth/services/auth.service.ts` | Extend (same file) | authService: requestReset | US-LGN01-020 | C-LGN01-10 | ST-LGN01-020-FE-05 |
| `frontend/tests/e2e/forgot-password.spec.ts` | New | empty username, same confirmation for known and unknown, limit message, I cannot use my app opens it | US-LGN01-020 | C-LGN01-10 | ST-LGN01-020-FE-06 |
| `frontend/tests/ux/forgot-password.ux.spec.ts` | New | UX-LGN-01-forgot-password | US-LGN01-020 | - | ST-LGN01-020-FE-07 |
| `frontend/src/features/auth/components/SessionExpiredNotice/SessionExpiredNotice.tsx` | New (named in the epic) | SessionExpiredNotice: render, onSignInAgain (idle figure comes from the answer; warns that unsaved input is lost) | US-LGN01-021 | C-LGN01-02, C-LGN01-04 | ST-LGN01-021-FE-01 |
| `frontend/src/lib/api-client.ts` | Extend (same file) | apiClient: handleUnauthorized (idle answer opens the ended page with the return page) | US-LGN01-021 | C-LGN01-04 | ST-LGN01-021-FE-02 |
| `frontend/src/proxy.ts` | Extend (same file) | proxy: keep_return_page (the return page is a console path only; the server decides) | US-LGN01-021 | C-LGN01-02 | ST-LGN01-021-FE-03 |
| `frontend/src/features/auth/hooks/useSessionRefresh.ts` | New | useSessionRefresh: start, stop (called by the console shells (EPIC-PLT-03, EPIC-TEN-01)) | US-LGN01-021 | C-LGN01-04 | ST-LGN01-021-FE-04 |
| `frontend/src/features/auth/hooks/useSignOut.ts` | New | useSignOut: signOut (called by the menu entry of every shell; C-LGN01-05 has no screen of its own here) | US-LGN01-021 | C-LGN01-05 | ST-LGN01-021-FE-05 |
| `frontend/src/features/auth/services/auth.service.ts` | Extend (same file) | authService: refresh, logout | US-LGN01-021 | C-LGN01-04, C-LGN01-05 | ST-LGN01-021-FE-06 |
| `frontend/tests/e2e/session-expired.spec.ts` | New | idle end shows the page with minutes, sign in again returns to the page, outside return page ignored, sign-out shows no ended page | US-LGN01-021 | C-LGN01-02, C-LGN01-04 | ST-LGN01-021-FE-07 |
| `frontend/tests/ux/session-expired.ux.spec.ts` | New | UX-LGN-01-session-expired | US-LGN01-021 | - | ST-LGN01-021-FE-08 |

**Steps: Front-end handling of forgot password and session end (US-LGN01-020, 021)**

| Step | What happens | Depends on (Class.method) |
|---|---|---|
| 1 | Request: check the username, send it, show 'the approver was asked' for every answer; 429 shows the standard limit message. | resetRequestSchema.parse, useResetRequest.submit |
| 2 | A 401 with `idle_minutes` anywhere in the console opens the ended page and keeps the address of the page as the return page. | apiClient.handleUnauthorized, SessionExpiredNotice.render |
| 3 | Sign in again; after the code the return page goes with the code call; the server accepts it only if the role may open it (control step for AC-SEC-LGN-01-12). | SessionExpiredNotice.onSignInAgain, useCodeSignIn.submit |
| 4 | A refresh every few minutes keeps an active session open; sign-out ends it on the server first. | useSessionRefresh.start, useSignOut.signOut |

**Page states of the sign-in route**

```mermaid
stateDiagram-v2
    [*] --> Step1
    Step1 --> Step2: mfa_required
    Step1 --> WrongPair: 401
    WrongPair --> Step1: try again
    Step2 --> SignedIn: right code
    Step2 --> WrongCode: 401
    WrongCode --> Step2
    [*] --> Locked: mailed recovery link
    Step2 --> Step1: Back
    Step1 --> Forgot: Forgot password
    SignedIn --> SessionEnded: idle end
    SessionEnded --> Step1: Sign in again
```

### 6.11 Slice S11 - End to end and the sign-in security pack (INT, stories 022 and 023)

No product code. The chain uses the real contracts. Until EPIC-PLT-04 and EPIC-TEN-09 place the Unlock and Approve actions, the chain calls C-LGN01-03 and C-LGN01-11 directly through a test client. The packs carry no build hours.

| File (repo path under source-code/) | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/tests/api/auth_chain_fakes.py` | New | ApproverClient: unlock, approve; FakeFirstAdminInvite: create (stand-ins for the PLT-08 and TEN-16 actions and for the PLT-01 invitation; removed when those epics exist) | US-LGN01-022 | - | ST-LGN01-022-IN-01 |
| `backend/tests/api/test_sign_in_chain_api.py` | New | test_invitation_to_first_sign_in, test_four_roles_own_menu, test_lock_unlock_same_password_and_app, test_reset_request_approve_use_once, test_old_password_and_app_stop, test_other_tenant_approval_refused, test_rollback_set_password_and_register | US-LGN01-022 | - | ST-LGN01-022-IN-02 |
| `frontend/tests/e2e/admin-sign-in-chain.spec.ts` | New | invitation, set password, set up app, sign in, platform and tenant landing, lock and unlock, reset | US-LGN01-022 | - | ST-LGN01-022-IN-03 |
| `backend/tests/security/test_sign_in_surface.py` | New | test_no_demo_accounts_or_codes, test_no_default_credentials, test_public_routes_equal_written_list, test_first_super_admin_has_no_preset_password | US-LGN01-023 | - | ST-LGN01-023-IN-01 |
| `backend/tests/security/test_sign_in_controls.py` | New | one test per AC-SEC-LGN-01-nn (see section 10) | US-LGN01-023 | - | ST-LGN01-023-IN-02 |
| `frontend/tests/e2e/no-demo-panel.spec.ts` | New | product build has no Demo accounts panel and no demo codes | US-LGN01-023 | - | ST-LGN01-023-IN-03 |

## 7. Contract ownership

Contract tables are in the stories and are not repeated. Each contract has one owner; reference-only contracts are marked.

| Contract | Method and path | Owner story | Used by | Owner epic |
|---|---|---|---|---|
| C-LGN01-01 | POST /admin/v1/auth/login | US-LGN01-001 | US-LGN01-015, 017 | EPIC-LGN-01 (owned here) |
| C-LGN01-02 | POST /admin/v1/auth/mfa | US-LGN01-002 | US-LGN01-016, 017, 021 | EPIC-LGN-01 (owned here) |
| C-LGN01-03 | POST /admin/v1/accounts/{user_id}/unlock (path suggested) | US-LGN01-003 | EPIC-PLT-04, EPIC-TEN-09 (Unlock action); chain test US-LGN01-022 | EPIC-LGN-01 (owned here) |
| C-LGN01-04 | POST /admin/v1/auth/refresh | US-LGN01-004 | US-LGN01-021 | EPIC-LGN-01 (owned here) |
| C-LGN01-05 | POST /admin/v1/auth/logout | US-LGN01-004 | console menu of every screen (sign-out entry) | EPIC-LGN-01 (owned here) |
| C-LGN01-06 | POST /admin/v1/auth/links/check (path suggested) | US-LGN01-007 | US-LGN01-018 | EPIC-LGN-01 (owned here) |
| C-LGN01-07 | POST /admin/v1/auth/set-password (path suggested) | US-LGN01-008 | US-LGN01-018 | EPIC-LGN-01 (owned here) |
| C-LGN01-08 | POST /admin/v1/auth/mfa/setup (path suggested) | US-LGN01-009 | US-LGN01-019 | EPIC-LGN-01 (owned here) |
| C-LGN01-09 | POST /admin/v1/auth/mfa/register (path suggested) | US-LGN01-009 | US-LGN01-019 | EPIC-LGN-01 (owned here) |
| C-LGN01-10 | POST /admin/v1/auth/reset-requests (path suggested) | US-LGN01-010 | US-LGN01-020 | EPIC-LGN-01 (owned here) |
| C-LGN01-11 | POST /admin/v1/auth/reset-requests/{request_id}/approve (path suggested) | US-LGN01-011 | EPIC-PLT-04, EPIC-TEN-09 (Approve action); chain test US-LGN01-022 | EPIC-LGN-01 (owned here) |

No contract here is reference-only. The device-side contracts and the tenant contracts of other epics are not used. Paths other than login, mfa, refresh and logout are Suggested because Annex D lists only those four (point 18 of the epic). The reset-request list the approvers need has no contract yet (point D4).

## 7a. Security controls (OWASP control table)

The secure coding baseline. Codes are an internal tag; this is not a compliance claim. Reuse rows name the platform class and EPIC-SEC-01 (or the owner epic) as its source.

| Code | Control (plain words) | Story or contract | Class.method | Sub-task | Epic criterion | Reuse or new |
|---|---|---|---|---|---|---|
| A01 | Only the approver named by rule L-D3 may approve a reset; any other user, including an Administrator of another tenant, is refused on the server and the refusal is logged | US-LGN01-011 | ResetApprovalService.require_approver | ST-LGN01-011-BE-03 | AC-SEC-LGN-01-10 | New - uses RolePermissionPolicy and TenantScopeService (EPIC-SEC-01) |
| A01 | The same rule decides who may unlock an account; a caller of another tenant, View-only Support and a Tenant Viewer get 403 and an audit entry | US-LGN01-003 | ApproverRulePolicy.may_manage | ST-LGN01-003-BE-03 | AC-SEC-LGN-01-10 | New - uses RolePermissionPolicy (EPIC-SEC-01) |
| A01 | The tenant of an account or request comes from the session of the caller, not from the path or body; another tenant's id gives 404 | US-LGN01-003, 011 | TenantScopeService.resolve_tenant | ST-LGN01-003-BE-09 | AC-SEC-LGN-01-10 | Reuse TenantScopeService (EPIC-SEC-01) |
| A01 | A person who passed step 1 only is refused on every protected route; the session exists only after the right code | US-LGN01-013 | session_dependency.require_session | ST-LGN01-013-BE-01 | AC-SEC-LGN-01-04 | New - thin guard over SessionAuthenticationService (EPIC-SEC-01) |
| A01 | Every route is on the written public list or needs a session; a route added without a guard fails the build | US-LGN01-013, 023 | PublicRouteList.is_public | ST-LGN01-013-BE-02 | AC-SEC-LGN-01-18 | New |
| A01 | The page to return to is used only if it is a console page the role may open; otherwise the landing page of the role | US-LGN01-002 | ReturnPathPolicy.choose_redirect | ST-LGN01-002-BE-06 | AC-SEC-LGN-01-12 | New |
| A01 | The browser sends a person with step 1 only to sign-in; the menu of a role shows only after the right code (the server refuses anyway) | US-LGN01-016 | proxy.proxy | ST-LGN01-015-FE-13 | AC-SEC-LGN-01-04 | New |
| A01 | The return page kept by the ended-session page is a console path only; the server decides whether it is used | US-LGN01-021 | SessionExpiredNotice.onSignInAgain | ST-LGN01-021-FE-01 | AC-SEC-LGN-01-12 | New |
| A02 | A link is stored as a hash only and the value is drawn from the secure random source; the Super Administrator never sees it | US-LGN01-007 | CredentialLinkService.create_invitation | ST-LGN01-007-BE-03 | AC-SEC-LGN-01-07 | New - uses SecureTokenService (EPIC-SEC-01) |
| A02 | A password or link value is in no response, log line or address; the set-password reply is not stored by the browser | US-LGN01-008 | SetPasswordService.set_password | ST-LGN01-008-BE-03 | AC-SEC-LGN-01-14 | New - uses Logging filter and header middleware (EPIC-SEC-01) |
| A02 | The app secret is stored encrypted, shown once, and kept out of logs and addresses; set-up replies are not stored by the browser | US-LGN01-009 | MfaSecretCipher.encrypt | ST-LGN01-009-BE-04 | AC-SEC-LGN-01-14 | New |
| A02 | The set-up page shows the secret only on that page; it is not kept in storage or address and is gone when the page is left | US-LGN01-019 | SecondFactorSetupPage.onConfirm | ST-LGN01-019-FE-02 | AC-SEC-LGN-01-14 | New - uses SecretShownOnce (EPIC-SEC-01) |
| A03 | Username and password are checked for type and length; markup and quotes stay plain text; the field is named in the refusal | US-LGN01-001 | LoginRequestSchema.validate_username | ST-LGN01-001-BE-02 | AC-SEC-LGN-01-13 | New - follows Request schemas (EPIC-SEC-01) |
| A03 | The code is exactly six digits and the return page has a sane type and length | US-LGN01-002 | CodeRequestSchema.validate_code | ST-LGN01-002-BE-02 | AC-SEC-LGN-01-13 | New - follows Request schemas (EPIC-SEC-01) |
| A03 | New and repeat password are checked for type and length; a very long text is refused and nothing is saved | US-LGN01-008 | SetPasswordRequestSchema.validate_lengths | ST-LGN01-008-BE-02 | AC-SEC-LGN-01-13 | New - follows Request schemas (EPIC-SEC-01) |
| A03 | The reset username and kind are checked; a wrong type, length or format names the field | US-LGN01-010 | ResetRequestSchema.validate_username | ST-LGN01-010-BE-02 | AC-SEC-LGN-01-13 | New - follows Request schemas (EPIC-SEC-01) |
| A03 | The sign-in form sends markup and quote characters as plain text and shows them as text | US-LGN01-015 | signInSchema.parse | ST-LGN01-015-FE-17 | AC-SEC-LGN-01-13 | New |
| A04 | An approval sent twice (double click or retry) has no second effect and only one link is made | US-LGN01-011 | IdempotencyGuard.run_once | ST-LGN01-011-BE-05 | AC-SEC-LGN-01-11 | Reuse IdempotencyGuard (EPIC-SEC-01) |
| A04 | A failure in any security check (for example the session store is down) refuses the request, never allows it | US-LGN01-013 | session_dependency.require_session | ST-LGN01-013-BE-01 | AC-SEC-LGN-01-19 | New - thin guard; fail closed |
| A04 | Link use-up and password write, or factor and session write, are one unit of work; a failure leaves nothing half-written | US-LGN01-008, 009 | UnitOfWork.run | ST-LGN01-008-BE-10 | AC-SEC-LGN-01-14 | Reuse UnitOfWork (EPIC-SEC-01) |
| A05 | A slow or failing mail service gives the standard answer with no internal detail; no stack, query or path in a failure body | US-LGN01-012 | InvitationMailService.send_link | ST-LGN01-012-BE-01 | AC-SEC-LGN-01-15 | New - uses ExceptionHandler (EPIC-SEC-01) |
| A05 | The production system has no demo account, no demo code and no default credential; the first Super Administrator holds no preset password | US-LGN01-014 | CreateSuperAdminCommand.run | ST-LGN01-014-BE-01 | AC-SEC-LGN-01-18 | New - uses the production settings check (EPIC-SEC-01) |
| A05 | The product build has no Demo accounts panel and does not load the demo scripts of the HF pages | US-LGN01-023 | test_sign_in_surface.test_no_demo_accounts_or_codes | ST-LGN01-023-IN-01 | AC-SEC-LGN-01-18 | New |
| A06 | N/A | - | N/A | - | - | Two small libraries are added (one-time code check, QR drawing); the dependency audit and lock files are EPIC-SEC-01 (AC-SEC-PLT-31 to 33) and no other library control is built here |
| A07 | The fifth wrong attempt locks the account until an administrator unlocks it; passwords and codes count together; the right values are refused while locked; the lock is audited | US-LGN01-003 | FailedAttemptService.register_failure | ST-LGN01-003-BE-01 | AC-SEC-LGN-01-01 | New - uses AccountLockPolicy (EPIC-SEC-01) |
| A07 | A wrong username and a wrong password give the same text, status and shape; the attempts-left figure does not show whether the account exists | US-LGN01-001 | LoginFlowService.start_sign_in | ST-LGN01-001-BE-04 | AC-SEC-LGN-01-02 | New - uses SignInService (EPIC-SEC-01) |
| A07 | Repeated sign-in calls from one source are limited and the answer does not say whether the account exists | US-LGN01-001 | RateLimitService.check | ST-LGN01-001-BE-12 | AC-SEC-LGN-01-03 | Reuse RateLimitService (EPIC-SEC-01) |
| A07 | Repeated reset requests from one source are limited; the answer is the same for every username | US-LGN01-010 | ResetRequestService.request_reset | ST-LGN01-010-BE-03 | AC-SEC-LGN-01-03 | New - uses RateLimitService (EPIC-SEC-01) |
| A07 | The reset page shows the standard limit message and never says whether the account exists | US-LGN01-020 | ForgotPasswordPage.onSubmit | ST-LGN01-020-FE-02 | AC-SEC-LGN-01-03 | New |
| A07 | A session is issued only after the right code, for both administrator roles, at every sign-in | US-LGN01-002 | CodeStepService.verify_and_sign_in | ST-LGN01-002-BE-03 | AC-SEC-LGN-01-04 | New - uses MfaService (EPIC-SEC-01) |
| A07 | A code already accepted once is refused again within its time window | US-LGN01-002 | AcceptedCodeService.was_used | ST-LGN01-002-BE-04 | AC-SEC-LGN-01-05 | New |
| A07 | A password under 12 characters, without a letter or a digit, in the last five, or on the common list is refused with the rule stated | US-LGN01-008 | PasswordPolicy.check_rule | ST-LGN01-008-BE-04 | AC-SEC-LGN-01-06 | Reuse PasswordPolicy (EPIC-SEC-01) |
| A07 | The set-password page shows the rule and keeps the old password when the server refuses | US-LGN01-018 | SetPasswordPage.onSubmit | ST-LGN01-018-FE-02 | AC-SEC-LGN-01-06 | New |
| A07 | A link is one-time, cannot be guessed, expires, and a newer link cancels the earlier one; a used, expired or cancelled link changes nothing | US-LGN01-007 | LinkCheckService.check_link | ST-LGN01-007-BE-04 | AC-SEC-LGN-01-07 | New |
| A07 | A new session value replaces any earlier one; the cookie is HTTP-only, secure and same-site | US-LGN01-002 | SessionIssueService.issue_session | ST-LGN01-002-BE-05 | AC-SEC-LGN-01-08 | New - cookie attributes from EPIC-SEC-01 settings |
| A07 | An idle or signed-out session is refused on the server; the refresh value is replaced on every use | US-LGN01-004 | SessionLifecycleService.refresh | ST-LGN01-004-BE-02 | AC-SEC-LGN-01-09 | New - uses SessionAuthenticationService (EPIC-SEC-01) |
| A07 | The page shows one message for a wrong pair and the same layout for an unknown name | US-LGN01-015 | SignInPage.onSubmit | ST-LGN01-015-FE-15 | AC-SEC-LGN-01-02 | New |
| A08 | N/A | - | N/A | - | - | No file, update or outside data is loaded by this epic; sessions and links are kept on the server and the append-only audit chain is EPIC-SEC-01 (AC-SEC-PLT-45) |
| A09 | Every sign-in, lock, unlock, reset request, approval, password set and registration is written with who, what, when and result, never a password or code | US-LGN01-006 | AuthAuditService.record_sign_in | ST-LGN01-006-BE-01 | AC-SEC-LGN-01-16 | New - writes through AuditService (EPIC-SEC-01) |
| A09 | Secret fields are stripped before an entry is written | US-LGN01-006 | AuditFieldFilter.strip_secrets | ST-LGN01-006-BE-03 | AC-SEC-LGN-01-16 | New |
| A09 | Failed sign-ins above a threshold in a short time raise an alert to the named operations owner | US-LGN01-006 | FailedSignInAlertRule.threshold | ST-LGN01-006-BE-06 | AC-SEC-LGN-01-17 | New - uses MetricsService (EPIC-SEC-01); the threshold is Suggested (rule file, no pseudo-code) |
| A10 | Invitation and reset e-mail goes only to the address held on the account, with a time limit, growing retries and a stop | US-LGN01-012 | HostMailAdapter.send | ST-LGN01-012-BE-03 | AC-SEC-LGN-01-15 | New - uses OutsideCallService (EPIC-SEC-01) |
| A10 | Line breaks are removed from every value placed in a mail header or subject | US-LGN01-012 | MailHeaderUtil.strip_line_breaks | ST-LGN01-012-BE-05 | AC-SEC-LGN-01-15 | New |

Wording note: every row is a control of the secure coding baseline built into the code. Criteria tagged CR-baseline keep that mark. The criterion ids have four blocks (AC-SEC-LGN-01-nn); see point 21 of the epic points.

## 8. Integration and Dependencies

### 8.1 What this epic needs from others

| Needs | From | Status | Where used | How reached (port) | Stand-in until it exists |
|---|---|---|---|---|---|
| Password check, code check, lock rule, password rule, session reading, rate limit, audit, idempotency, unit of work, outside-call client, exception handler | EPIC-SEC-01 | INTERNAL-CONFIRMED | S1 to S6 | Direct reuse through each library door | Fakes in tests; no product stand-in |
| E-mail service INT-04 (invitation and reset links) | Host e-mail service; EPIC-SEC-01 outside-call client | EXTERNAL-CONFIRMED | S6 | `MailSenderPort.send`, adapter `HostMailAdapter` | Local file adapter in tests and development; refused in the production profile; on-premise relay not contracted (HLD 7.8) |
| Landing pages Platform Overview and Tenant Dashboard | EPIC-PLT-03, EPIC-TEN-01 | INTERNAL-CONFIRMED | S8, S11 | Address from `ConsoleRoutes.landing_for` and `ROUTES` | Two placeholder pages |
| First tenant administrator and invitation request | EPIC-PLT-01 | INTERNAL-CONFIRMED | S4, S11 | Its `FirstAdminPort` adapter calls `UserService.create_invited_user`, `CredentialLinkService.create_invitation`, `InvitationMailService.send_link` | `FakeFirstAdminInvite` in `auth_chain_fakes.py` |
| Approve action on PLT-08 and TEN-16 (TBD-LGN01-06) | EPIC-PLT-04, EPIC-TEN-09 | INTERNAL-TBD-Future | S5, S11 | Contract C-LGN01-11 and the reader `ResetRequestRepository.list_open_for_approver` | `ApproverClient.approve` calls C-LGN01-11 directly in the chain tests |
| Unlock action on PLT-08 and TEN-16 | EPIC-PLT-04, EPIC-TEN-09 | INTERNAL-CONFIRMED | S2, S11 | Contract C-LGN01-03 | `ApproverClient.unlock` in the chain tests |
| Single sign-on with ABC's identity provider (TBD-LGN01-16, Q-IAM-01) | ABC (INT-03) | INTERNAL-TBD-Future | S1 | No port built; `SessionIssueService.issue_session` is the seam a second sign-in route would call | None needed; not tested; does not block |
| Alert rule tree and operations list | EPIC-SEC-01 monitoring | INTERNAL-CONFIRMED | S6 | `FailedSignInAlertRule` file | Rule file kept in this epic until the tree exists |

### 8.2 What other epics need from this one

| Epic | Needs | Provided by |
|---|---|---|
| EPIC-PLT-01 | First administrator account without a password, one-time invitation, invitation mail | `UserService.create_invited_user`, `CredentialLinkService.create_invitation`, `InvitationMailService.send_link` |
| EPIC-PLT-04, EPIC-TEN-09 | Unlock, approve, the list of open reset requests | C-LGN01-03, C-LGN01-11, `ResetRequestRepository.list_open_for_approver`, `ApproverRulePolicy.may_manage` |
| EPIC-PLT-03, EPIC-TEN-01 and every console screen | Session guard, session refresh, sign-out entry, api client, address map, ui pieces | `session_dependency`, `useSessionRefresh`, `useSignOut`, `apiClient`, `ROUTES`, `ui` |
| EPIC-PLT-02, EPIC-PLT-01 | Router prefix and the default guard in `create_app` | `main.create_app` |
| EPIC-SEC-01 | Behaviour tests of its classes through the sign-in flows | Sections S1 to S6 tests |

### 8.3 Risks

| Risk | Effect | Handling in this design |
|---|---|---|
| The lock and idle figures are not confirmed (CQ-02) | Rework of tests and messages | Held as settings read at use (`AuthSettingsService`); no release needed to change them |
| No screen yet for the approver (points 6 and 8) | Recovery cannot be finished | The calls and the reader exist; chain tests use a test client; the buttons are PLT-04 and TEN-09 |
| The two-step page shows that the password was right | Weaker protection against guessing | Open point D6; the code step never says which value was wrong |
| The only Super Administrator is locked | Nobody can unlock | `UnlockSuperAdminCommand` (Suggested); who may run it is open |
| Effort of the shared controls may exceed the estimate (baseline G-1) | Change request | Reuse of SEC-01 classes; criteria tagged CR-baseline stay marked; the allowance of 37.7 h is far below the 23 stories |

### 8.4 References to open decisions (TBD) and what the design does meanwhile

| Reference | Decision pending | Design meanwhile |
|---|---|---|
| TBD-LGN01-01 | Lock limit 5 and idle 15 minutes (CQ-02) | Settings with defaults 5 and 15; range check at load |
| TBD-LGN01-02 | One shared counter for passwords and codes | One counter in `FailedAttemptService` |
| TBD-LGN01-03 | Single submit or two calls; Back behaviour | Two calls as in Annex D; Back drops the step-1 value |
| TBD-LGN01-04 | When the locked answer may be shown | Decided (DR-15, 5 Dec 2026): never; a locked account gets the same reply as a wrong password; the check order sits in one method |
| TBD-LGN01-05 | Reset of password, app or both | `kind` accepted and recorded; page shows password wording |
| TBD-LGN01-06 | Where the Approve action lives | C-LGN01-11 and the list reader built here; chain tests call it directly |
| TBD-LGN01-07 | Validity of the reset link | 7 days like the invitation (`link_days`) |
| TBD-LGN01-08 | Recovery when the only Super Administrator is locked | `UnlockSuperAdminCommand` Suggested; who may run it open |
| TBD-LGN01-11 | Return page rules and unsaved input | Console pages of the role only; the page says unsaved input is lost |
| TBD-LGN01-12 | Password rule beyond 12 characters; common list source | Full rule from `PasswordPolicy`; shown on refusal |
| TBD-LGN01-13 | QR code and what happens to the old secret | QR drawn in the browser; the new registration ends the old app |
| TBD-LGN01-16 | Single sign-on (Q-IAM-01) | Not built; `SessionIssueService.issue_session` is the one door |
| TBD-LGN01-19 | One session per user | A new session ends the earlier one |
| TBD-LGN01-21 | Retention of sign-in audit | Not set here; follows the audit setting of EPIC-SEC-01 |

## 9. Build order

By dependency, not by story number. Sprint allocation comes at sprint planning.

| Step | What | Needs first |
|---|---|---|
| 1 | Migration `lgn01_auth_tables`; `AuthSettings`, enums, models and the five repositories | Base revision 0001; EPIC-SEC-01 repository pattern |
| 2 | S2 counter, lock policy use, settings (003 counter part, 005) | Step 1; AccountLockPolicy |
| 3 | S1 sign-in steps, cookies, session issue (001, 002) | Steps 1 and 2; SignInService, MfaService, RateLimitService, AuditService |
| 4 | S3 refresh, sign-out, `session_dependency`, public list, `main.create_app` (004, 013) | Step 3; SessionAuthenticationService |
| 5 | S2 unlock and `ApproverRulePolicy` (003) | Step 4 |
| 6 | S4 links, set password, app enrolment (007, 008, 009) | Steps 1 and 3; PasswordPolicy, SecureTokenService, UnitOfWork |
| 7 | S6 mail, audit events, alert, commands (012, 006, 014) | Steps 1 to 6; OutsideCallService |
| 8 | S5 reset request and approve (010, 011) | Steps 5, 6 and 7; IdempotencyGuard |
| 9 | S7 front-end base and sign-in page (015) | Steps 3 and 4 for the calls; HF stylesheet copy |
| 10 | S8, S9, S10 screens (016 to 021) | Step 9; steps 6 and 8 for the calls |
| 11 | S11 chain and security packs (022, 023) | Steps 1 to 10; repeat on the real EPIC-PLT-01, PLT-04, TEN-09 when they exist |

## 10. Test plan summary

The stories carry no separate test-plan field. Counts are taken from the stories' acceptance criteria and from the file tables of section 6; the formula is in the table.

| Type | Tool | How counted | Count | Result folder |
|---|---|---|---|---|
| J | pytest unit (J = back-end unit tests; the letter is kept from the skill, which names Jest) | one test per new or extended method in the file tables (min. 1 each) | 263 | beside the code, test_*.py (G7) |
| P | pytest API (httpx against the app) | one test per functional criterion of a BE story | 15 | backend/tests/api |
| C | contract test against the committed OpenAPI | one per contract this epic owns (reference-only: none here) | 11 | backend/tests/api, docs/openapi |
| S | security (pytest, tests/security) | one per distinct AC-SEC criterion served by a BE or INT story; rows of the OWASP table | 19 | backend/tests/security |
| S-FE | security in the browser (Playwright) | one per AC-SEC criterion row of an FE story | 7 | frontend/tests/e2e |
| V | Vitest unit (front end) | one per new component, hook, schema or service file | 34 | beside the code, Name.test.tsx |
| E | Playwright journey | one per FE story | 7 | frontend/tests/e2e |
| UX | UX state test per HF screen state | one per screen state of stories.json (screens list) | 8 | frontend/tests/ux (+ tests/visual against the HF page) |
| WF/IT | workflow or integration journey | one per INT story (the test packs count here too) | 2 | backend/tests/api, tests/security, tests/load, frontend/tests/e2e |
| O, N, F | dedicated OWASP, negative-case and performance suites | named in the skill; not written yet | 0 | - |

**Security tests by criterion (S).** One test per row of section 7a; pack file(s): `backend/tests/security/test_sign_in_controls.py` (sub-task ST-LGN01-023-IN-02), `test_sign_in_surface.py` (ST-LGN01-023-IN-01), `test_route_inventory_admin_api.py` (ST-LGN01-013-BE-04) and `test_auth_audit.py` (ST-LGN01-006-BE-07).

| Criterion | Stories | Test name |
|---|---|---|
| AC-SEC-LGN-01-01 | US-LGN01-003 | test_ac_sec_lgn_01_01 |
| AC-SEC-LGN-01-02 | US-LGN01-001, US-LGN01-015 | test_ac_sec_lgn_01_02 |
| AC-SEC-LGN-01-03 | US-LGN01-001, US-LGN01-010, US-LGN01-020 | test_ac_sec_lgn_01_03 |
| AC-SEC-LGN-01-04 | US-LGN01-002, US-LGN01-013, US-LGN01-016 | test_ac_sec_lgn_01_04 |
| AC-SEC-LGN-01-05 | US-LGN01-002 | test_ac_sec_lgn_01_05 |
| AC-SEC-LGN-01-06 | US-LGN01-008, US-LGN01-018 | test_ac_sec_lgn_01_06 |
| AC-SEC-LGN-01-07 | US-LGN01-007 | test_ac_sec_lgn_01_07 |
| AC-SEC-LGN-01-08 | US-LGN01-002 | test_ac_sec_lgn_01_08 |
| AC-SEC-LGN-01-09 | US-LGN01-004 | test_ac_sec_lgn_01_09 |
| AC-SEC-LGN-01-10 | US-LGN01-011, US-LGN01-022 | test_ac_sec_lgn_01_10 |
| AC-SEC-LGN-01-11 | US-LGN01-011 | test_ac_sec_lgn_01_11 |
| AC-SEC-LGN-01-12 | US-LGN01-002, US-LGN01-021 | test_ac_sec_lgn_01_12 |
| AC-SEC-LGN-01-13 | US-LGN01-001, US-LGN01-002, US-LGN01-008, US-LGN01-010, US-LGN01-015 | test_ac_sec_lgn_01_13 |
| AC-SEC-LGN-01-14 | US-LGN01-008, US-LGN01-009, US-LGN01-019 | test_ac_sec_lgn_01_14 |
| AC-SEC-LGN-01-15 | US-LGN01-012 | test_ac_sec_lgn_01_15 |
| AC-SEC-LGN-01-16 | US-LGN01-006 | test_ac_sec_lgn_01_16 |
| AC-SEC-LGN-01-17 | US-LGN01-006 | test_ac_sec_lgn_01_17 |
| AC-SEC-LGN-01-18 | US-LGN01-014, US-LGN01-023 | test_ac_sec_lgn_01_18 |
| AC-SEC-LGN-01-19 | US-LGN01-013 | test_ac_sec_lgn_01_19 |

**UX tests (one per screen state).** UX-LGN-01-main, UX-LGN-01-code-step, UX-LGN-01-sign-in-error, UX-LGN-01-account-locked, UX-LGN-01-set-password, UX-LGN-01-first-time-second-factor-set-up, UX-LGN-01-forgot-password, UX-LGN-01-session-expired.

**Journeys.** IT-LGN01-01 invitation to first sign-in, four roles, own menu (US-LGN01-022); IT-LGN01-02 lock and unlock with the same password and app; IT-LGN01-03 reset request, approval, one use; IT-LGN01-04 other-tenant approval refused. The forced-failure rollback tests of set-password and register sit in the API tests of stories 008 and 009. The sign-in security pack of story 023 carries one test per AC-SEC criterion in the table above.

## 11. Open points

From Appendix B of the epic (suggested answers in blue) and the design questions met while writing this LLD.

| # | Point (epic Appendix B) | Suggested answer |
|---|---|---|
| 1 | Lock limit 5 and idle 15 minutes not confirmed (CQ-02) | {blue}Keep as settings (`AuthSettings`); confirm before build{/blue} |
| 2 | Do wrong passwords and wrong codes share one counter | {blue}One shared counter, reset by a right sign-in or an unlock (built){/blue} |
| 3 | Step 2 appears only after the password was right, so the page shows it | {blue}Keep two calls as in Annex D; decide single submit before build (TBD-LGN01-03){/blue} |
| 4 | The locked message tells a stranger the account exists | Decided (DR-15, 5 Dec 2026, owner): the same message, status 401 and reply path as a wrong password; the lock is audited and alerted, the owner gets a mailed recovery notice whose link opens the page naming who unlocks (L-D3); the check order is one place in `LoginFlowService` (TBD-LGN01-04) |
| 5 | Reset page speaks of the password only; app reset not drawn | {blue}`kind` field is in the contract; page shows password wording now (TBD-LGN01-05){/blue} |
| 6 | No Approve action on PLT-08 and TEN-16 | {blue}C-LGN01-11 and the reader `list_open_for_approver` are built here; the buttons stay with PLT-04 and TEN-09 (TBD-LGN01-06){/blue} |
| 7 | Reset link validity | {blue}One-time, 7 days, same as the invitation (setting `link_days`){/blue} |
| 8 | Only Super Administrator locked: nobody can unlock | {blue}`UnlockSuperAdminCommand` (Suggested); who may run it is open (TBD-LGN01-08){/blue} |
| 9 | Demo accounts panel on the review page | {blue}Not built; test in the pack (AC-LGN-01-20){/blue} |
| 10 | Landing page after sign-in | {blue}Platform roles Platform Overview, tenant roles Tenant Dashboard (`ConsoleRoutes.landing_for`){/blue} |
| 11 | Return page rules; unsaved input | {blue}Console pages of the role only; the page warns that unsaved input is lost (TBD-LGN01-11){/blue} |
| 12 | Password rule beyond 12 characters | {blue}Full rule shown on refusal; common-password list source Suggested (TBD-LGN01-12){/blue} |
| 13 | Secret as text only; QR code; old secret | {blue}Text and QR; a new registration ends the old app (TBD-LGN01-13){/blue} |
| 14 | Backup codes in HLD v0.8 | {blue}Authenticator app only; none built{/blue} |
| 15 | TOTP tolerance and one use | {blue}One step either side; a code works once (built, AC-SEC-LGN-01-05){/blue} |
| 16 | Single sign-on optional (Q-IAM-01) | {blue}`SessionIssueService.issue_session` is the one door a later route would call; nothing built (TBD-LGN01-16){/blue} |
| 17 | FR-006.1 names tenant administrators only | {blue}Roles carry all four console roles; reword the FRD{/blue} |
| 18 | Annex D lacks the routes beyond login, mfa, refresh, logout | {blue}Add the seven suggested paths to Annex D{/blue} |
| 19 | One session per user or several | {blue}One session per user: a new sign-in ends the earlier one (TBD-LGN01-19){/blue} |
| 20 | Offboarded tenant's users | {blue}Refused at sign-in, refresh and link check{/blue} |
| 21 | Audit retention of sign-in events (TBD-LGN01-21) | {blue}State one period; the setting is EPIC-SEC-01's{/blue} |
| 22 | TLS 1.3 against TLS 1.2 or higher | {blue}Align the documents{/blue} |
| 23 | Baseline gaps G-1 and G-2; four-block ids | {blue}Project owner decides; the checker script needs a one-line change for four-block ids{/blue} |
| 24 | Naming of AC-SEC ids next to AC-SEC-PLT-nn | {blue}Keep the extra number block; confirm{/blue} |
| 25 | What the username is | {blue}The e-mail address of the account{/blue} |

**Design questions found while writing this LLD**

| # | Question | Suggested answer |
|---|---|---|
| D1 | Epic section 9c names `sign_in_service`, `mfa_service`, `user_service`, `account_lock_policy` as New here; EPIC-SEC-01 section 9c names the same files as New there | {blue}One file each. SEC-01 owns the rules; this epic owns the flows and repositories around them. Rows here are marked Reuse; adjust when the SEC-01 LLD exists{/blue} |
| D2 | The epic says `routers/auth`; the skeleton has `routers/accounts/accounts_router.py` with prefix `/accounts` | {blue}Login, mfa, refresh, logout, links, set-password, mfa setup and register, reset-requests in three files of `routers/auth/`; unlock in the existing accounts router{/blue} |
| D3 | Guard files are named by several epics: `session_dependency.py` here, `platform_role_dependency.py` in PLT-01, 'session and role guards' in SEC-01 | {blue}This epic builds `session_dependency.py` first; PLT-01 builds the role guard on top; names change if the SEC-01 LLD fixes others{/blue} |
| D4 | No contract lists open reset requests for the approver screens of PLT-04 and TEN-09 | {blue}{blue}Suggested: a read call owned by EPIC-PLT-04 and EPIC-TEN-09 over `ResetRequestRepository.list_open_for_approver`; this epic builds only the reader{/blue}{/blue} |
| D5 | The Re-register action on TEN-16 has no request id to approve | {blue}Suggested: `ResetApprovalService.approve_direct` made when EPIC-TEN-09 is written; not built now{/blue} |
| D6 | The wrong code must not reveal the password, but step 2 is reached only after a right password (point 3) | {blue}Keep Annex D (two calls); an unknown or wrong user never gets `mfa_required`; the page cannot hide the right-password fact; decision needed{/blue} |
| D7 | Link in the e-mail: address query or fragment | {blue}Fragment (`#`) so the value never reaches a server log or Referer; the page posts it in the body{/blue} |
| D8 | Secret and QR code | {blue}Server sends the secret and an otpauth address; the browser draws the QR code; no outside QR service{/blue} |
| D9 | Step-1 value and flow value | {blue}Random id in an HTTP-only cookie; the state is held on the server in the cache with a time limit; confirm 5 and 15 minutes{/blue} |
| D10 | Return pages are held twice (server `ConsoleRoutes`, front-end address map) | {blue}A test compares both lists on every build{/blue} |
| D11 | If the audit write fails the request is refused | {blue}Fail closed as the story suggests; confirm with EPIC-SEC-01{/blue} |
| D12 | Epic names one `authSchema.ts`; B8 asks one schema per file | {blue}Four schema files: signIn, code, setPassword, resetRequest{/blue} |
| D13 | `SessionIssueService` is not in the SEC-01 list | {blue}Kept here as the one door that makes a session; move to SEC-01 if its LLD asks{/blue} |
| D14 | Where the last-action time is written on each request | {blue}In the cache by `SessionAuthenticationService` (SEC-01); the refresh call reads it; a table write on every request is avoided{/blue} |

## 12. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the epic LLD, pass 1 (no pseudo-code) | Deepmindz |
| v0.1 (wording) | 6 Dec 2026 | Pass 2: the alert-rule row of table 7a says "rule file, no pseudo-code", as its file row does. No design change | Deepmindz |

**Decision register (5 Dec 2026).** The cross-epic decisions DR-01 to DR-22 in `docs/foundation/DECISIONS-LLD-v0.1.md` bind the sub-tasks and the next version of this LLD (v0.2). Where this document differs from the register (migration numbers, owners of shared classes, routes, table columns, names), the register applies.
