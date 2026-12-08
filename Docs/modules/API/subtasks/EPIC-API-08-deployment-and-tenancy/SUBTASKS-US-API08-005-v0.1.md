# Sub-tasks US-API08-005: Closed production configuration and encryption settings

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Colour: black is stated or agreed; {blue}blue{/blue} is Suggested, to confirm.

## 1. Purpose and status

This document lists the sub-tasks of story US-API08-005. Each card names the file, class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD): the card's steps come from the LLD steps table.

| Item | Value |
|---|---|
| Story | US-API08-005 Closed production configuration and encryption settings (BE) |
| Epic | EPIC-API-08 |
| Built from | `LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md` (slice 6.5), `stories.json`, decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22) |
| Sub-task count | 12 |
| Criteria | 2 (0 functional, 2 security) |
| Register decisions applied | DR-17 |
| Version | v0.1 |
| Status | Draft for review, pass 1 (no pseudo-code yet) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-API08-005-<letter><nn>`. Letters: J = unit test (pytest), P = API test (pytest and httpx), S = security test (`tests/security`). Security criteria have one `S` case; the J, P and E numbers count only the other criteria.

| Story criterion | Epic criterion | Meaning | Given, when, then | Test cases | Test file and class | Made to pass by |
|---|---|---|---|---|---|---|
| AC-API08-005-01 | AC-SEC-API-08-05 | Production configuration is closed | Given the production configuration, when it is inspected, then there are no default credentials outside the sandbox tenant, documentation endpoints are off, and containers run as a non-root user with least-privilege cloud roles. | TC-API08-005-S01 | `test_production_profile_deployed.py` `TestProductionProfileDeployed` (005-BE-11) | ST-API08-005-BE-06 |
| AC-API08-005-02 | AC-SEC-API-08-06 | Encryption settings | Given the cloud storage, when the settings are read, then database, backups and object storage are encrypted with managed keys, and transport is secure at the edge, to the database and to the cache. | TC-API08-005-S02 | `test_production_profile_deployed.py` `TestProductionProfileDeployed` (005-BE-11) | ST-API08-005-BE-12 |

The test-pack card of the story is **ST-API08-005-BE-11** (`backend/tests/security/test_production_profile_deployed.py`). It lists every case above as a placeholder before any code is written. Supporting tests without their own case id (for example contract checks of the routes) carry the story id and the criterion.

All criteria of this story are security criteria, so there are no J or P cases; each has one S case.

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (section 6.0): the shared items below are built by the epic named, and this story reuses them, never rebuilds them (DR-01).

| Needed item | Owner | Used by cards | Stand-in until it exists |
|---|---|---|---|
| `TransportSettings` | EPIC-API-07 | 005-BE-06 | Fakes in `*_fakes.py` (LLD 8.1) |

- Migration 0004 `row_level_security` (EPIC-SEC-01, DR-11) must be applied before any test that reads tenant rows.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code to write |
|---|---|---|---|
| 1 | ST-API08-005-BE-11 | S01, S02 | Nothing yet: this card only holds the tests of the whole story. |
| 2 | ST-API08-005-BE-10 | - | The test file itself (see Test first). |
| 3 | ST-API08-005-BE-12 | S01, S02 | The test file itself (see Test first). |
| 4 | ST-API08-005-BE-08 | - | `kms.tf` |
| 5 | ST-API08-005-BE-09 | - | `iam.tf` (BYPASSRLS) |
| 6 | ST-API08-005-BE-01 | - | `app.py` (AppSettings) |
| 7 | ST-API08-005-BE-02 | - | `auth.py` (AuthSettings) |
| 8 | ST-API08-005-BE-03 | - | `database.py` (DatabaseSettings) |
| 9 | ST-API08-005-BE-04 | - | `cache.py` (CacheSettings) |
| 10 | ST-API08-005-BE-05 | - | `models.py` (ModelSettings) |
| 11 | ST-API08-005-BE-06 | S01 | `production_profile.py` (ProductionProfile) |
| 12 | ST-API08-005-BE-07 | - | `Dockerfile` (HEALTHCHECK) |

## 5. The sub-tasks

### ST-API08-005-BE-01 AppSettings (app.py)

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/config/app.py` - New (folder holds `.gitkeep` only) |
| Classes and methods | `AppSettings`: `environment`, `deployment_mode`, `docs_enabled`. `deployment_mode` is `cloud` or `onprem` |
| What to do | 1. Create `backend/config/app.py` (folder holds `.gitkeep` only).<br>2. Write: `AppSettings`: `environment`, `deployment_mode`, `docs_enabled`.<br>3. Rule from the LLD: `deployment_mode` is `cloud` or `onprem`.<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-005-BE-11 (the story's tests are written first) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API08-005-BE-11 (`backend/tests/security/test_production_profile_deployed.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-005-BE-02 AuthSettings (auth.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/config/auth.py` - New |
| Classes and methods | `AuthSettings`: `admin_session_minutes`, `key_cache_seconds`. No default credential value exists; the field has no default |
| What to do | 1. Create `backend/config/auth.py`.<br>2. Write: `AuthSettings`: `admin_session_minutes`, `key_cache_seconds`.<br>3. Rule from the LLD: No default credential value exists; the field has no default.<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-005-BE-11 (the story's tests are written first) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API08-005-BE-11 (`backend/tests/security/test_production_profile_deployed.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-005-BE-03 DatabaseSettings (database.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/config/database.py` - New |
| Classes and methods | `DatabaseSettings`: `url`. Address comes from the secret source (story 013) |
| What to do | 1. Create `backend/config/database.py`.<br>2. Write: `DatabaseSettings`: `url`.<br>3. Rule from the LLD: Address comes from the secret source (story 013).<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-005-BE-11 (the story's tests are written first) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API08-005-BE-11 (`backend/tests/security/test_production_profile_deployed.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-005-BE-04 CacheSettings (cache.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/config/cache.py` - New |
| Classes and methods | `CacheSettings`: `url` |
| What to do | 1. Create `backend/config/cache.py`.<br>2. Write: `CacheSettings`: `url`.<br>3. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-005-BE-11 (the story's tests are written first) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API08-005-BE-11 (`backend/tests/security/test_production_profile_deployed.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-005-BE-05 ModelSettings (models.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/config/models.py` - New |
| Classes and methods | `ModelSettings`: `model_dir`, `embed_model_version` |
| What to do | 1. Create `backend/config/models.py`.<br>2. Write: `ModelSettings`: `model_dir`, `embed_model_version`.<br>3. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-005-BE-11 (the story's tests are written first) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API08-005-BE-11 (`backend/tests/security/test_production_profile_deployed.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-005-BE-06 ProductionProfile (production_profile.py)

| Row | Content |
|---|---|
| Relative size | Large |
| Files | `backend/config/production_profile.py` - New |
| Classes and methods | `ProductionProfile`: `check`, `_no_default_credentials`, `_docs_off`, `_secure_transport_on`. Collects every problem and returns the list; the loader (story 012) refuses to start when the list is not empty |
| What to do | 1. Create `backend/config/production_profile.py`.<br>2. Write: `ProductionProfile`: `check`, `_no_default_credentials`, `_docs_off`, `_secure_transport_on`.<br>3. Rule from the LLD: Collects every problem and returns the list; the loader (story 012) refuses to start when the list is not empty.<br>4. Follow these method steps (LLD steps table of `ProductionProfile.check`):<br>&nbsp;&nbsp;1. Return an empty list outside production. Uses: AppSettings.environment.<br>&nbsp;&nbsp;2. `_no_default_credentials`: every credential field must come from the secret source; any value equal to a known default (or the sandbox tenant's key outside the sandbox) is a problem (control A05). Uses: SecretSource.read.<br>&nbsp;&nbsp;3. `_docs_off`: documentation endpoints must be off (control A05). Uses: AppSettings.docs_enabled.<br>&nbsp;&nbsp;4. `_secure_transport_on`: `TransportSettings.require_https` must be true (EPIC-API-07). Uses: TransportSettings.<br>&nbsp;&nbsp;5. Return the list; the caller names each setting and stops. Uses: SettingsLoader.load_settings.<br>5. Per DR-17: Also report `PIPELINE_STAND_INS=true` as a problem in production: stand-ins are refused by the production profile.<br>6. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-005-BE-11 (the story's tests are written first); ST-API08-005-BE-01; ST-API08-012-BE-03; Reuse TransportSettings (EPIC-API-07) |
| Test first | Write first, from ST-API08-005-BE-11 (`backend/tests/security/test_production_profile_deployed.py`): TC-API08-005-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 / steps table of `ProductionProfile.check` |
| OWASP | A05 · AC-SEC-API-08-05 · Production profile is closed: no default credentials, docs off, non-root, least privilege |
| Done when | the code does what the steps above say and the cases named in Test first pass; the security test `S01` (TC-API08-005-S01) of `AC-SEC-API-08-05` passes, and `@owasp A05 AC-SEC-API-08-05` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |
| Register | DR-17: Also report `PIPELINE_STAND_INS=true` as a problem in production: stand-ins are refused by the production profile. |

### ST-API08-005-BE-07 HEALTHCHECK (Dockerfile)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/Dockerfile` - Extend (keep: 6 lines, `python:3.12-slim`, copies `apps`, `libs`, `config`) |
| Classes and methods | Add non-root user, `HEALTHCHECK` on `/health/live`, models baked in by the fetch step (EPIC-SEC-01), no `.env` (see `.dockerignore`) |
| What to do | 1. Open `backend/Dockerfile` (keep: 6 lines, `python:3.12-slim`, copies `apps`, `libs`, `config`).<br>2. Write: Add non-root user, `HEALTHCHECK` on `/health/live`, models baked in by the fetch step (EPIC-SEC-01), no `.env` (see `.dockerignore`). |
| Depends on | ST-API08-005-BE-11 (the story's tests are written first) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API08-005-BE-11 (`backend/tests/security/test_production_profile_deployed.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-005-BE-08 kms.tf

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `infra/terraform/kms.tf` - New |
| Classes and methods | Managed keys for database, backups and object storage; transport settings of edge, database and cache |
| What to do | 1. Create `infra/terraform/kms.tf`.<br>2. Write: Managed keys for database, backups and object storage; transport settings of edge, database and cache. |
| Depends on | ST-API08-005-BE-11 (the story's tests are written first) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API08-005-BE-11 (`backend/tests/security/test_production_profile_deployed.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 / file table row of this card |
| Done when | the file is valid for `terraform validate`, and the plan test of this story reads it without a cloud account; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-005-BE-09 BYPASSRLS (iam.tf)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `infra/terraform/iam.tf` - New |
| Classes and methods | Least-privilege task roles and the migration role (the application role has no `BYPASSRLS`) |
| What to do | 1. Create `infra/terraform/iam.tf`.<br>2. Write: Least-privilege task roles and the migration role (the application role has no `BYPASSRLS`). |
| Depends on | ST-API08-005-BE-11 (the story's tests are written first) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API08-005-BE-11 (`backend/tests/security/test_production_profile_deployed.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 / file table row of this card |
| Done when | the file is valid for `terraform validate`, and the plan test of this story reads it without a cloud account; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-005-BE-10 Tests TestProductionProfile

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/config/test_production_profile.py` - New |
| Classes and methods | `TestProductionProfile`: `test_default_credential_refused`, `test_docs_on_refused`, `test_clean_profile_passes` |
| What to do | 1. Create `backend/config/test_production_profile.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_default_credential_refused`: default credential refused.<br>3. Write `test_docs_on_refused`: docs on refused.<br>4. Write `test_clean_profile_passes`: clean profile passes.<br>5. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API08-005-BE-11 (the story's tests are written first) |
| Test first | Supporting test: carries the story and its criteria. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-005-BE-11 Tests TestProductionProfileDeployed

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_production_profile_deployed.py` - New |
| Classes and methods | `TestProductionProfileDeployed`: `test_no_default_credentials_outside_sandbox`, `test_docs_endpoints_off`, `test_container_non_root`, `test_roles_least_privilege` |
| What to do | 1. Create `backend/tests/security/test_production_profile_deployed.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_no_default_credentials_outside_sandbox`: no default credentials outside sandbox.<br>3. Write `test_docs_endpoints_off`: docs endpoints off.<br>4. Write `test_container_non_root`: container non root.<br>5. Write `test_roles_least_privilege`: roles least privilege.<br>6. This is the test-pack card of the story: record every test case id of section 2 here (S01, S02) as a placeholder, so each other card starts from it.<br>7. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | None |
| Test first | This card is a test file. Cases it holds: TC-API08-005-S01, TC-API08-005-S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-005-BE-12 Tests TestEncryptionSettings

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_encryption_settings.py` - New |
| Classes and methods | `TestEncryptionSettings`: `test_database_backups_object_storage_encrypted_with_managed_keys`, `test_transport_secure_edge_database_cache` |
| What to do | 1. Create `backend/tests/security/test_encryption_settings.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_database_backups_object_storage_encrypted_with_managed_keys`: database backups object storage encrypted with managed keys.<br>3. Write `test_transport_secure_edge_database_cache`: transport secure edge database cache.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API08-005-BE-11 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API08-005-S01, TC-API08-005-S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 / file table row of this card |
| OWASP | A02 · AC-SEC-API-08-06 · Database, backups and object storage encrypted with managed keys; secure transport at edge, database and cache |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); the security test `S02` (TC-API08-005-S02) of `AC-SEC-API-08-06` passes, and `@owasp A02 AC-SEC-API-08-06` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API08-005-BE-01 | supports the story | - | `backend/config/app.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.5 |
| ST-API08-005-BE-02 | supports the story | - | `backend/config/auth.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.5 |
| ST-API08-005-BE-03 | supports the story | - | `backend/config/database.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.5 |
| ST-API08-005-BE-04 | supports the story | - | `backend/config/cache.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.5 |
| ST-API08-005-BE-05 | supports the story | - | `backend/config/models.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.5 |
| ST-API08-005-BE-06 | AC-API08-005-01 | S01 | `backend/config/production_profile.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.5 |
| ST-API08-005-BE-07 | supports the story | - | `backend/Dockerfile` | LLD-EPIC-API-08-deployment-and-tenancy section 6.5 |
| ST-API08-005-BE-08 | supports the story | - | `infra/terraform/kms.tf` | LLD-EPIC-API-08-deployment-and-tenancy section 6.5 |
| ST-API08-005-BE-09 | supports the story | - | `infra/terraform/iam.tf` | LLD-EPIC-API-08-deployment-and-tenancy section 6.5 |
| ST-API08-005-BE-10 | supports the story | - | `backend/config/test_production_profile.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.5 |
| ST-API08-005-BE-11 | AC-API08-005-01, AC-API08-005-02 | S01, S02 | `backend/tests/security/test_production_profile_deployed.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.5 |
| ST-API08-005-BE-12 | AC-API08-005-02 | S01, S02 | `backend/tests/security/test_encryption_settings.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.5 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists each card gains the path of its pseudo-code file.
- Test first: open ST-API08-005-BE-11, take your cases, write them red, then write the code.
- Update the LLD with the code in the same change; `@status` moves pseudo -> elaborated -> built, and a control card is not `built` before its security test passes.
- Reuse the platform classes named in Depends on; do not rebuild them (DR-01). Platform method names are LLD suggestions until the EPIC-SEC-01 LLD fixes them.
- No secret, key, image or template in a log, a reply or a test fixture. Keep to the secure coding baseline (`SECURITY-BASELINE-v0.1.md`).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| OP-005-01 | ST-API08-005-BE-06: DR-17 adds a duty to this card: Also report `PIPELINE_STAND_INS=true` as a problem in production: stand-ins are refused by the production profile. | {blue}Built as written in the card; LLD v0.2 folds it in.{/blue} | Open |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First draft of the sub-tasks (pass 1, no pseudo-code). |
