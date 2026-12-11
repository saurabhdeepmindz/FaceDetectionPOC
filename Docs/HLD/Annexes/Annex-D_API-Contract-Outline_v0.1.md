# Annex D — API contract outline (FDAPI)

**Version:** v0.2 · **Date:** Fri, 4 Dec 2026 · **Status:** Draft, belongs to HLD v0.5 (sections 5.5, 12.5 and 13). v0.2 adds the dashboard calls.

**Purpose.** HLD section 5.5 names the API groups. This annex outlines every call, the request and reply, the error codes and the rules every call follows, so the integrator at ABC and the developers share one picture. The OpenAPI file generated from the code becomes the exact contract (committed in `docs/openapi/`); where the two differ, the OpenAPI file wins and this annex is corrected.

## D.1 Rules for every call

| Rule | Detail |
|---|---|
| Transport | HTTPS only, TLS 1.2 or higher; JSON bodies; gzip request bodies accepted (`Content-Encoding: gzip`, 50 MB limit) |
| Versions | `/v1` for the device API, `/admin/v1` for the console API; a breaking change gets a new version and the old one runs for a notice period |
| Device auth | header `X-API-Key: <key_id>.<secret>`; the key carries a tenant and a scope (`device` or `admin`) |
| Console auth | short-lived access token and rotating refresh token in HTTP-only cookies, after password and second code |
| Tenant | taken from the credential, never from the body or path |
| Request id | every reply has `X-Request-Id`; callers may send their own for tracing |
| Idempotency | `Idempotency-Key` header on enrolment and bulk calls; the same key returns the first result |
| Rate limit | per key per minute (default 600); replies carry `X-RateLimit-Limit` and `X-RateLimit-Remaining`; over the limit gives 429 with `Retry-After` |
| Time | UTC in ISO 8601 in the API; the console shows IST |
| Images | base64 in JSON; JPEG, PNG or WebP; a longest side cap applies; the service never stores them |
| Pagination | `limit` (default 50, maximum 200) and an opaque `cursor` |

## D.2 Reply shape

```json
{
  "request_id": "req_8f2c...",
  "outcome": "matched",
  "data": { "...": "call specific" },
  "error": null
}
```

On a refusal or failure `outcome` is `rejected` or `error`, `data` may carry the signals, and `error` is `{ "code": "FACE_OFF_CENTER", "message": "...", "hint": "Center your face inside the oval" }`. HTTP status: 200 for a completed check (matched or not), 400 for a bad request, 401 or 403 for credentials or scope, 404 when the employee is not found, 422 for a refused check (quality or live-person), 429 for rate limit, 503 when a dependency is down. A non-match is a normal result, not an error.

## D.3 Device API (`recognition_api`)

| Method and path | Purpose | Key request fields | Key reply fields |
|---|---|---|---|
| `POST /v1/sessions/challenge` | issue a single-use challenge (45 s) | none | `challenge_id`, `expires_at`, optional `flash_sequence` |
| `POST /v1/faces/enroll` | enrol one employee with quality gate and live-person check | `external_user_id`, `full_name`, `group_id`, `frames` (2 to 5) or `image`, optional `ir_image`, `challenge_id`, `metadata`, `require_liveness` | `enrolled`, template version, quality figures, liveness result |
| `POST /v1/faces/verify` | 1:1 check of a named employee | `external_user_id`, `group_id`, photos as above, optional `threshold` | `matched`, `similarity`, liveness result, gate figures, stage timings |
| `POST /v1/faces/identify` | 1:N search in a group | `group_id`, photos, optional `threshold`, `top_k` (1 to 10) | `matched`, best match and candidates with `similarity`, liveness result, `background_faces_ignored` |
| `POST /v1/faces/liveness` | live-person check alone | photos, optional `ir_image`, `challenge_id` | `is_live`, tier, score, reason code, signals |
| `POST /v1/faces/inspect-frame` | live guidance for a camera preview, nothing is logged | `image`, `mode` (`verify` or `enroll`) | gate figures, hint to show the person |
| `GET /v1/faces` | list enrolled employees of a group | `group_id`, `limit`, `cursor` | employees without templates |
| `DELETE /v1/faces/{external_user_id}` | right-to-delete | `group_id` | deletion record id |
| `GET /v1/telemetry/summary` | counts and rates for the tenant | period | totals, matched, refused, mean and p95 latency |
| `GET /v1/telemetry/series` | one time series for a graph of the dashboard (12.5) | `metric` (checks, outcome, reason, latency_avg, latency_p95, step_time, throughput, errors), `from`, `to`, `gate`, `step` (hour or day), optional `format=csv` | points `{t, value}` or a table; read from `check_rollups` |
| `GET /v1/telemetry/parameters` | table of the FRD 16.4.4 parameters | `period`, `gate`, optional `format=csv` | per parameter: value, target, status, source (live or evaluation run id) |
| `GET /v1/telemetry/evaluations` | evaluation runs and their curves | `limit`, `run_id`, optional `format=csv` | runs with data set, picture counts, model versions, threshold; curve points of the chosen run |
| `GET /v1/telemetry/logs` | recent check logs | `limit`, filters | log rows without images |
| `GET /v1/api-keys`, `POST /v1/api-keys`, `DELETE /v1/api-keys/{key_id}` | key management (admin-scope key) | `name`, `rate_limit_rpm` | key shown once at creation |
| `GET /health/live`, `GET /health/ready`, `GET /metrics` | probes and metrics | | status; metrics in Prometheus format |

Photos: `frames` is a burst of 2 to 5 images about 300 ms apart (3 recommended, Tier 2); `image` alone is the single-photo fallback (Tier 1); `ir_image` adds Tier 3. The reply always states the tier that ran.

## D.4 Console API (`admin_api`)

| Group | Calls | Role |
|---|---|---|
| Sign-in | `POST /admin/v1/auth/login`, `/auth/mfa`, `/auth/refresh`, `/auth/logout` | both |
| Tenants | `GET/POST /admin/v1/tenants`, `GET/PATCH /tenants/{id}`, `POST /tenants/{id}/suspend`, `/reactivate`, `/offboard`, `PUT /tenants/{id}/limits`, `PUT /tenants/{id}/features` | platform |
| Platform users | `GET/POST /admin/v1/platform-users`, `PATCH`, `DELETE` | platform |
| Platform usage | `GET /admin/v1/usage` (all tenants) | platform |
| Tenant users | `GET/POST /admin/v1/users`, `PATCH`, `DELETE`, `POST /users/{id}/reset-mfa` | tenant |
| Sites and groups | `GET/POST /admin/v1/sites`, `PATCH`, `DELETE`; `GET/POST /sites/{id}/groups` | tenant |
| Policy | `GET/PUT /admin/v1/sites/{id}/policy` (match strictness, gate limits) | tenant |
| API keys | `GET/POST /admin/v1/api-keys`, `DELETE /api-keys/{id}` | tenant |
| Employees | `GET/POST /admin/v1/employees`, `PATCH`, `DELETE`; `POST /employees/{id}/photos`; `POST /employees/bulk` (job) | tenant |
| Jobs | `GET /admin/v1/jobs/{id}` (progress and per-photo results) | tenant |
| Logs and KPIs | `GET /admin/v1/logs` (filters `kind` = passed, spoof or roaming and `search`; rows carry `person` {id, name} and `match_percent`), `GET /admin/v1/kpis` (adds `roaming_filtered`, `enrolled_profiles` and `decision_mix`) | tenant |
| Platform dashboard | `GET /admin/v1/platform/dashboard`, `GET /admin/v1/platform/dashboard/series` (filters `from`, `to`, `tenant`, `step`; numbers only; a tenant person is 403) | platform |
| Reports | `POST /admin/v1/reports` (job), `GET /reports/{id}`, `GET /reports/{id}/download` | tenant |
| Usage | `GET /admin/v1/usage` (own tenant) | tenant |

A role can call only its own routes; a platform administrator cannot read templates, and a tenant administrator cannot see another tenant.

## D.5 Reason codes

| Code | Meaning | Shown to the person |
|---|---|---|
| `INVALID_IMAGE` | image could not be read | retake |
| `NO_FACE` | no face found | stand in front of the camera |
| `MULTIPLE_FACES` | more than one face when enrolling | one person only |
| `MULTIPLE_FOREGROUND_FACES` | two people equally close | approach one at a time |
| `ROAMING_TOO_FAR` | face too small in the frame | step closer |
| `FACE_OFF_CENTER` | face outside the centre zone | centre your face |
| `HEAD_TURNED_AWAY`, `HEAD_TILTED_AWAY`, `HEAD_TILTED_ROLL` | head turned, nodded or tilted beyond the limit | look at the camera |
| `TOO_BLURRY`, `TOO_DARK`, `TOO_BRIGHT` | picture quality | retake |
| `INVALID_OR_REPLAYED_CHALLENGE` | challenge unknown, expired or used | start again |
| `STATIC_REPLAY_DETECTED` | frozen or duplicated frames | live face please |
| `SPOOF_DETECTED_PASSIVE_PAD`, `SPOOF_DETECTED_MULTI_FRAME_PAD` | looks like a print or screen | live face please |
| `PLANAR_MOTION_SPOOF_DETECTED` | flat object moved by hand | live face please |
| `BORDERLINE_LOW_MOTION_SPOOF`, `SCREEN_GLARE_SPOOF_SUSPECTED` | cannot confirm a live face | retry |
| `IR_NO_LIVE_FACE`, `IR_FLAT_SURFACE_SPOOF` | infrared check failed | live face please |
| `USER_NOT_ENROLLED` | 1:1 with an unknown employee | contact the administrator |
| `NOT_FOUND` | employee or key not found | |
| `UNAUTHORIZED`, `FORBIDDEN` | credential missing, wrong or out of scope | |
| `RATE_LIMITED` | over the key's limit | wait and retry |
| `TENANT_SUSPENDED`, `ALLOWANCE_EXCEEDED` | the tenant cannot make checks | contact the administrator |
| `SERVICE_UNAVAILABLE` | a dependency is down | retry |

Codes are stable once released; new codes are added, existing ones are not renamed.

## D.6 Webhook (optional, result push)

`POST` to the customer's HTTPS address, signed with HMAC-SHA256 in `X-FDAPI-Signature` and a timestamp; body: `event` (`check.completed`), `request_id`, `tenant`, `group_id`, `outcome`, `employee_id`, `similarity`, `occurred_at`. No photos or templates are sent. Failed deliveries are retried with back-off for 24 hours and kept in a delivery log the tenant can read.

## D.7 Sandbox and test keys

A sandbox tenant with its own `test` keys, synthetic employees and the same routes; sandbox checks are not counted against the allowance. Test keys are visibly different (`sk_test_...`) from live keys (`sk_live_...`) and never work on live data.

## D.8 Open items

| # | Item | Needed from |
|---|---|---|
| 1 | Does the terminal send bursts, or one photo (Q-002, Q-008)? | ABC |
| 2 | Result back to attendance: terminal passes it on, or webhook (Q-009)? | ABC |
| 3 | Which result fields ABC's terminal needs in the reply | ABC |
| 4 | Wording of the person-facing messages in ABC's language | ABC |
