# Sub-tasks US-API08-012: Thresholds and limits come from settings and bad values stop the start

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Colour: black is stated or agreed; {blue}blue{/blue} is Suggested, to confirm.

## 1. Purpose and status

This document lists the sub-tasks of story US-API08-012. Each card names the file, class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD): the card's steps come from the LLD steps table.

| Item | Value |
|---|---|
| Story | US-API08-012 Thresholds and limits come from settings and bad values stop the start (BE) |
| Epic | EPIC-API-08 |
| Built from | `LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md` (slice 6.12), `stories.json`, decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22) |
| Sub-task count | 8 |
| Criteria | 4 (2 functional, 2 security) |
| Register decisions applied | DR-15 |
| Version | v0.1 |
| Status | Draft for review, pass 1 (no pseudo-code yet) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-API08-012-<letter><nn>`. Letters: J = unit test (pytest), P = API test (pytest and httpx), S = security test (`tests/security`). Security criteria have one `S` case; the J, P and E numbers count only the other criteria.

| Story criterion | Epic criterion | Meaning | Given, when, then | Test cases | Test file and class | Made to pass by |
|---|---|---|---|---|---|---|
| AC-API08-012-01 | AC-API-08-10 | Change without a code change | Given a new value for the recognition threshold, live-person pass mark, a presence limit or the request limit, when it is set in configuration and the service reads it, then the new value applies without a new build or code change. (server side; the stored policy values of EPIC-TEN-06 and EPIC-PLT-02 are separate). | TC-API08-012-J01 and TC-API08-012-P01 | `test_loader.py` `TestSettingsLoader` (012-BE-05) and `test_settings_change_without_build.py` `TestSettingsChangeWithoutBuild` (012-BE-06) | ST-API08-012-BE-01, ST-API08-012-BE-02, ST-API08-012-BE-03, ST-API08-012-BE-04 |
| AC-API08-012-02 | AC-API-08-11 | {blue}Bad values are refused | Given a value that is missing, not a number or out of its allowed range, when the service starts, then it refuses to start and names the setting. | TC-API08-012-J02 and TC-API08-012-P02 | `test_loader.py` `TestSettingsLoader` (012-BE-05) and `test_settings_change_without_build.py` `TestSettingsChangeWithoutBuild` (012-BE-06) | ST-API08-012-BE-02, ST-API08-012-BE-03 |
| AC-API08-012-03 | AC-SEC-API-08-14 | Settings only from configuration | Given the code, when it is checked, then settings are read only in the configuration folder; no production value is stored in the repository. | TC-API08-012-S01 | `test_settings_only_in_config.py` `TestSettingsOnlyInConfig` (012-BE-07) | ST-API08-012-BE-03 |
| AC-API08-012-04 | AC-SEC-API-08-15 | {blue}Limits cannot be switched off in production | Given the production profile, when the request limit, size limit or bulk limit is set to zero, unlimited or disabled, then the service refuses to start. | TC-API08-012-S02 | `test_settings_only_in_config.py` `TestSettingsOnlyInConfig` (012-BE-07) | ST-API08-012-BE-02 |

The test-pack card of the story is **ST-API08-012-BE-06** (`backend/tests/api/test_settings_change_without_build.py`). It lists every case above as a placeholder before any code is written. Supporting tests without their own case id (for example contract checks of the routes) carry the story id and the criterion.

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (section 6.0): the shared items below are built by the epic named, and this story reuses them, never rebuilds them (DR-01).

| Needed item | Owner | Used by cards | Stand-in until it exists |
|---|---|---|---|
| None beyond the other cards of this story | - | - | - |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code to write |
|---|---|---|---|
| 1 | ST-API08-012-BE-06 | J01, J02, P01, P02, S01, S02 | Nothing yet: this card only holds the tests of the whole story. |
| 2 | ST-API08-012-BE-05 | J01, J02 | The test file itself (see Test first). |
| 3 | ST-API08-012-BE-07 | S01, S02 | The test file itself (see Test first). |
| 4 | ST-API08-012-BE-08 | S01, S02 | The test file itself (see Test first). |
| 5 | ST-API08-012-BE-01 | J01, P01 | `base.py` (FdapiSettings) |
| 6 | ST-API08-012-BE-02 | J01, P01, J02, P02, S02 | `limits.py` (LimitSettings) |
| 7 | ST-API08-012-BE-03 | J01, P01, J02, P02, S01 | `loader.py` (SettingsLoader) |
| 8 | ST-API08-012-BE-04 | J01, P01 | `.env.example` (SECRET_SOURCE) |

## 5. The sub-tasks

### ST-API08-012-BE-01 FdapiSettings (base.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/config/base.py` - New |
| Classes and methods | `FdapiSettings`. Base of the six settings classes; reads environment variables with `pydantic-settings`; only place that reads the environment (rule B12) |
| What to do | 1. Create `backend/config/base.py`.<br>2. Write: `FdapiSettings`.<br>3. Rule from the LLD: Base of the six settings classes; reads environment variables with `pydantic-settings`; only place that reads the environment (rule B12).<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-012-BE-06 (the story's tests are written first) |
| Test first | Write first, from ST-API08-012-BE-06 (`backend/tests/api/test_settings_change_without_build.py`): TC-API08-012-J01, TC-API08-012-P01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-012-BE-02 LimitSettings (limits.py)

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/config/limits.py` - New |
| Classes and methods | `LimitSettings`: `match_threshold`, `live_pass_mark`, `presence_limits`, `request_limit_per_minute`, `bulk_upload_max`, `key_cache_seconds`, `validate_production`. Defaults: 0.42, HLD 12.2 thresholds, detector 0.72, face height 18 % (20 % at enrolment), centre zone 32 %, pose 22/22/20, dominance 1.8, 600 a minute, 500 photos, 60 s |
| What to do | 1. Create `backend/config/limits.py`.<br>2. Write: `LimitSettings`: `match_threshold`, `live_pass_mark`, `presence_limits`, `request_limit_per_minute`, `bulk_upload_max`, `key_cache_seconds`, `validate_production`.<br>3. Rule from the LLD: Defaults: 0.42, HLD 12.2 thresholds, detector 0.72, face height 18 % (20 % at enrolment), centre zone 32 %, pose 22/22/20, dominance 1.8, 600 a minute, 500 photos, 60 s.<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-012-BE-06 (the story's tests are written first) |
| Test first | Write first, from ST-API08-012-BE-06 (`backend/tests/api/test_settings_change_without_build.py`): TC-API08-012-J01, TC-API08-012-P01, TC-API08-012-J02, TC-API08-012-P02, TC-API08-012-S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 / file table row of this card |
| OWASP | A04 · AC-SEC-API-08-15 · {blue}A request, size or bulk limit set to zero, unlimited or disabled stops the start in production{/blue} |
| Done when | the code does what the steps above say and the cases named in Test first pass; the security test `S02` (TC-API08-012-S02) of `AC-SEC-API-08-15` passes, and `@owasp A04 AC-SEC-API-08-15` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-012-BE-03 SettingsLoader (loader.py)

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/config/loader.py` - New |
| Classes and methods | `SettingsLoader`: `load_settings`, `_collect_problems`. Owner of C-API08-05; the only way the apps get settings |
| What to do | 1. Create `backend/config/loader.py`.<br>2. Write: `SettingsLoader`: `load_settings`, `_collect_problems`.<br>3. Rule from the LLD: Owner of C-API08-05; the only way the apps get settings.<br>4. Follow these method steps (LLD steps table of `SettingsLoader.load_settings(environment)`):<br>&nbsp;&nbsp;1. Read the environment through `FdapiSettings` (the only reader). Uses: FdapiSettings.<br>&nbsp;&nbsp;2. Build `AppSettings`, `AuthSettings`, `DatabaseSettings`, `CacheSettings`, `ModelSettings`, `LimitSettings`; a missing or non-numeric value is a problem naming the setting (control A05). Uses: settings classes of slices 6.5 and 6.12.<br>&nbsp;&nbsp;3. `LimitSettings.validate_production`: a request, size or bulk limit of zero, unlimited or disabled is a problem in production (control A04, blue). Uses: LimitSettings.validate_production.<br>&nbsp;&nbsp;4. `ProductionProfile.check` adds its problems. Uses: ProductionProfile.check.<br>&nbsp;&nbsp;5. `_collect_problems` returns all of them; when not empty raise one start-up error that lists them; the service stops and no default is used. Uses: standard failure body (no stack, no secret).<br>5. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-012-BE-06 (the story's tests are written first); ST-API08-005-BE-01; ST-API08-005-BE-02; ST-API08-005-BE-03; ST-API08-005-BE-04; ST-API08-005-BE-05; ST-API08-005-BE-06; ST-API08-012-BE-01; ST-API08-012-BE-02 |
| Test first | Write first, from ST-API08-012-BE-06 (`backend/tests/api/test_settings_change_without_build.py`): TC-API08-012-J01, TC-API08-012-P01, TC-API08-012-J02, TC-API08-012-P02, TC-API08-012-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 / steps table of `SettingsLoader.load_settings(environment)` |
| OWASP | A05 · AC-SEC-API-08-14 · Settings are read only in the configuration folder; no production value in the repository |
| Done when | the code does what the steps above say and the cases named in Test first pass; the security test `S01` (TC-API08-012-S01) of `AC-SEC-API-08-14` passes, and `@owasp A05 AC-SEC-API-08-14` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-012-BE-04 SECRET_SOURCE (.env.example)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `.env.example` - Extend (keep: 7 names with empty values) |
| Classes and methods | Names only; add the limit names and `SECRET_SOURCE`; never a value |
| What to do | 1. Open `.env.example` (keep: 7 names with empty values).<br>2. Write: Names only; add the limit names and `SECRET_SOURCE`; never a value.<br>3. Per DR-15: `JWT_SECRET` is removed from `.env.example`: sessions are opaque and server-side, so no such name is listed. |
| Depends on | ST-API08-012-BE-06 (the story's tests are written first) |
| Test first | Write first, from ST-API08-012-BE-06 (`backend/tests/api/test_settings_change_without_build.py`): TC-API08-012-J01, TC-API08-012-P01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |
| Register | DR-15: `JWT_SECRET` is removed from `.env.example`: sessions are opaque and server-side, so no such name is listed. |

### ST-API08-012-BE-05 Tests TestSettingsLoader

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/config/test_loader.py` - New |
| Classes and methods | `TestSettingsLoader`: `test_bad_value_names_the_setting`, `test_valid_values_load` |
| What to do | 1. Create `backend/config/test_loader.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_bad_value_names_the_setting`: bad value names the setting.<br>3. Write `test_valid_values_load`: valid values load.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API08-012-BE-06 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API08-012-J01, TC-API08-012-J02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-012-BE-06 Tests TestSettingsChangeWithoutBuild

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_settings_change_without_build.py` - New |
| Classes and methods | `TestSettingsChangeWithoutBuild`: `test_new_threshold_applies_after_restart_without_build` |
| What to do | 1. Create `backend/tests/api/test_settings_change_without_build.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_new_threshold_applies_after_restart_without_build`: new threshold applies after restart without build.<br>3. This is the test-pack card of the story: record every test case id of section 2 here (J01, J02, P01, P02, S01, S02) as a placeholder, so each other card starts from it.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | None |
| Test first | This card is a test file. Cases it holds: TC-API08-012-J01, TC-API08-012-J02, TC-API08-012-P01, TC-API08-012-P02, TC-API08-012-S01, TC-API08-012-S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-012-BE-07 Tests TestSettingsOnlyInConfig

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_settings_only_in_config.py` - New |
| Classes and methods | `TestSettingsOnlyInConfig`: `test_no_environment_read_outside_config`, `test_no_production_value_in_repository`. Backed by the structure checker rule B12 (`make lint-structure`) |
| What to do | 1. Create `backend/tests/security/test_settings_only_in_config.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_no_environment_read_outside_config`: no environment read outside config.<br>3. Write `test_no_production_value_in_repository`: no production value in repository.<br>4. LLD note: Backed by the structure checker rule B12 (`make lint-structure`).<br>5. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API08-012-BE-06 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API08-012-S01, TC-API08-012-S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-012-BE-08 Tests TestLimitsNotOffInProduction

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_limits_not_off_in_production.py` - New |
| Classes and methods | `TestLimitsNotOffInProduction`: `test_zero_unlimited_or_disabled_refuses_start` |
| What to do | 1. Create `backend/tests/security/test_limits_not_off_in_production.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_zero_unlimited_or_disabled_refuses_start`: zero unlimited or disabled refuses start.<br>3. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API08-012-BE-06 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API08-012-S01, TC-API08-012-S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API08-012-BE-01 | AC-API08-012-01 | J01, P01 | `backend/config/base.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.12 |
| ST-API08-012-BE-02 | AC-API08-012-01, AC-API08-012-02, AC-API08-012-04 | J01, P01, J02, P02, S02 | `backend/config/limits.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.12 |
| ST-API08-012-BE-03 | AC-API08-012-01, AC-API08-012-02, AC-API08-012-03 | J01, P01, J02, P02, S01 | `backend/config/loader.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.12 |
| ST-API08-012-BE-04 | AC-API08-012-01 | J01, P01 | `.env.example` | LLD-EPIC-API-08-deployment-and-tenancy section 6.12 |
| ST-API08-012-BE-05 | AC-API08-012-01, AC-API08-012-02 | J01, J02 | `backend/config/test_loader.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.12 |
| ST-API08-012-BE-06 | AC-API08-012-01, AC-API08-012-02, AC-API08-012-03, AC-API08-012-04 | J01, J02, P01, P02, S01, S02 | `backend/tests/api/test_settings_change_without_build.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.12 |
| ST-API08-012-BE-07 | AC-API08-012-03, AC-API08-012-04 | S01, S02 | `backend/tests/security/test_settings_only_in_config.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.12 |
| ST-API08-012-BE-08 | AC-API08-012-03, AC-API08-012-04 | S01, S02 | `backend/tests/security/test_limits_not_off_in_production.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.12 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists each card gains the path of its pseudo-code file.
- Test first: open ST-API08-012-BE-06, take your cases, write them red, then write the code.
- Update the LLD with the code in the same change; `@status` moves pseudo -> elaborated -> built, and a control card is not `built` before its security test passes.
- Reuse the platform classes named in Depends on; do not rebuild them (DR-01). Platform method names are LLD suggestions until the EPIC-SEC-01 LLD fixes them.
- No secret, key, image or template in a log, a reply or a test fixture. Keep to the secure coding baseline (`SECURITY-BASELINE-v0.1.md`).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| OP-012-01 | TBD-API08-B06: split between settings and stored policy (Appendix B B-06) | Stand-in: Defaults in settings (restart applies), per-site and per-tenant in the database (no restart). Resolved when: List confirmed in this LLD review. | Open |
| OP-012-02 | ST-API08-012-BE-04: DR-15 adds a duty to this card: `JWT_SECRET` is removed from `.env.example`: sessions are opaque and server-side, so no such name is listed. | {blue}Built as written in the card; LLD v0.2 folds it in.{/blue} | Open |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First draft of the sub-tasks (pass 1, no pseudo-code). |
