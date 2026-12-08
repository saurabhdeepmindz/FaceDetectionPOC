# Sub-tasks US-API04-002 Gate refusal reply, hand-on to the live-person step, fail closed and audit row

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: this story has no screen.

## 1. Purpose and status

As an Integrator developer I want every gate refusal to use the standard reply with a fixed code and a hint, and a failing model to refuse the check, so that the terminal can tell the person what to do and the gate can never pass by default.

This document breaks the story into sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are never changed here. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API04-002 Gate refusal reply, hand-on to the live-person step, fail closed and audit row |
| Epic | EPIC-API-04 Presence gate - user stories |
| Story type | BE (back end) |
| Built from | LLD-EPIC-API-04-presence-gate-v0.1.md (sections 6, 7a, 8, 10); stories.json v0.1; epic.json v0.1; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01..DR-22; the register wins where it differs) |
| Contracts | owns: C-API04-02; uses: none |
| Sub-tasks | 5 (`ST-API04-002-BE-01` to `ST-API04-002-BE-05`) |
| Test cases | 7 (C, J, P, S) |
| Test-pack card | `ST-API04-002-BE-05` closes the story's tests |
| Version | v0.1, 5 Dec 2026, draft (pass 1: pseudo-code does not exist yet; it comes in pass 2 of the LLD) |

## 2. Acceptance criteria and tests

Test case id form: `TC-API04-002-<letter><nn>`. Letters: J unit test (pytest, beside the code), P API test (pytest with httpx), E journey (pytest with httpx, DR-19: no Playwright in an API-only epic), C contract test, S security test. Security criteria are counted apart: S01, S02, ... The J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API04-002-01 | AC-API-04-06 | it uses the standard reply shape (`outcome` = rejected, `error.code`, `error.message`, `error.hint`) with HTTP 422 and carries the gate figures in `data`; no stack or internal detail. | `TC-API04-002-J01` unit (pytest); `TC-API04-002-P01` API (pytest + httpx) | `ST-API04-002-BE-01`, `ST-API04-002-BE-02`, `ST-API04-002-BE-03`, `ST-API04-002-BE-04` |
| SC-API04-002-02 | AC-API-04-07 | the check goes on to the live-person step; the gate never decides a match or a spoof itself. | `TC-API04-002-J02` unit (pytest); `TC-API04-002-P02` API (pytest + httpx) | `ST-API04-002-BE-05` |
| SC-API04-002-03 | AC-SEC-API-04-08 | the check is refused with 503 `SERVICE_UNAVAILABLE`; it never passes the gate by default. | `TC-API04-002-S01` security (pytest) | `ST-API04-002-BE-01`, `ST-API04-002-BE-05` |
| SC-API04-002-04 | AC-SEC-API-04-09 | a row exists with the request id, tenant, reason code, gate figures and time, and no image. | `TC-API04-002-S02` security (pytest) | `ST-API04-002-BE-05` |
| Contract of the story | C-API04-02 | Reply and errors match the OpenAPI file | `TC-API04-002-C02` contract (pytest) | `ST-API04-002-BE-05` |

Each security criterion is tested by one S case and is made true by the cards that carry an OWASP row.

## 3. What must exist first

The LLD reserves no foundation id with story number 000 for this epic. The thin foundation of slice 6.0 is reserved under story numbers (see the LLD file tables); the cards of this story need the items below. Platform classes are reused, never rebuilt.

| Needed | From | Why this story needs it |
|---|---|---|
| `ST-API04-001-BE-03` GateFigures and GateResult value classes | this epic, slice 6.1 (story US-API04-001) | Built first so the cards below can call it and the tests can run |
| `ST-API04-001-BE-13` PresenceGateService: assess and evaluate | this epic, slice 6.1 (story US-API04-001) | Built first so the cards below can call it and the tests can run |
| `ST-API04-001-BE-14` FrameAnalysisService: decode, detect, pose | this epic, slice 6.1 (story US-API04-001) | Built first so the cards below can call it and the tests can run |
| `ST-API04-003-BE-05` GateLimitsAdapterService | this epic, slice 6.3 (story US-API04-003) | Built first so the cards below can call it and the tests can run |
| Reuse BaseApiException (EPIC-SEC-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |
| Reuse ReplyEnvelopePresenter (EPIC-API-05) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |
| Reuse CheckLogService (EPIC-TEN-07), LogMaskingService (EPIC-SEC-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |

## 4. Work order (test first)

Step 1 writes every test case of the story as a failing placeholder from the criteria (the test-pack card). Every later card starts by making its own tests real, then writes the code. The test-pack card is closed last, when all cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-API04-002-BE-05` | all test cases of the story: TC-API04-002-C02, TC-API04-002-J01, TC-API04-002-J02, TC-API04-002-P01, TC-API04-002-P02, TC-API04-002-S01, TC-API04-002-S02 | no production code yet: placeholders only |
| 2 | `ST-API04-002-BE-01` | `TC-API04-002-J01`, `TC-API04-002-P01`, `TC-API04-002-S01` | `GateModelUnavailableException` |
| 3 | `ST-API04-002-BE-02` | `TC-API04-002-J01`, `TC-API04-002-P01` | `GateHintPolicy`: `hint_for` |
| 4 | `ST-API04-002-BE-04` | `TC-API04-002-J01`, `TC-API04-002-P01` | `GateFiguresSchema` |
| 5 | `ST-API04-002-BE-03` | `TC-API04-002-J01`, `TC-API04-002-P01` | `GateRefusalPresenter`: `present` |
| 6 | `ST-API04-002-BE-05` | `TC-API04-002-J02`, `TC-API04-002-P02`, `TC-API04-002-S01`, `TC-API04-002-S02`, `TC-API04-002-C02` | `GateStepService`: `run`, `record_refusal` |

## 5. The sub-tasks

### ST-API04-002-BE-01 GateModelUnavailableException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/presence_gate/errors/gate_model_unavailable_exception.py` (New) |
| Classes and methods | `GateModelUnavailableException` |
| What to do | Write `GateModelUnavailableException`: the detector or pose model failed or a model file does not match its checksum. It is answered as 503 SERVICE_UNAVAILABLE and never turned into a pass. It extends the base exception of EPIC-SEC-01. |
| Depends on | Reuse BaseApiException (EPIC-SEC-01) |
| Test first | `TC-API04-002-J01`, `TC-API04-002-P01`, `TC-API04-002-S01` (SC-API04-002-01, SC-API04-002-03). Written in the files named by the test-pack card `ST-API04-002-BE-05` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table (no steps table for this method) |
| Done when | the cases TC-API04-002-J01, TC-API04-002-P01, TC-API04-002-S01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-002-BE-02 GateHintPolicy

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/presence_gate/policies/gate_hint_policy.py` (New) |
| Classes and methods | `GateHintPolicy`: `hint_for` |
| What to do | Write `GateHintPolicy.hint_for`: a short hint text for each gate code (for example: come closer, look at the camera). ABC supplies the final wording (open point 11). |
| Depends on | `ST-API04-001-BE-03` |
| Test first | `TC-API04-002-J01`, `TC-API04-002-P01` (SC-API04-002-01). Written in the files named by the test-pack card `ST-API04-002-BE-05` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table (no steps table for this method) |
| Done when | the cases TC-API04-002-J01, TC-API04-002-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-002-BE-03 GateRefusalPresenter

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/presenters/gate_refusal_presenter.py` (New) |
| Classes and methods | `GateRefusalPresenter`: `present` |
| What to do | Write `GateRefusalPresenter.present`.<br>Steps (from the LLD, plain words):<br>**GateRefusalPresenter.present**<br>1. Take the exception, the request id and the hint from `GateHintPolicy.hint_for`.<br>2. Build the envelope through the `ReplyEnvelopePresenter` of EPIC-API-05: `outcome` rejected, `data` = `GateFiguresSchema`, `error` = code, message, hint, HTTP 422 (503 for a model failure).<br>3. Only the allowed fields are copied; no stack, no internal text. |
| Depends on | `ST-API04-002-BE-02`; `ST-API04-002-BE-04`; `ST-API04-001-BE-03`; Reuse ReplyEnvelopePresenter (EPIC-API-05) |
| Test first | `TC-API04-002-J01`, `TC-API04-002-P01` (SC-API04-002-01). Written in the files named by the test-pack card `ST-API04-002-BE-05` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2, table "Steps of the non-trivial methods" |
| Done when | the cases TC-API04-002-J01, TC-API04-002-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-002-BE-04 GateFiguresSchema

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/schemas/presence_gate/gate_figures_schema.py` (New) |
| Classes and methods | `GateFiguresSchema` |
| What to do | Write `GateFiguresSchema`: the figures of a gate refusal in the reply (height %, centre offset %, yaw, pitch, roll, faces found). The model refuses other fields, so no image or template can be added. |
| Depends on | `ST-API04-001-BE-03` |
| Test first | `TC-API04-002-J01`, `TC-API04-002-P01` (SC-API04-002-01). Written in the files named by the test-pack card `ST-API04-002-BE-05` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table (no steps table for this method) |
| Done when | the cases TC-API04-002-J01, TC-API04-002-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-002-BE-05 GateStepService: run and record the refusal

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/pipeline/services/gate_step_service.py` (New - file in the pipeline lib of EPIC-API-02) |
| Classes and methods | `GateStepService`: `run`, `record_refusal` |
| What to do | Write `GateStepService.run` and `record_refusal`: the one step the pipeline calls. It builds nothing itself; the reply is made by the presenter.<br>Steps (from the LLD, plain words):<br>**GateStepService.run**<br>1. Read the limits with `GateLimitsAdapterService.read` (tenant from the key context).<br>2. Analyse the frame with `FrameAnalysisService.analyse`.<br>3. Evaluate with `PresenceGateService.evaluate`.<br>4. On a gate exception call `record_refusal`, then re-raise it for the standard handler (422).<br>5. Control (fail closed, AC-SEC-API-04-08): a `GateModelUnavailableException` is re-raised as 503 and never turned into a pass.<br>6. On a pass return the `GateResult` to the pipeline, which goes on to the live-person step.<br>**GateStepService.record_refusal**<br>1. Build the row values: request id, tenant, endpoint, reason code, gate figures, time. No image, no template.<br>2. Control (audit, AC-SEC-API-04-09): call `CheckLogService.write` inside the check's transaction.<br>**Register DR-12:** the refused-check row is written through `CheckLogService` into `verification_logs`, whose `gate_figures` (JSON) column is owned by EPIC-TEN-07 (migration 0013 verification_logs, DR-11); this epic adds no migration. |
| Depends on | `ST-API04-001-BE-13`; `ST-API04-001-BE-14`; `ST-API04-002-BE-01`; `ST-API04-002-BE-02`; `ST-API04-002-BE-03`; `ST-API04-003-BE-05`; Reuse CheckLogService (EPIC-TEN-07), LogMaskingService (EPIC-SEC-01) |
| Test first | Write first, from the criteria, as failing placeholders: `TC-API04-002-C02`, `TC-API04-002-J01`, `TC-API04-002-J02`, `TC-API04-002-P01`, `TC-API04-002-P02`, `TC-API04-002-S01`, `TC-API04-002-S02`. Files: J cases in `backend/libs/pipeline/services/test_gate_step_service.py` (ST-API04-007-IN-07); P cases in `backend/tests/api/test_gate_in_checks.py` (ST-API04-007-IN-02); S cases in `backend/tests/security/test_gate_security.py` (ST-API04-007-IN-08), saved under `test-results/security/`; C case: the reply and errors compared with the OpenAPI file, written in the P file of the story. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2, table "Steps of the non-trivial methods" |
| OWASP | A04 · AC-SEC-API-04-08 · Model failure or checksum mismatch refuses the check with 503; never a pass by default<br>A08 · AC-SEC-API-04-08 · Model files are checked against their stored checksum on load; a mismatch fails closed<br>A09 · AC-SEC-API-04-09 · Every refused check writes a row with request id, tenant, code, figures and time; no image |
| Done when | every test case of the story is real and passes, and the results are saved under `test-results/` (security cases under `test-results/security/`); the security test S01 of AC-SEC-API-04-08, S02 of AC-SEC-API-04-09 passes, and `@owasp A04 AC-SEC-API-04-08`; `@owasp A08 AC-SEC-API-04-08`; `@owasp A09 AC-SEC-API-04-09` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Branch table: a gate refusal is 422 with the code and hint; a model failure is 503; a pass goes on. Each has a test (TC-API04-002-P01, TC-API04-002-P02, TC-API04-002-S01). Rollback test: the refused-check row is written in the check's transaction; make the write fail and show the refusal still stands and no partial row remains (TC-API04-002-S02). Others: not applicable. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-API04-002-BE-01` | SC-API04-002-01, SC-API04-002-03 | TC-API04-002-J01, TC-API04-002-P01, TC-API04-002-S01 | backend/libs/presence_gate/errors/gate_model_unavailable_exception.py | LLD 6.2 |
| `ST-API04-002-BE-02` | SC-API04-002-01 | TC-API04-002-J01, TC-API04-002-P01 | backend/libs/presence_gate/policies/gate_hint_policy.py | LLD 6.2 |
| `ST-API04-002-BE-03` | SC-API04-002-01 | TC-API04-002-J01, TC-API04-002-P01 | backend/apps/recognition_api/presenters/gate_refusal_presenter.py | LLD 6.2 |
| `ST-API04-002-BE-04` | SC-API04-002-01 | TC-API04-002-J01, TC-API04-002-P01 | backend/apps/recognition_api/schemas/presence_gate/gate_figures_schema.py | LLD 6.2 |
| `ST-API04-002-BE-05` | SC-API04-002-02, SC-API04-002-03, SC-API04-002-04, contract of the story | TC-API04-002-J02, TC-API04-002-P02, TC-API04-002-S01, TC-API04-002-S02, TC-API04-002-C02 | backend/libs/pipeline/services/gate_step_service.py | LLD 6.2 |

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
| 1 | {blue}Register DR-12{/blue} on `ST-API04-002-BE-05`: the register says: the refused-check row is written through `CheckLogService` into `verification_logs`, whose `gate_figures` (JSON) column is owned by EPIC-TEN-07 (migration 0013 verification_logs, DR-11); this epic adds no migration. LLD says: `gate_figures jsonb not null default '{}'` added in the operations migration of EPIC-TEN-07. | {blue}Follow the register; the LLD is corrected in v0.2.{/blue} | - |
| 2 | Hint wording per code (open point 11). | {blue}ABC supplies the wording; use a plain table until then.{/blue} | - |
| 3 | `verification_logs.gate_figures` column (open point 5; DR-12). | {blue}Owned by EPIC-TEN-07, migration 0013.{/blue} | - |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First sub-task document from LLD v0.1 (pass 1, no pseudo-code yet) and the decision register v0.1. |
