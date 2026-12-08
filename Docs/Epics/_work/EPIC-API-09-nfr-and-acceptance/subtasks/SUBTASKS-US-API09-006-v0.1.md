# Sub-tasks US-API09-006 Revoked keys stop at once and keys are stored as hashes - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API09-006 Revoked keys stop at once and keys are stored as hashes (BE) |
| Epic | EPIC-API-09 Non-functional requirements and acceptance |
| Built from | `LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 3 (006-BE-01, 006-BE-02, 006-BE-03) |
| Cards changed by the register | 2 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As an integrator developer I want a revoked key to be refused at once and a created key to be shown once and stored only as a hash so that a lost or leaked key does no harm.

## 2. Acceptance criteria and tests

Test case ids: `TC-API09-006-<letter><nn>`. J = unit test (pytest, beside the code); P = API test (pytest and httpx); S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-API09-006-01 | AC-API-09-09 | Revocation at once. Given a key was revoked, when it is used again, then the call is refused with `UNAUTHORIZED` at once (and never later than 60 seconds, the cache life). | TC-API09-006-J01<br>TC-API09-006-P01 | `TC-API09-006-J01`: `backend/libs/cache/services/test_key_cache_life.py` (ST-API09-006-BE-01): `test_entry_never_lives_beyond_60_seconds`<br>`TC-API09-006-P01`: `backend/tests/api/test_revoked_key.py` (ST-API09-006-BE-02): `test_revoked_key_unauthorized_at_once` | ST-API09-006-BE-01, ST-API09-006-BE-02 |
| AC-API09-006-02 | AC-SEC-API-09-07 (security) | Key shown once, stored as hash. Given a key was created, when the database and every later reply are read, then the secret is not present; only the SHA-256 hash is stored. | TC-API09-006-S01 | `TC-API09-006-S01`: `backend/tests/security/test_key_revocation_and_hash.py` (ST-API09-006-BE-03): `test_secret_absent_from_database_and_replies_after_create` | ST-API09-006-BE-03 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) | Platform or another epic; reused, not rebuilt | ST-API09-006-BE-02, ST-API09-006-BE-03 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-API09-006-BE-03: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API09-006-BE-03 | TC-API09-006-S01 (all cases of the story, as placeholders) | `backend/tests/security/test_key_revocation_and_hash.py` |
| 2 | ST-API09-006-BE-01 | TC-API09-006-J01 | `backend/libs/cache/services/test_key_cache_life.py` (tests only) |
| 3 | ST-API09-006-BE-02 | TC-API09-006-P01 | `backend/tests/api/test_revoked_key.py` (tests only) |

## 5. The sub-tasks

### ST-API09-006-BE-01 - TestKeyCacheLife

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/cache/services/test_key_cache_life.py` - New |
| Classes and methods | `TestKeyCacheLife`: `test_entry_never_lives_beyond_60_seconds` |
| What to do | 1. Create `backend/libs/cache/services/test_key_cache_life.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. **Register DR-05:** `KeyCacheService` is owned by EPIC-TEN-05. This card only proves the 60-second life of its entries. |
| Depends on | none inside this epic; skeleton files only |
| Test first | This card holds the tests; write them first.<br>`TC-API09-006-J01` (AC-API-09-09): `test_entry_never_lives_beyond_60_seconds` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-006-BE-02 - TestRevokedKey

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_revoked_key.py` - New |
| Classes and methods | `TestRevokedKey`: `test_revoked_key_unauthorized_at_once` |
| What to do | 1. Create `backend/tests/api/test_revoked_key.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-006-P01` (AC-API-09-09): `test_revoked_key_unauthorized_at_once` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-006-BE-03 - TestKeyRevocationAndHash

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_key_revocation_and_hash.py` - New |
| Classes and methods | `TestKeyRevocationAndHash`: `test_secret_absent_from_database_and_replies_after_create` |
| What to do | 1. Create `backend/tests/security/test_key_revocation_and_hash.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`.<br>3. **Register DR-05:** `KeyService` is owned by EPIC-TEN-05 (not EPIC-SEC-01). This card tests it from outside. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-006-S01` (AC-SEC-API-09-07): `test_secret_absent_from_database_and_replies_after_create`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table row (no steps table for this card) |
| OWASP | A02 · AC-SEC-API-09-07 · The key secret is not in the database or any later reply; only the SHA-256 hash is stored (KeyService.create) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-API09-006-J01, TC-API09-006-P01, TC-API09-006-S01; the security test `S01` of `AC-SEC-API-09-07` passes, and `@owasp A02 AC-SEC-API-09-07` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-API09-006-BE-01 | AC-API09-006-01 | TC-API09-006-J01, TC-API09-006-P01 | `backend/libs/cache/services/test_key_cache_life.py` | EPIC-API-09 LLD 6.6 |
| ST-API09-006-BE-02 | AC-API09-006-01 | TC-API09-006-J01, TC-API09-006-P01 | `backend/tests/api/test_revoked_key.py` | EPIC-API-09 LLD 6.6 |
| ST-API09-006-BE-03 | AC-API09-006-02 | TC-API09-006-S01 | `backend/tests/security/test_key_revocation_and_hash.py` | EPIC-API-09 LLD 6.6 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2 adds it to each card). Until then use the LLD steps table named in the card.
- Write the test first. The test-pack card holds the cases; each other card starts by turning its own cases from placeholder to real.
- Reuse, do not rebuild: where a card says `Reuse <class> (EPIC-...)`, call the class and test only the behaviour (DR-01).
- Update the LLD with the code. Status values in the class block: `pseudo`, `elaborated`, `built`. A control class is not `built` before its security test passes and `@owasp <code> <criterion>` is in its block.
- No secret, key, token, image or template in a log line, a reply or a test report.
- Class under 250 lines, method under 30 lines. Where the decision register and the LLD differ, the register applies.

## 8. Open points

| # | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | ST-API09-006-BE-01: register DR-05 applied. LLD says: EPIC-SEC-01 and EPIC-TEN-05 share the key classes. | {blue}Written as the register says: `KeyCacheService` is owned by EPIC-TEN-05. This card only proves the 60-second life of its entries.{/blue} | Register DR-05 (decided) |
| 2 | ST-API09-006-BE-03: register DR-05 applied. LLD says: Reuse KeyService (EPIC-SEC-01, EPIC-TEN-05). | {blue}Written as the register says: `KeyService` is owned by EPIC-TEN-05 (not EPIC-SEC-01). This card tests it from outside.{/blue} | Register DR-05 (decided) |
| 3 | LLD point B-06: 'At once' revocation against 60 seconds. | {blue}Accept 'at once by cache delete, never later than 60 seconds' as the test rule.{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
