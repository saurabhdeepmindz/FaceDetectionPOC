# Sub-tasks US-API03-008 Tenant Admin sees every live-person call and repeated spoof attempts in the log

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: this story has no screen.

## 1. Purpose and status

As a Tenant Admin, I want one unchangeable log entry for every live-person or challenge call and an alert when one key causes repeated spoof refusals, so that I can see who tried what.

This document breaks the story into sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are never changed here. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API03-008 Tenant Admin sees every live-person call and repeated spoof attempts in the log |
| Epic | EPIC-API-03 Live-person check |
| Story type | BE (back end) |
| Built from | LLD-EPIC-API-03-live-person-check-v0.1.md (sections 6, 7a, 8, 10); stories.json v0.1; epic.json v0.1; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01..DR-22; the register wins where it differs) |
| Contracts | owns: none; uses: C-API03-01 |
| Sub-tasks | 4 (`ST-API03-008-BE-01` to `ST-API03-008-BE-04`) |
| Test cases | 5 (C, J, P, S) |
| Test-pack card | `ST-API03-008-BE-02` closes the story's tests |
| Version | v0.1, 5 Dec 2026, draft (pass 1: pseudo-code does not exist yet; it comes in pass 2 of the LLD) |

## 2. Acceptance criteria and tests

Test case id form: `TC-API03-008-<letter><nn>`. Letters: J unit test (pytest, beside the code), P API test (pytest with httpx), E journey (pytest with httpx, DR-19: no Playwright in an API-only epic), C contract test, S security test. Security criteria are counted apart: S01, S02, ... The J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API03-008-01 | AC-API-03-19 | one log row with outcome, tier, score and reason code is written without images; whether a standalone call counts against the monthly allowance is an open point (Q-014). | `TC-API03-008-J01` unit (pytest); `TC-API03-008-P01` API (pytest + httpx) | `ST-API03-008-BE-03` |
| AC-US-API03-008-02 | AC-SEC-API-03-10 | one log entry with time, tenant, key prefix, group, outcome, reason code, request ID and stage timings is written, without any image or template, and it cannot be changed afterwards; a refusal is logged as well as a success. | `TC-API03-008-S01` security (pytest) | `ST-API03-008-BE-03` |
| {blue}AC-US-API03-008-03{/blue} | AC-SEC-API-03-18 | {blue}an alert goes to the named owner and the repeated failures are visible in the log of the tenant; the key is not blocked by this alone.{/blue} | `TC-API03-008-S02` security (pytest) | `ST-API03-008-BE-01`, `ST-API03-008-BE-02`, `ST-API03-008-BE-04` |
| Contract of the story | C-API03-01 | Reply and errors match the OpenAPI file | `TC-API03-008-C01` contract (pytest) | `ST-API03-001-BE-09` |

Each security criterion is tested by one S case and is made true by the cards that carry an OWASP row.

## 3. What must exist first

The LLD reserves no foundation id with story number 000 for this epic. The thin foundation of slice 6.0 is reserved under story numbers (see the LLD file tables); the cards of this story need the items below. Platform classes are reused, never rebuilt.

| Needed | From | Why this story needs it |
|---|---|---|
| `ST-API03-001-BE-06` Standalone live-person pipeline | this epic, slice 6.1 (story US-API03-001) | Built first so the cards below can call it and the tests can run |
| Reuse MetricsService.raise_alert (EPIC-SEC-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |

## 4. Work order (test first)

Step 1 writes every test case of the story as a failing placeholder from the criteria (the test-pack card). Every later card starts by making its own tests real, then writes the code. The test-pack card is closed last, when all cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-API03-008-BE-02` | all test cases of the story: TC-API03-008-C01, TC-API03-008-J01, TC-API03-008-P01, TC-API03-008-S01, TC-API03-008-S02 | no production code yet: placeholders only |
| 2 | `ST-API03-008-BE-01` | `TC-API03-008-S02` | SpoofAttemptService.record_refusal; SpoofAttemptService._count_in_minute |
| 3 | `ST-API03-008-BE-03` | `TC-API03-008-J01`, `TC-API03-008-P01`, `TC-API03-008-S01` | CallRecordService.record |
| 4 | `ST-API03-008-BE-04` | `TC-API03-008-S02` | MetricsService.raise_alert |

## 5. The sub-tasks

### ST-API03-008-BE-01 SpoofAttemptService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/liveness/services/spoof_attempt_service.py` (New) |
| Classes and methods | SpoofAttemptService.record_refusal; SpoofAttemptService._count_in_minute |
| What to do | Write `SpoofAttemptService.record_refusal` and `_count_in_minute`.<br>Steps (from the LLD, plain words):<br>1. A spoof refusal is raised by the check; the pipeline calls this method with the tenant and key prefix. [calls LivenessOnlyPipelineService.run]<br>2. Count refusals of this key in the current minute (counter in the cache). [calls SpoofAttemptService._count_in_minute]<br>3. At 5 in a minute (suggested threshold, a setting) raise an alert to the owner. The refusals are already in the tenant's log; the key is not blocked. [calls MetricsService.raise_alert]<br>4. A cache failure here never changes the refusal: the call stays refused. [calls SpoofAttemptService.record_refusal]<br>**Register DR-18:** the refusal alert fires at 20 refusals from one key in 5 minutes (a setting). |
| Depends on | Reuse MetricsService.raise_alert (EPIC-SEC-01); `ST-API03-001-BE-06` |
| Test first | `TC-API03-008-S02` (AC-US-API03-008-03). Written in the files named by the test-pack card `ST-API03-008-BE-02` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5, table "Steps: SpoofAttemptService.record_refusal (US-API03-008; AC-SEC-API-03-18, blue)" |
| OWASP | A09 · AC-SEC-API-03-18 · Repeated spoof refusals from one key (5 in a minute) raise an alert to the owner and show in the tenant log; the key is not blocked by this alone |
| Done when | the cases TC-API03-008-S02 pass; the security test S02 of AC-SEC-API-03-18 passes, and `@owasp A09 AC-SEC-API-03-18` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Date rule: counts per minute window, not per day; test with the clock moved across the window edge and at 23:00 local time. Others: not applicable. |

### ST-API03-008-BE-02 Unit test of the spoof-attempt alert

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/liveness/services/test_spoof_attempt_service.py` (New) |
| Classes and methods | TestSpoofAttempts.test_alert_at_five_in_a_minute |
| What to do | Write the alert test first: below the threshold no alert; at the threshold one alert; a cache failure never changes the refusal.<br>**Register DR-18:** the test case uses 20 in 5 minutes (read from the setting). |
| Depends on | `ST-API03-008-BE-01` |
| Test first | Write first, from the criteria, as failing placeholders: `TC-API03-008-C01`, `TC-API03-008-J01`, `TC-API03-008-P01`, `TC-API03-008-S01`, `TC-API03-008-S02`. Files: J cases in `backend/libs/liveness/services/test_spoof_attempt_service.py` (ST-API03-008-BE-02); P cases in `backend/tests/api/test_liveness.py` (file reserved by ST-API03-014-IN-01; the card that needs it first creates it); S cases in {blue}`backend/tests/security/test_liveness_controls.py` (Suggested file: the LLD reserves no security test file for this story){/blue}, saved under `test-results/security/`; C case in `backend/tests/api/test_liveness_contract.py` (ST-API03-001-BE-09). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 file table (no steps table for this method) |
| Done when | every test case of the story is real and passes, and the results are saved under `test-results/` (security cases under `test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-008-BE-03 Wire CallRecordService for every live-person call

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | No new file (reuse). Built by: backend/libs/pipeline/services/call_record_service.py (EPIC-API-01; writes through CheckLogService of EPIC-TEN-07). Wired in: LivenessOnlyPipelineService.run and the challenge route (outcome, tier, score, reason, no image). Action: reuse and wire |
| Classes and methods | CallRecordService.record |
| What to do | Reuse `CallRecordService.record` (backend/libs/pipeline/services/call_record_service.py (EPIC-API-01; writes through CheckLogService of EPIC-TEN-07)). Do not rebuild it. Call it where the LLD says: LivenessOnlyPipelineService.run and the challenge route (outcome, tier, score, reason, no image). Write the test that proves the behaviour: One unchangeable log row per live-person or challenge call with outcome, tier, score band and reason code; no image.<br>**Per DR-12:** the log row goes through `CheckLogService` into `verification_logs` (migration 0013, EPIC-TEN-07); this epic adds no table and no migration; the row has no image or template. |
| Depends on | nothing in this story (platform stand-ins only) |
| Test first | `TC-API03-008-J01`, `TC-API03-008-P01`, `TC-API03-008-S01` (AC-US-API03-008-01, AC-US-API03-008-02). Written in the files named by the test-pack card `ST-API03-008-BE-02` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 file table (no steps table for this method) |
| OWASP | A09 · AC-SEC-API-03-10 · One unchangeable log row per live-person or challenge call with outcome, tier, score band and reason code; no image |
| Done when | the cases TC-API03-008-J01, TC-API03-008-P01, TC-API03-008-S01 pass; the security test S01 of AC-SEC-API-03-10 passes, and `@owasp A09 AC-SEC-API-03-10` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Rollback test: the log row is the only write; the story-012 test makes it fail and shows nothing is left (see ST-API03-012-BE-04). Others: not applicable. |

### ST-API03-008-BE-04 Wire MetricsService.raise_alert

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | No new file (reuse). Built by: backend/libs/observability/services/metrics_service.py (EPIC-SEC-01; method suggested). Wired in: SpoofAttemptService.record_refusal (alert to the named owner). Action: reuse and wire |
| Classes and methods | MetricsService.raise_alert |
| What to do | Reuse `MetricsService.raise_alert` (backend/libs/observability/services/metrics_service.py (EPIC-SEC-01; method suggested)). Do not rebuild it. Call it where the LLD says: SpoofAttemptService.record_refusal (alert to the named owner). Write the test that proves the behaviour.<br>**Per DR-10:** `MetricsService` belongs to EPIC-SEC-01; the alert threshold is read from a setting (DR-18). |
| Depends on | nothing in this story (platform stand-ins only) |
| Test first | `TC-API03-008-S02` (AC-US-API03-008-03). Written in the files named by the test-pack card `ST-API03-008-BE-02` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 file table (no steps table for this method) |
| Done when | the cases TC-API03-008-S02 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-API03-008-BE-01` | AC-US-API03-008-03 | TC-API03-008-S02 | backend/libs/liveness/services/spoof_attempt_service.py | LLD 6.5 |
| `ST-API03-008-BE-02` | AC-US-API03-008-03 | TC-API03-008-S02 | backend/libs/liveness/services/test_spoof_attempt_service.py | LLD 6.5 |
| `ST-API03-008-BE-03` | AC-US-API03-008-01, AC-US-API03-008-02 | TC-API03-008-J01, TC-API03-008-P01, TC-API03-008-S01 | CallRecordService.record | LLD 6.5 |
| `ST-API03-008-BE-04` | AC-US-API03-008-03 | TC-API03-008-S02 | MetricsService.raise_alert | LLD 6.5 |

## 7. Rules for the developer

- Start from the pseudo-code once pass 2 exists: copy it into the class, then write the code. Until then use the numbered steps of the card (taken from the LLD).
- Test first: write the card's test cases from the test-pack card before the code. A test that cannot fail is not a test.
- Update the LLD with the code: if the real method differs from the LLD, change the LLD in the same pull request.
- Status values in the class block: `pseudo` -> `elaborated` -> `built`. Do not mark `built` before the card's Done when is true.
- No secrets in logs, replies or tests: no photo, key secret, token, threshold or model name. Images stay in memory.
- Reuse the platform classes of EPIC-SEC-01 and the classes of the other epics named in the cards. Do not write a second copy (DR-01).
- Stand-ins (fake gate, default policy reader) are bound only when `PIPELINE_STAND_INS=true`; the production profile refuses them (DR-17).
- Write "secure coding baseline" in comments and documents, and say only what the tests show.

## 8. Open points

| # | Open point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | {blue}Register DR-18{/blue} on `ST-API03-008-BE-01`: the register says: the refusal alert fires at 20 refusals from one key in 5 minutes (a setting). LLD says: the alert fires at 5 refusals in a minute (Suggested threshold). | {blue}Follow the register; the LLD is corrected in v0.2.{/blue} | - |
| 2 | {blue}Register DR-18{/blue} on `ST-API03-008-BE-02`: the register says: the test case uses 20 in 5 minutes (read from the setting). LLD says: `test_alert_at_five_in_a_minute`. | {blue}Follow the register; the LLD is corrected in v0.2.{/blue} | - |
| 3 | What counts as a check (Q-014; TBD-API03-03). | {blue}Log the call; count it with `NullUsageCounter` until answered.{/blue} | - |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First sub-task document from LLD v0.1 (pass 1, no pseudo-code yet) and the decision register v0.1. |
