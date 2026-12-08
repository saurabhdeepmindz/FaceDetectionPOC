# Sub-tasks US-SEC01-019 Audit and logging: alerts, one log store and an incident plan - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-SEC01-019 Audit and logging: alerts, one log store and an incident plan (BE) |
| Epic | EPIC-SEC-01 Security baseline |
| Built from | `LLD-EPIC-SEC-01-security-baseline-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 6 (019-BE-01, 019-BE-02, 019-BE-03, 019-BE-04, 019-BE-05, 019-BE-06) |
| Cards changed by the register | 2 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a Deepmindz DevOps engineer I want repeated failed sign-ins or unusual key use to raise an alert, all logs to go to one store that the writing services cannot change and that keeps 3 months, and a short written incident plan walked through once before go-live.

## 2. Acceptance criteria and tests

Test case ids: `TC-SEC01-019-<letter><nn>`. S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-SEC01-019-01 | AC-SEC-PLT-49 (security) | {blue}Given repeated failed sign-ins or unusual key use passing the stated threshold, when it happens, then an alert is raised to the named owner.{/blue} | TC-SEC01-019-S01 | `TC-SEC01-019-S01`: `backend/tests/security/test_alert_rules.py`, `backend/tests/security/test_log_store_settings.py` (ST-SEC01-019-BE-05) (case names to be fixed from the criterion at pass 2) | ST-SEC01-019-BE-01, ST-SEC01-019-BE-05 |
| AC-SEC01-019-02 | AC-SEC-PLT-50 (security) | {blue}Given the logs of every service, when the settings are read, then they go to one store, cannot be changed by the services that write them, and are kept for 3 months (T-D4).{/blue} | TC-SEC01-019-S02 | `TC-SEC01-019-S02`: `backend/tests/security/test_alert_rules.py`, `backend/tests/security/test_log_store_settings.py` (ST-SEC01-019-BE-05) (case names to be fixed from the criterion at pass 2) | ST-SEC01-019-BE-05 |
| AC-SEC01-019-03 | AC-SEC-PLT-51 (security) | {blue}Given a suspected security event, when the team needs to act, then a short written plan names the owner, steps, contacts and evidence to keep, and it was walked through once before go-live.{/blue} | TC-SEC01-019-S03 | `TC-SEC01-019-S03`: `docs/modules/SEC/INCIDENT-PLAN-v0.1.md` (ST-SEC01-019-BE-06): `walk_through` | ST-SEC01-019-BE-06 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| ST-SEC01-028-IN-01 | US-SEC01-028 - SecurityTestKit | ST-SEC01-019-BE-05 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-SEC01-019-BE-05: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-SEC01-019-BE-05 | TC-SEC01-019-S01, TC-SEC01-019-S02 (all cases of the story, as placeholders) | `backend/tests/security/test_alert_rules.py` |
| 2 | ST-SEC01-019-BE-01 | TC-SEC01-019-S01; unit file `test_metrics_service.py` | MetricsService, TracingService |
| 3 | ST-SEC01-019-BE-02 | unit file `test_security_log_service.py` | SecurityLogService, LogSinkPort |
| 4 | ST-SEC01-019-BE-03 | supporting test only | LogSettings |
| 5 | ST-SEC01-019-BE-04 | supporting test only | (alert rules) |
| 6 | ST-SEC01-019-BE-06 | TC-SEC01-019-S03 | IncidentPlanDocument |

## 5. The sub-tasks

### ST-SEC01-019-BE-01 - MetricsService, TracingService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/observability/services/metrics_service.py` - New<br>`backend/libs/observability/services/tracing_service.py` - New<br>`backend/libs/observability/services/test_metrics_service.py` - New (unit test beside the class) |
| Classes and methods | **MetricsService**, **TracingService**: `count_failed_sign_in(role_scope)`, `count_key_rejected(reason)`, `count_refusal(route)`; `new_request_id()`, `accept_request_id(header)` (validated, else new) |
| What to do | 1. Write the unit test file `backend/libs/observability/services/test_metrics_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/observability/services/metrics_service.py`; Create `backend/libs/observability/services/tracing_service.py`.<br>3. Build what the LLD names: MetricsService, TracingService: `count_failed_sign_in(role_scope)`, `count_key_rejected(reason)`, `count_refusal(route)`; `new_request_id()`, `accept_request_id(header)` (validated, else new).<br>4. Steps of `MetricsService.count_failed_sign_in` (LLD 6.4): 1. Increment `fdapi_failed_sign_in_total{role_scope}`; alert rules read it<br>5. **Register DR-10:** `MetricsService` belongs to this epic (DR-10). `TracingService` calls `SafeHeaderService` of EPIC-API-05; DR-10 names EPIC-API-06 next to `TracingService`, so the owner of `TracingService` is an open point.<br>6. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/libs/observability/services/test_metrics_service.py` (supporting, no TC id; carries US-SEC01-019 and the criterion).<br>`TC-SEC01-019-S01` (AC-SEC-PLT-49) in `backend/tests/security/test_alert_rules.py`, `backend/tests/security/test_log_store_settings.py` (card ST-SEC01-019-BE-05) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 steps table (`MetricsService.count_failed_sign_in`) |
| OWASP | {blue}A09 · AC-SEC-PLT-49 · Alert on repeated failed sign-ins or unusual key use (MetricsService.count_failed_sign_in){/blue} |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-49` passes, and `@owasp A09 AC-SEC-PLT-49` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-019-BE-02 - SecurityLogService, LogSinkPort

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/observability/services/security_log_service.py` - New<br>`backend/libs/observability/ports/log_sink_port.py` - New<br>`backend/libs/observability/services/test_security_log_service.py` - New (unit test beside the class) |
| Classes and methods | **SecurityLogService**, **LogSinkPort**: `refusal(request_ctx, reason)`, `sign_in(result)`; `LogSinkPort.write(line)`; stand-in `StdoutLogSink` writes JSON lines to standard output |
| What to do | 1. Write the unit test file `backend/libs/observability/services/test_security_log_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/observability/services/security_log_service.py`; Create `backend/libs/observability/ports/log_sink_port.py`.<br>3. Build what the LLD names: SecurityLogService, LogSinkPort: `refusal(request_ctx, reason)`, `sign_in(result)`; `LogSinkPort.write(line)`; stand-in `StdoutLogSink` writes JSON lines to standard output.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/libs/observability/services/test_security_log_service.py` (supporting, no TC id; carries US-SEC01-019 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-019-BE-03 - LogSettings

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/config/log_settings.py` - New |
| Classes and methods | **LogSettings**: `log_retention_days=90`, `audit_retention_months=12`, sink name; checked by `LogStoreSettingsCheck` |
| What to do | 1. Create `backend/config/log_settings.py`.<br>2. Build what the LLD names: LogSettings: `log_retention_days=90`, `audit_retention_months=12`, sink name; checked by `LogStoreSettingsCheck`.<br>3. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-019-BE-05 (LogStoreSettingsCheck) |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a pytest unit test beside the class{/blue} that carries US-SEC01-019; the story's cases are closed in ST-SEC01-019-BE-05. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table row (no steps table for this card) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-019-BE-04 - (alert rules)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `deploy/monitoring/security_alerts.rules.yml` - New |
| Classes and methods | (alert rules): failed sign-ins over N in M minutes; unusual key use (rejected-key rate); audit chain broken; mail to the operations list |
| What to do | 1. Create `deploy/monitoring/security_alerts.rules.yml`.<br>2. Build what the LLD names: (alert rules): failed sign-ins over N in M minutes; unusual key use (rejected-key rate); audit chain broken; mail to the operations list.<br>3. **Register DR-21:** File is `deploy/monitoring/security_alerts.rules.yml` (new top-level folder `deploy/monitoring/`). The unusual-key-use rule starts at 20 refusals from one key in 5 minutes (DR-18, a setting). |
| Depends on | none inside this epic; skeleton files only |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a pytest unit test beside the class{/blue} that carries US-SEC01-019; the story's cases are closed in ST-SEC01-019-BE-05. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table row (no steps table for this card) |
| Done when | pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: compare days and times through `ClockService` (the shared day helper); {blue}a case with the clock at 23:00 local time{/blue} |


### ST-SEC01-019-BE-05 - AlertRulesCheck, LogStoreSettingsCheck

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_alert_rules.py` - New<br>`backend/tests/security/test_log_store_settings.py` - New |
| Classes and methods | **AlertRulesCheck**, **LogStoreSettingsCheck**: `verify(rules_path)` rules exist with owner and threshold; `verify(settings)` one sink, write-only role named, 90 days |
| What to do | 1. Create `backend/tests/security/test_alert_rules.py`, `backend/tests/security/test_log_store_settings.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | ST-SEC01-028-IN-01 (SecurityTestKit) - story 028 |
| Test first | This card holds the tests; write them first.<br>`TC-SEC01-019-S01` (AC-SEC-PLT-49): see Classes and methods<br>`TC-SEC01-019-S02` (AC-SEC-PLT-50): see Classes and methods<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table row (no steps table for this card) |
| OWASP | {blue}A09 · AC-SEC-PLT-49 · Alert rules exist with an owner and a threshold (AlertRulesCheck.verify){/blue}<br>{blue}A09 · AC-SEC-PLT-50 · One write-only log store, 3 months kept (LogStoreSettingsCheck.verify){/blue} |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-019-S01, TC-SEC01-019-S02, TC-SEC01-019-S03; the security test `S01` of `AC-SEC-PLT-49` passes, and `@owasp A09 AC-SEC-PLT-49` is in the class block of the pseudo-code; the security test `S02` of `AC-SEC-PLT-50` passes, and `@owasp A09 AC-SEC-PLT-50` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-019-BE-06 - IncidentPlanDocument

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `docs/modules/SEC/INCIDENT-PLAN-v0.1.md` - New<br>`docs/modules/SEC/incident-walkthrough-record.md` - New |
| Classes and methods | **IncidentPlanDocument**: `walk_through(date, attendees)` records the walk-through; first text is Appendix B of this LLD |
| What to do | 1. Write `docs/modules/SEC/INCIDENT-PLAN-v0.1.md`. The first text is the LLD appendix named in the row above; record the review or walk-through (date and attendees) in the file. |
| Depends on | none inside this epic; skeleton files only |
| Test first | `TC-SEC01-019-S03` (AC-SEC-PLT-51) in `docs/modules/SEC/INCIDENT-PLAN-v0.1.md` (card ST-SEC01-019-BE-06) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table row (no steps table for this card) |
| OWASP | {blue}A09 · AC-SEC-PLT-51 · Written incident plan walked through once before go-live (IncidentPlanDocument.walk_through){/blue} |
| Done when | the security test `S03` of `AC-SEC-PLT-51` passes, and `@owasp A09 AC-SEC-PLT-51` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-SEC01-019-BE-01 | AC-SEC01-019-01 | TC-SEC01-019-S01 | `backend/libs/observability/services/metrics_service.py` | EPIC-SEC-01 LLD 6.4 |
| ST-SEC01-019-BE-02 | - | - | `backend/libs/observability/services/security_log_service.py` | EPIC-SEC-01 LLD 6.4 |
| ST-SEC01-019-BE-03 | - | - | `backend/config/log_settings.py` | EPIC-SEC-01 LLD 6.4 |
| ST-SEC01-019-BE-04 | - | - | `infra/monitoring/security_alerts.rules.yml` | EPIC-SEC-01 LLD 6.4 |
| ST-SEC01-019-BE-05 | AC-SEC01-019-01, AC-SEC01-019-02 | TC-SEC01-019-S01, TC-SEC01-019-S02 | `backend/tests/security/test_alert_rules.py` | EPIC-SEC-01 LLD 6.4 |
| ST-SEC01-019-BE-06 | AC-SEC01-019-03 | TC-SEC01-019-S03 | `docs/modules/SEC/INCIDENT-PLAN-v0.1.md` | EPIC-SEC-01 LLD 6.4 |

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
| 1 | ST-SEC01-019-BE-01: register DR-10 applied. | {blue}`MetricsService` belongs to this epic (DR-10). `TracingService` calls `SafeHeaderService` of EPIC-API-05; DR-10 names EPIC-API-06 next to `TracingService`, so the owner of `TracingService` is an open point.{/blue} | Register DR-10 (decided) |
| 2 | ST-SEC01-019-BE-04: register DR-21 applied. LLD says: `infra/monitoring/security_alerts.rules.yml`. | {blue}Written as the register says: File is `deploy/monitoring/security_alerts.rules.yml` (new top-level folder `deploy/monitoring/`). The unusual-key-use rule starts at 20 refusals from one key in 5 minutes (DR-18, a setting).{/blue} | Register DR-21 (decided) |
| 3 | TBD-Future: log store depends on EPIC-API-08 (assumed interface in section 11) | {blue}Use the Suggested stand-in of the LLD (section 8); change by setting only{/blue} | Open |
| 4 | LLD point 27: `docs/modules/SEC/` is a new folder under `docs` | {blue}Accept (rule G1), it holds the three security documents and the evidence files{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
