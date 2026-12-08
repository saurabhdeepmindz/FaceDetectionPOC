# Sub-tasks US-API05-014 Terminal link end to end for burst and single-photo terminals (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Colour rule: black is stated or agreed; {blue}blue is Suggested, to confirm{/blue}. Paths are relative to `source-code/`. Tests: J unit (pytest, beside the code), P API test in `tests/api`, E journey (pytest with httpx in `tests/e2e`, DR-19), C contract, S security (`tests/security`).

## 1. Purpose and status

As an Integrator developer I want to prove the whole link, from challenge to result at the terminal, for both a terminal that sends a burst and one that sends one photo, so that ABC's unknown device is not a blocker.

| Item | Value |
|---|---|
| Story | US-API05-014 Terminal link end to end for burst and single-photo terminals |
| Epic | EPIC-API-05 REST contract and terminal link |
| Story type | INT (integration; no screen) |
| Built from | LLD EPIC-API-05 v0.1 (slices M), stories v0.1, decision register DR-01 to DR-22 (the register wins where it differs) |
| Contracts | none owned (test, document or integration story) |
| Sub-tasks | 2 (ST-API05-014-IN-01 to ST-API05-014-IN-02) |
| Criteria | 1 (1 functional, 0 security) |
| Version and status | v0.1, draft. Pass 1: pseudo-code is not yet written (pass 2 follows the LLD acceptance). |

## 2. Acceptance criteria and tests

Each criterion has its tests named; the card that makes it pass is in the last column. Every test is written first. A criterion that no card names on its own is made to pass by the card that closes the story's tests (**ST-API05-014-IN-02**).

| Story criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API05-014-01 | AC-API-05-22 | {blue}Given ABC has not yet confirmed the terminal, the way it calls FDAPI or the photos per check, when the contract is used, then it works for a terminal that sends a burst and for one that sends a single photo, and the result is returned in the reply for the terminal to pass on (W12 steps 2 and 3). | `TC-API05-014-P01`, `TC-API05-014-E01` | ST-API05-014-IN-01 |

Contract tests of the story (letter C):

| Contract | Test case | Written in | Made to pass by |
|---|---|---|---|
| C-API05-11 | `TC-API05-014-C11` | `backend/tests/e2e/test_terminal_link.py` | ST-API05-014-IN-02 |
| C-API05-12 | `TC-API05-014-C12` | `backend/tests/e2e/test_terminal_link.py` | ST-API05-014-IN-02 |
| C-API05-13 | `TC-API05-014-C13` | `backend/tests/e2e/test_terminal_link.py` | ST-API05-014-IN-02 |
| C-API05-14 | `TC-API05-014-C14` | `backend/tests/e2e/test_terminal_link.py` | ST-API05-014-IN-02 |

Test layers: J is a pytest unit test beside the code; P an API test in `backend/tests/api`; E a pytest journey with httpx in `backend/tests/e2e` (DR-19); C a contract check through the API client; S a security test in `backend/tests/security`, saved under `.../test-results/security/`. Supporting tests without a case id of their own are allowed; they carry the story and the criterion.

## 3. What must exist first

The LLD of EPIC-API-05 reserves no foundation sub-tasks (no story number 000). What this story needs is already built, is built by another epic, or has a stand-in.

| Needed first | Used by cards | If it is not built yet |
|---|---|---|
| ST-API05-012-BE-02 `CheckResultPresenter` | ST-API05-014-IN-01 | build that card first (LLD build order) |
| ST-API05-013-BE-13 `WebhookSigningService` | ST-API05-014-IN-01 | build that card first (LLD build order) |

Stand-ins from the LLD (section 8.1) for the slices of this story:

| Needs | From | Stand-in until it exists |
|---|---|---|
| TBD-Future: Q-002, Q-008, Q-009 answered by ABC; terminal make, model, photos per check (Appendix B 10) | ABC (INT-01) | `TerminalSimulator` for burst and single-photo terminals |

## 4. Work order (test first)

Step 1 writes the failing tests of the whole story. After that every card starts by writing its own tests from that list, then writes its code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-API05-014-IN-02 | `TC-API05-014-C11`, `TC-API05-014-C12`, `TC-API05-014-C13`, `TC-API05-014-C14`, `TC-API05-014-E01`, `TC-API05-014-P01` (the full list of the story) | test `test_terminal_link.py` |
| 2 | ST-API05-014-IN-01 | `TC-API05-014-P01`, `TC-API05-014-E01` | test `terminal_simulator.py` (TerminalSimulator) |

## 5. The sub-tasks

### ST-API05-014-IN-01 TerminalSimulator (test, new)

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/api/support/terminal_simulator.py` (New) |
| Classes and methods | `TerminalSimulator`: `send_burst`, `send_single`, `receive_webhook` |
| What to do | **`TerminalSimulator.send_burst`**<br>1. Send 3 photos and a challenge to verify; read employee id and time from the reply (W12 steps 2 and 3).<br>**`TerminalSimulator.send_single`**<br>1. Send one photo; the reply states tier 1 and the result is marked weaker (AC-API-05-22).<br>**`TerminalSimulator.receive_webhook`**<br>1. A small HTTPS listener that checks the signature and the timestamp of a delivery (AC-API-05-23). |
| Depends on | ST-API05-012-BE-02 `CheckResultPresenter`; ST-API05-013-BE-13 `WebhookSigningService`; ST-API05-014-IN-02 (the story's tests are written first) |
| Test first | `TC-API05-014-P01` in `backend/tests/e2e/test_terminal_link.py`; `TC-API05-014-E01` in `backend/tests/e2e/test_terminal_link.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.13 slice M, steps table |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-014-IN-02 test_terminal_link.py (test, new)

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/e2e/test_terminal_link.py` (New) |
| Classes and methods | test file |
| What to do | 1. Create `backend/tests/e2e/test_terminal_link.py`: pytest journeys with httpx (DR-19).<br>2. Journey 1: a burst terminal sends 3 photos and a challenge to verify and reads employee id and time from the reply (W12 steps 2 and 3).<br>3. Journey 2: a single-photo terminal; the reply states tier 1 and is marked weaker.<br>4. Journey 3 (only if Q-009 says yes): a signed delivery arrives at the simulator and its signature and timestamp are checked. |
| Depends on | this card writes the story's tests first |
| Test first | `TC-API05-014-C11` in `backend/tests/e2e/test_terminal_link.py`; `TC-API05-014-C12` in `backend/tests/e2e/test_terminal_link.py`; `TC-API05-014-C13` in `backend/tests/e2e/test_terminal_link.py`; `TC-API05-014-C14` in `backend/tests/e2e/test_terminal_link.py`; `TC-API05-014-E01` in `backend/tests/e2e/test_terminal_link.py`; `TC-API05-014-P01` in `backend/tests/e2e/test_terminal_link.py`<br>This card closes the story's tests: every other card of the story starts from this list. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.13 slice M |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the register rule DR-19 is applied; class under 250 lines, method under 30 |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-API05-014-IN-01 | AC-API-05-22 | TC-API05-014-P01, TC-API05-014-E01 | `backend/tests/api/support/terminal_simulator.py` | 6.13 slice M |
| ST-API05-014-IN-02 | - | TC-API05-014-C11, TC-API05-014-C12, TC-API05-014-C13, TC-API05-014-C14, TC-API05-014-E01, TC-API05-014-P01 | `backend/tests/e2e/test_terminal_link.py` | 6.13 slice M |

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
| 1 | ST-API05-014-IN-02: the register DR-19 differs from the LLD. LLD says: section 10 says Playwright for E. | Follow the register: API-only epics use pytest journeys with httpx in `backend/tests/e2e`; the test letter E is kept. | Decided (DR-19) |
| 2 | Webhook versus the baseline statement 'no callbacks' (LLD point 6) | {blue}If Q-009 chooses the webhook, switch the baseline controls on (A08, A10) and keep AC-SEC-API-05-15.{/blue} | Open: suggested answer applies |
| 3 | Terminal unknowns (make, photos per check, fields, wording) (LLD point 10) | {blue}Ask ABC; keep tiers 1 and 2; fields as in `CheckResultSchema`.{/blue} | Open: suggested answer applies |
| 4 | The P case of this story has no file of its own. | {blue}Suggested: the P case is the API-level part of `backend/tests/e2e/test_terminal_link.py`.{/blue} | Open: suggested answer applies |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task id of the LLD; pseudo-code not yet written (pass 2) | Deepmindz |
