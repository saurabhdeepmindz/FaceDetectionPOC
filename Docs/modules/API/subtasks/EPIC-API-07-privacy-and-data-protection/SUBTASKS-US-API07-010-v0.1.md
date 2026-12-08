# Sub-tasks US-API07-010: API keys are stored as hashes and compared in constant time

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Colour: black is stated or agreed; {blue}blue{/blue} is Suggested, to confirm.

## 1. Purpose and status

This document lists the sub-tasks of story US-API07-010. Each card names the file, class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD): the card's steps come from the LLD steps table.

| Item | Value |
|---|---|
| Story | US-API07-010 API keys are stored as hashes and compared in constant time (BE) |
| Epic | EPIC-API-07 |
| Built from | `LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md` (slice 6.10), `stories.json`, decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22) |
| Sub-task count | 3 |
| Criteria | 3 (2 functional, 1 security) |
| Register decisions applied | none changed a card in this story |
| Version | v0.1 |
| Status | Draft for review, pass 1 (no pseudo-code yet) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-API07-010-<letter><nn>`. Letters: J = unit test (pytest), P = API test (pytest and httpx), S = security test (`tests/security`). Security criteria have one `S` case; the J, P and E numbers count only the other criteria.

| Story criterion | Epic criterion | Meaning | Given, when, then | Test cases | Test file and class | Made to pass by |
|---|---|---|---|---|---|---|
| AC-API07-010-01 | AC-API-07-14 | Keys stored as hashes | Given an API key was created, when the database is read, then it holds only the SHA-256 hash of the full key, never the key; the key was shown once at creation. | TC-API07-010-J01 and TC-API07-010-P01 | `test_key_storage.py` `TestKeyStorage` (010-BE-01) and `test_key_hash_stored.py` `TestKeyHashStored` (010-BE-03) | ST-API07-010-BE-01, ST-API07-010-BE-03 |
| AC-API07-010-02 | AC-API-07-15 | Constant-time comparison | Given a wrong key that differs from a real key in the first character and another that differs in the last, when both are sent many times, then the time to refuse shows no measurable difference. | TC-API07-010-J02 and TC-API07-010-P02 | `test_key_storage.py` `TestKeyStorage` (010-BE-01) and `test_key_hash_stored.py` `TestKeyHashStored` (010-BE-03) | ST-API07-010-BE-02 |
| AC-API07-010-03 | AC-SEC-API-07-19 | Hashes and secrets | Given the repository, test files, build images and logs, when they are scanned, then no key, secret or template is found; stored keys are hashes (AC-SEC-PLT-07, 08). | TC-API07-010-S01 | `test_key_storage.py` `TestKeyStorage` (010-BE-01) | ST-API07-010-BE-01 |

The test-pack card of the story is **ST-API07-010-BE-03** (`backend/tests/api/test_key_hash_stored.py`). It lists every case above as a placeholder before any code is written. Supporting tests without their own case id (for example contract checks of the routes) carry the story id and the criterion.

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (section 6.0): the shared items below are built by the epic named, and this story reuses them, never rebuilds them (DR-01).

| Needed item | Owner | Used by cards | Stand-in until it exists |
|---|---|---|---|
| None beyond the other cards of this story | - | - | - |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code to write |
|---|---|---|---|
| 1 | ST-API07-010-BE-03 | J01, J02, P01, P02, S01 | Nothing yet: this card only holds the tests of the whole story. |
| 2 | ST-API07-010-BE-01 | S01 | The test file itself (see Test first). |
| 3 | ST-API07-010-BE-02 | S01 | The test file itself (see Test first). |

## 5. The sub-tasks

### ST-API07-010-BE-01 Tests TestKeyStorage

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_key_storage.py` - New |
| Classes and methods | `TestKeyStorage`: `test_database_holds_hash_only`, `test_secret_shown_once_not_in_later_reply`; `TestSecretsScan`: `test_repo_images_logs_hold_no_key_or_template` |
| What to do | 1. Create `backend/tests/security/test_key_storage.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_database_holds_hash_only`: database holds hash only.<br>3. Write `test_secret_shown_once_not_in_later_reply`: secret shown once not in later reply.<br>4. Write `test_repo_images_logs_hold_no_key_or_template`: repo images logs hold no key or template.<br>5. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API07-010-BE-03 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API07-010-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.10 / file table row of this card |
| OWASP | A02 · AC-SEC-API-07-19 · Keys are stored only as hashes; no key, secret or template in repository, images or logs |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); the security test `S01` (TC-API07-010-S01) of `AC-SEC-API-07-19` passes, and `@owasp A02 AC-SEC-API-07-19` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-010-BE-02 Tests TestKeyTiming

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_key_timing.py` - New |
| Classes and methods | `TestKeyTiming`: `test_first_and_last_character_differ_same_refusal_time` |
| What to do | 1. Create `backend/tests/security/test_key_timing.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_first_and_last_character_differ_same_refusal_time`: first and last character differ same refusal time.<br>3. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API07-010-BE-03 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API07-010-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.10 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-010-BE-03 Tests TestKeyHashStored

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_key_hash_stored.py` - New |
| Classes and methods | `TestKeyHashStored`: `test_created_key_row_is_sha256_hash` |
| What to do | 1. Create `backend/tests/api/test_key_hash_stored.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_created_key_row_is_sha256_hash`: created key row is sha256 hash.<br>3. This is the test-pack card of the story: record every test case id of section 2 here (J01, J02, P01, P02, S01) as a placeholder, so each other card starts from it.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | None |
| Test first | This card is a test file. Cases it holds: TC-API07-010-J01, TC-API07-010-J02, TC-API07-010-P01, TC-API07-010-P02, TC-API07-010-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.10 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API07-010-BE-01 | AC-API07-010-01, AC-API07-010-03 | S01 | `backend/tests/security/test_key_storage.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.10 |
| ST-API07-010-BE-02 | AC-API07-010-02 | S01 | `backend/tests/security/test_key_timing.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.10 |
| ST-API07-010-BE-03 | AC-API07-010-01 | J01, J02, P01, P02, S01 | `backend/tests/api/test_key_hash_stored.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.10 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists each card gains the path of its pseudo-code file.
- Test first: open ST-API07-010-BE-03, take your cases, write them red, then write the code.
- Update the LLD with the code in the same change; `@status` moves pseudo -> elaborated -> built, and a control card is not `built` before its security test passes.
- Reuse the platform classes named in Depends on; do not rebuild them (DR-01). Platform method names are LLD suggestions until the EPIC-SEC-01 LLD fixes them.
- No secret, key, image or template in a log, a reply or a test fixture. Keep to the secure coding baseline (`SECURITY-BASELINE-v0.1.md`).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| OP-010-01 | None raised for this story. | - | Open |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First draft of the sub-tasks (pass 1, no pseudo-code). |
