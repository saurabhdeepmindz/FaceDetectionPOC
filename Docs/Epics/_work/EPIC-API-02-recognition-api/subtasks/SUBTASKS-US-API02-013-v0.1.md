# Sub-tasks US-API02-013: Integrator developer cannot replay a captured request

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: no screen, so no HF reference row.

## 1. Purpose and status

This document is the work list of one story. It names, for each reserved sub-task, the file, the class and method, what to do, what it needs, the test written first and when it is done. IDs come from the LLD and are not changed. Where the decision register (`docs/foundation/DECISIONS-LLD-v0.1.md`) differs from the LLD, the register wins and the card says so. The story: *As an integrator developer, I want a request that carries a used or expired challenge to be refused, so that a recorded request cannot be sent again.*

| Item | Value |
|---|---|
| Story | US-API02-013 Integrator developer cannot replay a captured request (BE) |
| Epic | EPIC-API-02 Recognition API |
| Built from | LLD-EPIC-API-02-recognition-api-v0.1.md; stories.json (v0.1); decision register DR-01..DR-22 |
| Contracts | none owned; uses C-API02-01, C-API02-02 |
| Sub-tasks (cards) | 2 (BE-01, BE-02) |
| Test-pack card | ST-API02-013-BE-01 |
| Version | v0.1, 5 December 2026, draft for review |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD method steps instead. |

## 2. Acceptance criteria and tests

Test case id form: `TC-API02-013-<letter><nn>`. J = unit test (pytest, beside the code), P = API test (pytest and httpx), E = end-to-end journey (pytest and httpx in `backend/tests/e2e`, per DR-19), S = security test (one per security criterion, in `backend/tests/security`). The J, P and E numbers count the functional criteria only; the S numbers count the security criteria.

| Criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API02-013-01 | AC-SEC-API-02-19 | Given a captured valid request is sent again, when it carries a challenge that was already used or has expired, then it is refused with INVALID_OR_REPLAYED_CHALLENGE and no decision is returned (rules in EPIC-API-03). | TC-API02-013-S01 (security test, `backend/tests/security/test_recognition_challenge_replay.py`) | ST-API02-013-BE-01 |

## 3. What must exist first

This epic reserves no foundation sub-tasks with story number 000. Its thin foundation is slice 6.0 of the LLD; those cards carry their own story numbers and are listed here when this story needs them.

No card of another story is needed first.

Platform classes this story reuses and does not rebuild:

| Platform class | Used by |
|---|---|
| Reuse LivePersonPort.consume_challenge (EPIC-API-01) | ST-API02-013-BE-02 |

Stand-ins: the presence gate, the live-person check, the tenant policy, the check log and the usage counter are other epics. They are reached through ports and stand-ins of the LLD (section 8); a stand-in is bound only when `PIPELINE_STAND_INS=true` and never in the production profile.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API02-013-BE-01 | all cases of the story as placeholders: TC-API02-013-S01 | backend/libs/pipeline/services/check_pipeline_service.py and backend/tests/security/test_recognition_challenge_replay.py |
| 2 | ST-API02-013-BE-02 | cases of the test-pack card stay green | LivePersonPort.consume_challenge |

## 5. The sub-tasks

### ST-API02-013-BE-01 CheckPipelineService.consume_challenge

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/pipeline/services/check_pipeline_service.py` (New; same file; challenge step); the same file is also touched by ST-API02-002-BE-01; also New (Suggested, the LLD names no test file for this story): `backend/tests/security/test_recognition_challenge_replay.py` |
| Classes and methods | CheckPipelineService.consume_challenge |
| What to do | Write the service class. Keep every method under 30 lines; split a long method into the private helpers named.<br>Steps (from LLD 6.3, CheckPipelineService.verify and identify (US-API02-002, 006, 013)):<br>1. If challenge_id was sent, consume it once. Unknown, expired, used or another tenant's challenge is INVALID_OR_REPLAYED_CHALLENGE; no decision is returned (CheckPipelineService.consume_challenge)<br>Controls built here: A captured request replayed with a used or expired challenge is refused INVALID_OR_REPLAYED_CHALLENGE; no decision is returned<br>**Per DR-17:** The challenge is optional for a burst, behind a setting that is off by default; when it is sent it is consumed once. |
| Depends on | None (no other card needed) |
| Test first | Writes all cases of the story first: TC-API02-013-S01 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 table "Steps: CheckPipelineService.verify and identify (US-API02-002, 006, 013)" |
| OWASP | A04 · AC-SEC-API-02-19 · A captured request replayed with a used or expired challenge is refused INVALID_OR_REPLAYED_CHALLENGE; no decision is returned |
| Prevention checks | Date rule: challenge expiry compared with the shared clock helper; test with the clock at 23:00 local time. |
| Done when | the security test `S01` of `AC-SEC-API-02-19` passes, and `@owasp A04 AC-SEC-API-02-19` is in the class block of the pseudo-code; every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-17 value above is used, not the LLD value. |

### ST-API02-013-BE-02 Wire LivePersonPort.consume_challenge

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Extend `backend/libs/pipeline/services/check_pipeline_service.py` (the wiring site, CheckPipelineService.consume_challenge); built in backend/libs/pipeline/ports/live_person_port.py (EPIC-API-01 port; ChallengeService by EPIC-API-03) (not changed here) |
| Classes and methods | LivePersonPort.consume_challenge (platform class; contract -) |
| What to do | Do not rebuild `LivePersonPort.consume_challenge`. Call it from CheckPipelineService.consume_challenge (built by backend/libs/pipeline/ports/live_person_port.py (EPIC-API-01 port; ChallengeService by EPIC-API-03)). The card is the wiring and the test that proves the control. |
| Depends on | Reuse LivePersonPort.consume_challenge (EPIC-API-01) |
| Test first | No case of its own; the cases of ST-API02-013-BE-01 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 reuse table (wiring row of LivePersonPort.consume_challenge) |
| Prevention checks | Date rule: challenge expiry compared with the shared clock helper; test with the clock at 23:00 local time. |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API02-013-BE-01 | AC-US-API02-013-01 | TC-API02-013-S01 | backend/libs/pipeline/services/check_pipeline_service.py | 6.3 |
| ST-API02-013-BE-02 | supporting | covered by ST-API02-013-BE-01 | LivePersonPort.consume_challenge | 6.3 |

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
| 1 | TBD-API02-01 (EPIC-API-03 live-person and EPIC-API-04 presence gate ports) | {blue}Stand-in `FakePresenceGate`, `FakeLivePerson` behind `PresenceGatePort`, `LivePersonPort` until: Their LLD or build{/blue} | |
| 2 | The LLD reserves no test-file card for this story; the test-pack card is ST-API02-013-BE-01. | {blue}Add the test file `backend/tests/security/test_recognition_challenge_replay.py`{/blue} | |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First draft of the sub-tasks (written from LLD v0.1, stories v0.1 and the decision register). |
