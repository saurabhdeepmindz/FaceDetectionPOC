# Sub-tasks US-API08-003: Cache entries and stored objects are tenant-prefixed

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Colour: black is stated or agreed; {blue}blue{/blue} is Suggested, to confirm.

## 1. Purpose and status

This document lists the sub-tasks of story US-API08-003. Each card names the file, class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD): the card's steps come from the LLD steps table.

| Item | Value |
|---|---|
| Story | US-API08-003 Cache entries and stored objects are tenant-prefixed (BE) |
| Epic | EPIC-API-08 |
| Built from | `LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md` (slice 6.3), `stories.json`, decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22) |
| Sub-task count | 5 |
| Criteria | 1 (0 functional, 1 security) |
| Register decisions applied | DR-05, DR-15 |
| Version | v0.1 |
| Status | Draft for review, pass 1 (no pseudo-code yet) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-API08-003-<letter><nn>`. Letters: J = unit test (pytest), P = API test (pytest and httpx), S = security test (`tests/security`). Security criteria have one `S` case; the J, P and E numbers count only the other criteria.

| Story criterion | Epic criterion | Meaning | Given, when, then | Test cases | Test file and class | Made to pass by |
|---|---|---|---|---|---|---|
| AC-API08-003-01 | AC-SEC-API-08-03 | Cache and storage are tenant-prefixed | Given any cache entry or object path, when it is listed, then it starts with the tenant; a key of tenant A cannot read an entry of tenant B. | TC-API08-003-S01 | `test_cache_prefix.py` `TestCachePrefix` (003-BE-05) | ST-API08-003-BE-01 |

The test-pack card of the story is **ST-API08-003-BE-05** (`backend/tests/security/test_cache_prefix.py`). It lists every case above as a placeholder before any code is written. Supporting tests without their own case id (for example contract checks of the routes) carry the story id and the criterion.

All criteria of this story are security criteria, so there are no J or P cases; each has one S case.

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (section 6.0): the shared items below are built by the epic named, and this story reuses them, never rebuilds them (DR-01).

| Needed item | Owner | Used by cards | Stand-in until it exists |
|---|---|---|---|
| `CacheKeyService` | EPIC-API-08 | 003-BE-02, 003-BE-03 | Fakes in `*_fakes.py` (LLD 8.1) |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code to write |
|---|---|---|---|
| 1 | ST-API08-003-BE-05 | S01 | Nothing yet: this card only holds the tests of the whole story. |
| 2 | ST-API08-003-BE-04 | - | The test file itself (see Test first). |
| 3 | ST-API08-003-BE-01 | S01 | `cache_key_service.py` (CacheKeyService) |
| 4 | ST-API08-003-BE-02 | - | `key_cache_service.py` (KeyCacheService, CacheKeyService.build_key) |
| 5 | ST-API08-003-BE-03 | - | `rate_limit_service.py` (RateLimitService, CacheKeyService) |

## 5. The sub-tasks

### ST-API08-003-BE-01 CacheKeyService (cache_key_service.py)

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/cache/services/cache_key_service.py` - New (skeleton: `libs/cache/__init__.py` only) |
| Classes and methods | `CacheKeyService`: `build_key`, `build_object_path`, `assert_prefixed`. `build_key(tenant, name)` returns `<tenant>:<name>`; refuses an empty tenant or a name that holds the separator |
| What to do | 1. Create `backend/libs/cache/services/cache_key_service.py` (skeleton: `libs/cache/__init__.py` only).<br>2. Write: `CacheKeyService`: `build_key`, `build_object_path`, `assert_prefixed`.<br>3. Rule from the LLD: `build_key(tenant, name)` returns `<tenant>:<name>`; refuses an empty tenant or a name that holds the separator.<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-003-BE-05 (the story's tests are written first) |
| Test first | Write first, from ST-API08-003-BE-05 (`backend/tests/security/test_cache_prefix.py`): TC-API08-003-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 / file table row of this card |
| OWASP | A01 · AC-SEC-API-08-03 · Cache keys and object paths start with the tenant; tenant A cannot read tenant B's entry |
| Done when | the code does what the steps above say and the cases named in Test first pass; the security test `S01` (TC-API08-003-S01) of `AC-SEC-API-08-03` passes, and `@owasp A01 AC-SEC-API-08-03` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-003-BE-02 KeyCacheService (key_cache_service.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/cache/services/key_cache_service.py` - Extend (file is created by EPIC-TEN-05; this epic changes only the key it uses) |
| Classes and methods | `KeyCacheService`: `get`, `put`, `drop`. Calls `CacheKeyService.build_key`; the key cache of API keys keeps its 60-second life |
| What to do | 1. Open `backend/libs/cache/services/key_cache_service.py` (file is created by EPIC-TEN-05; this epic changes only the key it uses).<br>2. Write: `KeyCacheService`: `get`, `put`, `drop`.<br>3. Rule from the LLD: Calls `CacheKeyService.build_key`; the key cache of API keys keeps its 60-second life.<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-003-BE-05 (the story's tests are written first); ST-API08-003-BE-01; Reuse CacheKeyService (EPIC-API-08) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API08-003-BE-05 (`backend/tests/security/test_cache_prefix.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |
| Register | DR-05: LLD names EPIC-SEC-01 with EPIC-TEN-05 as owner of `KeyCacheService`; DR-05 gives it to EPIC-TEN-05 |

### ST-API08-003-BE-03 RateLimitService (rate_limit_service.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/cache/services/rate_limit_service.py` - Extend (file is created by EPIC-SEC-01; this epic changes only the key it uses) |
| Classes and methods | `RateLimitService`: `check`. Counter key is built by `CacheKeyService` |
| What to do | 1. Open `backend/libs/cache/services/rate_limit_service.py` (file is created by EPIC-SEC-01; this epic changes only the key it uses).<br>2. Write: `RateLimitService`: `check`.<br>3. Rule from the LLD: Counter key is built by `CacheKeyService`.<br>4. Per DR-15: When Redis is down the device API falls back to an in-process counter and sign-in fails closed; the tenant-prefix rule applies to the Redis key only.<br>5. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-003-BE-05 (the story's tests are written first); ST-API08-003-BE-01; Reuse CacheKeyService (EPIC-API-08) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API08-003-BE-05 (`backend/tests/security/test_cache_prefix.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |
| Register | DR-15: When Redis is down the device API falls back to an in-process counter and sign-in fails closed; the tenant-prefix rule applies to the Redis key only. |

### ST-API08-003-BE-04 Tests TestCacheKeyService

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/cache/services/test_cache_key_service.py` - New |
| Classes and methods | `TestCacheKeyService`: `test_key_starts_with_tenant`, `test_empty_tenant_refused` |
| What to do | 1. Create `backend/libs/cache/services/test_cache_key_service.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_key_starts_with_tenant`: key starts with tenant.<br>3. Write `test_empty_tenant_refused`: empty tenant refused.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API08-003-BE-05 (the story's tests are written first) |
| Test first | Supporting test: carries the story and its criteria. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-003-BE-05 Tests TestCachePrefix

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_cache_prefix.py` - New |
| Classes and methods | `TestCachePrefix`: `test_every_cache_key_and_object_path_starts_with_tenant`, `test_tenant_a_cannot_read_tenant_b_entry` |
| What to do | 1. Create `backend/tests/security/test_cache_prefix.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_every_cache_key_and_object_path_starts_with_tenant`: every cache key and object path starts with tenant.<br>3. Write `test_tenant_a_cannot_read_tenant_b_entry`: tenant a cannot read tenant b entry.<br>4. This is the test-pack card of the story: record every test case id of section 2 here (S01) as a placeholder, so each other card starts from it.<br>5. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | None |
| Test first | This card is a test file. Cases it holds: TC-API08-003-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API08-003-BE-01 | AC-API08-003-01 | S01 | `backend/libs/cache/services/cache_key_service.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.3 |
| ST-API08-003-BE-02 | supports the story | - | `backend/libs/cache/services/key_cache_service.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.3 |
| ST-API08-003-BE-03 | supports the story | - | `backend/libs/cache/services/rate_limit_service.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.3 |
| ST-API08-003-BE-04 | supports the story | - | `backend/libs/cache/services/test_cache_key_service.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.3 |
| ST-API08-003-BE-05 | AC-API08-003-01 | S01 | `backend/tests/security/test_cache_prefix.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.3 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists each card gains the path of its pseudo-code file.
- Test first: open ST-API08-003-BE-05, take your cases, write them red, then write the code.
- Update the LLD with the code in the same change; `@status` moves pseudo -> elaborated -> built, and a control card is not `built` before its security test passes.
- Reuse the platform classes named in Depends on; do not rebuild them (DR-01). Platform method names are LLD suggestions until the EPIC-SEC-01 LLD fixes them.
- No secret, key, image or template in a log, a reply or a test fixture. Keep to the secure coding baseline (`SECURITY-BASELINE-v0.1.md`).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| OP-003-01 | ST-API08-003-BE-02: LLD names EPIC-SEC-01 with EPIC-TEN-05 as owner of `KeyCacheService`; DR-05 gives it to EPIC-TEN-05. | {blue}Write the register value (DR-05); LLD v0.2 folds it in.{/blue} | Open |
| OP-003-02 | ST-API08-003-BE-03: DR-15 adds a duty to this card: When Redis is down the device API falls back to an in-process counter and sign-in fails closed; the tenant-prefix rule applies to the Redis key only. | {blue}Built as written in the card; LLD v0.2 folds it in.{/blue} | Open |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First draft of the sub-tasks (pass 1, no pseudo-code). |
