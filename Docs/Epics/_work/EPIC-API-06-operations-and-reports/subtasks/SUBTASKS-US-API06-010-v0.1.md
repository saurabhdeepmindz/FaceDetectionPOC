# Sub-tasks US-API06-010 Monitoring hook-up: load balancer and metrics scraper (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Colour rule: black is stated or agreed; {blue}blue is Suggested, to confirm{/blue}. Paths are relative to `source-code/`. Tests: J unit (pytest, beside the code), P API test in `tests/api`, E journey (pytest with httpx in `tests/e2e`, DR-19), C contract, S security (`tests/security`).

## 1. Purpose and status

As a Platform operator I want the load balancer and monitoring tool connected to the health and metrics routes, so that traffic goes only to ready instances and alerts fire on latency, errors and spoof counters.

| Item | Value |
|---|---|
| Story | US-API06-010 Monitoring hook-up: load balancer and metrics scraper |
| Epic | EPIC-API-06 Operations and reports |
| Story type | INT (integration; no screen) |
| Built from | LLD EPIC-API-06 v0.1 (slices F), stories v0.1, decision register DR-01 to DR-22 (the register wins where it differs) |
| Contracts | none owned (test, document or integration story) |
| Sub-tasks | 3 (ST-API06-010-IN-01 to ST-API06-010-IN-03) |
| Criteria | 2 (2 functional, 0 security) |
| Version and status | v0.1, draft. Pass 1: pseudo-code is not yet written (pass 2 follows the LLD acceptance). |

## 2. Acceptance criteria and tests

Each criterion has its tests named; the card that makes it pass is in the last column. Every test is written first. A criterion that no card names on its own is made to pass by the card that closes the story's tests (**ST-API06-010-IN-03**).

| Story criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API06-010-01 | AC-API-06-03 | Given the models are not yet loaded (start-up warm-up) or the database cannot be reached, when `GET /health/ready` is called, then it answers 503 with a status and no internal detail, so a load balancer holds back traffic (HLD 15.2 risk 5). | `TC-API06-010-P01`, `TC-API06-010-E01` | ST-API06-010-IN-03 |
| SC-API06-010-02 | AC-API-06-04 | Given the service has served checks, when `GET /metrics` is called by the monitoring tool, then it returns the metrics in Prometheus text format, including request counts, errors, spoof counters and latency histograms (HLD 15 observability). | `TC-API06-010-P02`, `TC-API06-010-E02` | ST-API06-010-IN-03 |

Contract tests of the story (letter C):

| Contract | Test case | Written in | Made to pass by |
|---|---|---|---|
| C-API06-01 | `TC-API06-010-C01` | `backend/tests/e2e/test_monitoring_hookup.py` | ST-API06-010-IN-03 |
| C-API06-02 | `TC-API06-010-C02` | `backend/tests/e2e/test_monitoring_hookup.py` | ST-API06-010-IN-03 |
| C-API06-03 | `TC-API06-010-C03` | `backend/tests/e2e/test_monitoring_hookup.py` | ST-API06-010-IN-03 |

Test layers: J is a pytest unit test beside the code; P an API test in `backend/tests/api`; E a pytest journey with httpx in `backend/tests/e2e` (DR-19); C a contract check through the API client; S a security test in `backend/tests/security`, saved under `.../test-results/security/`. Supporting tests without a case id of their own are allowed; they carry the story and the criterion.

## 3. What must exist first

The LLD of EPIC-API-06 reserves no foundation sub-tasks (no story number 000). What this story needs is already built, is built by another epic, or has a stand-in.

| Needed first | Used by cards | If it is not built yet |
|---|---|---|
| ST-API06-002-BE-03 `HealthService` | ST-API06-010-IN-03 | build that card first (LLD build order) |
| ST-API06-003-BE-03 `MetricsAccessPolicy` | ST-API06-010-IN-03 | build that card first (LLD build order) |

Stand-ins from the LLD (section 8.1) for the slices of this story:

| Needs | From | Stand-in until it exists |
|---|---|---|
| Guards, route registry, validator, repeat protection, audit, log masking, queue schema, no-store header, outside-call client | EPIC-SEC-01 | fakes in `tests/api/support` |
| Monitoring tool and load balancer; alert owner | platform operations | none needed |

## 4. Work order (test first)

Step 1 writes the failing tests of the whole story. After that every card starts by writing its own tests from that list, then writes its code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-API06-010-IN-03 | `TC-API06-010-C01`, `TC-API06-010-C02`, `TC-API06-010-C03`, `TC-API06-010-E01`, `TC-API06-010-E02`, `TC-API06-010-P01`, `TC-API06-010-P02` (the full list of the story) | test `test_monitoring_hookup.py` |
| 2 | ST-API06-010-IN-01 | supporting test (no case id) | script `Dockerfile` |
| 3 | ST-API06-010-IN-02 | supporting test (no case id) | doc `MONITORING-HOOKUP-v0.1.md` |

## 5. The sub-tasks

### ST-API06-010-IN-01 Dockerfile (script, extend)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/Dockerfile` (Extend) |
| Classes and methods | container file: adds a HEALTHCHECK on `/health/live` |
| What to do | 1. Add a `HEALTHCHECK` to `backend/Dockerfile` that calls `/health/live`.<br>2. It must not call `/health/ready` (a cold container is alive but not ready). |
| Depends on | ST-API06-010-IN-03 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/tests/e2e/test_monitoring_hookup.py` (no case id of its own; carries US-API06-010). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 slice F |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-010-IN-02 MONITORING-HOOKUP-v0.1.md (doc, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `docs/ops/MONITORING-HOOKUP-v0.1.md` (New) |
| Classes and methods | document: probe paths, scrape interval, alert owner |
| What to do | 1. Write `docs/ops/MONITORING-HOOKUP-v0.1.md`: the probe paths (`/health/live`, `/health/ready`), the scrape path and interval for `/metrics`, the allowed network and the credential name, and the alert owner (Requires Customer Input).<br>2. Add the refusal alert of DR-18: 20 refusals from one key in 5 minutes (suggested value, kept in settings). |
| Depends on | ST-API06-010-IN-03 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/tests/e2e/test_monitoring_hookup.py` (no case id of its own; carries US-API06-010). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 slice F |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the register rule DR-18 is applied; class under 250 lines, method under 30 |

### ST-API06-010-IN-03 test_monitoring_hookup.py (test, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/e2e/test_monitoring_hookup.py` (New) |
| Classes and methods | test file |
| What to do | **`test_monitoring_hookup`**<br>1. Start the container cold: `/health/live` is 200 at once; `/health/ready` is 503 until warm-up ends, then 200 (AC-API-06-03).<br>2. Run a scrape of `/metrics` from the allowed network; check the text format and that a probe from outside is refused.<br>3. Record the alert owner in the runbook (Requires Customer Input). |
| Depends on | ST-API06-002-BE-03 `HealthService`; ST-API06-003-BE-03 `MetricsAccessPolicy`; this card writes the story's tests first |
| Test first | `TC-API06-010-C01` in `backend/tests/e2e/test_monitoring_hookup.py`; `TC-API06-010-C02` in `backend/tests/e2e/test_monitoring_hookup.py`; `TC-API06-010-C03` in `backend/tests/e2e/test_monitoring_hookup.py`; `TC-API06-010-E01` in `backend/tests/e2e/test_monitoring_hookup.py`; `TC-API06-010-E02` in `backend/tests/e2e/test_monitoring_hookup.py`; `TC-API06-010-P01` in `backend/tests/e2e/test_monitoring_hookup.py`; `TC-API06-010-P02` in `backend/tests/e2e/test_monitoring_hookup.py`<br>This card closes the story's tests: every other card of the story starts from this list. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 slice F, steps table |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the register rule DR-19 is applied; class under 250 lines, method under 30 |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-API06-010-IN-01 | - | supporting | `backend/Dockerfile` | 6.9 slice F |
| ST-API06-010-IN-02 | - | supporting | `docs/ops/MONITORING-HOOKUP-v0.1.md` | 6.9 slice F |
| ST-API06-010-IN-03 | AC-API-06-03, AC-API-06-04 | TC-API06-010-C01, TC-API06-010-C02, TC-API06-010-C03, TC-API06-010-E01, TC-API06-010-E02, TC-API06-010-P01, TC-API06-010-P02 | `backend/tests/e2e/test_monitoring_hookup.py` | 6.9 slice F |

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
| 1 | ST-API06-010-IN-02: the register DR-18 differs from the LLD. LLD says: the alert owner is named, no alert rule is given. | Follow the register: refusal alert at 20 refusals from one key in 5 minutes (suggested value, in settings). | Decided (DR-18) |
| 2 | ST-API06-010-IN-03: the register DR-19 differs from the LLD. LLD says: section 10 says Playwright for E. | Follow the register: API-only epics use pytest journeys with httpx in `backend/tests/e2e`; the test letter E is kept. | Decided (DR-19) |
| 3 | Who may read `/metrics` (LLD point 5) | {blue}Monitoring network or a monitoring credential; add `/metrics` to the baseline with this rule.{/blue} | Open: suggested answer applies |
| 4 | No workflow for FR-025 or FR-026 (LLD point 14) | {blue}Add an operations workflow if ABC wants one.{/blue} | Open: suggested answer applies |
| 5 | The alert owner is not named (Requires Customer Input). | {blue}Ask the operations owner; record the name in the runbook; the refusal alert rule is DR-18.{/blue} | Open: suggested answer applies |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task id of the LLD; pseudo-code not yet written (pass 2) | Deepmindz |
