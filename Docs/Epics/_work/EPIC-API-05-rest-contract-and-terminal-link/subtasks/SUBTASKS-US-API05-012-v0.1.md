# Sub-tasks US-API05-012 Result block for the terminal: recognition result only (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Colour rule: black is stated or agreed; {blue}blue is Suggested, to confirm{/blue}. Paths are relative to `source-code/`. Tests: J unit (pytest, beside the code), P API test in `tests/api`, E journey (pytest with httpx in `tests/e2e`, DR-19), C contract, S security (`tests/security`).

## 1. Purpose and status

As an Integrator developer I want the reply of a check to hold the recognition result and nothing about attendance, in the same call, so that the terminal passes the result on at once.

| Item | Value |
|---|---|
| Story | US-API05-012 Result block for the terminal: recognition result only |
| Epic | EPIC-API-05 REST contract and terminal link |
| Story type | BE (back end; no screen) |
| Built from | LLD EPIC-API-05 v0.1 (slices K), stories v0.1, decision register DR-01 to DR-22 (the register wins where it differs) |
| Contracts | C-API05-11 |
| Sub-tasks | 2 (ST-API05-012-BE-01 to ST-API05-012-BE-02) |
| Criteria | 3 (3 functional, 0 security) |
| Version and status | v0.1, draft. Pass 1: pseudo-code is not yet written (pass 2 follows the LLD acceptance). |

## 2. Acceptance criteria and tests

Each criterion has its tests named; the card that makes it pass is in the last column. Every test is written first. A criterion that no card names on its own is made to pass by the card that closes the story's tests (**ST-API05-012-BE-02**).

| Story criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API05-012-01 | AC-API-05-19 | Given a matched check, when the reply is read, then it carries the recognition result (outcome, employee id, similarity, tier, timings) and no attendance, shift or late-mark field; FDAPI stores no attendance. | `TC-API05-012-J01`, `TC-API05-012-P01` | ST-API05-012-BE-02 |
| SC-API05-012-02 | AC-API-05-20 | Given a burst of 3 photos sent in one request, when the check completes, then the result is in the same reply, while the person is at the terminal; no polling is needed. | `TC-API05-012-J02`, `TC-API05-012-P02` | ST-API05-012-BE-02 |
| SC-API05-012-03 | AC-API-05-24 | Given a check with no match, when the reply is read (W12 alternative path), then it carries the reason so the terminal can show it, and no employee is recorded by FDAPI. | `TC-API05-012-J03`, `TC-API05-012-P03` | ST-API05-012-BE-02 |

Contract tests of the story (letter C):

| Contract | Test case | Written in | Made to pass by |
|---|---|---|---|
| C-API05-11 | `TC-API05-012-C11` | `backend/tests/api/test_contract_envelope.py` | ST-API05-012-BE-02 |

Test layers: J is a pytest unit test beside the code; P an API test in `backend/tests/api`; E a pytest journey with httpx in `backend/tests/e2e` (DR-19); C a contract check through the API client; S a security test in `backend/tests/security`, saved under `.../test-results/security/`. Supporting tests without a case id of their own are allowed; they carry the story and the criterion.

## 3. What must exist first

The LLD of EPIC-API-05 reserves no foundation sub-tasks (no story number 000). What this story needs is already built, is built by another epic, or has a stand-in.

| Needed first | Used by cards | If it is not built yet |
|---|---|---|
| ST-API05-001-BE-06 `ReplyEnvelopePresenter` | ST-API05-012-BE-02 | build that card first (LLD build order) |

Stand-ins from the LLD (section 8.1) for the slices of this story:

| Needs | From | Stand-in until it exists |
|---|---|---|
| Check pipeline, verify and identify routers, usage counter | EPIC-API-01, -02, -03, -04 | fake routers that return the envelope in the contract tests |
| TBD-Future: Q-002, Q-008, Q-009 answered by ABC; terminal make, model, photos per check (Appendix B 10) | ABC (INT-01) | `TerminalSimulator` for burst and single-photo terminals |

## 4. Work order (test first)

Step 1 writes the failing tests of the whole story. After that every card starts by writing its own tests from that list, then writes its code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-API05-012-BE-02 | `TC-API05-012-C11`, `TC-API05-012-J01`, `TC-API05-012-J02`, `TC-API05-012-J03`, `TC-API05-012-P01`, `TC-API05-012-P02`, `TC-API05-012-P03` (the full list of the story) | presenter `check_result_presenter.py` (CheckResultPresenter) |
| 2 | ST-API05-012-BE-01 | supporting test (no case id) | schema `check_result_schema.py` (CheckResultSchema) |

## 5. The sub-tasks

### ST-API05-012-BE-01 CheckResultSchema (schema, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/schemas/faces/check_result_schema.py` (New) |
| Classes and methods | `CheckResultSchema` |
| What to do | 1. `CheckResultSchema`: `matched`, employee id, similarity, tier, stage timings and, for a non-match, the reason.<br>2. No attendance, shift or late-mark field exists in the schema (AC-API-05-19). |
| Depends on | ST-API05-012-BE-02 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/apps/recognition_api/schemas/faces/test_check_result_schema.py` (no case id of its own; carries US-API05-012). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.11 slice K |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-012-BE-02 CheckResultPresenter (presenter, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/presenters/check_result_presenter.py` (New) |
| Classes and methods | `CheckResultPresenter`: `present`, `_reason_on_no_match` |
| What to do | **`CheckResultPresenter.present`**<br>1. Take the check result of the pipeline (outcome, employee id, similarity, tier, stage timings, gate figures).<br>2. Copy only the allowed fields; no attendance, shift or late-mark field exists in the schema (AC-API-05-19).<br>3. `_reason_on_no_match`: for a completed non-match return HTTP 200 with `matched` false and the reason, so the terminal can show it (AC-API-05-24); FDAPI records no employee.<br>4. Return the result in the same reply, so no polling is needed (AC-API-05-20). |
| Depends on | ST-API05-012-BE-01 `CheckResultSchema`; ST-API05-001-BE-06 `ReplyEnvelopePresenter`; this card writes the story's tests first |
| Test first | `TC-API05-012-C11` in `backend/tests/api/test_contract_envelope.py`; `TC-API05-012-J01` in `backend/apps/recognition_api/presenters/test_check_result_presenter.py`; `TC-API05-012-J02` in `backend/apps/recognition_api/presenters/test_check_result_presenter.py`; `TC-API05-012-J03` in `backend/apps/recognition_api/presenters/test_check_result_presenter.py`; `TC-API05-012-P01` in `backend/tests/api/test_contract_envelope.py`; `TC-API05-012-P02` in `backend/tests/api/test_contract_envelope.py`; `TC-API05-012-P03` in `backend/tests/api/test_contract_envelope.py`<br>This card closes the story's tests: every other card of the story starts from this list. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.11 slice K, steps table |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-API05-012-BE-01 | - | supporting | `backend/apps/recognition_api/schemas/faces/check_result_schema.py` | 6.11 slice K |
| ST-API05-012-BE-02 | AC-API-05-19, AC-API-05-20, AC-API-05-24 | TC-API05-012-C11, TC-API05-012-J01, TC-API05-012-J02, TC-API05-012-J03, TC-API05-012-P01, TC-API05-012-P02, TC-API05-012-P03 | `backend/apps/recognition_api/presenters/check_result_presenter.py` | 6.11 slice K |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD steps; when pass 2 of the LLD exists the card gains the file path, and `@status` moves pseudo -> elaborated -> built.
- Test first: write the failing test of the card from the criterion's Given / When / Then, then the code, then run it green.
- Reuse the platform classes of EPIC-SEC-01 (and the owners named by the decision register); never build a copy.
- Limits: 250 lines a class, 30 lines a method; one job per class; the router stays thin.
- Update the LLD with the code when a file, class or method changes; the sub-task id never changes.
- No secret, key, image, template or token in a log line, a reply or a test fixture; use test values only.
- A control card is not marked built until its security test passes and `@owasp <code> <criterion>` is in the class block.

## 8. Open points

| # | Question | Suggested answer | Decision made |
|---|---|---|---|
| 1 | Terminal unknowns (make, photos per check, fields, wording) (LLD point 10) | {blue}Ask ABC; keep tiers 1 and 2; fields as in `CheckResultSchema`.{/blue} | Open: suggested answer applies |
| 2 | LLD names no P or C file for the cases of this story. | {blue}Suggested: use `backend/tests/api/test_contract_envelope.py` (reserved by ST-API05-015-IN-01).{/blue} | Open: suggested answer applies |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task id of the LLD; pseudo-code not yet written (pass 2) | Deepmindz |
