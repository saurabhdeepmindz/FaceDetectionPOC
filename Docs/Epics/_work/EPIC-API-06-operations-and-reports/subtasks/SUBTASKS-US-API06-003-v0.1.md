# Sub-tasks US-API06-003 Metrics route in Prometheus format (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Colour rule: black is stated or agreed; {blue}blue is Suggested, to confirm{/blue}. Paths are relative to `source-code/`. Tests: J unit (pytest, beside the code), P API test in `tests/api`, E journey (pytest with httpx in `tests/e2e`, DR-19), C contract, S security (`tests/security`).

## 1. Purpose and status

As a Platform operator I want a metrics route with counts, errors, spoof counters and latency, so that the monitoring tool can raise alerts.

| Item | Value |
|---|---|
| Story | US-API06-003 Metrics route in Prometheus format |
| Epic | EPIC-API-06 Operations and reports |
| Story type | BE (back end; no screen) |
| Built from | LLD EPIC-API-06 v0.1 (slices B), stories v0.1, decision register DR-01 to DR-22 (the register wins where it differs) |
| Contracts | C-API06-03 |
| Sub-tasks | 4 (ST-API06-003-BE-01 to ST-API06-003-BE-04) |
| Criteria | 4 (2 functional, 2 security) |
| Version and status | v0.1, draft. Pass 1: pseudo-code is not yet written (pass 2 follows the LLD acceptance). |

## 2. Acceptance criteria and tests

Each criterion has its tests named; the card that makes it pass is in the last column. Every test is written first. A criterion that no card names on its own is made to pass by the card that closes the story's tests (**ST-API06-003-BE-02**).

| Story criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API06-003-01 | AC-API-06-04 | Given the service has served checks, when `GET /metrics` is called by the monitoring tool, then it returns the metrics in Prometheus text format, including request counts, errors, spoof counters and latency histograms (HLD 15 observability). | `TC-API06-003-J01`, `TC-API06-003-P01` | ST-API06-003-BE-02 |
| SC-API06-003-02 | AC-API-06-09 | Given a check has completed, when `/metrics` is read, then each stage time is recorded in a histogram, labelled by stage and without tenant secrets or personal data. | `TC-API06-003-J02`, `TC-API06-003-P02` | ST-API06-003-BE-02 |
| SC-API06-003-03 | AC-SEC-API-06-02 (security) | {blue}Given a caller from the public internet, when it calls `/metrics`, then the call is refused unless it comes from the monitoring network or carries a monitoring credential. | `TC-API06-003-S01` | ST-API06-003-BE-03 |
| SC-API06-003-04 | AC-SEC-API-06-04 (security) | Given the metrics, headers and logs of any call, when they are scanned, then no image, template, key, token, employee name or employee id appears as a value or label. | `TC-API06-003-S02` | ST-API06-003-BE-02 |

Contract tests of the story (letter C):

| Contract | Test case | Written in | Made to pass by |
|---|---|---|---|
| C-API06-03 | `TC-API06-003-C03` | `backend/tests/api/test_health_routes.py` | ST-API06-003-BE-02 |

Test layers: J is a pytest unit test beside the code; P an API test in `backend/tests/api`; E a pytest journey with httpx in `backend/tests/e2e` (DR-19); C a contract check through the API client; S a security test in `backend/tests/security`, saved under `.../test-results/security/`. Supporting tests without a case id of their own are allowed; they carry the story and the criterion.

## 3. What must exist first

The LLD of EPIC-API-06 reserves no foundation sub-tasks (no story number 000). What this story needs is already built, is built by another epic, or has a stand-in.

| Needed first | Used by cards | If it is not built yet |
|---|---|---|
| Reuse `AuditService.record` (EPIC-SEC-01) | ST-API06-003-BE-03 | build it in its own epic first, or use the stand-in below |
| ST-API06-005-BE-01 `StageName` | ST-API06-003-BE-02 | build that card first (LLD build order) |

Stand-ins from the LLD (section 8.1) for the slices of this story:

| Needs | From | Stand-in until it exists |
|---|---|---|
| Guards, route registry, validator, repeat protection, audit, log masking, queue schema, no-store header, outside-call client | EPIC-SEC-01 | fakes in `tests/api/support` |
| Monitoring tool and load balancer; alert owner | platform operations | none needed |

## 4. Work order (test first)

Step 1 writes the failing tests of the whole story. After that every card starts by writing its own tests from that list, then writes its code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-API06-003-BE-02 | `TC-API06-003-C03`, `TC-API06-003-J01`, `TC-API06-003-J02`, `TC-API06-003-P01`, `TC-API06-003-P02`, `TC-API06-003-S01`, `TC-API06-003-S02` (the full list of the story) | service `metrics_service.py` (MetricsService) |
| 2 | ST-API06-003-BE-01 | supporting test (no case id) | config `observability.py` (ObservabilitySettings) |
| 3 | ST-API06-003-BE-03 | `TC-API06-003-S01` | policy `metrics_access_policy.py` (MetricsAccessPolicy) |
| 4 | ST-API06-003-BE-04 | supporting test (no case id) | dependency `metrics_access_dependency.py` (MetricsAccessDependency) |

## 5. The sub-tasks

### ST-API06-003-BE-01 ObservabilitySettings (config, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/config/observability.py` (New) |
| Classes and methods | `ObservabilitySettings` |
| What to do | 1. Write `ObservabilitySettings` in `backend/config/observability.py`: `metrics_allowed_networks`, the name of the environment value that holds the monitoring credential, the fixed list of label names, the probe timeout (suggested 1 second) and the public-route limit (suggested 60 per source per minute).<br>2. Values come from the environment; no secret is kept in the file. |
| Depends on | ST-API06-003-BE-02 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/config/test_observability.py` (no case id of its own; carries US-API06-003). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 slice B |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-003-BE-02 MetricsService (service, new)

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/observability/services/metrics_service.py` (Reuse (EPIC-SEC-01, per DR-10)) |
| Classes and methods | `MetricsService`: `observe_request`, `observe_stage`, `count_spoof`, `render` |
| What to do | **`MetricsService.observe_request`**<br>1. Count a request by route template (never the raw path), method and status class; count errors by route and code.<br>2. Control (A02, AC-SEC-API-06-04): the label names are a fixed list; a tenant id, key id, employee name or id is never a label or a value.<br>**`MetricsService.observe_stage`**<br>1. Record a stage time in the histogram `fdapi_stage_seconds`, label `stage` from `StageName` only (AC-API-06-09). `count_spoof` counts spoof refusals by code.<br>**`MetricsService.render`**<br>1. Render all counters and histograms as Prometheus text; nothing else is added (no host name, no environment detail).<br>Per DR-10 the class belongs to EPIC-SEC-01. This card checks that `observe_request`, `observe_stage`, `count_spoof` and `render` exist and keep the fixed label list; any gap is closed in EPIC-SEC-01. |
| Depends on | ST-API06-005-BE-01 `StageName`; this card writes the story's tests first |
| Test first | `TC-API06-003-C03` in `backend/tests/api/test_health_routes.py`; `TC-API06-003-J01` in `backend/libs/observability/services/test_metrics_service.py`; `TC-API06-003-J02` in `backend/libs/observability/services/test_metrics_service.py`; `TC-API06-003-P01` in `backend/tests/api/test_health_routes.py`; `TC-API06-003-P02` in `backend/tests/api/test_health_routes.py`; `TC-API06-003-S01` in `backend/tests/security/test_ops_security.py`; `TC-API06-003-S02` in `backend/tests/security/test_ops_security.py`<br>This card closes the story's tests: every other card of the story starts from this list. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 slice B, steps table |
| OWASP | A02 · AC-SEC-API-06-04 · No image, template, key, token, employee name or id appears in metrics, headers or logs |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S02 of AC-SEC-API-06-04 passes, and `@owasp A02 AC-SEC-API-06-04` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the register rule DR-10 is applied; class under 250 lines, method under 30 |

### ST-API06-003-BE-03 MetricsAccessPolicy (policy, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/observability/policies/metrics_access_policy.py` (New) |
| Classes and methods | `MetricsAccessPolicy`: `allows` |
| What to do | **`MetricsAccessPolicy.allows`**<br>1. {blue}Control (A01, A05, AC-SEC-API-06-02): allow when the source address is inside `metrics_allowed_networks`, or the request carries the monitoring credential (a bearer value compared in constant time with the value from the environment). Otherwise 403 `FORBIDDEN` (or 401 with no credential) and a security-log entry.{/blue} |
| Depends on | Reuse `AuditService.record` (EPIC-SEC-01); ST-API06-003-BE-02 (the story's tests are written first) |
| Test first | `TC-API06-003-S01` in `backend/tests/security/test_ops_security.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 slice B, steps table |
| OWASP | A01 · AC-SEC-API-06-02 · {blue}`/metrics` is refused unless the call comes from the monitoring network or carries the monitoring credential{/blue} |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S01 of AC-SEC-API-06-02 passes, and `@owasp A01 AC-SEC-API-06-02` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-003-BE-04 MetricsAccessDependency (dependency, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/dependencies/metrics_access_dependency.py` (New) |
| Classes and methods | `MetricsAccessDependency`: `__call__` |
| What to do | **`MetricsAccessDependency.__call__`**<br>1. {blue}Call the policy; the route `/metrics` answers only on its own path.{/blue}<br>2. Production profile: no `/metrics` on any other path (AC-SEC-API-06-05). |
| Depends on | ST-API06-003-BE-03 `MetricsAccessPolicy`; ST-API06-003-BE-02 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/apps/recognition_api/dependencies/test_metrics_access_dependency.py` (no case id of its own; carries US-API06-003). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 slice B, steps table |
| Prevention checks | Branch table: 403 or 401 refused with a log entry; allowed network; valid credential; other paths, each with its own case (ids under Test first); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-API06-003-BE-01 | - | supporting | `backend/config/observability.py` | 6.2 slice B |
| ST-API06-003-BE-02 | AC-API-06-04, AC-API-06-09, AC-SEC-API-06-04 | TC-API06-003-C03, TC-API06-003-J01, TC-API06-003-J02, TC-API06-003-P01, TC-API06-003-P02, TC-API06-003-S01, TC-API06-003-S02 | `backend/libs/observability/services/metrics_service.py` | 6.2 slice B |
| ST-API06-003-BE-03 | AC-SEC-API-06-02 | TC-API06-003-S01 | `backend/libs/observability/policies/metrics_access_policy.py` | 6.2 slice B |
| ST-API06-003-BE-04 | - | supporting | `backend/apps/recognition_api/dependencies/metrics_access_dependency.py` | 6.2 slice B |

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
| 1 | ST-API06-003-BE-02: the register DR-10 differs from the LLD. LLD says: new in this epic. | Follow the register: `MetricsService` belongs to EPIC-SEC-01 and other epics list it as Reuse. | Decided (DR-10) |
| 2 | Who may read `/metrics` (LLD point 5) | {blue}Monitoring network or a monitoring credential; add `/metrics` to the baseline with this rule.{/blue} | Open: suggested answer applies |
| 3 | Metric names, label rules, stage names; timings for identify and liveness (LLD point 7) | {blue}Labels: route template, status class, stage; stages decode, gate, liveness, embed, match, decide; add the block to identify and liveness in Annex D.3; names fixed in the OpenAPI file.{/blue} | Open: suggested answer applies |
| 4 | Metric names and the histogram buckets (LLD point 22) | {blue}Names `fdapi_requests_total`, `fdapi_errors_total`, `fdapi_spoof_total`, `fdapi_stage_seconds`; buckets chosen at the first load test (EPIC-API-09).{/blue} | Open: suggested answer applies |
| 5 | Method names of the platform classes (`is_public`, `assert_inventory`, `allows`, `record`, `mask`, `hit`) (LLD point 24) | {blue}Align this LLD with the LLD of EPIC-SEC-01 when it is published.{/blue} | Open: suggested answer applies |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task id of the LLD; pseudo-code not yet written (pass 2) | Deepmindz |
