# Sub-tasks US-API03-014 Integrator developer sees the live-person check run inside verify, identify and enrol

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: this story has no screen.

## 1. Purpose and status

As an integrator developer, I want the burst check to run by default inside verify, identify and enrol and a spoof to stop those calls, so that the same protection works everywhere with one contract.

This document breaks the story into sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are never changed here. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API03-014 Integrator developer sees the live-person check run inside verify, identify and enrol |
| Epic | EPIC-API-03 Live-person check |
| Story type | INT (integration or test) |
| Built from | LLD-EPIC-API-03-live-person-check-v0.1.md (sections 6, 7a, 8, 10); stories.json v0.1; epic.json v0.1; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01..DR-22; the register wins where it differs) |
| Contracts | owns: none; uses: C-API03-01, C-API03-02 |
| Sub-tasks | 2 (`ST-API03-014-IN-01` to `ST-API03-014-IN-02`) |
| Test cases | 8 (C, E, P) |
| Test-pack card | `ST-API03-014-IN-01` closes the story's tests |
| Version | v0.1, 5 Dec 2026, draft (pass 1: pseudo-code does not exist yet; it comes in pass 2 of the LLD) |

## 2. Acceptance criteria and tests

Test case id form: `TC-API03-014-<letter><nn>`. Letters: J unit test (pytest, beside the code), P API test (pytest with httpx), E journey (pytest with httpx, DR-19: no Playwright in an API-only epic), C contract test, S security test. Security criteria are counted apart: S01, S02, ... The J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API03-014-01 | AC-API-03-01 | the burst check runs and a spoof ends the call with its reason code. | `TC-API03-014-P01` API (pytest + httpx); `TC-API03-014-E01` journey (pytest + httpx, DR-19) | `ST-API03-014-IN-01`, `ST-API03-014-IN-02` |
| AC-US-API03-014-02 | AC-API-03-03 | the burst check runs by default without any extra setting. | `TC-API03-014-P02` API (pytest + httpx); `TC-API03-014-E02` journey (pytest + httpx, DR-19) | `ST-API03-014-IN-01`, `ST-API03-014-IN-02` |
| AC-US-API03-014-03 | AC-API-03-04 | it is processed within the speed targets of EPIC-API-02; the number of photos stays open until Q-001 and Q-002 are answered. | `TC-API03-014-P03` API (pytest + httpx); `TC-API03-014-E03` journey (pytest + httpx, DR-19) | `ST-API03-014-IN-01`, `ST-API03-014-IN-02` |
| Contract of the story | C-API03-01, C-API03-02 | Reply and errors match the OpenAPI file | `TC-API03-014-C01` contract (pytest) | `ST-API03-001-BE-09` |
| Contract of the story | C-API03-01, C-API03-02 | Reply and errors match the OpenAPI file | `TC-API03-014-C02` contract (pytest) | `ST-API03-001-BE-09` |

Each security criterion is tested by one S case and is made true by the cards that carry an OWASP row.

## 3. What must exist first

The LLD reserves no foundation id with story number 000 for this epic. The thin foundation of slice 6.0 is reserved under story numbers (see the LLD file tables); the cards of this story need the items below. Platform classes are reused, never rebuilt.

| Needed | From | Why this story needs it |
|---|---|---|
| `ST-API03-001-BE-03` Standalone route POST /v1/faces/liveness | this epic, slice 6.1 (story US-API03-001) | Built first so the cards below can call it and the tests can run |
| `ST-API03-002-BE-07` Stage adapter LivePersonStageService | this epic, slice 6.2 (story US-API03-002) | Built first so the cards below can call it and the tests can run |
| `ST-API03-006-BE-02` Challenge route POST /v1/sessions/challenge | this epic, slice 6.4 (story US-API03-006) | Built first so the cards below can call it and the tests can run |
| Reuse tests/api/conftest.py (EPIC-API-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |

## 4. Work order (test first)

Step 1 writes every test case of the story as a failing placeholder from the criteria (the test-pack card). Every later card starts by making its own tests real, then writes the code. The test-pack card is closed last, when all cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-API03-014-IN-01` | all test cases of the story: TC-API03-014-C01, TC-API03-014-C02, TC-API03-014-E01, TC-API03-014-E02, TC-API03-014-E03, TC-API03-014-P01, TC-API03-014-P02, TC-API03-014-P03 | no production code yet: placeholders only |
| 2 | `ST-API03-014-IN-02` | `TC-API03-014-P01`, `TC-API03-014-E01`, `TC-API03-014-P02`, `TC-API03-014-E02`, `TC-API03-014-P03`, `TC-API03-014-E03` | TestLivenessJourney.test_burst_runs_in_verify_identify_enrol |

## 5. The sub-tasks

### ST-API03-014-IN-01 API tests of the live-person check in the three calls

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/api/test_liveness.py` (New) |
| Classes and methods | TestLivenessApi (genuine and spoof bursts to the three calls; tiers; infrared; switch) |
| What to do | Write `TestLivenessApi`: genuine and spoof bursts sent to the standalone call and to enrol, verify and identify (through their routes); the tiers, the infrared tier and the standalone switch. Use the fakes and the test doubles of `tests/api/conftest.py` (EPIC-API-01). |
| Depends on | `ST-API03-001-BE-03`; `ST-API03-002-BE-07`; `ST-API03-006-BE-02`; Reuse tests/api/conftest.py (EPIC-API-01) |
| Test first | Write first, from the criteria, as failing placeholders: `TC-API03-014-C01`, `TC-API03-014-C02`, `TC-API03-014-E01`, `TC-API03-014-E02`, `TC-API03-014-E03`, `TC-API03-014-P01`, `TC-API03-014-P02`, `TC-API03-014-P03`. Files: P cases in `backend/tests/api/test_liveness.py` (ST-API03-014-IN-01); E cases in `backend/tests/e2e/test_liveness_in_calls_journey.py` (ST-API03-014-IN-02, pytest with httpx, DR-19); C cases in `backend/tests/api/test_liveness_contract.py` (ST-API03-001-BE-09). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table (no steps table for this method) |
| Done when | every test case of the story is real and passes, and the results are saved under `test-results/` (security cases under `test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-014-IN-02 Journey: burst runs in verify, identify and enrol

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/e2e/test_liveness_in_calls_journey.py` (New) |
| Classes and methods | TestLivenessJourney.test_burst_runs_in_verify_identify_enrol |
| What to do | Write `TestLivenessJourney.test_burst_runs_in_verify_identify_enrol`: the journey of workflows W6, W7 and W8, with pytest and httpx (DR-19).<br>**Per DR-19:** API-only epics use pytest journeys with httpx in `backend/tests/e2e`; the test letter E is kept; no Playwright. |
| Depends on | `ST-API03-014-IN-01` |
| Test first | `TC-API03-014-P01`, `TC-API03-014-E01`, `TC-API03-014-P02`, `TC-API03-014-E02`, `TC-API03-014-P03`, `TC-API03-014-E03` (AC-US-API03-014-01, AC-US-API03-014-02, AC-US-API03-014-03). This card is a test file: write the test methods named in Classes and methods first, from the criteria. Test-pack card: `ST-API03-014-IN-01`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table (no steps table for this method) |
| Done when | the cases TC-API03-014-P01, TC-API03-014-E01, TC-API03-014-P02, TC-API03-014-E02, TC-API03-014-P03, TC-API03-014-E03 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-API03-014-IN-01` | AC-US-API03-014-01, AC-US-API03-014-02, AC-US-API03-014-03 | TC-API03-014-P01, TC-API03-014-E01, TC-API03-014-P02, TC-API03-014-E02, TC-API03-014-P03, TC-API03-014-E03 | backend/tests/api/test_liveness.py | LLD 6.7 |
| `ST-API03-014-IN-02` | AC-US-API03-014-01, AC-US-API03-014-02, AC-US-API03-014-03 | TC-API03-014-P01, TC-API03-014-E01, TC-API03-014-P02, TC-API03-014-E02, TC-API03-014-P03, TC-API03-014-E03 | backend/tests/e2e/test_liveness_in_calls_journey.py | LLD 6.7 |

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
| 1 | The LLD test plan leaves a Playwright question open for E cases. | {blue}DR-19 settles it: pytest with httpx.{/blue} | - |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First sub-task document from LLD v0.1 (pass 1, no pseudo-code yet) and the decision register v0.1. |
