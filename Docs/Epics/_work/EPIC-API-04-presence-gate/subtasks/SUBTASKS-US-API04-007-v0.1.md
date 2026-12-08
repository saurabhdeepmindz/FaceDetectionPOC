# Sub-tasks US-API04-007 Gate test pack and calibration run on ABC's pictures

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: this story has no screen.

## 1. Purpose and status

As a Security reviewer and the project test lead I want one test pack that runs every gate rule and code with edge pictures and later with ABC's pictures, so that the default limits are proved or changed before go-live.

This document breaks the story into sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are never changed here. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API04-007 Gate test pack and calibration run on ABC's pictures |
| Epic | EPIC-API-04 Presence gate - user stories |
| Story type | INT (integration or test) |
| Built from | LLD-EPIC-API-04-presence-gate-v0.1.md (sections 6, 7a, 8, 10); stories.json v0.1; epic.json v0.1; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01..DR-22; the register wins where it differs) |
| Contracts | owns: none; uses: C-API04-01, C-API04-02, C-API04-03, C-API04-04, C-API04-05 |
| Sub-tasks | 9 (`ST-API04-007-IN-01` to `ST-API04-007-IN-09`) |
| Test cases | 15 (C, E, P) |
| Test-pack card | `ST-API04-007-IN-02` closes the story's tests |
| Version | v0.1, 5 Dec 2026, draft (pass 1: pseudo-code does not exist yet; it comes in pass 2 of the LLD) |

## 2. Acceptance criteria and tests

Test case id form: `TC-API04-007-<letter><nn>`. Letters: J unit test (pytest, beside the code), P API test (pytest with httpx), E journey (pytest with httpx, DR-19: no Playwright in an API-only epic), C contract test, S security test. Security criteria are counted apart: S01, S02, ... The J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API04-007-01 | AC-API-04-01 | the reply is refused with `ROAMING_TOO_FAR` and the hint 'step closer'; no match is attempted and no template is read. | `TC-API04-007-P01` API (pytest + httpx); `TC-API04-007-E01` journey (pytest + httpx, DR-19) | `ST-API04-007-IN-01`, `ST-API04-007-IN-02`, `ST-API04-007-IN-03`, `ST-API04-007-IN-04`, `ST-API04-007-IN-05`, `ST-API04-007-IN-06`, `ST-API04-007-IN-07`, `ST-API04-007-IN-08`, `ST-API04-007-IN-09` |
| SC-API04-007-02 | AC-API-04-02 | the check runs for the largest face only; the smaller faces are ignored and their number is returned as `background_faces_ignored`. | `TC-API04-007-P02` API (pytest + httpx); `TC-API04-007-E02` journey (pytest + httpx, DR-19) | `ST-API04-007-IN-02`, `ST-API04-007-IN-03`, `ST-API04-007-IN-04`, `ST-API04-007-IN-09` |
| SC-API04-007-03 | AC-API-04-03 | the reply is refused with `MULTIPLE_FOREGROUND_FACES` and the hint 'approach one at a time'. | `TC-API04-007-P03` API (pytest + httpx); `TC-API04-007-E03` journey (pytest + httpx, DR-19) | `ST-API04-007-IN-02`, `ST-API04-007-IN-03`, `ST-API04-007-IN-04`, `ST-API04-007-IN-09` |
| SC-API04-007-04 | AC-API-04-04 | the reply is refused with `FACE_OFF_CENTER`. | `TC-API04-007-P04` API (pytest + httpx); `TC-API04-007-E04` journey (pytest + httpx, DR-19) | `ST-API04-007-IN-02`, `ST-API04-007-IN-03`, `ST-API04-007-IN-04`, `ST-API04-007-IN-09` |
| SC-API04-007-05 | AC-API-04-05 | the reply is refused with the head-pose code (`HEAD_TURNED_AWAY`, `HEAD_TILTED_AWAY` or `HEAD_TILTED_ROLL`) and the hint 'look at the camera'. | `TC-API04-007-P05` API (pytest + httpx); `TC-API04-007-E05` journey (pytest + httpx, DR-19) | `ST-API04-007-IN-02`, `ST-API04-007-IN-03`, `ST-API04-007-IN-04`, `ST-API04-007-IN-09` |
| Contract of the story | C-API04-01, C-API04-02, C-API04-03, C-API04-04, C-API04-05 | Reply and errors match the OpenAPI file | `TC-API04-007-C01` contract (pytest) | `ST-API04-007-IN-02` |
| Contract of the story | C-API04-01, C-API04-02, C-API04-03, C-API04-04, C-API04-05 | Reply and errors match the OpenAPI file | `TC-API04-007-C02` contract (pytest) | `ST-API04-007-IN-02` |
| Contract of the story | C-API04-01, C-API04-02, C-API04-03, C-API04-04, C-API04-05 | Reply and errors match the OpenAPI file | `TC-API04-007-C03` contract (pytest) | `ST-API04-007-IN-02` |
| Contract of the story | C-API04-01, C-API04-02, C-API04-03, C-API04-04, C-API04-05 | Reply and errors match the OpenAPI file | `TC-API04-007-C04` contract (pytest) | `ST-API04-007-IN-02` |
| Contract of the story | C-API04-01, C-API04-02, C-API04-03, C-API04-04, C-API04-05 | Reply and errors match the OpenAPI file | `TC-API04-007-C05` contract (pytest) | `ST-API04-007-IN-02` |

Each security criterion is tested by one S case and is made true by the cards that carry an OWASP row.

## 3. What must exist first

The LLD reserves no foundation id with story number 000 for this epic. The thin foundation of slice 6.0 is reserved under story numbers (see the LLD file tables); the cards of this story need the items below. Platform classes are reused, never rebuilt.

| Needed | From | Why this story needs it |
|---|---|---|
| `ST-API04-001-BE-12` GateRulesPolicy: one method per rule | this epic, slice 6.1 (story US-API04-001) | Built first so the cards below can call it and the tests can run |
| `ST-API04-001-BE-13` PresenceGateService: assess and evaluate | this epic, slice 6.1 (story US-API04-001) | Built first so the cards below can call it and the tests can run |
| `ST-API04-002-BE-05` GateStepService: run and record the refusal | this epic, slice 6.2 (story US-API04-002) | Built first so the cards below can call it and the tests can run |
| `ST-API04-003-BE-02` PresenceLimitsPolicy: standard and resolve | this epic, slice 6.3 (story US-API04-003) | Built first so the cards below can call it and the tests can run |
| `ST-API04-004-BE-01` PresenceRangesPolicy: ranges, validate, diff | this epic, slice 6.4 (story US-API04-004) | Built first so the cards below can call it and the tests can run |
| `ST-API04-004-IN-01` Route fake for gate-limit saves (tests only) | this epic, slice 6.4 (story US-API04-004) | Built first so the cards below can call it and the tests can run |
| `ST-API04-005-BE-01` Inspect-frame route | this epic, slice 6.5 (story US-API04-005) | Built first so the cards below can call it and the tests can run |

## 4. Work order (test first)

Step 1 writes every test case of the story as a failing placeholder from the criteria (the test-pack card). Every later card starts by making its own tests real, then writes the code. The test-pack card is closed last, when all cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-API04-007-IN-02` | all test cases of the story: TC-API04-007-C01, TC-API04-007-C02, TC-API04-007-C03, TC-API04-007-C04, TC-API04-007-C05, TC-API04-007-E01, TC-API04-007-E02, TC-API04-007-E03, TC-API04-007-E04, TC-API04-007-E05, TC-API04-007-P01, TC-API04-007-P02, TC-API04-007-P03, TC-API04-007-P04, TC-API04-007-P05 | no production code yet: placeholders only |
| 2 | `ST-API04-007-IN-01` | `TC-API04-007-P01`, `TC-API04-007-E01` | test file |
| 3 | `ST-API04-007-IN-03` | `TC-API04-007-P01`, `TC-API04-007-E01`, `TC-API04-007-P02`, `TC-API04-007-E02`, `TC-API04-007-P03`, `TC-API04-007-E03`, `TC-API04-007-P04`, `TC-API04-007-E04`, `TC-API04-007-P05`, `TC-API04-007-E05` | test file |
| 4 | `ST-API04-007-IN-04` | `TC-API04-007-P01`, `TC-API04-007-E01`, `TC-API04-007-P02`, `TC-API04-007-E02`, `TC-API04-007-P03`, `TC-API04-007-E03`, `TC-API04-007-P04`, `TC-API04-007-E04`, `TC-API04-007-P05`, `TC-API04-007-E05` | test file |
| 5 | `ST-API04-007-IN-05` | `TC-API04-007-P01`, `TC-API04-007-E01` | test file |
| 6 | `ST-API04-007-IN-06` | `TC-API04-007-P01`, `TC-API04-007-E01` | test file |
| 7 | `ST-API04-007-IN-07` | `TC-API04-007-P01`, `TC-API04-007-E01` | test file |
| 8 | `ST-API04-007-IN-08` | `TC-API04-007-P01`, `TC-API04-007-E01` | test file |
| 9 | `ST-API04-007-IN-09` | `TC-API04-007-P01`, `TC-API04-007-E01`, `TC-API04-007-P02`, `TC-API04-007-E02`, `TC-API04-007-P03`, `TC-API04-007-E03`, `TC-API04-007-P04`, `TC-API04-007-E04`, `TC-API04-007-P05`, `TC-API04-007-E05` | test file; reads ABC pictures when supplied |

## 5. The sub-tasks

### ST-API04-007-IN-01 API tests of inspect-frame

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_inspect_frame.py` (New) |
| Classes and methods | test file |
| What to do | Write the API tests of inspect-frame: ready and refusal replies, `mode` enroll (20 %), nothing logged or counted, the same reply for the same frame, and no check produced by inspect-frame calls alone. |
| Depends on | `ST-API04-005-BE-01` |
| Test first | `TC-API04-007-P01`, `TC-API04-007-E01` (SC-API04-007-01). This card is a test file: write the test methods named in Classes and methods first, from the criteria. Test-pack card: `ST-API04-007-IN-02`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this method) |
| Done when | the cases TC-API04-007-P01, TC-API04-007-E01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-007-IN-02 API tests of the gate inside every check (fake pipeline)

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/api/test_gate_in_checks.py` (New) |
| Classes and methods | test file (fake pipeline) |
| What to do | Write the tests of the gate inside every check with a fake pipeline: refusal replies (422 with code, hint and figures), the pass that goes on to the live-person step, and the journey cases E01 to E05.<br>**Register DR-19:** E cases are pytest journeys with httpx in `backend/tests/e2e`, not Playwright. |
| Depends on | `ST-API04-002-BE-05`; `ST-API04-001-BE-13` |
| Test first | Write first, from the criteria, as failing placeholders: `TC-API04-007-C01`, `TC-API04-007-C02`, `TC-API04-007-C03`, `TC-API04-007-C04`, `TC-API04-007-C05`, `TC-API04-007-E01`, `TC-API04-007-E02`, `TC-API04-007-E03`, `TC-API04-007-E04`, `TC-API04-007-E05`, `TC-API04-007-P01`, `TC-API04-007-P02`, `TC-API04-007-P03`, `TC-API04-007-P04`, `TC-API04-007-P05`. Files: P cases in `backend/tests/api/test_inspect_frame.py` (ST-API04-007-IN-01), `backend/tests/api/test_gate_in_checks.py` (ST-API04-007-IN-02) and the unit files of ST-API04-007-IN-03 to IN-07; E cases {blue}in a new file `backend/tests/e2e/test_gate_rules_journey.py` (Suggested; the LLD reserves no E file for this story, pytest with httpx, DR-19){/blue}; S files `backend/tests/security/test_gate_security.py` (ST-API04-007-IN-08); calibration in `backend/tests/accuracy/test_gate_calibration.py` (ST-API04-007-IN-09); C case: the reply and errors compared with the OpenAPI file, written in the P file of the story. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this method) |
| Done when | every test case of the story is real and passes, and the results are saved under `test-results/` (security cases under `test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-007-IN-03 Unit tests of PresenceGateService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/presence_gate/services/test_presence_gate_service.py` (New) |
| Classes and methods | test file |
| What to do | Write the unit tests of `assess` and `evaluate`: no face, the four rules in order, first rule wins, background faces ignored. |
| Depends on | `ST-API04-001-BE-13` |
| Test first | `TC-API04-007-P01`, `TC-API04-007-E01`, `TC-API04-007-P02`, `TC-API04-007-E02`, `TC-API04-007-P03`, `TC-API04-007-E03`, `TC-API04-007-P04`, `TC-API04-007-E04`, `TC-API04-007-P05`, `TC-API04-007-E05` (SC-API04-007-01, SC-API04-007-02, SC-API04-007-03, SC-API04-007-04, SC-API04-007-05). This card is a test file: write the test methods named in Classes and methods first, from the criteria. Test-pack card: `ST-API04-007-IN-02`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this method) |
| Done when | the cases TC-API04-007-P01, TC-API04-007-E01, TC-API04-007-P02, TC-API04-007-E02, TC-API04-007-P03, TC-API04-007-E03, TC-API04-007-P04, TC-API04-007-E04, TC-API04-007-P05, TC-API04-007-E05 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-007-IN-04 Unit tests of GateRulesPolicy

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/presence_gate/policies/test_gate_rules_policy.py` (New) |
| Classes and methods | test file |
| What to do | Write the unit tests of the four rule methods with edge values (at the limit and just beyond). |
| Depends on | `ST-API04-001-BE-12` |
| Test first | `TC-API04-007-P01`, `TC-API04-007-E01`, `TC-API04-007-P02`, `TC-API04-007-E02`, `TC-API04-007-P03`, `TC-API04-007-E03`, `TC-API04-007-P04`, `TC-API04-007-E04`, `TC-API04-007-P05`, `TC-API04-007-E05` (SC-API04-007-01, SC-API04-007-02, SC-API04-007-03, SC-API04-007-04, SC-API04-007-05). This card is a test file: write the test methods named in Classes and methods first, from the criteria. Test-pack card: `ST-API04-007-IN-02`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this method) |
| Done when | the cases TC-API04-007-P01, TC-API04-007-E01, TC-API04-007-P02, TC-API04-007-E02, TC-API04-007-P03, TC-API04-007-E03, TC-API04-007-P04, TC-API04-007-E04, TC-API04-007-P05, TC-API04-007-E05 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-007-IN-05 Unit tests of PresenceLimitsPolicy

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/presence_gate/policies/test_presence_limits_policy.py` (New) |
| Classes and methods | test file |
| What to do | Write the unit tests of `standard` and `resolve`: standard values, an override of one group, the enrol minimum of 20 %. |
| Depends on | `ST-API04-003-BE-02` |
| Test first | `TC-API04-007-P01`, `TC-API04-007-E01` (SC-API04-007-01). This card is a test file: write the test methods named in Classes and methods first, from the criteria. Test-pack card: `ST-API04-007-IN-02`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this method) |
| Done when | the cases TC-API04-007-P01, TC-API04-007-E01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-007-IN-06 Unit tests of PresenceRangesPolicy

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/presence_gate/policies/test_presence_ranges_policy.py` (New) |
| Classes and methods | test file |
| What to do | Write the unit tests of `ranges`, `validate` and `diff`: a value outside the range names the field; face height 0 % is refused. |
| Depends on | `ST-API04-004-BE-01` |
| Test first | `TC-API04-007-P01`, `TC-API04-007-E01` (SC-API04-007-01). This card is a test file: write the test methods named in Classes and methods first, from the criteria. Test-pack card: `ST-API04-007-IN-02`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this method) |
| Done when | the cases TC-API04-007-P01, TC-API04-007-E01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-007-IN-07 Unit tests of GateStepService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/pipeline/services/test_gate_step_service.py` (New) |
| Classes and methods | test file |
| What to do | Write the unit tests of `run` and `record_refusal` with a recording fake of the log writer: refusal row, model failure is 503, pass goes on. |
| Depends on | `ST-API04-002-BE-05` |
| Test first | `TC-API04-007-P01`, `TC-API04-007-E01` (SC-API04-007-01). This card is a test file: write the test methods named in Classes and methods first, from the criteria. Test-pack card: `ST-API04-007-IN-02`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this method) |
| Done when | the cases TC-API04-007-P01, TC-API04-007-E01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-007-IN-08 Security tests of the gate

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/security/test_gate_security.py` (New) |
| Classes and methods | test file (S tests of the 11 criteria) |
| What to do | Write the S tests of the 11 security criteria of the epic (AC-SEC-API-04-01 to -11): key, tenant, role, input, rate, reply content, fail closed, audit, range. |
| Depends on | `ST-API04-005-BE-01`; `ST-API04-004-IN-01`; `ST-API04-002-BE-05` |
| Test first | `TC-API04-007-P01`, `TC-API04-007-E01` (SC-API04-007-01). This card is a test file: write the test methods named in Classes and methods first, from the criteria. Test-pack card: `ST-API04-007-IN-02`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this method) |
| Done when | the cases TC-API04-007-P01, TC-API04-007-E01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-007-IN-09 Gate calibration run on ABC's pictures

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/accuracy/test_gate_calibration.py` (New) |
| Classes and methods | test file; reads ABC pictures when supplied (`tests/data/datasets.json` exists) |
| What to do | Write `test_gate_calibration`: run the gate suite on ABC's pictures when supplied and record the result per rule. The speed target (about 15 ms) is accepted in EPIC-API-09.<br>Steps (from the LLD, plain words):<br>**test_gate_calibration**<br>1. Collect ABC's pictures (TBD-Future: ABC test pictures).<br>2. Run the gate suite; compare against the limits.<br>3. Record the result per rule in the test-results folder. Acceptance of speed (about 15 ms) belongs to EPIC-API-09. |
| Depends on | `ST-API04-001-BE-13` |
| Test first | `TC-API04-007-P01`, `TC-API04-007-E01`, `TC-API04-007-P02`, `TC-API04-007-E02`, `TC-API04-007-P03`, `TC-API04-007-E03`, `TC-API04-007-P04`, `TC-API04-007-E04`, `TC-API04-007-P05`, `TC-API04-007-E05` (SC-API04-007-01, SC-API04-007-02, SC-API04-007-03, SC-API04-007-04, SC-API04-007-05). This card is a test file: write the test methods named in Classes and methods first, from the criteria. Test-pack card: `ST-API04-007-IN-02`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6, table "Steps of the non-trivial methods" |
| Done when | the cases TC-API04-007-P01, TC-API04-007-E01, TC-API04-007-P02, TC-API04-007-E02, TC-API04-007-P03, TC-API04-007-E03, TC-API04-007-P04, TC-API04-007-E04, TC-API04-007-P05, TC-API04-007-E05 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-API04-007-IN-01` | SC-API04-007-01 | TC-API04-007-P01, TC-API04-007-E01 | backend/tests/api/test_inspect_frame.py | LLD 6.6 |
| `ST-API04-007-IN-02` | SC-API04-007-01, SC-API04-007-02, SC-API04-007-03, SC-API04-007-04, SC-API04-007-05, contract of the story | TC-API04-007-P01, TC-API04-007-E01, TC-API04-007-P02, TC-API04-007-E02, TC-API04-007-P03, TC-API04-007-E03, TC-API04-007-P04, TC-API04-007-E04, TC-API04-007-P05, TC-API04-007-E05, TC-API04-007-C01, TC-API04-007-C02, TC-API04-007-C03, TC-API04-007-C04, TC-API04-007-C05 | backend/tests/api/test_gate_in_checks.py | LLD 6.6 |
| `ST-API04-007-IN-03` | SC-API04-007-01, SC-API04-007-02, SC-API04-007-03, SC-API04-007-04, SC-API04-007-05 | TC-API04-007-P01, TC-API04-007-E01, TC-API04-007-P02, TC-API04-007-E02, TC-API04-007-P03, TC-API04-007-E03, TC-API04-007-P04, TC-API04-007-E04, TC-API04-007-P05, TC-API04-007-E05 | backend/libs/presence_gate/services/test_presence_gate_service.py | LLD 6.6 |
| `ST-API04-007-IN-04` | SC-API04-007-01, SC-API04-007-02, SC-API04-007-03, SC-API04-007-04, SC-API04-007-05 | TC-API04-007-P01, TC-API04-007-E01, TC-API04-007-P02, TC-API04-007-E02, TC-API04-007-P03, TC-API04-007-E03, TC-API04-007-P04, TC-API04-007-E04, TC-API04-007-P05, TC-API04-007-E05 | backend/libs/presence_gate/policies/test_gate_rules_policy.py | LLD 6.6 |
| `ST-API04-007-IN-05` | SC-API04-007-01 | TC-API04-007-P01, TC-API04-007-E01 | backend/libs/presence_gate/policies/test_presence_limits_policy.py | LLD 6.6 |
| `ST-API04-007-IN-06` | SC-API04-007-01 | TC-API04-007-P01, TC-API04-007-E01 | backend/libs/presence_gate/policies/test_presence_ranges_policy.py | LLD 6.6 |
| `ST-API04-007-IN-07` | SC-API04-007-01 | TC-API04-007-P01, TC-API04-007-E01 | backend/libs/pipeline/services/test_gate_step_service.py | LLD 6.6 |
| `ST-API04-007-IN-08` | SC-API04-007-01 | TC-API04-007-P01, TC-API04-007-E01 | backend/tests/security/test_gate_security.py | LLD 6.6 |
| `ST-API04-007-IN-09` | SC-API04-007-01, SC-API04-007-02, SC-API04-007-03, SC-API04-007-04, SC-API04-007-05 | TC-API04-007-P01, TC-API04-007-E01, TC-API04-007-P02, TC-API04-007-E02, TC-API04-007-P03, TC-API04-007-E03, TC-API04-007-P04, TC-API04-007-E04, TC-API04-007-P05, TC-API04-007-E05 | backend/tests/accuracy/test_gate_calibration.py | LLD 6.6 |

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
| 1 | {blue}Register DR-19{/blue} on `ST-API04-007-IN-02`: the register says: E cases are pytest journeys with httpx in `backend/tests/e2e`, not Playwright. LLD says: section 10 says Playwright for E and C. | {blue}Follow the register; the LLD is corrected in v0.2.{/blue} | - |
| 2 | Calibration needs ABC's pictures (HLD 15.3, OI-005). | {blue}Use synthetic pictures from `tests/data/datasets.json` until ABC supplies them.{/blue} | - |
| 3 | The LLD reserves no E file for this story. | {blue}Suggested `backend/tests/e2e/test_gate_rules_journey.py`.{/blue} | - |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First sub-task document from LLD v0.1 (pass 1, no pseudo-code yet) and the decision register v0.1. |
