# Backlog: EPIC-PLT-05 Decision parameters as settings (planned, not yet written)

Raised 7 December 2026 by the product owner. Status: **To write** (no stories, LLD or cards yet). Source list: HLD v0.10 Appendix E (CD-06 and WV-01 to WV-10).

**Goal.** Every value that was decided or assumed during development becomes a setting an administrator can read and change, with history, instead of a fixed value in the code.

**First parameters (from the code, each in one named place today):**
| Parameter | Today | Where it lives now |
|---|---|---|
| Gate: centre offset, yaw, pitch, roll | 25 % / 25 / 20 / 20 | `libs/pipeline/policies/gate_profile_policy.py` |
| Gate: face height, sharpness, brightness, second face | 20 % + 80 px / 45 / 38-225 / 20 % | same file |
| Photos per call | 2 to 5 | `apps/recognition_api/schemas/common/photo_input_schema.py` |
| Metadata limits | 20 keys, 200 chars, 4000 bytes | `schemas/enrollment/enroll_request_schema.py` |
| Image limits | 12 MB, 1280 px | security settings |
| Not-enrolled status | 422 | `libs/recognition/errors/user_not_enrolled_exception.py` |
| Deactivated employee on enrol | 409 refused | `libs/employees/errors/` |
| Idempotency lifetime | 24 h (suggested) | later card |
| Tenant minimum photos, liveness on | per tenant (already a policy) | `PolicyReaderPort` |
| Wrong-key limit and window (WV-33) | 20 in 300 s per source | `libs/access/services/failed_key_guard_service.py` |
| Per-key request limit | 600 a minute | security settings (`rate_limit_per_minute`) |
| Request body cap (WV-34) | image limit as text + 64 KB | `apps/recognition_api/middleware/body_size_middleware.py` |
| Face vector index (WV-31) | HNSW m 16, ef_construction 64, search ef 40 | migration 0011, `vector_search/database.py` |
| Model file and version | env FDAPI_MODEL_* | `config/models.py` |
| Second-face share that refuses an enrolment (WV-37) | 20 percent | `libs/pipeline/policies/gate_profile_policy.py` |
| Test-key prefix (WV-38) | `sk_test_` | `libs/common/policies/sandbox_key_policy.py` |

**Rules:** platform defaults, tenant override only where marked adjustable; security limits may be tightened but not loosened; every change audited; value range checked. Later sprints that add a decision value keep it in one named constant so this epic can wire it without changing logic.

**Needs from the owner before it is cut:** which parameters a tenant may change, and who approves a change.
| Recognition thresholds, top-k, search width, exact-scan limit (WV-41) | 0.42 / 0.30 / 3 / 10 / 40 / 5000 | `config/recognition.py` (env FDAPI_RECOGNITION_) |
| Administrator lock limit (CD-07) | 5 failed tries, allowed 3 to 20 | `libs/accounts/services/auth_settings_service.py` |
| Administrator idle limit (CD-07) | 15 minutes, allowed 5 to 60 | same file (`SessionTimePolicy` reads it in a later card) |
| Sign-in limits (CD-09) | 30 a minute per source, 5 per name; code step 10 per source | `libs/accounts/services/login_flow_service.py`, `code_step_service.py` |
| Failed administrator sign-in alert (CD-10) | more than 10 in 5 minutes | `deploy/monitoring/failed_sign_in_alert.rules.yml` |
| Session renewal interval (S63) | every 4 minutes, only for an active person | `frontend/src/features/auth/constants/auth.constants.ts` (`REFRESH_EVERY_MS`) |
| Starting limits of a new tenant (S64) | region `ap-south-1`; 1 to 6000 requests a minute; 1 to 100,000,000 checks a month (suggested ranges) | `backend/apps/admin_api/schemas/tenants/create_tenant_schema.py` |
| Reason text length, short-code length, usage record months, regions (S65) | 10 to 500 characters; 2 to 12 characters; 12 months (Suggested); `ap-south-1` | `backend/config/tenants.py` (`TenantSettings`) |
| Invitation link life and mail send limits (S66) | link 7 days (T-D8); mail time limit 5 seconds, 2 more tries, waits 0.5 s then 1 s | `libs/accounts/services/invitation_link_service.py`, `invitation_mail_service.py` |
| Repeat-safe key life (S65) | 24 hours | `libs/database/services/idempotency_service.py` |
| Flow value life and link check limit (S70) | flow value 15 minutes; 20 link checks a minute from one source (Suggested) | `libs/accounts/services/flow_value_service.py` (`FLOW_TTL_SECONDS`), `link_check_service.py` (`CHECKS_PER_MINUTE`) |
| Short-code length (CD-14) | 2 to 8 characters | `backend/config/tenants.py` |
| Password rules and set-password flow (S71) | at least 12 characters, a letter and a digit, at most 1024; not the user name, not on the common list, not one of the last 5; flow value 15 minutes (kept while the app is registered) | `libs/accounts/policies/password_policy.py`, `flow_value_service.py`; the page check in `frontend/src/features/auth/schemas/setPasswordSchema.ts` |

