# Sub-tasks US-API06-005 Stage timings in each recognition reply (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Colour rule: black is stated or agreed; {blue}blue is Suggested, to confirm{/blue}. Paths are relative to `source-code/`. Tests: J unit (pytest, beside the code), P API test in `tests/api`, E journey (pytest with httpx in `tests/e2e`, DR-19), C contract, S security (`tests/security`).

## 1. Purpose and status

As an Integrator developer I want each recognition reply to carry the time of each stage, so that a slow check can be traced to a stage.

| Item | Value |
|---|---|
| Story | US-API06-005 Stage timings in each recognition reply |
| Epic | EPIC-API-06 Operations and reports |
| Story type | BE (back end; no screen) |
| Built from | LLD EPIC-API-06 v0.1 (slices D), stories v0.1, decision register DR-01 to DR-22 (the register wins where it differs) |
| Contracts | C-API06-05 |
| Sub-tasks | 3 (ST-API06-005-BE-01 to ST-API06-005-BE-03) |
| Criteria | 1 (1 functional, 0 security) |
| Version and status | v0.1, draft. Pass 1: pseudo-code is not yet written (pass 2 follows the LLD acceptance). |

## 2. Acceptance criteria and tests

Each criterion has its tests named; the card that makes it pass is in the last column. Every test is written first. A criterion that no card names on its own is made to pass by the card that closes the story's tests (**ST-API06-005-BE-02**).

| Story criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API06-005-01 | AC-API-06-08 | Given a verify or identify reply, when it is read, then it carries the time of each stage of the check (stage names fixed in the OpenAPI file) and the total. | `TC-API06-005-J01`, `TC-API06-005-P01` | ST-API06-005-BE-02 |

Contract tests of the story (letter C):

| Contract | Test case | Written in | Made to pass by |
|---|---|---|---|
| C-API06-05 | `TC-API06-005-C05` | `backend/tests/api/test_request_headers.py` | ST-API06-005-BE-02 |

Test layers: J is a pytest unit test beside the code; P an API test in `backend/tests/api`; E a pytest journey with httpx in `backend/tests/e2e` (DR-19); C a contract check through the API client; S a security test in `backend/tests/security`, saved under `.../test-results/security/`. Supporting tests without a case id of their own are allowed; they carry the story and the criterion.

## 3. What must exist first

The LLD of EPIC-API-06 reserves no foundation sub-tasks (no story number 000). What this story needs is already built, is built by another epic, or has a stand-in.

| Needed first | Used by cards | If it is not built yet |
|---|---|---|
| ST-API06-003-BE-02 `MetricsService` | ST-API06-005-BE-02 | build that card first (LLD build order) |

Stand-ins from the LLD (section 8.1) for the slices of this story:

| Needs | From | Stand-in until it exists |
|---|---|---|
| Guards, route registry, validator, repeat protection, audit, log masking, queue schema, no-store header, outside-call client | EPIC-SEC-01 | fakes in `tests/api/support` |
| TBD-Future: EPIC-API-02 pipeline written; Appendix B 7; stage timing in the check pipeline | EPIC-API-02 | a fake pipeline that times two dummy stages |

## 4. Work order (test first)

Step 1 writes the failing tests of the whole story. After that every card starts by writing its own tests from that list, then writes its code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-API06-005-BE-02 | `TC-API06-005-C05`, `TC-API06-005-J01`, `TC-API06-005-P01` (the full list of the story) | service `stage_timer_service.py` (StageTimerService) |
| 2 | ST-API06-005-BE-01 | supporting test (no case id) | enum `stage_name_enum.py` (StageName) |
| 3 | ST-API06-005-BE-03 | supporting test (no case id) | schema `stage_timings_schema.py` (StageTimingsSchema) |

## 5. The sub-tasks

### ST-API06-005-BE-01 StageName (enum, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/pipeline/enums/stage_name_enum.py` (New) |
| Classes and methods | `StageName` |
| What to do | 1. Write the enum `StageName` with the stage names {blue}decode, gate, liveness, embed, match, decide{/blue} (names suggested, Appendix B 7; shared with EPIC-API-02).<br>2. These are the only values allowed as the metric label `stage`. |
| Depends on | ST-API06-005-BE-02 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/pipeline/enums/test_stage_name_enum.py` (no case id of its own; carries US-API06-005). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 slice D |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-005-BE-02 StageTimerService (service, new)

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/pipeline/services/stage_timer_service.py` (New) |
| Classes and methods | `StageTimerService`: `time`, `snapshot` |
| What to do | **`StageTimerService.time`**<br>1. A context manager: start a timer for a `StageName`, stop it on exit, even when the stage raises.<br>2. Send the value to `MetricsService.observe_stage` and keep it for `snapshot`.<br>**`StageTimerService.snapshot`**<br>1. Return the stage names with milliseconds and the total, as `StageTimingsSchema` (verify, identify and liveness replies; {blue}suggested names: decode, gate, liveness, embed, match, decide{/blue}). |
| Depends on | ST-API06-003-BE-02 `MetricsService`; ST-API06-005-BE-03 `StageTimingsSchema`; this card writes the story's tests first |
| Test first | `TC-API06-005-C05` in `backend/tests/api/test_request_headers.py`; `TC-API06-005-J01` in `backend/libs/pipeline/services/test_stage_timer_service.py`; `TC-API06-005-P01` in `backend/tests/api/test_request_headers.py`<br>This card closes the story's tests: every other card of the story starts from this list. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 slice D, steps table |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-005-BE-03 StageTimingsSchema (schema, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/schemas/faces/stage_timings_schema.py` (New) |
| Classes and methods | `StageTimingsSchema` |
| What to do | 1. `StageTimingsSchema`: one entry per stage (name from `StageName`, milliseconds) and the total in milliseconds.<br>2. It is added to the verify, identify and liveness replies; the reply shapes themselves belong to EPIC-API-02 and EPIC-API-05. |
| Depends on | ST-API06-005-BE-02 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/apps/recognition_api/schemas/faces/test_stage_timings_schema.py` (no case id of its own; carries US-API06-005). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 slice D |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-API06-005-BE-01 | - | supporting | `backend/libs/pipeline/enums/stage_name_enum.py` | 6.4 slice D |
| ST-API06-005-BE-02 | AC-API-06-08 | TC-API06-005-C05, TC-API06-005-J01, TC-API06-005-P01 | `backend/libs/pipeline/services/stage_timer_service.py` | 6.4 slice D |
| ST-API06-005-BE-03 | - | supporting | `backend/apps/recognition_api/schemas/faces/stage_timings_schema.py` | 6.4 slice D |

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
| 1 | Metric names, label rules, stage names; timings for identify and liveness (LLD point 7) | {blue}Labels: route template, status class, stage; stages decode, gate, liveness, embed, match, decide; add the block to identify and liveness in Annex D.3; names fixed in the OpenAPI file.{/blue} | Open: suggested answer applies |
| 2 | Counting of checks and test-key traffic (LLD point 12) | {blue}Follow the answer to Q-014; leave test calls out of usage reports.{/blue} | Open: suggested answer applies |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task id of the LLD; pseudo-code not yet written (pass 2) | Deepmindz |
