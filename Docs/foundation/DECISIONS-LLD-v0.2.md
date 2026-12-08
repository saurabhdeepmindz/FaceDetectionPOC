# Design decisions across the epic LLDs (register DR, v0.2, 5 December 2026)

Status: **decided by Deepmindz for the build** (v0.2 adds the six owner decisions of 5 December 2026, listed under "Changes in v0.2") (technical, internal). They bind the sub-tasks (S19) and the next version of each LLD (v0.2 folds them in when the LLDs are accepted). Where a decision changes a document the customer holds (HLD, Annex C, Annex D), the change is listed in "Documents to amend" and is not sent to ABC without the owner.

Not settled here, because they need ABC or a commercial decision: template size (128 or 512), minimum TLS version, the billable-check unit (Q-001, Q-014), the FR-026 report phase, the webhook (Q-009), terminal details (Q-002), retention periods (Q-003, Q-016), the key format and default key limit, the group model on the customer side, and the effort excess of gap G-1 (a commercial matter for the owner). Until answered, the epic's suggested answer (blue) applies.

## A. Cross-epic ownership

| ID | Decision | Epics affected |
|---|---|---|
| DR-01 | **One owner per route and per class.** Routes: employee delete, series, usage, health, logs, key creation as in `docs/Epics/_work/contract-overlaps.md`. A second epic calls the owner's class through a port or the owner's contract; it never builds a copy. | all |
| DR-02 | **`GET /admin/v1/usage` is one route with two scopes by role** (platform roles: all tenants, EPIC-PLT-03; tenant roles: own tenant, EPIC-TEN-08). One router function dispatches on the session role; the tenant guard always refuses a platform session on the tenant scope and the reverse. | PLT-03, TEN-08, TEN-01 |
| DR-03 | **Series routes are owned by EPIC-TEN-01** (`/admin/v1/kpis/series` and its CSV). EPIC-TEN-10 uses them; its contracts C-TEN10-03, C-TEN10-04 and the `/v1/telemetry/series` copy C-TEN10-07 become reference-only. | TEN-01, TEN-10 |
| DR-04 | **One link table `auth_links`** (invitation, password reset, second-factor re-register; column `purpose`) and one `MailSenderPort`, both owned by EPIC-LGN-01. EPIC-TEN-09 and PLT-04 use them; the `invitations` table of TEN-09 is dropped. The public redeem route is added to the public route list of EPIC-SEC-01 (now six routes). | LGN-01, TEN-09, PLT-04, SEC-01 |
| DR-05 | **Key classes.** EPIC-TEN-05 owns `KeyService`, `KeyVerificationService`, `KeyCacheService`; EPIC-SEC-01 supplies only the secure token helper (`SecureTokenService`). **User classes.** EPIC-SEC-01 owns the rules (`AccountLockPolicy`, password policy, session rules); EPIC-LGN-01 owns the flows and repositories (`SignInService`, `MfaService`, `UserService`); PLT-04 and TEN-09 add small services beside, not into, `UserService`. | SEC-01, TEN-05, LGN-01, PLT-04, TEN-09 |
| DR-06 | **Shared console pieces.** EPIC-LGN-01 builds first the console base: ported HF stylesheets (`hf-tokens.css`, `hf-ui.css`), `ApiClient`, `proxy.ts`, ui kit, address map. EPIC-PLT-03 builds `PlatformShell`; EPIC-TEN-01 builds `TenantShell`, `EmptyState`, `FilterBar`, and the one read-only notice named **`ViewerNote`** (the name `ReadOnlyNotice` is retired). EPIC-SEC-01 supplies `SafeText`, `SafeLink`, `ConfirmWithReason`, `SecretShownOnce`. | LGN-01, PLT-03, TEN-01, TEN-02, TEN-05, TEN-06, TEN-08..10 |
| DR-07 | **Reset requests.** EPIC-LGN-01 owns the reset-request table, the approve call (`approve`, and `approve_direct` for a tenant administrator re-registering a user) and the open-request read. EPIC-PLT-04 adds a read contract and an approve control for platform users and tenant administrators; EPIC-TEN-09 adds them for tenant users (Re-register action carries the request id). Self-approval is refused by the server. | LGN-01, PLT-04, TEN-09 |
| DR-08 | **Group model.** The flat model of the FRD stands: the `sites` table is the one entry table and the group id a terminal sends is the `site_id` as text. The Annex C `groups` table is not built in Phase 1. One group per employee in Phase 1. | TEN-02, TEN-04, API-02 |
| DR-09 | **Deletion.** EPIC-TEN-02 builds the console delete route first; EPIC-API-07 builds the deletion service (`libs/privacy`) behind `PrivacyDeletionPort`, adapter in `libs/pipeline`. API-07 ships a stand-in function with a fixed name until then. | TEN-02, API-07 |
| DR-10 | **Common services.** Request-id header safety: `SafeHeaderService` (API-05) is the one owner; `TracingService` (API-06) calls it. `SecretCipherService` (SEC-01), `MetricsService`, `RequestIdMiddleware`, `InvalidImageException`, `PayloadTooLargeException` belong to SEC-01; other epics list them as `Reuse (EPIC-SEC-01)`. The error body is `ErrorBodyService` and `ErrorPresenter` (SEC-01); the API-05 `ErrorHandlerUtil` is a thin adapter that calls them. | SEC-01, API-05, API-06, API-07, API-08, API-09 |

## B. Data and migrations

| ID | Decision |
|---|---|
| DR-11 | **Migration register** (one number per file, in dependency order; a LLD that names another number is corrected): 0000 tenants_base (SEC-01) · 0001 accounts_tables, with sessions and second factors (SEC-01) · 0002 idempotency_records (SEC-01; `api_keys` is not here) · 0003 audit_log (SEC-01) · 0004 row_level_security (SEC-01) · 0005 auth_links_and_reset_requests (LGN-01) · 0006 tenant_lifecycle_and_limits (PLT-01; creates tenant_limits and tenant_features, because creating a tenant writes a limits row) · 0007 limits_extras (PLT-02; its own extra columns and tables only) · 0008 sites (TEN-04) · 0009 api_keys (TEN-05) · 0010 site_policies (TEN-06) · 0011 biometrics: employees and face templates (API-01) · 0012 enrolment_jobs_and_rows (TEN-03) · 0013 verification_logs (TEN-07) · 0014 employee_edit_columns (TEN-02) · 0015 usage_rollups (PLT-03) · 0016 check_rollups (TEN-01) · 0017 check_rollup_speed_columns (TEN-10) · 0018 evaluation_runs (TEN-10) · 0019 privacy_deletion_records (API-07) · 0020 webhooks (API-05, optional) · 0021 report_jobs_and_schedules (API-06). Annex C's single "workspace" migration is split as above. |
| DR-12 | **Columns missing in Annex C, now added:** `site_policies`: `centre_zone_pct`, `dominance_ratio`, `min_face_px` (TEN-06 owns, API-04 reads); `verification_logs`: `gate_figures` (JSON), `strictness_used`, `liveness_pass_mark`, `photos_count`, `is_test` (TEN-07 owns); `employees.version` (TEN-02); `admin_users.status`; `check_rollups` latency histogram per hour (TEN-01) and stage columns (TEN-10); `evaluation_runs.kind` and `result_digest` (TEN-10); `usage_rollup_state` and `check_rollup_state` watermark rows. |
| DR-13 | **Double counting.** The check transaction writes the daily and monthly usage rows (counter); the roll-up job recomputes the month from the daily sum under a row lock, never adds (PLT-03). Percentiles come from a latency histogram per hour in `check_rollups`, not from sums. |
| DR-14 | **Photo staging for bulk enrolment** is an encrypted Redis slot with a time limit behind `PhotoStagingPort`; images never touch disk (FR-028). The bulk route takes multipart; the job table and report storage are owned by TEN-03; job states are `queued`, `running`, `done`, `failed` (the API says `done`; the word `finished` is retired). |

## C. Security and platform

| ID | Decision |
|---|---|
| DR-15 | **Sessions** are opaque and server-side (no signed token; `JWT_SECRET` removed from `.env.example`). Rate limit when Redis is down: the device API, including the live-person burst, falls back to an in-process counter and is not refused (confirmed v0.2); sign-in fails closed. A locked account gets the same message, status and reply path as a wrong password (confirmed v0.2); the lock is recorded in the audit log and alert, the account owner gets a mailed notice, and no Locked page is shown to the person signing in. Second factor is required for all four console roles (a setting, on by default). The only Platform Super Administrator is unlocked by a host-run `UnlockAccountCommand`. |
| DR-16 | **Reason codes** added to Annex D.5: `INVALID_REQUEST`, `PAYLOAD_TOO_LARGE` (413), `CONFLICT`, `INTERNAL_ERROR`, `GROUP_INACTIVE`, and the photo codes the HF page shows (`FACE_TOO_SMALL`, `SPOOF_SUSPECTED`) mapped to the Annex D codes in `RejectionCode`. One `PhotoRejectedException` carries a `RejectionCode` (no file per code). Raised by `GateStepService` in `libs/pipeline`; `libs/presence_gate` returns the code in `GateResult` and never imports the exception (layer rule B3; confirmed v0.2). |
| DR-17 | **Pipeline.** The quality-gate port lives in `libs/pipeline/ports`; `libs/recognition` reads templates through a read-only `TemplateIndexRow`; the bulk job table belongs to TEN-03. Stand-ins are bound only when `PIPELINE_STAND_INS=true`, refused by the production profile. Standalone live-person check: HTTP 200 with `is_live: false`; inside enrol, verify and identify the refusal is 422. The challenge is optional for a burst, behind a setting that is off by default. |
| DR-18 | **Alerts and limits (suggested values, in settings):** refusal alert at 20 refusals from one key in 5 minutes; export limit 31 days and 100,000 rows; audit tamper rule: a row MAC plus a daily sealed digest (no hash chain). |
| DR-19 | **API-only epics use pytest journeys with httpx** (`backend/tests/e2e`) in place of Playwright; the test letter `E` is kept. |
| DR-20 | **Platform roles on tenant data.** Platform Super Administrator and Platform Support are refused on tenant routes (tenant data is for tenant roles). **Viewer reads lists and exports what it can see (changed in v0.2; the stories and HF pages stand); Viewer cannot create, change or delete.** Export limits of DR-18 apply to every role. |

## D. Structure and tooling

| ID | Decision |
|---|---|
| DR-21 | New top-level folders added to the Project Structure (v0.3): `infra/terraform/`, `deploy/onprem/`, `deploy/monitoring/`, `deploy/environments/`, `docs/modules/SEC/`. New library `libs/deployment` (layer 1) with one line in `structure.config.json`. New dependency `cryptography` (Ed25519 signing of the on-premise bundle). |
| DR-22 | Front-end feature folder for dashboards is `features/monitoring` (not `dashboards`); component names follow EPIC-TEN-01 (`ExportCsvButton`, `GraphTableSwitch`). |

## Documents to amend (owner approves before anything goes to ABC)
Project Structure v0.3 (DR-21) · HLD Annex C (DR-08, 11, 12) · HLD Annex D.5 reason codes (DR-16) and the public route list (DR-04) · SECURITY-BASELINE (public routes, sessions, DR-15).

## Changes in v0.2 (5 December 2026, owner decisions)
| No. | Decision | Effect |
|---|---|---|
| 1 | Viewer may export (DR-20) | About 15 sub-task documents amended (TEN-01, 02, 04, 05, 06, 07, 08, 09, 10). Register wording reversed. |
| 2 | Locked account gives the same reply as a wrong password (DR-15 stands) | LGN-01 sub-task documents follow DR-15. Stories 003 and 017, AC-LGN-01-06/07/09, the LGN-01 LLD and the HF Locked page must be amended in their next versions. |
| 3 | Redis down: the live-person burst falls back to the in-process counter (DR-15) | API-03 story 007 amended; the criterion wording is to be amended in the next story version. |
| 4 | `PhotoRejectedException` raised by `GateStepService`; the gate returns the code (DR-16) | Confirmed; open points closed. |
| 5 | `tenant_limits` and `tenant_features` are created in 0006 (PLT-01); 0007 (PLT-02) keeps only its own extras (DR-11) | PLT-01 and PLT-02 sub-task documents amended. |
| 6 | The extra OWASP rows (about 25) are accepted as Suggested; LLD v0.2 adds the missing 7a rows | No document change now. |

Also to fix in the LLD v0.2 pass: audit table is `audit_log` (LLD says `admin_audit_log`); usage table is `usage_rollups` (LLD says `usage_monthly`); evaluation tables are migration 0018 (API-09 LLD says 0007); `password_history`, `failed_attempts`, `locked_at` and `password_changed_at` need a place in migrations 0001 or 0005; 409 reason code is `CONFLICT`; PLT-04 LLD header says 62 sub-tasks and its tables hold 68; `FilterBar` has no reserved card in EPIC-TEN-01; two route inventories (`RouteInventory`, `RouteInventoryHelper`) become one owner; PLT-04 needs ids for the reset-request read and approve control (DR-07); EPIC-TEN-08 and PLT-03 share one usage router function (DR-02).
