# Sub-tasks US-API04-006 Terminal that cannot run the waiting rule still gets the full gate

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: this story has no screen.

## 1. Purpose and status

As an Integrator developer I want a terminal that cannot show a guide or run the waiting rule to send checks straight away and still get the full gate, so that ABC's device is not a blocker.

This document breaks the story into sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are never changed here. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API04-006 Terminal that cannot run the waiting rule still gets the full gate |
| Epic | EPIC-API-04 Presence gate - user stories |
| Story type | INT (integration or test) |
| Built from | LLD-EPIC-API-04-presence-gate-v0.1.md (sections 6, 7a, 8, 10); stories.json v0.1; epic.json v0.1; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01..DR-22; the register wins where it differs) |
| Contracts | owns: none; uses: C-API04-01, C-API04-02 |
| Sub-tasks | 2 (`ST-API04-006-IN-01` to `ST-API04-006-IN-02`) |
| Test cases | 4 (C, E, P) |
| Test-pack card | `ST-API04-006-IN-02` closes the story's tests |
| Version | v0.1, 5 Dec 2026, draft (pass 1: pseudo-code does not exist yet; it comes in pass 2 of the LLD) |

## 2. Acceptance criteria and tests

Test case id form: `TC-API04-006-<letter><nn>`. Letters: J unit test (pytest, beside the code), P API test (pytest with httpx), E journey (pytest with httpx, DR-19: no Playwright in an API-only epic), C contract test, S security test. Security criteria are counted apart: S01, S02, ... The J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API04-006-01 | AC-API-04-17 | {blue}the check applies the full gate and refuses with the same codes, so the gate does not depend on the guide.{/blue} | `TC-API04-006-P01` API (pytest + httpx); `TC-API04-006-E01` journey (pytest + httpx, DR-19) | `ST-API04-006-IN-01`, `ST-API04-006-IN-02` |
| Contract of the story | C-API04-01, C-API04-02 | Reply and errors match the OpenAPI file | `TC-API04-006-C01` contract (pytest) | `ST-API04-006-IN-02` |
| Contract of the story | C-API04-01, C-API04-02 | Reply and errors match the OpenAPI file | `TC-API04-006-C02` contract (pytest) | `ST-API04-006-IN-02` |

Each security criterion is tested by one S case and is made true by the cards that carry an OWASP row.

## 3. What must exist first

The LLD reserves no foundation id with story number 000 for this epic. The thin foundation of slice 6.0 is reserved under story numbers (see the LLD file tables); the cards of this story need the items below. Platform classes are reused, never rebuilt.

| Needed | From | Why this story needs it |
|---|---|---|
| `ST-API04-001-BE-13` PresenceGateService: assess and evaluate | this epic, slice 6.1 (story US-API04-001) | Built first so the cards below can call it and the tests can run |
| `ST-API04-002-BE-05` GateStepService: run and record the refusal | this epic, slice 6.2 (story US-API04-002) | Built first so the cards below can call it and the tests can run |
| `ST-API04-005-BE-01` Inspect-frame route | this epic, slice 6.5 (story US-API04-005) | Built first so the cards below can call it and the tests can run |
| Reuse terminal simulator (EPIC-API-05) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |

## 4. Work order (test first)

Step 1 writes every test case of the story as a failing placeholder from the criteria (the test-pack card). Every later card starts by making its own tests real, then writes the code. The test-pack card is closed last, when all cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-API04-006-IN-02` | all test cases of the story: TC-API04-006-C01, TC-API04-006-C02, TC-API04-006-E01, TC-API04-006-P01 | no production code yet: placeholders only |
| 2 | `ST-API04-006-IN-01` | `TC-API04-006-P01`, `TC-API04-006-E01` | test file |

## 5. The sub-tasks

### ST-API04-006-IN-01 API test: checks without the guide

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_gate_terminal_fallback.py` (New) |
| Classes and methods | test file |
| What to do | Write `test_gate_terminal_fallback`: a simulator sends checks without calling inspect-frame (AC-API-04-17). A terminal that cannot run the waiting rule or show a guide still gets the full gate.<br>Steps (from the LLD, plain words):<br>**test_gate_terminal_fallback**<br>1. Prepare a simulator that sends checks without calling inspect-frame (AC-API-04-17).<br>2. Send a frame with a face too small and one off centre; expect the codes and hints.<br>3. Send a good frame; expect the check to go on to the live-person step. |
| Depends on | `ST-API04-002-BE-05`; `ST-API04-001-BE-13` |
| Test first | `TC-API04-006-P01`, `TC-API04-006-E01` (SC-API04-006-01). This card is a test file: write the test methods named in Classes and methods first, from the criteria. Test-pack card: `ST-API04-006-IN-02`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6, table "Steps of the non-trivial methods" |
| Done when | the cases TC-API04-006-P01, TC-API04-006-E01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-006-IN-02 Journey: terminal guide with the simulator

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/e2e/test_gate_terminal_guide.py` (New) |
| Classes and methods | test file (uses the terminal simulator of EPIC-API-05) |
| What to do | Write the journey test with the terminal simulator of EPIC-API-05: the person is guided by inspect-frame, then the check runs; and the same journey without any guide call. The waiting rule is the terminal's (FR-022.2); the server keeps no dwell service (open point 1).<br>**Register DR-19:** API-only epics use pytest journeys with httpx in `backend/tests/e2e`; the letter E is kept; no Playwright. |
| Depends on | `ST-API04-006-IN-01`; `ST-API04-005-BE-01`; Reuse terminal simulator (EPIC-API-05) |
| Test first | Write first, from the criteria, as failing placeholders: `TC-API04-006-C01`, `TC-API04-006-C02`, `TC-API04-006-E01`, `TC-API04-006-P01`. Files: P cases in `backend/tests/api/test_gate_terminal_fallback.py` (ST-API04-006-IN-01); E case in `backend/tests/e2e/test_gate_terminal_guide.py` (ST-API04-006-IN-02, pytest with httpx, DR-19); C case: the reply and errors compared with the OpenAPI file, written in the P file of the story. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this method) |
| Done when | every test case of the story is real and passes, and the results are saved under `test-results/` (security cases under `test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-API04-006-IN-01` | SC-API04-006-01 | TC-API04-006-P01, TC-API04-006-E01 | backend/tests/api/test_gate_terminal_fallback.py | LLD 6.6 |
| `ST-API04-006-IN-02` | SC-API04-006-01, contract of the story | TC-API04-006-P01, TC-API04-006-E01, TC-API04-006-C01, TC-API04-006-C02 | backend/tests/e2e/test_gate_terminal_guide.py | LLD 6.6 |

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
| 1 | {blue}Register DR-19{/blue} on `ST-API04-006-IN-02`: the register says: API-only epics use pytest journeys with httpx in `backend/tests/e2e`; the letter E is kept; no Playwright. LLD says: section 10 says Playwright for E and C. | {blue}Follow the register; the LLD is corrected in v0.2.{/blue} | - |
| 2 | Terminal capability for the guide and waiting rule (Q-002). | {blue}Keep the fallback; ask ABC for the terminal make and model.{/blue} | - |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First sub-task document from LLD v0.1 (pass 1, no pseudo-code yet) and the decision register v0.1. |
