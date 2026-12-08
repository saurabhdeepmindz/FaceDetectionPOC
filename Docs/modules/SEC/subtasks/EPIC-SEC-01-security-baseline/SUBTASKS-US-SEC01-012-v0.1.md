# Sub-tasks US-SEC01-012 Input handling: background jobs accept plain data only - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-SEC01-012 Input handling: background jobs accept plain data only (BE) |
| Epic | EPIC-SEC-01 Security baseline |
| Built from | `LLD-EPIC-SEC-01-security-baseline-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 3 (012-BE-01, 012-BE-02, 012-BE-03) |
| Cards changed by the register | 0 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a security reviewer I want a job read from the queue to be plain data with a schema and never code or an object type from the input.

## 2. Acceptance criteria and tests

Test case ids: `TC-SEC01-012-<letter><nn>`. S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-SEC01-012-01 | AC-SEC-PLT-46 (security) | {blue}Given a background job read from the queue, when it is read, then only plain data with a schema is accepted and no code or object type comes from the input.{/blue} | TC-SEC01-012-S01 | `TC-SEC01-012-S01`: `backend/tests/security/test_job_payloads.py` (ST-SEC01-012-BE-02): `test_crafted_payload_refused` | ST-SEC01-012-BE-01, ST-SEC01-012-BE-02 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| ST-SEC01-028-IN-01 | US-SEC01-028 - SecurityTestKit | ST-SEC01-012-BE-02 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-SEC01-012-BE-02: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-SEC01-012-BE-02 | TC-SEC01-012-S01 (all cases of the story, as placeholders) | `backend/tests/security/test_job_payloads.py` |
| 2 | ST-SEC01-012-BE-01 | TC-SEC01-012-S01; unit file `test_job_queue_port.py` | JobQueuePort, JobNamesService |
| 3 | ST-SEC01-012-BE-03 | supporting test only | (door) |

## 5. The sub-tasks

### ST-SEC01-012-BE-01 - JobQueuePort, JobNamesService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/queues/ports/job_queue_port.py` - New<br>`backend/libs/queues/services/job_names_service.py` - New<br>`backend/libs/queues/ports/test_job_queue_port.py` - New (unit test beside the class) |
| Classes and methods | **JobQueuePort**, **JobNamesService**: `enqueue(name, payload)`, `dequeue()`; `register(name, schema)`, `parse(name, raw_json)` (JSON only, schema from a fixed registry, `extra=forbid`) |
| What to do | 1. Write the unit test file `backend/libs/queues/ports/test_job_queue_port.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/queues/ports/job_queue_port.py`; Create `backend/libs/queues/services/job_names_service.py`.<br>3. Build what the LLD names: JobQueuePort, JobNamesService: `enqueue(name, payload)`, `dequeue()`; `register(name, schema)`, `parse(name, raw_json)` (JSON only, schema from a fixed registry, `extra=forbid`).<br>4. Steps of `JobNamesService.parse` (LLD 6.2): 1. `json.loads` only (never `pickle`); the job name must be in the fixed registry 2. **control:** Validate with the registered schema, `extra=forbid`; no type hint or class path in the payload is followed<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/libs/queues/ports/test_job_queue_port.py` (supporting, no TC id; carries US-SEC01-012 and the criterion).<br>`TC-SEC01-012-S01` (AC-SEC-PLT-46) in `backend/tests/security/test_job_payloads.py` (card ST-SEC01-012-BE-02) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table (`JobNamesService.parse`) |
| OWASP | {blue}A08 · AC-SEC-PLT-46 · Queue jobs are JSON with a schema; no pickle, no object types (JobNamesService.parse){/blue} |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-46` passes, and `@owasp A08 AC-SEC-PLT-46` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-012-BE-02 - TestJobPayloads

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_job_payloads.py` - New |
| Classes and methods | **TestJobPayloads**: `test_crafted_payload_refused` (pickle bytes, unknown job name, extra fields, object type hints) |
| What to do | 1. Create `backend/tests/security/test_job_payloads.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | ST-SEC01-028-IN-01 (SecurityTestKit) - story 028 |
| Test first | This card holds the tests; write them first.<br>`TC-SEC01-012-S01` (AC-SEC-PLT-46): `test_crafted_payload_refused`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-012-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-012-BE-03 - (door)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/queues/__init__.py` - Extend (exists in skeleton) |
| Classes and methods | (door): `__all__` |
| What to do | 1. Open `backend/libs/queues/__init__.py`. Replace the empty `__all__` with the public names of the library: `JobQueuePort`, `JobNamesService`. |
| Depends on | ST-SEC01-012-BE-01 (JobQueuePort) |
| Test first | No test case of its own. Supporting test (no TC id): {blue}an import check that every name in `__all__` resolves{/blue} that carries US-SEC01-012; the story's cases are closed in ST-SEC01-012-BE-02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-SEC01-012-BE-01 | AC-SEC01-012-01 | TC-SEC01-012-S01 | `backend/libs/queues/ports/job_queue_port.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-012-BE-02 | AC-SEC01-012-01 | TC-SEC01-012-S01 | `backend/tests/security/test_job_payloads.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-012-BE-03 | - | - | `backend/libs/queues/__init__.py` | EPIC-SEC-01 LLD 6.2 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2 adds it to each card). Until then use the LLD steps table named in the card.
- Write the test first. The test-pack card holds the cases; each other card starts by turning its own cases from placeholder to real.
- Reuse, do not rebuild: where a card says `Reuse <class> (EPIC-...)`, call the class and test only the behaviour (DR-01).
- Update the LLD with the code. Status values in the class block: `pseudo`, `elaborated`, `built`. A control class is not `built` before its security test passes and `@owasp <code> <criterion>` is in its block.
- No secret, key, token, image or template in a log line, a reply or a test report.
- Class under 250 lines, method under 30 lines. Where the decision register and the LLD differ, the register applies.

## 8. Open points

| # | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | No open point for this story beyond the LLD. | - | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
