# Sub-tasks US-API02-015: Terminal operator gets the result at the gate and ABC's attendance stays in ABC's system

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: no screen, so no HF reference row.

## 1. Purpose and status

This document is the work list of one story. It names, for each reserved sub-task, the file, the class and method, what to do, what it needs, the test written first and when it is done. IDs come from the LLD and are not changed. Where the decision register (`docs/foundation/DECISIONS-LLD-v0.1.md`) differs from the LLD, the register wins and the card says so. The story: *As a terminal operator at ABC, I want the terminal to receive the decision in the same call and pass the employee number and time to ABC's attendance system, so that the gate gives an answer while the person is still standing there and attendance rules stay in ABC's system.*

| Item | Value |
|---|---|
| Story | US-API02-015 Terminal operator gets the result at the gate and ABC's attendance stays in ABC's system (INT) |
| Epic | EPIC-API-02 Recognition API |
| Built from | LLD-EPIC-API-02-recognition-api-v0.1.md; stories.json (v0.1); decision register DR-01..DR-22 |
| Contracts | none owned; uses C-API02-01, C-API02-02 |
| Sub-tasks (cards) | 3 (IN-01, IN-02, IN-03) |
| Test-pack card | ST-API02-015-IN-01 |
| Version | v0.1, 5 December 2026, draft for review |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD method steps instead. |

## 2. Acceptance criteria and tests

Test case id form: `TC-API02-015-<letter><nn>`. J = unit test (pytest, beside the code), P = API test (pytest and httpx), E = end-to-end journey (pytest and httpx in `backend/tests/e2e`, per DR-19), S = security test (one per security criterion, in `backend/tests/security`). The J, P and E numbers count the functional criteria only; the S numbers count the security criteria.

| Criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API02-015-01 | AC-API-02-14 | Given a completed check, when the reply is sent, then the decision is in that same reply and the terminal receives no later message and has to poll nothing. | TC-API02-015-P01 (API, `backend/tests/api/test_verify_identify.py`); TC-API02-015-E01 (journey, `backend/tests/e2e/test_terminal_result_journey.py`) | ST-API02-015-IN-03, ST-API02-015-IN-01 |
| AC-US-API02-015-02 | AC-API-02-20 | Given the terminal receives the result, when attendance is recorded, then FDAPI returns only the recognition result and attendance, shifts and late marks stay in ABC's system. | TC-API02-015-P02 (API, `backend/tests/api/test_verify_identify.py`); TC-API02-015-E02 (journey, `backend/tests/e2e/test_terminal_result_journey.py`) | ST-API02-015-IN-02, ST-API02-015-IN-03, ST-API02-015-IN-01 |

## 3. What must exist first

This epic reserves no foundation sub-tasks with story number 000. Its thin foundation is slice 6.0 of the LLD; those cards carry their own story numbers and are listed here when this story needs them.

No card of another story is needed first.

Stand-ins: the presence gate, the live-person check, the tenant policy, the check log and the usage counter are other epics. They are reached through ports and stand-ins of the LLD (section 8); a stand-in is bound only when `PIPELINE_STAND_INS=true` and never in the production profile.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API02-015-IN-01 | all cases of the story as placeholders: TC-API02-015-P01/TC-API02-015-E01, TC-API02-015-P02/TC-API02-015-E02 | tests of backend/tests/api/test_verify_identify.py |
| 2 | ST-API02-015-IN-02 | TC-API02-015-P02, TC-API02-015-E02 | backend/tests/api/attendance_fakes.py |
| 3 | ST-API02-015-IN-03 | TC-API02-015-P01, TC-API02-015-E01, TC-API02-015-P02, TC-API02-015-E02 | backend/tests/e2e/test_terminal_result_journey.py |

## 5. The sub-tasks

### ST-API02-015-IN-01 TestVerifyIdentifyApi

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_verify_identify.py` (New) |
| Classes and methods | TestVerifyIdentifyApi (both routes, tiers, refusals, same-call decision) |
| What to do | Write the tests named in Class and methods first. They fail until the cards they cover are built, and then they pass. |
| Depends on | None to start (written first). |
| Test first | Writes all cases of the story first: TC-API02-015-P01/TC-API02-015-E01, TC-API02-015-P02/TC-API02-015-E02; named tests: TestVerifyIdentifyApi (both routes, tiers, refusals, same-call decision) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-015-IN-02 FakeAttendanceSystem.record

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/attendance_fakes.py` (New) |
| Classes and methods | FakeAttendanceSystem.record (stand-in for ABC's system; TBD-API02-06) |
| What to do | Write the tests named in Class and methods first. They fail until the cards they cover are built, and then they pass. |
| Depends on | None to start (written first). |
| Test first | TC-API02-015-P02, TC-API02-015-E02 (written first in ST-API02-015-IN-01) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the tests named in Class and methods are written first, run and fail for the right reason, then pass when the covered cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-015-IN-03 TestTerminalJourney.test_result_in_same_call_no_later_message

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/e2e/test_terminal_result_journey.py` (New) |
| Classes and methods | TestTerminalJourney.test_result_in_same_call_no_later_message |
| What to do | Write the tests named in Class and methods first. They fail until the cards they cover are built, and then they pass. |
| Depends on | None to start (written first). |
| Test first | TC-API02-015-P01, TC-API02-015-E01, TC-API02-015-P02, TC-API02-015-E02 (written first in ST-API02-015-IN-01) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the tests named in Class and methods are written first, run and fail for the right reason, then pass when the covered cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API02-015-IN-01 | supporting | covered by ST-API02-015-IN-01 | backend/tests/api/test_verify_identify.py | 6.6 |
| ST-API02-015-IN-02 | AC-US-API02-015-02 | TC-API02-015-P02, TC-API02-015-E02 | backend/tests/api/attendance_fakes.py | 6.6 |
| ST-API02-015-IN-03 | AC-US-API02-015-01, AC-US-API02-015-02 | TC-API02-015-P01, TC-API02-015-E01, TC-API02-015-P02, TC-API02-015-E02 | backend/tests/e2e/test_terminal_result_journey.py | 6.6 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2 gives the file; until then use the LLD method steps named on the card). `@status` moves pseudo -> elaborated -> built; `/dev` does not mark a class built before its security test passes.
- Test first: the test-pack card writes every case of the story as a placeholder; each other card starts by making its own cases real.
- Update the LLD with the code when a name, path or step changes; the register of decisions wins over the LLD.
- A method stays under 30 lines and a service under 250 lines; split as the card says.
- No secrets, photos, templates or vectors in logs, errors or replies (secure coding baseline). Reuse the platform classes; do not copy them.
- The routes have no identifier in the path; the credential question (forms) and the late call after a sign-out do not apply to this API-only story.
- Sizes are relative; hours are shared out at sprint planning.

## 8. Open points

| # | Open point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | TBD-API02-06 (EPIC-API-05 terminal link and webhook; Q-009) | {blue}Stand-in `FakeAttendanceSystem` in tests behind none: no webhook is sent until: Q-009 answered{/blue} | |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First draft of the sub-tasks (written from LLD v0.1, stories v0.1 and the decision register). |
