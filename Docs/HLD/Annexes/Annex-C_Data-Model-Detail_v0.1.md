# Annex C — Data model detail (FDAPI)

**Version:** v0.2 · **Date:** Fri, 4 Dec 2026 · **Status:** Draft, belongs to HLD v0.5 (sections 12.5, 14 and 19, Appendix A). v0.2 adds the dashboard tables.

**Purpose.** HLD Appendix A lists the tables and columns. This annex adds what a developer needs next: how the tables relate, the keys and indexes, how tenant isolation is enforced in the database, how the vector search is set up, how data is removed, and the first migrations. It is design level; the migrations fix the final names and types.

## C.1 Relationships

```text
tenants 1──1 tenant_limits
        1──* tenant_features
        1──* admin_users 1──* mfa_factors
                         1──* admin_sessions
        1──* sites 1──* groups
        1──1 site_policies (per site)
        1──* api_keys
        1──* employees 1──* face_templates      (one current template per employee)
                       1──* consent_records
        1──* verification_logs                  (refers to key_prefix, group, matched employee id by value)
        1──* admin_audit_log
        1──* usage_daily, usage_monthly
        1──* check_rollups                      (hourly counts for the dashboard)
        1──* evaluation_runs 1──* evaluation_results, evaluation_points
        1──* enrolment_jobs
        1──* deletion_records
```

Logs refer to people and keys by value (the customer's employee id and the key prefix), not by foreign key, so that deleting an employee or revoking a key never rewrites history.

## C.2 Keys, uniqueness and indexes

| Table | Primary key | Unique | Other indexes | Note |
|---|---|---|---|---|
| tenants | `tenant_id` | `name` | status | stable string id |
| tenant_limits | `tenant_id` | - | - | one row per tenant |
| admin_users | `user_id` | `username`; `(tenant_id, email)` | `(tenant_id, role)` | platform users have `tenant_id` null |
| admin_sessions | `session_id` | - | `user_id`; `expires_at` | purged after expiry |
| sites | `site_id` | `(tenant_id, name)` | - | - |
| groups | `(tenant_id, group_id)` | - | `site_id` | `default` group exists for every tenant |
| site_policies | `site_id` | - | - | defaults copied from platform values on site creation |
| api_keys | `id` | `key_id`; `key_hash` | `(tenant_id, is_active)` | hash lookup on every call, cached |
| employees | `id` | `(tenant_id, group_id, external_user_id)` | `(tenant_id, status)` | the customer's id is the business key |
| face_templates | `id` | one `is_current` per employee (partial unique index) | `(tenant_id, group_id)`; HNSW on `embedding` | - |
| verification_logs | `(id, created_at)` | - | `(tenant_id, created_at desc)`; `(tenant_id, outcome, created_at)` | partitioned by month |
| admin_audit_log | `id` | - | `(tenant_id, created_at desc)`; `(actor_user_id, created_at)` | append-only |
| usage_daily | `(tenant_id, day)` | - | - | rebuilt from logs if lost |
| usage_monthly | `(tenant_id, month)` | - | - | - |
| check_rollups | `(tenant_id, hour, group_id, endpoint, outcome, reason_code, liveness_tier)` | - | `(tenant_id, hour desc)` | written by a scheduler job each minute (upsert); rebuilt from `verification_logs` if lost; kept as long as the check log |
| evaluation_runs | `run_id` | - | `(tenant_id, started_at desc)` | one row per accuracy, speed or load run; tenant is the one whose pictures were used |
| evaluation_results | `(run_id, metric)` | - | - | value, target, status (met, close to the limit, not met) for FAR, FRR, APCER, BPCER, latency, p95, throughput, server errors |
| evaluation_points | `(run_id, curve, x)` | - | - | points of the FAR and FRR curve (by match threshold) and the APCER and BPCER curve (by live-person score) |
| enrolment_jobs | `job_id` | - | `(tenant_id, status)` | - |
| consent_records | `id` | - | `(tenant_id, employee_id)` | Phase 3 |
| deletion_records | `id` | - | `(tenant_id, completed_at)` | kept after the data is gone |

## C.3 Tenant isolation in the database

Every table except `tenants` has `tenant_id`. Row-level security is on for all of them.

```sql
-- the application sets the tenant once per transaction
SELECT set_config('app.tenant_id', :tenant, true);

ALTER TABLE employees ENABLE ROW LEVEL SECURITY;
ALTER TABLE employees FORCE ROW LEVEL SECURITY;
CREATE POLICY tenant_isolation ON employees
  USING (tenant_id = current_setting('app.tenant_id', true));
```

* The application connects with a role that does **not** own the tables and has no `BYPASSRLS`; only the migration role owns them.
* A platform administrator uses a separate, audited role for cross-tenant reads (the tenant list, usage); it never reads templates.
* The repository adds `WHERE tenant_id = :tenant` as well; row-level security is the second lock, not the first.
* A test creates two tenants and proves that every table returns nothing across tenants, for every role.

## C.4 Vector storage and search

| Item | Setting | Reason |
|---|---|---|
| Column | `embedding vector(512)` | one size per model version; a model with a new size gets a new table or column |
| Distance | cosine (`vector_cosine_ops`); vectors L2-normalised before storing | matches the match threshold |
| Index | HNSW, `m = 16`, `ef_construction = 64` | good recall at the scale of 10,000 to 1,000,000 templates |
| Query | `SET LOCAL hnsw.ef_search = 40`; `SET LOCAL hnsw.iterative_scan = relaxed_order` | keeps recall when a tenant and group filter removes most candidates |
| Small groups | below about 5,000 templates in the group the planner may scan exactly using `(tenant_id, group_id)` | exact and fast |
| 1:N query | `SELECT employee_id, 1 - (embedding <=> :q) AS similarity FROM face_templates WHERE tenant_id = :t AND group_id = :g AND is_current ORDER BY embedding <=> :q LIMIT :k` | the threshold is applied after the search |
| Check | a recall test against an exact scan at 10,000, 100,000 and 1,000,000 templates, with filters | pass: recall at or above 99% at the chosen settings |
| Model change | new `embed_model_version` rows are added; both versions can be searched during a migration; the old version is deleted when the move is done | no in-place edit |

## C.5 Time-based tables and retention

* `verification_logs` and `usage_daily` are partitioned by month. The retention job drops whole partitions older than 3 months (cloud) or the agreed on-premise period, which is fast and leaves no bloat.
* `admin_audit_log` is kept 12 months and `usage_monthly` 24 months (suggested; to be confirmed, HLD G.5-07).
* `admin_sessions` rows are deleted when they expire.
* Deleting an employee removes their `employees`, `face_templates` and `consent_records` rows in one transaction and writes a `deletion_records` row; log rows keep the employee id by value until their own retention ends, unless the customer asks for erasure of those too (a flag on the deletion request).

## C.6 Writes in one transaction

A check writes its `verification_logs` row and its `usage_daily` increment in the same transaction as any template change, so counts and records cannot disagree. If the database is unavailable the request fails with 503; nothing is half-written.

## C.7 First migrations

| # | Migration | Contents |
|---|---|---|
| 0001 | base | extensions (`vector`), roles, `tenants`, `tenant_limits`, `tenant_features` |
| 0002 | identity | `admin_users`, `mfa_factors`, `admin_sessions` |
| 0003 | workspace | `sites`, `groups`, `site_policies`, `api_keys` |
| 0004 | biometrics | `employees`, `face_templates`, HNSW index, `enrolment_jobs` |
| 0005 | operations | `verification_logs` (partitioned), `admin_audit_log`, usage tables, `check_rollups` |
| 0006 | security | row-level security policies on all tenant tables, grants |
| 0007 | evaluation | `evaluation_runs`, `evaluation_results`, `evaluation_points` (row-level security as the other tenant tables) |
| 0008 | seed | reason codes, roles, default policy values, sandbox tenant |
| 0038 | check person (R127) | `check_log.external_user_id` (the matched person's outside ID, nullable) and `check_log.match_score` (a number, nullable); index on tenant, group and outside ID; a column-level UPDATE right on `external_user_id` only, so erasing a person can clear it; the table stays insert-and-read for every other column. In the built system the check record table is named `check_log` (the design name above is `verification_logs`) |
| later | privacy | `consent_records`, `deletion_records` (Phase 3) |

Rules: forward-only; additive for one release so a rollback works; run before the new version starts; tested on an empty database and on a copy of the previous version; no table is created or altered by application start-up.

## C.8 Data classes

| Class | Examples | Protection |
|---|---|---|
| Biometric | `face_templates.embedding`, quality figures | encryption at rest, row-level security, least privilege, audit of access, no copy in logs |
| Personal | employee id and name, administrator name and e-mail | encryption at rest, tenant isolation, deletion on request |
| Credential | password hashes, MFA secrets, key hashes | hashed or encrypted, never logged, never returned |
| Operational | logs without biometric data, usage, metrics | tenant isolation, retention |
| Reference | reason codes, defaults | none special |

## C.8a Check record and the person (release R127)

The check record (`check_log`) now keeps, for a verify or an identify, the matched person's outside ID and the match score, and never a name, photo or embedding. The tenant dashboard reads the name from `employees` at the time of viewing. Erasing a person clears the outside ID from that person's earlier checks (same tenant and group); the score stays as a number. The platform role reads the same table for counts and times only (release R126, no new column used). See HLD 20.7 to 20.9.

## C.9 Open items

| # | Item | Decision owner |
|---|---|---|
| 1 | Keep source photos for re-embedding, or templates only (HLD G.1-04) | ABC and Deepmindz |
| 2 | Protection of the vector column beyond disk encryption (HLD G.1-03) | ABC security and Deepmindz |
| 3 | Whether deletion also erases log rows by value (C.5) | ABC |
| 4 | On-premise log retention (OI-004) | ABC |
