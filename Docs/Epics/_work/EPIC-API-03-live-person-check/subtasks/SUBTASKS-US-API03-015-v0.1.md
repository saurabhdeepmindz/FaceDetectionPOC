# Sub-tasks US-API03-015 Test engineer measures spoof acceptance, wrong refusals and single-photo time

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: this story has no screen.

## 1. Purpose and status

As a test engineer, I want an attack and genuine-person run and a timing run, so that the spoof targets and the thresholds are measured on ABC's pictures before they become a promise.

This document breaks the story into sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are never changed here. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API03-015 Test engineer measures spoof acceptance, wrong refusals and single-photo time |
| Epic | EPIC-API-03 Live-person check |
| Story type | INT (integration or test) |
| Built from | LLD-EPIC-API-03-live-person-check-v0.1.md (sections 6, 7a, 8, 10); stories.json v0.1; epic.json v0.1; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01..DR-22; the register wins where it differs) |
| Contracts | owns: none; uses: C-API03-01, C-API03-02 |
| Sub-tasks | 4 (`ST-API03-015-IN-01` to `ST-API03-015-IN-04`) |
| Test cases | 9 (C, E, P, S) |
| Test-pack card | `ST-API03-015-IN-01` closes the story's tests |
| Version | v0.1, 5 Dec 2026, draft (pass 1: pseudo-code does not exist yet; it comes in pass 2 of the LLD) |

## 2. Acceptance criteria and tests

Test case id form: `TC-API03-015-<letter><nn>`. Letters: J unit test (pytest, beside the code), P API test (pytest with httpx), E journey (pytest with httpx, DR-19: no Playwright in an API-only epic), C contract test, S security test. Security criteria are counted apart: S01, S02, ... The J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API03-015-01 | AC-API-03-05 | the reply is HTTP 422 rejected with SPOOF_DETECTED_MULTI_FRAME_PAD, STATIC_REPLAY_DETECTED or SCREEN_GLARE_SPOOF_SUSPECTED, no template is computed and the attempt is logged. | `TC-API03-015-P01` API (pytest + httpx); `TC-API03-015-E01` journey (pytest + httpx, DR-19) | `ST-API03-015-IN-02`, `ST-API03-015-IN-04` |
| AC-US-API03-015-02 | AC-API-03-06 | PLANAR_MOTION_SPOOF_DETECTED or BORDERLINE_LOW_MOTION_SPOOF is returned. | `TC-API03-015-P02` API (pytest + httpx); `TC-API03-015-E02` journey (pytest + httpx, DR-19) | `ST-API03-015-IN-02`, `ST-API03-015-IN-04` |
| AC-US-API03-015-03 | AC-API-03-17 | it takes about 32 ms (POC figure, to be validated). | `TC-API03-015-P03` API (pytest + httpx); `TC-API03-015-E03` journey (pytest + httpx, DR-19) | `ST-API03-015-IN-03` |
| AC-US-API03-015-04 | AC-SEC-API-03-14 | exactly one call can use the challenge and the other is refused with INVALID_OR_REPLAYED_CHALLENGE. | `TC-API03-015-S01` security (pytest) | `ST-API03-015-IN-01` |
| Contract of the story | C-API03-01, C-API03-02 | Reply and errors match the OpenAPI file | `TC-API03-015-C01` contract (pytest) | `ST-API03-001-BE-09` |
| Contract of the story | C-API03-01, C-API03-02 | Reply and errors match the OpenAPI file | `TC-API03-015-C02` contract (pytest) | `ST-API03-001-BE-09` |

Each security criterion is tested by one S case and is made true by the cards that carry an OWASP row.

## 3. What must exist first

The LLD reserves no foundation id with story number 000 for this epic. The thin foundation of slice 6.0 is reserved under story numbers (see the LLD file tables); the cards of this story need the items below. Platform classes are reused, never rebuilt.

| Needed | From | Why this story needs it |
|---|---|---|
| `ST-API03-001-BE-03` Standalone route POST /v1/faces/liveness | this epic, slice 6.1 (story US-API03-001) | Built first so the cards below can call it and the tests can run |
| `ST-API03-002-BE-07` Stage adapter LivePersonStageService | this epic, slice 6.2 (story US-API03-002) | Built first so the cards below can call it and the tests can run |
| `ST-API03-004-BE-01` Single-photo liveness service | this epic, slice 6.3 (story US-API03-004) | Built first so the cards below can call it and the tests can run |
| `ST-API03-006-BE-04` ChallengeService: issue and consume | this epic, slice 6.4 (story US-API03-006) | Built first so the cards below can call it and the tests can run |
| `ST-API03-006-BE-06` Redis challenge store | this epic, slice 6.4 (story US-API03-006) | Built first so the cards below can call it and the tests can run |

## 4. Work order (test first)

Step 1 writes every test case of the story as a failing placeholder from the criteria (the test-pack card). Every later card starts by making its own tests real, then writes the code. The test-pack card is closed last, when all cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-API03-015-IN-01` | all test cases of the story: TC-API03-015-C01, TC-API03-015-C02, TC-API03-015-E01, TC-API03-015-E02, TC-API03-015-E03, TC-API03-015-P01, TC-API03-015-P02, TC-API03-015-P03, TC-API03-015-S01 | no production code yet: placeholders only |
| 2 | `ST-API03-015-IN-04` | `TC-API03-015-P01`, `TC-API03-015-E01`, `TC-API03-015-P02`, `TC-API03-015-E02` | add set liveness-attacks |
| 3 | `ST-API03-015-IN-02` | `TC-API03-015-P01`, `TC-API03-015-E01`, `TC-API03-015-P02`, `TC-API03-015-E02` | TestApcerBpcer.test_burst_single_infrared_reported_separately |
| 4 | `ST-API03-015-IN-03` | `TC-API03-015-P03`, `TC-API03-015-E03` | TestSinglePhotoTime.test_about_32_ms_on_reference_cpu |

## 5. The sub-tasks

### ST-API03-015-IN-01 Security test: challenge replay

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_challenge_replay.py` (New) |
| Classes and methods | TestChallengeReplay.test_second_use_refused; TestChallengeReplay.test_two_calls_one_wins; TestChallengeReplay.test_other_tenant_refused; TestChallengeReplay.test_expired_refused |
| What to do | Write `TestChallengeReplay`: `test_second_use_refused`, `test_two_calls_one_wins`, `test_other_tenant_refused`, `test_expired_refused` (the clock is moved past 45 seconds). |
| Depends on | `ST-API03-006-BE-04`; `ST-API03-006-BE-06` |
| Test first | Write first, from the criteria, as failing placeholders: `TC-API03-015-C01`, `TC-API03-015-C02`, `TC-API03-015-E01`, `TC-API03-015-E02`, `TC-API03-015-E03`, `TC-API03-015-P01`, `TC-API03-015-P02`, `TC-API03-015-P03`, `TC-API03-015-S01`. Files: P and E cases in `backend/tests/accuracy/test_apcer_bpcer.py` (ST-API03-015-IN-02), `backend/tests/api/test_liveness_single_photo_time.py` (ST-API03-015-IN-03) and the data set of ST-API03-015-IN-04; S01 in `backend/tests/security/test_challenge_replay.py` (ST-API03-015-IN-01); C cases in `backend/tests/api/test_liveness_contract.py` (ST-API03-001-BE-09). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table (no steps table for this method) |
| OWASP | A04, A01 · AC-SEC-API-03-14 · the replay test proves one winner, expiry after 45 seconds and refusal for another tenant (the control itself is built by ST-API03-006-BE-04 and ST-API03-006-BE-06) |
| Done when | every test case of the story is real and passes, and the results are saved under `test-results/` (security cases under `test-results/security/`); the security test S01 of AC-SEC-API-03-14 passes, and `@owasp A04, A01 AC-SEC-API-03-14` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Date rule: the expiry test moves the clock across 45 seconds and runs once with the clock at 23:00 local time. Late call: a second call that arrives after the first consumed the challenge is refused. Others: not applicable. |

### ST-API03-015-IN-02 APCER and BPCER run by tier

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/accuracy/test_apcer_bpcer.py` (New) |
| Classes and methods | TestApcerBpcer.test_burst_single_infrared_reported_separately |
| What to do | Write `TestApcerBpcer.test_burst_single_infrared_reported_separately`: send the labelled sets of the data set `liveness-attacks` and report the spoof acceptance rate (APCER) and the wrong refusal rate (BPCER) for each tier separately. Targets: APCER below 2 to 5 percent on the burst and BPCER below 2 percent, to be validated on ABC's pictures (Annex E E.5). The calibration run is not build work. |
| Depends on | `ST-API03-015-IN-04`; `ST-API03-002-BE-07` |
| Test first | `TC-API03-015-P01`, `TC-API03-015-E01`, `TC-API03-015-P02`, `TC-API03-015-E02` (AC-US-API03-015-01, AC-US-API03-015-02). This card is a test file: write the test methods named in Classes and methods first, from the criteria. Test-pack card: `ST-API03-015-IN-01`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table (no steps table for this method) |
| Done when | the cases TC-API03-015-P01, TC-API03-015-E01, TC-API03-015-P02, TC-API03-015-E02 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-015-IN-03 Single-photo timing test

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_liveness_single_photo_time.py` (New) |
| Classes and methods | TestSinglePhotoTime.test_about_32_ms_on_reference_cpu |
| What to do | Write `TestSinglePhotoTime.test_about_32_ms_on_reference_cpu`: time a single-photo call on the reference CPU server. 32 ms is a POC figure, to be validated on ABC's site. |
| Depends on | `ST-API03-004-BE-01`; `ST-API03-001-BE-03` |
| Test first | `TC-API03-015-P03`, `TC-API03-015-E03` (AC-US-API03-015-03). This card is a test file: write the test methods named in Classes and methods first, from the criteria. Test-pack card: `ST-API03-015-IN-01`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table (no steps table for this method) |
| Done when | the cases TC-API03-015-P03, TC-API03-015-E03 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-015-IN-04 Data set liveness-attacks

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/data/datasets.json` (Extend - exists; also extended by EPIC-API-01 and EPIC-API-02) |
| Classes and methods | add set liveness-attacks (printed photo, phone screen, frozen frame, genuine; made-up people) |
| What to do | Extend `tests/data/datasets.json` (also extended by EPIC-API-01 and EPIC-API-02) with the set `liveness-attacks`: printed photo, phone screen, frozen frame and genuine, all made-up people. No real person's photo is committed. |
| Depends on | nothing in this story (platform stand-ins only) |
| Test first | `TC-API03-015-P01`, `TC-API03-015-E01`, `TC-API03-015-P02`, `TC-API03-015-E02` (AC-US-API03-015-01, AC-US-API03-015-02). This card is a test file: write the test methods named in Classes and methods first, from the criteria. Test-pack card: `ST-API03-015-IN-01`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table (no steps table for this method) |
| Done when | the cases TC-API03-015-P01, TC-API03-015-E01, TC-API03-015-P02, TC-API03-015-E02 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-API03-015-IN-01` | AC-US-API03-015-04 | TC-API03-015-S01 | backend/tests/security/test_challenge_replay.py | LLD 6.7 |
| `ST-API03-015-IN-02` | AC-US-API03-015-01, AC-US-API03-015-02 | TC-API03-015-P01, TC-API03-015-E01, TC-API03-015-P02, TC-API03-015-E02 | backend/tests/accuracy/test_apcer_bpcer.py | LLD 6.7 |
| `ST-API03-015-IN-03` | AC-US-API03-015-03 | TC-API03-015-P03, TC-API03-015-E03 | backend/tests/api/test_liveness_single_photo_time.py | LLD 6.7 |
| `ST-API03-015-IN-04` | AC-US-API03-015-01, AC-US-API03-015-02 | TC-API03-015-P01, TC-API03-015-E01, TC-API03-015-P02, TC-API03-015-E02 | backend/tests/data/datasets.json | LLD 6.7 |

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
| 1 | The APCER and BPCER runs and the single-photo timing are the first use of the letter F in this epic. | {blue}Keep the file names of the LLD; name the cases with the letters P and E until the F suite exists.{/blue} | - |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First sub-task document from LLD v0.1 (pass 1, no pseudo-code yet) and the decision register v0.1. |
