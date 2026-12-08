# Sub-tasks US-API08-013: Secrets come from the secret store and never from code

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Colour: black is stated or agreed; {blue}blue{/blue} is Suggested, to confirm.

## 1. Purpose and status

This document lists the sub-tasks of story US-API08-013. Each card names the file, class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD): the card's steps come from the LLD steps table.

| Item | Value |
|---|---|
| Story | US-API08-013 Secrets come from the secret store and never from code (BE) |
| Epic | EPIC-API-08 |
| Built from | `LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md` (slice 6.13), `stories.json`, decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22) |
| Sub-task count | 6 |
| Criteria | 4 (3 functional, 1 security) |
| Register decisions applied | none changed a card in this story |
| Version | v0.1 |
| Status | Draft for review, pass 1 (no pseudo-code yet) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-API08-013-<letter><nn>`. Letters: J = unit test (pytest), P = API test (pytest and httpx), S = security test (`tests/security`). Security criteria have one `S` case; the J, P and E numbers count only the other criteria.

| Story criterion | Epic criterion | Meaning | Given, when, then | Test cases | Test file and class | Made to pass by |
|---|---|---|---|---|---|---|
| AC-API08-013-01 | AC-API-08-12 | No secret in code | Given the repository and the images, when they are scanned for the database address, cache address, admin master key and certificates, then none is found; values arrive from the secret store or equivalent. | TC-API08-013-J01 and TC-API08-013-P01 | `test_secret_source.py` `TestSecretSource` (013-BE-04) and `test_secret_rotation.py` `TestSecretRotation` (013-BE-05) | ST-API08-013-BE-01, ST-API08-013-BE-03, ST-API08-013-BE-06 |
| AC-API08-013-02 | AC-API-08-13 | Missing secret stops the start | Given a required secret is absent, when the service starts, then it stops with a clear message and never runs with a default. | TC-API08-013-J02 and TC-API08-013-P02 | `test_secret_source.py` `TestSecretSource` (013-BE-04) and `test_secret_rotation.py` `TestSecretRotation` (013-BE-05) | ST-API08-013-BE-01, ST-API08-013-BE-02 |
| AC-API08-013-03 | AC-API-08-14 | {blue}Rotated secret applies without a rebuild | Given a secret is replaced in the store, when the service is restarted, then the new value is used and no image is rebuilt. | TC-API08-013-J03 and TC-API08-013-P03 | `test_secret_source.py` `TestSecretSource` (013-BE-04) and `test_secret_rotation.py` `TestSecretRotation` (013-BE-05) | ST-API08-013-BE-01, ST-API08-013-BE-03, ST-API08-013-BE-05 |
| AC-API08-013-04 | AC-SEC-API-08-13 | No secret in repository, image or logs | Given the repository, the build images, test fixtures and logs, when they are scanned, then no secret, key, token or password is found; `.env.example` holds names only. | TC-API08-013-S01 | `test_no_secret_in_repo.py` `TestNoSecretInRepo` (013-BE-06) | ST-API08-013-BE-01, ST-API08-013-BE-06 |

The test-pack card of the story is **ST-API08-013-BE-05** (`backend/tests/api/test_secret_rotation.py`). It lists every case above as a placeholder before any code is written. Supporting tests without their own case id (for example contract checks of the routes) carry the story id and the criterion.

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (section 6.0): the shared items below are built by the epic named, and this story reuses them, never rebuilds them (DR-01).

| Needed item | Owner | Used by cards | Stand-in until it exists |
|---|---|---|---|
| None beyond the other cards of this story | - | - | - |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code to write |
|---|---|---|---|
| 1 | ST-API08-013-BE-05 | J01, J02, J03, P01, P02, P03, S01 | Nothing yet: this card only holds the tests of the whole story. |
| 2 | ST-API08-013-BE-04 | J01, J02, J03 | The test file itself (see Test first). |
| 3 | ST-API08-013-BE-06 | S01 | The test file itself (see Test first). |
| 4 | ST-API08-013-BE-02 | J02, P02 | `missing_secret_exception.py` (MissingSecretException) |
| 5 | ST-API08-013-BE-03 | J01, P01, J03, P03 | `secrets.tf` |
| 6 | ST-API08-013-BE-01 | J01, P01, J02, P02, J03, P03, S01 | `secret_source.py` (EnvSecretSource, FileSecretSource) |

## 5. The sub-tasks

### ST-API08-013-BE-01 EnvSecretSource (secret_source.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/config/secret_source.py` - New |
| Classes and methods | `EnvSecretSource`: `read`; `FileSecretSource`: `read`. `read(name)` returns the value or raises `MissingSecretException`; `FileSecretSource` reads `<NAME>_FILE` |
| What to do | 1. Create `backend/config/secret_source.py`.<br>2. Write: `EnvSecretSource`: `read`; `FileSecretSource`: `read`.<br>3. Rule from the LLD: `read(name)` returns the value or raises `MissingSecretException`; `FileSecretSource` reads `<NAME>_FILE`.<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-013-BE-05 (the story's tests are written first); ST-API08-013-BE-02 |
| Test first | Write first, from ST-API08-013-BE-05 (`backend/tests/api/test_secret_rotation.py`): TC-API08-013-J01, TC-API08-013-P01, TC-API08-013-J02, TC-API08-013-P02, TC-API08-013-J03, TC-API08-013-P03, TC-API08-013-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.13 / file table row of this card |
| OWASP | A02 · AC-SEC-API-08-13 · No secret in repository, images, fixtures or logs; secrets arrive from the store |
| Done when | the code does what the steps above say and the cases named in Test first pass; the security test `S01` (TC-API08-013-S01) of `AC-SEC-API-08-13` passes, and `@owasp A02 AC-SEC-API-08-13` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-013-BE-02 MissingSecretException (missing_secret_exception.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/errors/missing_secret_exception.py` - New (extends the base exception of EPIC-SEC-01) |
| Classes and methods | `MissingSecretException`. Message names the secret, never a value |
| What to do | 1. Create `backend/libs/common/errors/missing_secret_exception.py` (extends the base exception of EPIC-SEC-01).<br>2. Write: `MissingSecretException`.<br>3. Rule from the LLD: Message names the secret, never a value.<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-013-BE-05 (the story's tests are written first) |
| Test first | Write first, from ST-API08-013-BE-05 (`backend/tests/api/test_secret_rotation.py`): TC-API08-013-J02, TC-API08-013-P02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.13 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-013-BE-03 secrets.tf

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `infra/terraform/secrets.tf` - New |
| Classes and methods | Secret store entries and the injection into the task definitions |
| What to do | 1. Create `infra/terraform/secrets.tf`.<br>2. Write: Secret store entries and the injection into the task definitions. |
| Depends on | ST-API08-013-BE-05 (the story's tests are written first) |
| Test first | Write first, from ST-API08-013-BE-05 (`backend/tests/api/test_secret_rotation.py`): TC-API08-013-J01, TC-API08-013-P01, TC-API08-013-J03, TC-API08-013-P03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.13 / file table row of this card |
| Done when | the file is valid for `terraform validate`, and the plan test of this story reads it without a cloud account; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-013-BE-04 Tests TestSecretSource

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/config/test_secret_source.py` - New |
| Classes and methods | `TestSecretSource`: `test_env_value_read`, `test_file_value_read`, `test_missing_secret_raises` |
| What to do | 1. Create `backend/config/test_secret_source.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_env_value_read`: env value read.<br>3. Write `test_file_value_read`: file value read.<br>4. Write `test_missing_secret_raises`: missing secret raises.<br>5. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API08-013-BE-05 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API08-013-J01, TC-API08-013-J02, TC-API08-013-J03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.13 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-013-BE-05 Tests TestSecretRotation

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_secret_rotation.py` - New |
| Classes and methods | `TestSecretRotation`: `test_rotated_secret_used_after_restart_without_rebuild`, `test_missing_secret_stops_start`, `test_missing_secret_message_clear` |
| What to do | 1. Create `backend/tests/api/test_secret_rotation.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_rotated_secret_used_after_restart_without_rebuild`: rotated secret used after restart without rebuild.<br>3. Write `test_missing_secret_stops_start`: missing secret stops start.<br>4. Write `test_missing_secret_message_clear`: missing secret message clear.<br>5. This is the test-pack card of the story: record every test case id of section 2 here (J01, J02, J03, P01, P02, P03, S01) as a placeholder, so each other card starts from it.<br>6. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | None |
| Test first | This card is a test file. Cases it holds: TC-API08-013-J01, TC-API08-013-J02, TC-API08-013-J03, TC-API08-013-P01, TC-API08-013-P02, TC-API08-013-P03, TC-API08-013-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.13 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-013-BE-06 Tests TestNoSecretInRepo

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_no_secret_in_repo.py` - New |
| Classes and methods | `TestNoSecretInRepo`: `test_repo_images_fixtures_logs_hold_no_secret`, `test_env_example_holds_names_only`. Runs the secrets-scan gate of EPIC-SEC-01 and the name-only check |
| What to do | 1. Create `backend/tests/security/test_no_secret_in_repo.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_repo_images_fixtures_logs_hold_no_secret`: repo images fixtures logs hold no secret.<br>3. Write `test_env_example_holds_names_only`: env example holds names only.<br>4. LLD note: Runs the secrets-scan gate of EPIC-SEC-01 and the name-only check.<br>5. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API08-013-BE-05 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API08-013-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.13 / file table row of this card |
| OWASP | A05 · AC-SEC-API-08-13 · No secret value or setting in any failure body; `.env.example` holds names only |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); the security test `S01` (TC-API08-013-S01) of `AC-SEC-API-08-13` passes, and `@owasp A05 AC-SEC-API-08-13` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API08-013-BE-01 | AC-API08-013-01, AC-API08-013-02, AC-API08-013-03, AC-API08-013-04 | J01, P01, J02, P02, J03, P03, S01 | `backend/config/secret_source.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.13 |
| ST-API08-013-BE-02 | AC-API08-013-02 | J02, P02 | `backend/libs/common/errors/missing_secret_exception.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.13 |
| ST-API08-013-BE-03 | AC-API08-013-01, AC-API08-013-03 | J01, P01, J03, P03 | `infra/terraform/secrets.tf` | LLD-EPIC-API-08-deployment-and-tenancy section 6.13 |
| ST-API08-013-BE-04 | AC-API08-013-01, AC-API08-013-02, AC-API08-013-03 | J01, J02, J03 | `backend/config/test_secret_source.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.13 |
| ST-API08-013-BE-05 | AC-API08-013-03 | J01, J02, J03, P01, P02, P03, S01 | `backend/tests/api/test_secret_rotation.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.13 |
| ST-API08-013-BE-06 | AC-API08-013-01, AC-API08-013-04 | S01 | `backend/tests/security/test_no_secret_in_repo.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.13 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists each card gains the path of its pseudo-code file.
- Test first: open ST-API08-013-BE-05, take your cases, write them red, then write the code.
- Update the LLD with the code in the same change; `@status` moves pseudo -> elaborated -> built, and a control card is not `built` before its security test passes.
- Reuse the platform classes named in Depends on; do not rebuild them (DR-01). Platform method names are LLD suggestions until the EPIC-SEC-01 LLD fixes them.
- No secret, key, image or template in a log, a reply or a test fixture. Keep to the secure coding baseline (`SECURITY-BASELINE-v0.1.md`).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| OP-013-01 | TBD-API08-B07: meaning of the admin master key (Appendix B B-07) | Stand-in: Not read at start; the name is kept out of `.env.example`. Resolved when: ABC or HLD defines it, or the name is removed. | Open |
| OP-013-02 | TBD-API08-B08: on-premise secret store (Appendix B B-08) | Stand-in: Files with owner-only rights read through `<NAME>_FILE`. Resolved when: Customer vault named. | Open |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First draft of the sub-tasks (pass 1, no pseudo-code). |
