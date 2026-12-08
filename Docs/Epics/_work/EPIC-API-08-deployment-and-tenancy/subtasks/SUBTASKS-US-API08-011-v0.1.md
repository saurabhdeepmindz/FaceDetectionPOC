# Sub-tasks US-API08-011: Reference server load run

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Colour: black is stated or agreed; {blue}blue{/blue} is Suggested, to confirm.

## 1. Purpose and status

This document lists the sub-tasks of story US-API08-011. Each card names the file, class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD): the card's steps come from the LLD steps table.

| Item | Value |
|---|---|
| Story | US-API08-011 Reference server load run (INT) |
| Epic | EPIC-API-08 |
| Built from | `LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md` (slice 6.11), `stories.json`, decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22) |
| Sub-task count | 3 |
| Criteria | 1 (1 functional, 0 security) |
| Register decisions applied | none changed a card in this story |
| Version | v0.1 |
| Status | Draft for review, pass 1 (no pseudo-code yet) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-API08-011-<letter><nn>`. Letters: P = API test (pytest and httpx), E = end-to-end journey (pytest, DR-19), S = security test (`tests/security`). Security criteria have one `S` case; the J, P and E numbers count only the other criteria.

| Story criterion | Epic criterion | Meaning | Given, when, then | Test cases | Test file and class | Made to pass by |
|---|---|---|---|---|---|---|
| AC-API08-011-01 | AC-API-08-08 | Reference size sustains the target | Given the reference server, when the load test of EPIC-API-09 runs, then the measured checks per second and response times are reported against the target of 15 to 25 checks a second; the figure is a target until measured. | TC-API08-011-P01 and TC-API08-011-E01 | `test_reference_run_install.py` `TestReferenceRunInstall` (011-IN-03) and `reference_server_run.py` `` (011-IN-01) | ST-API08-011-IN-01, ST-API08-011-IN-02, ST-API08-011-IN-03 |

The test-pack card of the story is **ST-API08-011-IN-03** (`backend/tests/api/test_reference_run_install.py`). It lists every case above as a placeholder before any code is written. Supporting tests without their own case id (for example contract checks of the routes) carry the story id and the criterion.

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (section 6.0): the shared items below are built by the epic named, and this story reuses them, never rebuilds them (DR-01).

| Needed item | Owner | Used by cards | Stand-in until it exists |
|---|---|---|---|
| None beyond the other cards of this story | - | - | - |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code to write |
|---|---|---|---|
| 1 | ST-API08-011-IN-03 | P01, E01 | Nothing yet: this card only holds the tests of the whole story. |
| 2 | ST-API08-011-IN-01 | E01 | The test file itself (see Test first). |
| 3 | ST-API08-011-IN-02 | E01 | The test file itself (see Test first). |

## 5. The sub-tasks

### ST-API08-011-IN-01 Tests in reference_server_run.py

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/load/reference_server_run.py` - New (folder holds `.gitkeep` only) |
| Classes and methods | `ReferenceServerRun`: `execute`, `_simple_loop`. Uses the Locust profile of EPIC-API-09 when it exists; `_simple_loop` is the stand-in |
| What to do | 1. Create `backend/tests/load/reference_server_run.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write: `ReferenceServerRun`: `execute`, `_simple_loop`.<br>3. LLD note: Uses the Locust profile of EPIC-API-09 when it exists; `_simple_loop` is the stand-in.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API08-011-IN-03 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API08-011-E01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.11 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-011-IN-02 Tests TestReferenceRunReport

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/e2e/test_reference_run_report.py` - New |
| Classes and methods | `TestReferenceRunReport`: `test_report_states_measured_figure_against_target` |
| What to do | 1. Create `backend/tests/e2e/test_reference_run_report.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_report_states_measured_figure_against_target`: report states measured figure against target.<br>3. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API08-011-IN-03 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API08-011-E01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.11 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-011-IN-03 Tests TestReferenceRunInstall

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_reference_run_install.py` - New |
| Classes and methods | `TestReferenceRunInstall`: `test_run_starts_after_install` |
| What to do | 1. Create `backend/tests/api/test_reference_run_install.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_run_starts_after_install`: run starts after install.<br>3. This is the test-pack card of the story: record every test case id of section 2 here (P01, E01) as a placeholder, so each other card starts from it.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | None |
| Test first | This card is a test file. Cases it holds: TC-API08-011-P01, TC-API08-011-E01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.11 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API08-011-IN-01 | AC-API08-011-01 | E01 | `backend/tests/load/reference_server_run.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.11 |
| ST-API08-011-IN-02 | AC-API08-011-01 | E01 | `backend/tests/e2e/test_reference_run_report.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.11 |
| ST-API08-011-IN-03 | AC-API08-011-01 | P01, E01 | `backend/tests/api/test_reference_run_install.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.11 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists each card gains the path of its pseudo-code file.
- Test first: open ST-API08-011-IN-03, take your cases, write them red, then write the code.
- Update the LLD with the code in the same change; `@status` moves pseudo -> elaborated -> built, and a control card is not `built` before its security test passes.
- Reuse the platform classes named in Depends on; do not rebuild them (DR-01). Platform method names are LLD suggestions until the EPIC-SEC-01 LLD fixes them.
- No secret, key, image or template in a log, a reply or a test fixture. Keep to the secure coding baseline (`SECURITY-BASELINE-v0.1.md`).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| OP-011-01 | None raised for this story. | - | Open |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First draft of the sub-tasks (pass 1, no pseudo-code). |
