# Sub-tasks US-API06-002 Readiness route that fails closed (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Colour rule: black is stated or agreed; {blue}blue is Suggested, to confirm{/blue}. Paths are relative to `source-code/`. Tests: J unit (pytest, beside the code), P API test in `tests/api`, E journey (pytest with httpx in `tests/e2e`, DR-19), C contract, S security (`tests/security`).

## 1. Purpose and status

As a Platform operator I want a route that says the service is ready only when models are loaded and the database can be reached, so that no traffic reaches a cold instance.

| Item | Value |
|---|---|
| Story | US-API06-002 Readiness route that fails closed |
| Epic | EPIC-API-06 Operations and reports |
| Story type | BE (back end; no screen) |
| Built from | LLD EPIC-API-06 v0.1 (slices A), stories v0.1, decision register DR-01 to DR-22 (the register wins where it differs) |
| Contracts | C-API06-02 |
| Sub-tasks | 5 (ST-API06-002-BE-01 to ST-API06-002-BE-05) |
| Criteria | 3 (2 functional, 1 security) |
| Version and status | v0.1, draft. Pass 1: pseudo-code is not yet written (pass 2 follows the LLD acceptance). |

## 2. Acceptance criteria and tests

Each criterion has its tests named; the card that makes it pass is in the last column. Every test is written first. A criterion that no card names on its own is made to pass by the card that closes the story's tests (**ST-API06-002-BE-03**).

| Story criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API06-002-01 | AC-API-06-02 | Given the models are loaded and the database can be reached, when `GET /health/ready` is called, then it answers 200 with a status. | `TC-API06-002-J01`, `TC-API06-002-P01` | ST-API06-002-BE-03 |
| SC-API06-002-02 | AC-API-06-03 | Given the models are not yet loaded (start-up warm-up) or the database cannot be reached, when `GET /health/ready` is called, then it answers 503 with a status and no internal detail, so a load balancer holds back traffic (HLD 15.2 risk 5). | `TC-API06-002-J02`, `TC-API06-002-P02` | ST-API06-002-BE-04 |
| SC-API06-002-03 | AC-SEC-API-06-07 (security) | Given a failure inside the readiness check, when it is called, then it answers not ready (503), never ready by default. | `TC-API06-002-S01` | ST-API06-002-BE-03 |

Contract tests of the story (letter C):

| Contract | Test case | Written in | Made to pass by |
|---|---|---|---|
| C-API06-02 | `TC-API06-002-C02` | `backend/tests/api/test_health_routes.py` | ST-API06-002-BE-03 |

Test layers: J is a pytest unit test beside the code; P an API test in `backend/tests/api`; E a pytest journey with httpx in `backend/tests/e2e` (DR-19); C a contract check through the API client; S a security test in `backend/tests/security`, saved under `.../test-results/security/`. Supporting tests without a case id of their own are allowed; they carry the story and the criterion.

## 3. What must exist first

The LLD of EPIC-API-06 reserves no foundation sub-tasks (no story number 000). What this story needs is already built, is built by another epic, or has a stand-in.

| Needed first | Used by cards | If it is not built yet |
|---|---|---|
| Reuse ModelIntegrityCheck.verify (EPIC-SEC-01) | ST-API06-002-BE-04 | build it in its own epic first, or use the stand-in below |
| Reuse `LogMaskingService.filter` (EPIC-SEC-01) | ST-API06-002-BE-03 | build it in its own epic first, or use the stand-in below |

Stand-ins from the LLD (section 8.1) for the slices of this story:

| Needs | From | Stand-in until it exists |
|---|---|---|
| Guards, route registry, validator, repeat protection, audit, log masking, queue schema, no-store header, outside-call client | EPIC-SEC-01 | fakes in `tests/api/support` |
| Monitoring tool and load balancer; alert owner | platform operations | none needed |

## 4. Work order (test first)

Step 1 writes the failing tests of the whole story. After that every card starts by writing its own tests from that list, then writes its code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-API06-002-BE-03 | `TC-API06-002-C02`, `TC-API06-002-J01`, `TC-API06-002-J02`, `TC-API06-002-P01`, `TC-API06-002-P02`, `TC-API06-002-S01` (the full list of the story) | service `health_service.py` (HealthService) |
| 2 | ST-API06-002-BE-01 | supporting test (no case id) | model `health_status_model.py` (HealthStatus) |
| 3 | ST-API06-002-BE-02 | supporting test (no case id) | port `readiness_probe_port.py` (ReadinessProbePort) |
| 4 | ST-API06-002-BE-04 | `TC-API06-002-J02`, `TC-API06-002-P02` | util `readiness_probes_util.py` (ModelsLoadedProbe, DatabaseProbe) |
| 5 | ST-API06-002-BE-05 | supporting test (no case id) | util `readiness_probes_util.py` (AdminDatabaseProbe) |

## 5. The sub-tasks

### ST-API06-002-BE-01 HealthStatus (model, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/observability/models/health_status_model.py` (New) |
| Classes and methods | `HealthStatus`: `as_body` |
| What to do | 1. `HealthStatus` is a plain value: a status word only (for example `ok` or `not_ready`).<br>2. `as_body` returns it as the reply body: no version, host name, dependency address or error text. |
| Depends on | ST-API06-002-BE-03 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/observability/models/test_health_status_model.py` (no case id of its own; carries US-API06-002). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 slice A |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-002-BE-02 ReadinessProbePort (port, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/observability/ports/readiness_probe_port.py` (New) |
| Classes and methods | `ReadinessProbePort`: `name`, `check` |
| What to do | 1. Write the port `ReadinessProbePort` with `name()` and `check()` returning true or false.<br>2. `libs/observability` knows only the port: the app passes the probes in (libraries may not import each other). |
| Depends on | ST-API06-002-BE-03 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/observability/ports/test_readiness_probe_port.py` (no case id of its own; carries US-API06-002). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 slice A |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-002-BE-03 HealthService (service, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/observability/services/health_service.py` (New) |
| Classes and methods | `HealthService`: `liveness`, `readiness`, `_run_probe` |
| What to do | **`HealthService.readiness`**<br>1. Run each probe of the list `ReadinessProbePort.check` with a short timeout (`_run_probe`, {blue}1 second each{/blue}).<br>2. Control (A04, AC-SEC-API-06-07): a probe that returns false, raises or times out makes the answer not ready; an error inside the check itself is also not ready, never ready by default.<br>3. Return `HealthStatus(ready)`. Detail (which probe failed) goes to the log with the request id, not to the body (Appendix B 6). |
| Depends on | ST-API06-002-BE-02 `ReadinessProbePort`; Reuse `LogMaskingService.filter` (EPIC-SEC-01); this card writes the story's tests first |
| Test first | `TC-API06-002-C02` in `backend/tests/api/test_health_routes.py`; `TC-API06-002-J01` in `backend/libs/observability/services/test_health_service.py`; `TC-API06-002-J02` in `backend/libs/observability/services/test_health_service.py`; `TC-API06-002-P01` in `backend/tests/api/test_health_routes.py`; `TC-API06-002-P02` in `backend/tests/api/test_health_routes.py`; `TC-API06-002-S01` in `backend/tests/security/test_ops_security.py`<br>This card closes the story's tests: every other card of the story starts from this list. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 slice A, steps table |
| OWASP | A04 · AC-SEC-API-06-07 · A failure inside the readiness check answers not ready (503), never ready by default |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S01 of AC-SEC-API-06-07 passes, and `@owasp A04 AC-SEC-API-06-07` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-002-BE-04 ModelsLoadedProbe (util, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/utils/readiness_probes_util.py` (New) |
| Classes and methods | `ModelsLoadedProbe`: `check`; `DatabaseProbe`: `check` |
| What to do | **`ModelsLoadedProbe.check`**<br>1. Ask `libs.ml_runtime` through its door whether the detector, pose, embedder and live-person models are loaded and their checksums matched at start-up. False while warming (AC-API-06-03).<br>**`DatabaseProbe.check`**<br>1. Run one trivial query through `libs.database` with a short timeout; any error is false. |
| Depends on | Reuse ModelIntegrityCheck.verify (EPIC-SEC-01); ST-API06-002-BE-03 (the story's tests are written first) |
| Test first | `TC-API06-002-J02` in `backend/libs/observability/services/test_health_service.py`; `TC-API06-002-P02` in `backend/tests/api/test_health_routes.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 slice A, steps table |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-002-BE-05 AdminDatabaseProbe (util, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/utils/readiness_probes_util.py` (New) |
| Classes and methods | `AdminDatabaseProbe`: `check` |
| What to do | 1. `AdminDatabaseProbe.check` in `admin_api`: one trivial query through `libs.database` with a short timeout; any error is false (blue: probes for `admin_api`). |
| Depends on | ST-API06-002-BE-03 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/apps/admin_api/utils/test_readiness_probes_util.py` (no case id of its own; carries US-API06-002). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 slice A |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-API06-002-BE-01 | - | supporting | `backend/libs/observability/models/health_status_model.py` | 6.1 slice A |
| ST-API06-002-BE-02 | - | supporting | `backend/libs/observability/ports/readiness_probe_port.py` | 6.1 slice A |
| ST-API06-002-BE-03 | AC-API-06-02, AC-SEC-API-06-07 | TC-API06-002-C02, TC-API06-002-J01, TC-API06-002-J02, TC-API06-002-P01, TC-API06-002-P02, TC-API06-002-S01 | `backend/libs/observability/services/health_service.py` | 6.1 slice A |
| ST-API06-002-BE-04 | AC-API-06-03 | TC-API06-002-J02, TC-API06-002-P02 | `backend/apps/recognition_api/utils/readiness_probes_util.py` | 6.1 slice A |
| ST-API06-002-BE-05 | - | supporting | `backend/apps/admin_api/utils/readiness_probes_util.py` | 6.1 slice A |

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
| 1 | What readiness checks (LLD point 6) | {blue}Models loaded and database reachable; Redis and the queue shown on an internal route only.{/blue} | Open: suggested answer applies |
| 2 | Probes on `admin_api` as well (LLD point 8) | {blue}Same three routes on both apps (rows in slice A are blue).{/blue} | Open: suggested answer applies |
| 3 | Plain value objects (`HealthStatus`, `ReportJobMessage`) in `libs/*/models/` (LLD point 23) | {blue}Allow them (no database import) or move to a `values/` folder; confirm with the structure checker.{/blue} | Open: suggested answer applies |
| 4 | Method names of the platform classes (`is_public`, `assert_inventory`, `allows`, `record`, `mask`, `hit`) (LLD point 24) | {blue}Align this LLD with the LLD of EPIC-SEC-01 when it is published.{/blue} | Open: suggested answer applies |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task id of the LLD; pseudo-code not yet written (pass 2) | Deepmindz |
