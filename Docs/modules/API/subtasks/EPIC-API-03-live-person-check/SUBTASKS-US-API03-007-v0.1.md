# Sub-tasks US-API03-007 Integrator developer is never let through when the cache is down

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: this story has no screen.

## 1. Purpose and status

As an integrator developer, I want a burst call whose challenge cannot be checked to be refused (the rate limit falls back to the in-process counter and limits it), so that a cache failure never opens a way past the check.

This document breaks the story into sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are never changed here. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API03-007 Integrator developer is never let through when the cache is down |
| Epic | EPIC-API-03 Live-person check |
| Story type | BE (back end) |
| Built from | LLD-EPIC-API-03-live-person-check-v0.1.md (sections 6, 7a, 8, 10); stories.json v0.1; epic.json v0.1; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01..DR-22; the register wins where it differs) |
| Contracts | owns: none; uses: C-API03-01 |
| Sub-tasks | 2 (`ST-API03-007-BE-01` to `ST-API03-007-BE-02`) |
| Test cases | 4 (C, J, P, S) |
| Test-pack card | `ST-API03-007-BE-02` closes the story's tests |
| Version | v0.1, 5 Dec 2026, draft (pass 1: pseudo-code does not exist yet; it comes in pass 2 of the LLD) |

## 2. Acceptance criteria and tests

Test case id form: `TC-API03-007-<letter><nn>`. Letters: J unit test (pytest, beside the code), P API test (pytest with httpx), E journey (pytest with httpx, DR-19: no Playwright in an API-only epic), C contract test, S security test. Security criteria are counted apart: S01, S02, ... The J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API03-007-01 | AC-API-03-20 | it fails closed (refused with SERVICE_UNAVAILABLE), and the single-photo tier can still be used; the call is never allowed without the challenge check. | `TC-API03-007-J01` unit (pytest); `TC-API03-007-P01` API (pytest + httpx) | `ST-API03-007-BE-01`, `ST-API03-007-BE-02` |
| {blue}AC-US-API03-007-02{/blue} | AC-SEC-API-03-15 | {blue}the burst call whose challenge cannot be checked is refused and never allowed through; when Redis is down the rate limit falls back to the in-process counter (DR-15) and the burst is limited, not refused by that alone; the single-photo tier is offered only if the tenant policy allows the weaker tier (downgrade is not chosen by the caller).{/blue} | `TC-API03-007-S01` security (pytest) | `ST-API03-007-BE-01`, `ST-API03-007-BE-02` |
| Contract of the story | C-API03-01 | Reply and errors match the OpenAPI file | `TC-API03-007-C01` contract (pytest) | `ST-API03-001-BE-09` |

Each security criterion is tested by one S case and is made true by the cards that carry an OWASP row.

## 3. What must exist first

The LLD reserves no foundation id with story number 000 for this epic. The thin foundation of slice 6.0 is reserved under story numbers (see the LLD file tables); the cards of this story need the items below. Platform classes are reused, never rebuilt.

| Needed | From | Why this story needs it |
|---|---|---|
| `ST-API03-001-BE-02` Live-person check port and value classes | this epic, slice 6.0 (story US-API03-001) | Built first so the cards below can call it and the tests can run |
| Reuse PolicyReaderPort (EPIC-API-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |
| Reuse CallRecordService (EPIC-API-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |

## 4. Work order (test first)

Step 1 writes every test case of the story as a failing placeholder from the criteria (the test-pack card). Every later card starts by making its own tests real, then writes the code. The test-pack card is closed last, when all cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-API03-007-BE-02` | all test cases of the story: TC-API03-007-C01, TC-API03-007-J01, TC-API03-007-P01, TC-API03-007-S01 | no production code yet: placeholders only |
| 2 | `ST-API03-007-BE-01` | `TC-API03-007-J01`, `TC-API03-007-P01`, `TC-API03-007-S01` | WeakerTierPolicy.allow |

## 5. The sub-tasks

### ST-API03-007-BE-01 WeakerTierPolicy and the fail-closed path

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/liveness/policies/weaker_tier_policy.py` (New) |
| Classes and methods | WeakerTierPolicy.allow |
| What to do | Write `WeakerTierPolicy.allow`: the single-photo downgrade is offered only if the tenant policy allows it; the caller never chooses and every downgrade is marked in the log row. The burst is never let through when the challenge cannot be checked; the rate limit alone never refuses it.<br>Steps (from the LLD, plain words):<br>1. Try to read the challenge. The rate counter is read from the cache, or from the in-process counter when the cache is down (DR-15). When the cache answers, nothing changes. [calls LivePersonStageService.consume_challenge]<br>2. When the cache is down and the call is a burst and its challenge cannot be checked: refuse with SERVICE_UNAVAILABLE. It is never allowed through. The rate limit is not a reason to refuse: it falls back to the in-process counter. [calls LivePersonStageService.check]<br>3. When the cache is down and the call is a single photo: allow it only if the tenant policy allows the weaker tier; the caller does not choose. [calls WeakerTierPolicy.allow]<br>4. Mark the downgrade in the log row. [calls CallRecordService.record]<br>**Per DR-17:** the weaker-tier flag is read through the policy port; its stand-in (`DefaultPolicyReader`, weaker tier allowed) is bound only when `PIPELINE_STAND_INS=true`.<br>**Register DR-15:** when Redis is down the device API rate limit falls back to an in-process counter and does not refuse by itself; the burst is refused only because its challenge cannot be checked. Decided 5 Dec 2026: the burst/rate limit falls back to the in-process counter and is not refused; sign-in elsewhere stays fail-closed. |
| Depends on | `ST-API03-001-BE-02`; Reuse PolicyReaderPort (EPIC-API-01); Reuse CallRecordService (EPIC-API-01) |
| Test first | `TC-API03-007-J01`, `TC-API03-007-P01`, `TC-API03-007-S01` (AC-US-API03-007-01, AC-US-API03-007-02). Written in the files named by the test-pack card `ST-API03-007-BE-02` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4, table "Steps: WeakerTierPolicy.allow and the fail-closed path (US-API03-007)" |
| OWASP | A04 · AC-SEC-API-03-15 · When the cache is down a burst whose challenge cannot be checked is refused and never allowed (the rate limit falls back to the in-process counter, DR-15); the single-photo tier is offered only if the tenant policy allows it |
| Done when | the cases TC-API03-007-J01, TC-API03-007-P01, TC-API03-007-S01 pass; the security test S01 of AC-SEC-API-03-15 passes, and `@owasp A04 AC-SEC-API-03-15` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-007-BE-02 Unit tests of the weaker-tier policy

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/liveness/policies/test_weaker_tier_policy.py` (New) |
| Classes and methods | TestWeakerTier.test_cache_down_burst_refused; TestWeakerTier.test_cache_down_rate_limit_uses_in_process_counter; TestWeakerTier.test_single_photo_only_if_policy_allows |
| What to do | Write `test_cache_down_burst_refused`, `test_cache_down_rate_limit_uses_in_process_counter` (with the cache down and the challenge readable, the call is counted in process and not refused) and `test_single_photo_only_if_policy_allows` first, with a cache fake that fails. |
| Depends on | `ST-API03-007-BE-01` |
| Test first | Write first, from the criteria, as failing placeholders: `TC-API03-007-C01`, `TC-API03-007-J01`, `TC-API03-007-P01`, `TC-API03-007-S01`. Files: J cases in `backend/libs/liveness/policies/test_weaker_tier_policy.py` (ST-API03-007-BE-02); P cases in `backend/tests/api/test_liveness.py` (file reserved by ST-API03-014-IN-01; the card that needs it first creates it); S cases in {blue}`backend/tests/security/test_liveness_controls.py` (Suggested file: the LLD reserves no security test file for this story){/blue}, saved under `test-results/security/`; C case in `backend/tests/api/test_liveness_contract.py` (ST-API03-001-BE-09). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table (no steps table for this method) |
| Done when | every test case of the story is real and passes, and the results are saved under `test-results/` (security cases under `test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-API03-007-BE-01` | AC-US-API03-007-01, AC-US-API03-007-02 | TC-API03-007-J01, TC-API03-007-P01, TC-API03-007-S01 | backend/libs/liveness/policies/weaker_tier_policy.py | LLD 6.4 |
| `ST-API03-007-BE-02` | AC-US-API03-007-01, AC-US-API03-007-02 | TC-API03-007-J01, TC-API03-007-P01, TC-API03-007-S01 | backend/libs/liveness/policies/test_weaker_tier_policy.py | LLD 6.4 |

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
| 1 | {blue}Register DR-15{/blue} on `ST-API03-007-BE-01`: the register says: when Redis is down the device API rate limit falls back to an in-process counter and does not refuse by itself; the burst is refused because its challenge cannot be checked. LLD says: the cache-down path tries to read the challenge and the rate counter and refuses the burst when either fails. | {blue}Follow the register; the LLD is corrected in v0.2.{/blue} | - |
| 2 | Story criterion AC-SEC-API-03-15 used to say the burst is refused when the rate limit cannot be checked; DR-15 says the device rate limit falls back to an in-process counter. | {blue}Decided 5 Dec 2026: fall back to the in-process counter; criterion wording amended (stories, epic, LLD).{/blue} | - |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First sub-task document from LLD v0.1 (pass 1, no pseudo-code yet) and the decision register v0.1. |
