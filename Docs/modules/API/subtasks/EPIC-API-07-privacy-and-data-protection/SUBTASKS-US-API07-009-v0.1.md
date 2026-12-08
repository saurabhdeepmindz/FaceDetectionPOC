# Sub-tasks US-API07-009: Encryption in transit and at rest

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Colour: black is stated or agreed; {blue}blue{/blue} is Suggested, to confirm.

## 1. Purpose and status

This document lists the sub-tasks of story US-API07-009. Each card names the file, class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD): the card's steps come from the LLD steps table.

| Item | Value |
|---|---|
| Story | US-API07-009 Encryption in transit and at rest (BE) |
| Epic | EPIC-API-07 |
| Built from | `LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md` (slice 6.9), `stories.json`, decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22) |
| Sub-task count | 7 |
| Criteria | 4 (2 functional, 2 security) |
| Register decisions applied | none changed a card in this story |
| Version | v0.1 |
| Status | Draft for review, pass 1 (no pseudo-code yet) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-API07-009-<letter><nn>`. Letters: J = unit test (pytest), P = API test (pytest and httpx), S = security test (`tests/security`). Security criteria have one `S` case; the J, P and E numbers count only the other criteria.

| Story criterion | Epic criterion | Meaning | Given, when, then | Test cases | Test file and class | Made to pass by |
|---|---|---|---|---|---|---|
| AC-API07-009-01 | AC-API-07-12 | Encryption in transit | Given a connection to the service, when it is made over plain HTTP or with a version below the one fixed in Appendix B (the FRD says TLS 1.3), then it is refused; allowed connections are encrypted. | TC-API07-009-J01 and TC-API07-009-P01 | `test_transport_policy.py` `TestTransportPolicy` (009-BE-05) and `test_transport_encryption.py` `TestTransportEncryption` (009-BE-06) | ST-API07-009-BE-01, ST-API07-009-BE-02, ST-API07-009-BE-03, ST-API07-009-BE-04 |
| AC-API07-009-02 | AC-API-07-13 | Encryption at rest | Given the stored data and the backups, when the storage settings are inspected, then AES-256 encryption is on with keys held in a key service. | TC-API07-009-J02 and TC-API07-009-P02 | `test_transport_policy.py` `TestTransportPolicy` (009-BE-05) and `test_transport_encryption.py` `TestTransportEncryption` (009-BE-06) | ST-API07-009-BE-07 |
| AC-API07-009-03 | AC-SEC-API-07-17 | Transport settings | Given a plain HTTP request to the entry point, when it arrives, then it is redirected or refused; database, cache and outside connections use secure transport. | TC-API07-009-S01 | `test_transport_encryption.py` `TestTransportEncryption` (009-BE-06) | ST-API07-009-BE-03 |
| AC-API07-009-04 | AC-SEC-API-07-18 | Storage encryption settings | Given the production configuration, when it is inspected, then database, backups and object storage are encrypted at rest. | TC-API07-009-S02 | `test_transport_encryption.py` `TestTransportEncryption` (009-BE-06) | ST-API07-009-BE-07 |

The test-pack card of the story is **ST-API07-009-BE-06** (`backend/tests/security/test_transport_encryption.py`). It lists every case above as a placeholder before any code is written. Supporting tests without their own case id (for example contract checks of the routes) carry the story id and the criterion.

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (section 6.0): the shared items below are built by the epic named, and this story reuses them, never rebuilds them (DR-01).

| Needed item | Owner | Used by cards | Stand-in until it exists |
|---|---|---|---|
| `TransportPolicy` | EPIC-API-07 | 009-BE-03 | Fakes in `*_fakes.py` (LLD 8.1) |
| `TransportSettings` | EPIC-API-07 | 009-BE-02, 009-BE-03 | Fakes in `*_fakes.py` (LLD 8.1) |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code to write |
|---|---|---|---|
| 1 | ST-API07-009-BE-06 | J01, J02, P01, P02, S01, S02 | Nothing yet: this card only holds the tests of the whole story. |
| 2 | ST-API07-009-BE-05 | J01, J02 | The test file itself (see Test first). |
| 3 | ST-API07-009-BE-07 | S01, S02 | The test file itself (see Test first). |
| 4 | ST-API07-009-BE-02 | J01, P01 | `transport_policy.py` (TransportPolicy) |
| 5 | ST-API07-009-BE-01 | J01, P01 | `transport.py` (TransportSettings) |
| 6 | ST-API07-009-BE-03 | J01, P01, S01 | `https_only_middleware.py` (HttpsOnlyMiddleware, TransportPolicy.check_request) |
| 7 | ST-API07-009-BE-04 | J01, P01 | `https_only_middleware.py` (HttpsOnlyMiddleware) |

## 5. The sub-tasks

### ST-API07-009-BE-01 TransportSettings (transport.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/config/transport.py` - New (folder holds `.gitkeep`; read by the settings loader of EPIC-API-08 US-API08-012) |
| Classes and methods | `TransportSettings`: `min_tls_version`, `require_https`. {blue}Suggested{/blue} default `1.2` or higher until B-02 is decided; production profile refuses `require_https = false` |
| What to do | 1. Create `backend/config/transport.py` (folder holds `.gitkeep`; read by the settings loader of EPIC-API-08 US-API08-012).<br>2. Write: `TransportSettings`: `min_tls_version`, `require_https`.<br>3. Rule from the LLD: {blue}Suggested{/blue} default `1.2` or higher until B-02 is decided; production profile refuses `require_https = false`.<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-009-BE-06 (the story's tests are written first) |
| Test first | Write first, from ST-API07-009-BE-06 (`backend/tests/security/test_transport_encryption.py`): TC-API07-009-J01, TC-API07-009-P01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-009-BE-02 TransportPolicy (transport_policy.py)

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/access/policies/transport_policy.py` - New |
| Classes and methods | `TransportPolicy`: `check_request`. Refuses a request that arrived over plain HTTP when production profile is on (forwarded protocol header from the trusted edge) |
| What to do | 1. Create `backend/libs/access/policies/transport_policy.py`.<br>2. Write: `TransportPolicy`: `check_request`.<br>3. Rule from the LLD: Refuses a request that arrived over plain HTTP when production profile is on (forwarded protocol header from the trusted edge).<br>4. Follow these method steps (LLD steps table of `TransportPolicy.check_request`):<br>&nbsp;&nbsp;1. Read the profile: outside production the check passes (local work over HTTP). Uses: TransportSettings.require_https.<br>&nbsp;&nbsp;2. Read the forwarded protocol set by the trusted edge; plain HTTP gives a redirect or `FORBIDDEN` in the standard body (control A02). Uses: standard error handler (EPIC-SEC-01).<br>&nbsp;&nbsp;3. The minimum TLS version is enforced at the edge and probed by `TestTransportEncryption`; the app only reads and reports the setting. Uses: TransportSettings.min_tls_version.<br>5. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-009-BE-06 (the story's tests are written first); ST-API07-009-BE-01; Reuse TransportSettings (EPIC-API-07) |
| Test first | Write first, from ST-API07-009-BE-06 (`backend/tests/security/test_transport_encryption.py`): TC-API07-009-J01, TC-API07-009-P01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 / steps table of `TransportPolicy.check_request` |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-009-BE-03 HttpsOnlyMiddleware (https_only_middleware.py)

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/middleware/https_only_middleware.py` - New |
| Classes and methods | `HttpsOnlyMiddleware`: `dispatch`. Thin: one call to `TransportPolicy.check_request` |
| What to do | 1. Create `backend/apps/recognition_api/middleware/https_only_middleware.py`.<br>2. Write: `HttpsOnlyMiddleware`: `dispatch`.<br>3. Rule from the LLD: Thin: one call to `TransportPolicy.check_request`.<br>4. Follow these method steps (LLD steps table of `TransportPolicy.check_request`):<br>&nbsp;&nbsp;1. Read the profile: outside production the check passes (local work over HTTP). Uses: TransportSettings.require_https.<br>&nbsp;&nbsp;2. Read the forwarded protocol set by the trusted edge; plain HTTP gives a redirect or `FORBIDDEN` in the standard body (control A02). Uses: standard error handler (EPIC-SEC-01).<br>&nbsp;&nbsp;3. The minimum TLS version is enforced at the edge and probed by `TestTransportEncryption`; the app only reads and reports the setting. Uses: TransportSettings.min_tls_version.<br>5. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-009-BE-06 (the story's tests are written first); ST-API07-009-BE-01; ST-API07-009-BE-02; Reuse TransportSettings (EPIC-API-07); Reuse TransportPolicy (EPIC-API-07) |
| Test first | Write first, from ST-API07-009-BE-06 (`backend/tests/security/test_transport_encryption.py`): TC-API07-009-J01, TC-API07-009-P01, TC-API07-009-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 / steps table of `TransportPolicy.check_request` |
| OWASP | A02 · AC-SEC-API-07-17 · Plain HTTP is refused or redirected; secure transport to database, cache and outside calls |
| Done when | the code does what the steps above say and the cases named in Test first pass; the security test `S01` (TC-API07-009-S01) of `AC-SEC-API-07-17` passes, and `@owasp A02 AC-SEC-API-07-17` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-009-BE-04 HttpsOnlyMiddleware (https_only_middleware.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/middleware/https_only_middleware.py` - New |
| Classes and methods | `HttpsOnlyMiddleware`: `dispatch`. Same thin class for the console API (an app never imports another app, so the file is repeated; the rule is shared in `libs/access`) |
| What to do | 1. Create `backend/apps/admin_api/middleware/https_only_middleware.py`.<br>2. Write: `HttpsOnlyMiddleware`: `dispatch`.<br>3. Rule from the LLD: Same thin class for the console API (an app never imports another app, so the file is repeated; the rule is shared in `libs/access`).<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-009-BE-06 (the story's tests are written first); ST-API07-009-BE-03 |
| Test first | Write first, from ST-API07-009-BE-06 (`backend/tests/security/test_transport_encryption.py`): TC-API07-009-J01, TC-API07-009-P01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-009-BE-05 Tests TestTransportPolicy

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/access/policies/test_transport_policy.py` - New |
| Classes and methods | `TestTransportPolicy`: `test_http_refused_in_production`, `test_https_allowed` |
| What to do | 1. Create `backend/libs/access/policies/test_transport_policy.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_http_refused_in_production`: http refused in production.<br>3. Write `test_https_allowed`: https allowed.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API07-009-BE-06 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API07-009-J01, TC-API07-009-J02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-009-BE-06 Tests TestTransportEncryption

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_transport_encryption.py` - New |
| Classes and methods | `TestTransportEncryption`: `test_plain_http_refused_or_redirected`, `test_old_tls_version_refused`, `test_db_cache_outside_calls_use_secure_transport` |
| What to do | 1. Create `backend/tests/security/test_transport_encryption.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_plain_http_refused_or_redirected`: plain http refused or redirected.<br>3. Write `test_old_tls_version_refused`: old tls version refused.<br>4. Write `test_db_cache_outside_calls_use_secure_transport`: db cache outside calls use secure transport.<br>5. This is the test-pack card of the story: record every test case id of section 2 here (J01, J02, P01, P02, S01, S02) as a placeholder, so each other card starts from it.<br>6. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | None |
| Test first | This card is a test file. Cases it holds: TC-API07-009-J01, TC-API07-009-J02, TC-API07-009-P01, TC-API07-009-P02, TC-API07-009-S01, TC-API07-009-S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-009-BE-07 Tests TestStorageEncryption

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_storage_encryption.py` - New |
| Classes and methods | `TestStorageEncryption`: `test_database_backups_object_storage_encrypted`. Reads the infrastructure plan of EPIC-API-08 and the on-premise install check |
| What to do | 1. Create `backend/tests/security/test_storage_encryption.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_database_backups_object_storage_encrypted`: database backups object storage encrypted.<br>3. LLD note: Reads the infrastructure plan of EPIC-API-08 and the on-premise install check.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API07-009-BE-06 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API07-009-S01, TC-API07-009-S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 / file table row of this card |
| OWASP | A02 · AC-SEC-API-07-18 · Database, backups and object storage are encrypted at rest |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); the security test `S02` (TC-API07-009-S02) of `AC-SEC-API-07-18` passes, and `@owasp A02 AC-SEC-API-07-18` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API07-009-BE-01 | AC-API07-009-01 | J01, P01 | `backend/config/transport.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.9 |
| ST-API07-009-BE-02 | AC-API07-009-01 | J01, P01 | `backend/libs/access/policies/transport_policy.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.9 |
| ST-API07-009-BE-03 | AC-API07-009-01, AC-API07-009-03 | J01, P01, S01 | `backend/apps/recognition_api/middleware/https_only_middleware.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.9 |
| ST-API07-009-BE-04 | AC-API07-009-01 | J01, P01 | `backend/apps/admin_api/middleware/https_only_middleware.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.9 |
| ST-API07-009-BE-05 | AC-API07-009-01, AC-API07-009-02 | J01, J02 | `backend/libs/access/policies/test_transport_policy.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.9 |
| ST-API07-009-BE-06 | AC-API07-009-01, AC-API07-009-02, AC-API07-009-03, AC-API07-009-04 | J01, J02, P01, P02, S01, S02 | `backend/tests/security/test_transport_encryption.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.9 |
| ST-API07-009-BE-07 | AC-API07-009-02, AC-API07-009-04 | S01, S02 | `backend/tests/security/test_storage_encryption.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.9 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists each card gains the path of its pseudo-code file.
- Test first: open ST-API07-009-BE-06, take your cases, write them red, then write the code.
- Update the LLD with the code in the same change; `@status` moves pseudo -> elaborated -> built, and a control card is not `built` before its security test passes.
- Reuse the platform classes named in Depends on; do not rebuild them (DR-01). Platform method names are LLD suggestions until the EPIC-SEC-01 LLD fixes them.
- No secret, key, image or template in a log, a reply or a test fixture. Keep to the secure coding baseline (`SECURITY-BASELINE-v0.1.md`).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| OP-009-01 | TBD-API07-B02: minimum TLS version (Appendix B B-02) | Stand-in: {blue}1.2 or higher until decided{/blue}. Resolved when: ABC checks the terminal (OI-002). | Open |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First draft of the sub-tasks (pass 1, no pseudo-code). |
