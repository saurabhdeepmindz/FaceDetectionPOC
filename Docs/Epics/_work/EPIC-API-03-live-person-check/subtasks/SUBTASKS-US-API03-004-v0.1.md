# Sub-tasks US-API03-004 Integrator developer can still use a single photo when the terminal cannot send a burst

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: this story has no screen.

## 1. Purpose and status

As an integrator developer, I want a request with one image to get the single-photo check, marked as the weaker tier, so that older terminals still take part.

This document breaks the story into sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are never changed here. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API03-004 Integrator developer can still use a single photo when the terminal cannot send a burst |
| Epic | EPIC-API-03 Live-person check |
| Story type | BE (back end) |
| Built from | LLD-EPIC-API-03-live-person-check-v0.1.md (sections 6, 7a, 8, 10); stories.json v0.1; epic.json v0.1; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01..DR-22; the register wins where it differs) |
| Contracts | owns: none; uses: C-API03-01 |
| Sub-tasks | 2 (`ST-API03-004-BE-01` to `ST-API03-004-BE-02`) |
| Test cases | 7 (C, J, P) |
| Test-pack card | `ST-API03-004-BE-02` closes the story's tests |
| Version | v0.1, 5 Dec 2026, draft (pass 1: pseudo-code does not exist yet; it comes in pass 2 of the LLD) |

## 2. Acceptance criteria and tests

Test case id form: `TC-API03-004-<letter><nn>`. Letters: J unit test (pytest, beside the code), P API test (pytest with httpx), E journey (pytest with httpx, DR-19: no Playwright in an API-only epic), C contract test, S security test. Security criteria are counted apart: S01, S02, ... The J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API03-004-01 | AC-API-03-09 | the single-image passive live-person check (Tier 1) runs. | `TC-API03-004-J01` unit (pytest); `TC-API03-004-P01` API (pytest + httpx) | `ST-API03-004-BE-01` |
| AC-US-API03-004-02 | AC-API-03-10 | it states which check was used (single photo or burst, with the tier); a single-photo result is marked as the weaker tier. | `TC-API03-004-J02` unit (pytest); `TC-API03-004-P02` API (pytest + httpx) | `ST-API03-004-BE-01` |
| AC-US-API03-004-03 | AC-API-03-11 | the code is SPOOF_DETECTED_PASSIVE_PAD (real score below 0.58); a live photo returns LIVE_PASSIVE_VERIFIED. | `TC-API03-004-J03` unit (pytest); `TC-API03-004-P03` API (pytest + httpx) | `ST-API03-004-BE-01`, `ST-API03-004-BE-02` |
| Contract of the story | C-API03-01 | Reply and errors match the OpenAPI file | `TC-API03-004-C01` contract (pytest) | `ST-API03-001-BE-09` |

Each security criterion is tested by one S case and is made true by the cards that carry an OWASP row.

## 3. What must exist first

The LLD reserves no foundation id with story number 000 for this epic. The thin foundation of slice 6.0 is reserved under story numbers (see the LLD file tables); the cards of this story need the items below. Platform classes are reused, never rebuilt.

| Needed | From | Why this story needs it |
|---|---|---|
| `ST-API03-001-BE-02` Live-person check port and value classes | this epic, slice 6.0 (story US-API03-001) | Built first so the cards below can call it and the tests can run |
| `ST-API03-002-BE-01` Live-person model port | this epic, slice 6.0 (story US-API03-002) | Built first so the cards below can call it and the tests can run |
| `ST-API03-002-BE-04` Fakes for the three model ports | this epic, slice 6.0 (story US-API03-002) | Built first so the cards below can call it and the tests can run |
| `ST-API03-003-BE-01` Pass codes enum | this epic, slice 6.0 (story US-API03-003) | Built first so the cards below can call it and the tests can run |
| `ST-API03-003-BE-03` LivenessSettings | this epic, slice 6.0 (story US-API03-003) | Built first so the cards below can call it and the tests can run |

## 4. Work order (test first)

Step 1 writes every test case of the story as a failing placeholder from the criteria (the test-pack card). Every later card starts by making its own tests real, then writes the code. The test-pack card is closed last, when all cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-API03-004-BE-02` | all test cases of the story: TC-API03-004-C01, TC-API03-004-J01, TC-API03-004-J02, TC-API03-004-J03, TC-API03-004-P01, TC-API03-004-P02, TC-API03-004-P03 | no production code yet: placeholders only |
| 2 | `ST-API03-004-BE-01` | `TC-API03-004-J01`, `TC-API03-004-P01`, `TC-API03-004-J02`, `TC-API03-004-P02`, `TC-API03-004-J03`, `TC-API03-004-P03` | SinglePhotoLivenessService.check |

## 5. The sub-tasks

### ST-API03-004-BE-01 Single-photo liveness service

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/liveness/services/single_photo_liveness_service.py` (New) |
| Classes and methods | SinglePhotoLivenessService.check |
| What to do | Write `SinglePhotoLivenessService.check` (tier 1, the weaker tier).<br>Steps (from the LLD, plain words):<br>1. Decode is done by the capture stage; take the one image. [calls LivenessInput]<br>2. Score it with both models. [calls LivePersonModelPort.score]<br>3. Compare the real score with 0.58 (a setting). At or above: LIVE_PASSIVE_VERIFIED. Below: SPOOF_DETECTED_PASSIVE_PAD. [calls LivenessSettings]<br>4. Return tier 1 and the reason; the presenter marks tier 1 as the weaker check. [calls LivenessVerdict] |
| Depends on | `ST-API03-002-BE-01`; `ST-API03-003-BE-01`; `ST-API03-003-BE-03`; `ST-API03-001-BE-02` |
| Test first | `TC-API03-004-J01`, `TC-API03-004-P01`, `TC-API03-004-J02`, `TC-API03-004-P02`, `TC-API03-004-J03`, `TC-API03-004-P03` (AC-US-API03-004-01, AC-US-API03-004-02, AC-US-API03-004-03). Written in the files named by the test-pack card `ST-API03-004-BE-02` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3, table "Steps: SinglePhotoLivenessService.check (US-API03-004)" |
| Done when | the cases TC-API03-004-J01, TC-API03-004-P01, TC-API03-004-J02, TC-API03-004-P02, TC-API03-004-J03, TC-API03-004-P03 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-004-BE-02 Unit tests of the single-photo check

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/liveness/services/test_single_photo_liveness_service.py` (New) |
| Classes and methods | TestSinglePhoto.test_passes_at_058; TestSinglePhoto.test_print_or_screen_refused; TestSinglePhoto.test_marked_weaker_tier |
| What to do | Write `test_passes_at_058`, `test_print_or_screen_refused` and `test_marked_weaker_tier` first, using `FakeLivePersonModel`. |
| Depends on | `ST-API03-004-BE-01`; `ST-API03-002-BE-04` |
| Test first | Write first, from the criteria, as failing placeholders: `TC-API03-004-C01`, `TC-API03-004-J01`, `TC-API03-004-J02`, `TC-API03-004-J03`, `TC-API03-004-P01`, `TC-API03-004-P02`, `TC-API03-004-P03`. Files: J cases in `backend/libs/liveness/services/test_single_photo_liveness_service.py` (ST-API03-004-BE-02); P cases in `backend/tests/api/test_liveness.py` (file reserved by ST-API03-014-IN-01; the card that needs it first creates it); C case in `backend/tests/api/test_liveness_contract.py` (ST-API03-001-BE-09). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table (no steps table for this method) |
| Done when | every test case of the story is real and passes, and the results are saved under `test-results/` (security cases under `test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-API03-004-BE-01` | AC-US-API03-004-01, AC-US-API03-004-02, AC-US-API03-004-03 | TC-API03-004-J01, TC-API03-004-P01, TC-API03-004-J02, TC-API03-004-P02, TC-API03-004-J03, TC-API03-004-P03 | backend/libs/liveness/services/single_photo_liveness_service.py | LLD 6.3 |
| `ST-API03-004-BE-02` | AC-US-API03-004-03 | TC-API03-004-J03, TC-API03-004-P03 | backend/libs/liveness/services/test_single_photo_liveness_service.py | LLD 6.3 |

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
| 1 | A genuine digital HR photo may be judged a print or screen at enrolment (Appendix B item 12). | {blue}Decide how HR photos are handled before enrolment uses tier 1.{/blue} | - |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First sub-task document from LLD v0.1 (pass 1, no pseudo-code yet) and the decision register v0.1. |
