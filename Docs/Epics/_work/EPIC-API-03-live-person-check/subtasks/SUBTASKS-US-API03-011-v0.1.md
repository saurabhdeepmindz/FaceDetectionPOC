# Sub-tasks US-API03-011 Integrator developer is limited by a per-minute rate and a monthly allowance

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: this story has no screen.

## 1. Purpose and status

As an integrator developer, I want a key over its limit to get 429 and a used-up allowance to get ALLOWANCE_EXCEEDED, so that one caller cannot slow the service for others.

This document breaks the story into sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are never changed here. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API03-011 Integrator developer is limited by a per-minute rate and a monthly allowance |
| Epic | EPIC-API-03 Live-person check |
| Story type | BE (back end) |
| Built from | LLD-EPIC-API-03-live-person-check-v0.1.md (sections 6, 7a, 8, 10); stories.json v0.1; epic.json v0.1; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01..DR-22; the register wins where it differs) |
| Contracts | owns: none; uses: C-API03-01, C-API03-02 |
| Sub-tasks | 1 (`ST-API03-011-BE-01` to `ST-API03-011-BE-01`) |
| Test cases | 3 (C, S) |
| Test-pack card | `ST-API03-011-BE-01` closes the story's tests |
| Version | v0.1, 5 Dec 2026, draft (pass 1: pseudo-code does not exist yet; it comes in pass 2 of the LLD) |

## 2. Acceptance criteria and tests

Test case id form: `TC-API03-011-<letter><nn>`. Letters: J unit test (pytest, beside the code), P API test (pytest with httpx), E journey (pytest with httpx, DR-19: no Playwright in an API-only epic), C contract test, S security test. Security criteria are counted apart: S01, S02, ... The J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API03-011-01 | AC-SEC-API-03-07 | the server answers 429 with Retry-After and the rate-limit headers, does no image work, and the count restarts with the next minute; a monthly allowance that is used up refuses with ALLOWANCE_EXCEEDED. | `TC-API03-011-S01` security (pytest) | `ST-API03-011-BE-01` |
| Contract of the story | C-API03-01, C-API03-02 | Reply and errors match the OpenAPI file | `TC-API03-011-C01` contract (pytest) | `ST-API03-001-BE-09` |
| Contract of the story | C-API03-01, C-API03-02 | Reply and errors match the OpenAPI file | `TC-API03-011-C02` contract (pytest) | `ST-API03-001-BE-09` |

Each security criterion is tested by one S case and is made true by the cards that carry an OWASP row.

## 3. What must exist first

The LLD reserves no foundation id with story number 000 for this epic. The thin foundation of slice 6.0 is reserved under story numbers (see the LLD file tables); the cards of this story need the items below. Platform classes are reused, never rebuilt.

| Needed | From | Why this story needs it |
|---|---|---|
| Reuse RateLimitService.check_rate (EPIC-SEC-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |

## 4. Work order (test first)

Step 1 writes every test case of the story as a failing placeholder from the criteria (the test-pack card). Every later card starts by making its own tests real, then writes the code. The test-pack card is closed last, when all cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-API03-011-BE-01` | all test cases of the story: TC-API03-011-C01, TC-API03-011-C02, TC-API03-011-S01 | no production code yet: placeholders only |
| 2 | `ST-API03-011-BE-01` | `TC-API03-011-S01` | RateLimitService.check_rate |

## 5. The sub-tasks

### ST-API03-011-BE-01 Wire the per-minute limit and monthly allowance

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | No new file (reuse). Built by: backend/libs/cache/services/rate_limit_service.py (EPIC-SEC-01). Wired in: rate_limit_dependency.require_rate_limit on /faces/liveness (per-minute limit and monthly allowance). Action: reuse and wire |
| Classes and methods | RateLimitService.check_rate |
| What to do | Reuse `RateLimitService.check_rate` (backend/libs/cache/services/rate_limit_service.py (EPIC-SEC-01)). Do not rebuild it. Call it where the LLD says: rate_limit_dependency.require_rate_limit on /faces/liveness (per-minute limit and monthly allowance). Write the test that proves the behaviour: 600 requests a minute per key by default (429 with Retry-After); used-up allowance gives ALLOWANCE_EXCEEDED.<br>**Per DR-15:** when Redis is down the device API uses an in-process counter. |
| Depends on | Reuse RateLimitService.check_rate (EPIC-SEC-01) |
| Test first | Write first, from the criteria, as failing placeholders: `TC-API03-011-C01`, `TC-API03-011-C02`, `TC-API03-011-S01`. Files: S cases in {blue}`backend/tests/security/test_liveness_controls.py` (Suggested file: the LLD reserves no security test file for this story){/blue}, saved under `test-results/security/`; C case in `backend/tests/api/test_liveness_contract.py` (ST-API03-001-BE-09). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this method) |
| OWASP | A04 · AC-SEC-API-03-07 · 600 requests a minute per key by default (429 with Retry-After); used-up allowance gives ALLOWANCE_EXCEEDED |
| Done when | every test case of the story is real and passes, and the results are saved under `test-results/` (security cases under `test-results/security/`); the security test S01 of AC-SEC-API-03-07 passes, and `@owasp A04 AC-SEC-API-03-07` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Branch table: 429 RATE_LIMITED with Retry-After over the limit (600 a minute by default); ALLOWANCE_EXCEEDED when the monthly allowance is used up. Test: TC-API03-011-S01. Others: not applicable. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-API03-011-BE-01` | AC-US-API03-011-01 | TC-API03-011-S01 | RateLimitService.check_rate | LLD 6.6 |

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
| 1 | Whether a standalone call counts against the monthly allowance (Q-014). | {blue}It counts as one check.{/blue} | - |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First sub-task document from LLD v0.1 (pass 1, no pseudo-code yet) and the decision register v0.1. |
