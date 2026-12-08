# Sub-tasks US-API03-006 Integrator developer asks for a single-use challenge before a capture

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: this story has no screen.

## 1. Purpose and status

As an integrator developer, I want POST /v1/sessions/challenge to give me a challenge that works once and lives 45 seconds, so that a recorded burst cannot be sent again.

This document breaks the story into sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are never changed here. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API03-006 Integrator developer asks for a single-use challenge before a capture |
| Epic | EPIC-API-03 Live-person check |
| Story type | BE (back end) |
| Built from | LLD-EPIC-API-03-live-person-check-v0.1.md (sections 6, 7a, 8, 10); stories.json v0.1; epic.json v0.1; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01..DR-22; the register wins where it differs) |
| Contracts | owns: C-API03-02; uses: none |
| Sub-tasks | 8 (`ST-API03-006-BE-01` to `ST-API03-006-BE-08`) |
| Test cases | 5 (C, J, P, S) |
| Test-pack card | `ST-API03-006-BE-04` closes the story's tests |
| Version | v0.1, 5 Dec 2026, draft (pass 1: pseudo-code does not exist yet; it comes in pass 2 of the LLD) |

## 2. Acceptance criteria and tests

Test case id form: `TC-API03-006-<letter><nn>`. Letters: J unit test (pytest, beside the code), P API test (pytest with httpx), E journey (pytest with httpx, DR-19: no Playwright in an API-only epic), C contract test, S security test. Security criteria are counted apart: S01, S02, ... The J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| {blue}AC-US-API03-006-01{/blue} | AC-API-03-08 | {blue}it holds challenge_id and expires_at (45 seconds) and optionally a flash_sequence; the challenge works once, and a second use or a use after 45 seconds is refused with INVALID_OR_REPLAYED_CHALLENGE.{/blue} | `TC-API03-006-J01` unit (pytest); `TC-API03-006-P01` API (pytest + httpx) | `ST-API03-006-BE-01`, `ST-API03-006-BE-02`, `ST-API03-006-BE-03`, `ST-API03-006-BE-04`, `ST-API03-006-BE-05`, `ST-API03-006-BE-06`, `ST-API03-006-BE-07` |
| AC-US-API03-006-02 | AC-SEC-API-03-14 | exactly one call can use the challenge; the other is refused with INVALID_OR_REPLAYED_CHALLENGE; a challenge older than 45 seconds is refused; it cannot be used by a key of another tenant. | `TC-API03-006-S01` security (pytest) | `ST-API03-006-BE-01`, `ST-API03-006-BE-04`, `ST-API03-006-BE-06` |
| {blue}AC-US-API03-006-03{/blue} | AC-SEC-API-03-19 | {blue}they count against the same limit and are refused with 429; the stored challenges are removed after 45 seconds so the store does not grow without limit.{/blue} | `TC-API03-006-S02` security (pytest) | `ST-API03-006-BE-06`, `ST-API03-006-BE-08` |
| Contract of the story | C-API03-02 | Reply and errors match the OpenAPI file | `TC-API03-006-C02` contract (pytest) | `ST-API03-001-BE-09` |

Each security criterion is tested by one S case and is made true by the cards that carry an OWASP row.

## 3. What must exist first

The LLD reserves no foundation id with story number 000 for this epic. The thin foundation of slice 6.0 is reserved under story numbers (see the LLD file tables); the cards of this story need the items below. Platform classes are reused, never rebuilt.

| Needed | From | Why this story needs it |
|---|---|---|
| `ST-API03-001-BE-03` Standalone route POST /v1/faces/liveness | this epic, slice 6.1 (story US-API03-001) | Built first so the cards below can call it and the tests can run |
| Reuse BaseApiException (EPIC-SEC-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |
| Reuse api_key_dependency, tenant_dependency (EPIC-SEC-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |
| Reuse SecureTokenService (EPIC-SEC-01, per DR-05) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |
| Reuse RateLimitService.check_rate (EPIC-SEC-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |

## 4. Work order (test first)

Step 1 writes every test case of the story as a failing placeholder from the criteria (the test-pack card). Every later card starts by making its own tests real, then writes the code. The test-pack card is closed last, when all cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-API03-006-BE-04` | all test cases of the story: TC-API03-006-C02, TC-API03-006-J01, TC-API03-006-P01, TC-API03-006-S01, TC-API03-006-S02 | no production code yet: placeholders only |
| 2 | `ST-API03-006-BE-01` | `TC-API03-006-J01`, `TC-API03-006-P01`, `TC-API03-006-S01` | InvalidChallengeException.__init__ |
| 3 | `ST-API03-006-BE-05` | `TC-API03-006-J01`, `TC-API03-006-P01` | ChallengeStorePort.put; ChallengeStorePort.take |
| 4 | `ST-API03-006-BE-04` | `TC-API03-006-J01`, `TC-API03-006-P01`, `TC-API03-006-S01` | ChallengeService.issue; ChallengeService.consume; ChallengeService._flash_sequence |
| 5 | `ST-API03-006-BE-03` | `TC-API03-006-J01`, `TC-API03-006-P01` | ChallengeResponse.from_challenge |
| 6 | `ST-API03-006-BE-07` | `TC-API03-006-J01`, `TC-API03-006-P01` | main.create_app |
| 7 | `ST-API03-006-BE-08` | `TC-API03-006-S02` | RateLimitService.check_rate |
| 8 | `ST-API03-006-BE-02` | `TC-API03-006-J01`, `TC-API03-006-P01` | challenge_router.issue |
| 9 | `ST-API03-006-BE-06` | `TC-API03-006-J01`, `TC-API03-006-P01`, `TC-API03-006-S01`, `TC-API03-006-S02` | RedisChallengeStoreService.put; RedisChallengeStoreService.take |

## 5. The sub-tasks

### ST-API03-006-BE-01 InvalidChallengeException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/liveness/errors/invalid_challenge_exception.py` (New) |
| Classes and methods | InvalidChallengeException.__init__ |
| What to do | Write `InvalidChallengeException.__init__`: the reason code INVALID_OR_REPLAYED_CHALLENGE, a message and a hint; the same answer for unknown, expired, used and other-tenant challenges.<br>**Per DR-16:** one exception class carries a `RejectionCode`; no file per code. |
| Depends on | Reuse BaseApiException (EPIC-SEC-01) |
| Test first | `TC-API03-006-J01`, `TC-API03-006-P01`, `TC-API03-006-S01` (AC-US-API03-006-01, AC-US-API03-006-02). Written in the files named by the test-pack card `ST-API03-006-BE-04` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (no steps table for this method) |
| Done when | the cases TC-API03-006-J01, TC-API03-006-P01, TC-API03-006-S01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-006-BE-02 Challenge route POST /v1/sessions/challenge

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/routers/liveness/challenge_router.py` (New - folder routers/liveness exists) |
| Classes and methods | challenge_router.issue |
| What to do | Write `challenge_router.issue` in a new file: prefix `/sessions`, route `/challenge`, so the call is `POST /v1/sessions/challenge` (C-API03-02). It takes no body and makes one call to `ChallengeService.issue`. Guards: key, scope, tenant, rate limit. |
| Depends on | `ST-API03-006-BE-03`; `ST-API03-006-BE-04`; `ST-API03-006-BE-07`; `ST-API03-006-BE-08`; Reuse api_key_dependency, tenant_dependency (EPIC-SEC-01) |
| Test first | `TC-API03-006-J01`, `TC-API03-006-P01` (AC-US-API03-006-01). Written in the files named by the test-pack card `ST-API03-006-BE-04` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table (no steps table for this method) |
| Done when | the cases TC-API03-006-J01, TC-API03-006-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Branch table (answer classes of the route): 401, 403, 413, 429, 503 and the 200 answer; each has a test, P cases of this story plus the S and P cases of stories 009 to 012 (for example TC-API03-009-S01 to S04, TC-API03-010-S01 to S03, TC-API03-011-S01, TC-API03-012-S01 to S03). Identifiers in the path: none (the route takes no path identifier and no body); the route is added to the hostile-input sweep and to the company-scope manifest. Credential question: not applicable (no form). Late call: not applicable. |

### ST-API03-006-BE-03 Challenge reply schema

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/schemas/liveness/challenge_response_schema.py` (New) |
| Classes and methods | ChallengeResponse.from_challenge |
| What to do | Write `ChallengeResponse.from_challenge`: `{request_id, outcome, data:{challenge_id, expires_at, flash_sequence (optional)}, error:null}`. `expires_at` is UTC, ISO 8601. |
| Depends on | `ST-API03-006-BE-04` |
| Test first | `TC-API03-006-J01`, `TC-API03-006-P01` (AC-US-API03-006-01). Written in the files named by the test-pack card `ST-API03-006-BE-04` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table (no steps table for this method) |
| Done when | the cases TC-API03-006-J01, TC-API03-006-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-006-BE-04 ChallengeService: issue and consume

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/liveness/services/challenge_service.py` (New) |
| Classes and methods | ChallengeService.issue; ChallengeService.consume; ChallengeService._flash_sequence |
| What to do | Write `ChallengeService.issue`, `consume` and `_flash_sequence`. The tenant comes from the key and the challenge belongs to it; the expiry is compared with a clock that a test can set.<br>Steps (from the LLD, plain words):<br>1. Issue: the guards have set the tenant from the key. Make a random `challenge_id` from the secure random source (helper of EPIC-SEC-01). [calls ChallengeService.issue]<br>2. Store it with the tenant and a 45-second expiry; the store removes it by itself after 45 seconds, so it cannot grow without limit. [calls RedisChallengeStoreService.put]<br>3. Return `challenge_id`, `expires_at` and, when used, a `flash_sequence` (a list of colours; measured and returned but not part of the decision, HLD 12.2). [calls ChallengeService._flash_sequence]<br>4. Consume: read and delete in one atomic step; compare the stored tenant with the caller's tenant. [calls RedisChallengeStoreService.take]<br>5. Unknown, expired, already used or another tenant's challenge: InvalidChallengeException (INVALID_OR_REPLAYED_CHALLENGE). Two calls at the same moment: only one gets the value. [calls ChallengeService.consume]<br>**Per DR-05:** the random `challenge_id` comes from `SecureTokenService`, the only key-related helper that EPIC-SEC-01 supplies. |
| Depends on | `ST-API03-006-BE-01`; `ST-API03-006-BE-05`; Reuse SecureTokenService (EPIC-SEC-01, per DR-05) |
| Test first | Write first, from the criteria, as failing placeholders: `TC-API03-006-C02`, `TC-API03-006-J01`, `TC-API03-006-P01`, `TC-API03-006-S01`, `TC-API03-006-S02`. Files: J cases in {blue}`backend/libs/liveness/services/test_challenge_service.py` (Suggested file: the LLD reserves no unit test file for this story){/blue}; P cases in `backend/tests/api/test_liveness.py` (file reserved by ST-API03-014-IN-01; the card that needs it first creates it); S cases in {blue}`backend/tests/security/test_liveness_controls.py` (Suggested file: the LLD reserves no security test file for this story){/blue}, saved under `test-results/security/`; C case in `backend/tests/api/test_liveness_contract.py` (ST-API03-001-BE-09). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4, table "Steps: ChallengeService (US-API03-006)" |
| OWASP | A01 · AC-SEC-API-03-14 · A challenge works only for the tenant that asked for it |
| Done when | every test case of the story is real and passes, and the results are saved under `test-results/` (security cases under `test-results/security/`); the security test S01 of AC-SEC-API-03-14 passes, and `@owasp A01 AC-SEC-API-03-14` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Date rule: the 45-second expiry is not a day comparison; it uses the test clock of the story rule. Test: set the clock to 44 s (accepted once) and 46 s (refused), and once at 23:00 local time to show no day boundary effect. Rollback, branch table, path identifier, credential question, late call: not applicable. |

### ST-API03-006-BE-05 Challenge store port

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/liveness/ports/challenge_store_port.py` (New) |
| Classes and methods | ChallengeStorePort.put; ChallengeStorePort.take |
| What to do | Write `ChallengeStorePort.put` and `take` as a `typing.Protocol`: `take` reads and deletes in one step. |
| Depends on | nothing in this story (platform stand-ins only) |
| Test first | `TC-API03-006-J01`, `TC-API03-006-P01` (AC-US-API03-006-01). A shape test with an in-memory fake used by the service tests. Supporting test. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table (no steps table for this method) |
| Done when | the cases TC-API03-006-J01, TC-API03-006-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-006-BE-06 Redis challenge store

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/cache/services/redis_challenge_store_service.py` (New - libs/cache holds only its door today) |
| Classes and methods | RedisChallengeStoreService.put; RedisChallengeStoreService.take (read and delete in one step, 45 s expiry) |
| What to do | Write `RedisChallengeStoreService.put` and `take` in `libs/cache` (epic-specific class in a shared library, DQ-06). `take` is one atomic read-and-delete, so two calls at the same moment give exactly one winner. The key expires by itself after 45 seconds, so the store cannot grow without limit. |
| Depends on | `ST-API03-006-BE-05` |
| Test first | `TC-API03-006-J01`, `TC-API03-006-P01`, `TC-API03-006-S01`, `TC-API03-006-S02` (AC-US-API03-006-01, AC-US-API03-006-02, AC-US-API03-006-03). Written in the files named by the test-pack card `ST-API03-006-BE-04` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table (no steps table for this method) |
| OWASP | A04 · AC-SEC-API-03-14 · A recorded burst replayed, or two calls using one challenge at once, gives one winner; the challenge is read and deleted in one atomic step and expires after 45 seconds |
| Done when | the cases TC-API03-006-J01, TC-API03-006-P01, TC-API03-006-S01, TC-API03-006-S02 pass; the security test S01 of AC-SEC-API-03-14 passes, and `@owasp A04 AC-SEC-API-03-14` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Date rule: expiry set by the store (45 s); test with a clock that can be moved. Other prevention checks: not applicable. |

### ST-API03-006-BE-07 Register the routers in main.create_app

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/main.py` (Extend - also touched by EPIC-API-01 and EPIC-API-02) |
| Classes and methods | main.create_app (include the liveness and challenge routers; start-up integrity) |
| What to do | Extend `main.create_app` (also touched by EPIC-API-01 and EPIC-API-02): include the liveness and challenge routers and start the integrity check at start-up. Keep the other epics' lines; add only these. |
| Depends on | `ST-API03-006-BE-02`; `ST-API03-001-BE-03` |
| Test first | `TC-API03-006-J01`, `TC-API03-006-P01` (AC-US-API03-006-01). Written in the files named by the test-pack card `ST-API03-006-BE-04` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table (no steps table for this method) |
| Done when | the cases TC-API03-006-J01, TC-API03-006-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-006-BE-08 Wire the rate limit on the challenge route

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | No new file (reuse). Built by: backend/libs/cache/services/rate_limit_service.py (EPIC-SEC-01). Wired in: rate_limit_dependency.require_rate_limit on challenge_router.issue (a flood is counted and refused 429). Action: reuse and wire |
| Classes and methods | RateLimitService.check_rate |
| What to do | Reuse `RateLimitService.check_rate` (backend/libs/cache/services/rate_limit_service.py (EPIC-SEC-01)). Do not rebuild it. Call it where the LLD says: rate_limit_dependency.require_rate_limit on challenge_router.issue (a flood is counted and refused 429). Write the test that proves the behaviour: Challenge requests count against the same per-minute limit; a flood is refused 429 and stored challenges expire. Count challenge requests against the same per-minute limit as every call; a flood is refused 429 with Retry-After. |
| Depends on | Reuse RateLimitService.check_rate (EPIC-SEC-01); `ST-API03-006-BE-02` |
| Test first | `TC-API03-006-S02` (AC-US-API03-006-03). Written in the files named by the test-pack card `ST-API03-006-BE-04` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table (no steps table for this method) |
| OWASP | A04 · AC-SEC-API-03-19 · Challenge requests count against the same per-minute limit; a flood is refused 429 and stored challenges expire |
| Done when | the cases TC-API03-006-S02 pass; the security test S02 of AC-SEC-API-03-19 passes, and `@owasp A04 AC-SEC-API-03-19` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-API03-006-BE-01` | AC-US-API03-006-01, AC-US-API03-006-02 | TC-API03-006-J01, TC-API03-006-P01, TC-API03-006-S01 | backend/libs/liveness/errors/invalid_challenge_exception.py | LLD 6.0 |
| `ST-API03-006-BE-02` | AC-US-API03-006-01 | TC-API03-006-J01, TC-API03-006-P01 | backend/apps/recognition_api/routers/liveness/challenge_router.py | LLD 6.4 |
| `ST-API03-006-BE-03` | AC-US-API03-006-01 | TC-API03-006-J01, TC-API03-006-P01 | backend/apps/recognition_api/schemas/liveness/challenge_response_schema.py | LLD 6.4 |
| `ST-API03-006-BE-04` | AC-US-API03-006-01, AC-US-API03-006-02 | TC-API03-006-J01, TC-API03-006-P01, TC-API03-006-S01 | backend/libs/liveness/services/challenge_service.py | LLD 6.4 |
| `ST-API03-006-BE-05` | AC-US-API03-006-01 | TC-API03-006-J01, TC-API03-006-P01 | backend/libs/liveness/ports/challenge_store_port.py | LLD 6.4 |
| `ST-API03-006-BE-06` | AC-US-API03-006-01, AC-US-API03-006-02, AC-US-API03-006-03 | TC-API03-006-J01, TC-API03-006-P01, TC-API03-006-S01, TC-API03-006-S02 | backend/libs/cache/services/redis_challenge_store_service.py | LLD 6.4 |
| `ST-API03-006-BE-07` | AC-US-API03-006-01 | TC-API03-006-J01, TC-API03-006-P01 | backend/apps/recognition_api/main.py | LLD 6.4 |
| `ST-API03-006-BE-08` | AC-US-API03-006-03 | TC-API03-006-S02 | RateLimitService.check_rate | LLD 6.4 |

## 7. Rules for the developer

- Start from the pseudo-code once pass 2 exists: copy it into the class, then write the code. Until then use the numbered steps of the card (taken from the LLD).
- Test first: write the card's test cases from the test-pack card before the code. A test that cannot fail is not a test.
- Update the LLD with the code: if the real method differs from the LLD, change the LLD in the same pull request.
- Status values in the class block: `pseudo` -> `elaborated` -> `built`. Do not mark `built` before the card's Done when is true.
- No secrets in logs, replies or tests: no photo, key secret, token, threshold or model name. Images stay in memory.
- Reuse the platform classes of EPIC-SEC-01 and the classes of the other epics named in the cards. Do not write a second copy (DR-01).
- Stand-ins (fake gate, default policy reader) are bound only when `PIPELINE_STAND_INS=true`; the production profile refuses them (DR-17).
- Write "secure coding baseline" in comments and documents, and say only what the tests show.

## 8. Open points

| # | Open point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | The challenge path is in Annex D but not in FR-031.1; required or optional for a burst (Appendix B item 2; DR-17 makes it optional, setting off by default). | {blue}Follow DR-17; add a requirement to the FRD.{/blue} | - |
| 2 | The LLD reserves no unit test file for this story. | {blue}Suggested `backend/libs/liveness/services/test_challenge_service.py`.{/blue} | - |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First sub-task document from LLD v0.1 (pass 1, no pseudo-code yet) and the decision register v0.1. |
