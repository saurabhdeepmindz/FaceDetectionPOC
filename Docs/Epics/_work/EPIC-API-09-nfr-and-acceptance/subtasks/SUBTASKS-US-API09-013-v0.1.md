# Sub-tasks US-API09-013 Environments start from one release and hold no live data - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API09-013 Environments start from one release and hold no live data (INT) |
| Epic | EPIC-API-09 Non-functional requirements and acceptance |
| Built from | `LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 7 (013-BE-01, 013-BE-02, 013-IN-01, 013-IN-02, 013-IN-03, 013-IN-04, 013-IN-05) |
| Cards changed by the register | 3 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a QA lead I want the four environments to start from the same release and the test environments to hold no live data so that acceptance runs on safe data.

## 2. Acceptance criteria and tests

Test case ids: `TC-API09-013-<letter><nn>`. P = API test (pytest and httpx); E = journey (pytest and httpx, DR-19); S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-API09-013-01 | AC-API-09-18 | Environments exist. Given the four environments of FR-045.1 (local proof of concept, staging, production cloud on CPU or GPU, customer on-premise), when each is deployed from the same release, then each starts and answers its ready probe; their naming against HLD 7.7 is fixed in Appendix B. | TC-API09-013-P01<br>TC-API09-013-E01 | `TC-API09-013-P01`: `backend/tests/api/test_environment_ready.py` (ST-API09-013-IN-03): `test_each_environment_answers_ready_from_same_release`<br>`TC-API09-013-E01`: `backend/tests/e2e/test_environment_start.py` (ST-API09-013-IN-04): `test_four_environments_start_from_one_release` | ST-API09-013-BE-01, ST-API09-013-BE-02, ST-API09-013-IN-03, ST-API09-013-IN-04 |
| AC-API09-013-02 | AC-SEC-API-09-16 (security) | No live data in test environments. Given the preview and test environments, when their data is checked, then it is synthetic or the agreed customer test set; live keys and live tenants are absent. | TC-API09-013-S01 | `TC-API09-013-S01`: `backend/tests/security/test_no_live_data_in_test_env.py` (ST-API09-013-IN-05): `test_no_live_keys_or_tenants` | ST-API09-013-BE-02, ST-API09-013-IN-05 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) | Platform or another epic; reused, not rebuilt | ST-API09-013-IN-03, ST-API09-013-IN-04, ST-API09-013-IN-05 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-API09-013-IN-05: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API09-013-IN-05 | TC-API09-013-S01 (all cases of the story, as placeholders) | `backend/tests/security/test_no_live_data_in_test_env.py` |
| 2 | ST-API09-013-IN-02 | - | `backend/libs/deployment/policies/test_environment_policy.py` (tests only) |
| 3 | ST-API09-013-IN-03 | TC-API09-013-P01 | `backend/tests/api/test_environment_ready.py` (tests only) |
| 4 | ST-API09-013-IN-04 | TC-API09-013-E01 | `backend/tests/e2e/test_environment_start.py` (tests only) |
| 5 | ST-API09-013-BE-01 | TC-API09-013-P01, TC-API09-013-E01 | local, staging (HLD Test/UAT; preview on Railway for demos), |
| 6 | ST-API09-013-BE-02 | TC-API09-013-P01, TC-API09-013-E01, TC-API09-013-S01 | EnvironmentPolicy |
| 7 | ST-API09-013-IN-01 | supporting test only | Not changed; the new test calls it |

## 5. The sub-tasks

### ST-API09-013-BE-01 - local, staging (HLD Test/UAT; preview on Railway for demos),

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `deploy/environments/environments.yml` - New |
| Classes and methods | `local`, `staging` (HLD Test/UAT; preview on Railway for demos), `production-cloud` (CPU or GPU), `onprem`; each with its data rule |
| What to do | 1. Create `deploy/environments/environments.yml`.<br>2. Build what the LLD names: `local`, `staging` (HLD Test/UAT; preview on Railway for demos), `production-cloud` (CPU or GPU), `onprem`; each with its data rule.<br>3. **Register DR-21:** Path `deploy/environments/environments.yml` is in the new top-level folder `deploy/environments/` (DR-21). |
| Depends on | none inside this epic; skeleton files only |
| Test first | `TC-API09-013-P01` (AC-API-09-18) in `backend/tests/api/test_environment_ready.py` (card ST-API09-013-IN-03)<br>`TC-API09-013-E01` (AC-API-09-18) in `backend/tests/e2e/test_environment_start.py` (card ST-API09-013-IN-04) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.13 file table row (no steps table for this card) |
| Done when | pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-013-BE-02 - EnvironmentPolicy

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/deployment/policies/environment_policy.py` - New |
| Classes and methods | `EnvironmentPolicy`: `assert_no_live_data`. Reads `environments.yml`; refuses a live key or a live tenant in `local` and `staging`; the guard of `tests/data/seed_test_data.py` (test or staging only) is kept |
| What to do | 1. Create `backend/libs/deployment/policies/environment_policy.py`.<br>2. Build what the LLD names: `EnvironmentPolicy`: `assert_no_live_data`. Reads `environments.yml`; refuses a live key or a live tenant in `local` and `staging`; the guard of `tests/data/seed_test_data.py` (test or staging only) is kept.<br>3. **Register DR-21:** `libs/deployment` is a new library (layer 1) with one line in `structure.config.json` (DR-21). EPIC-API-08 owns the door `__init__.py`; this card adds files under `policies/` only.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | `TC-API09-013-P01` (AC-API-09-18) in `backend/tests/api/test_environment_ready.py` (card ST-API09-013-IN-03)<br>`TC-API09-013-E01` (AC-API-09-18) in `backend/tests/e2e/test_environment_start.py` (card ST-API09-013-IN-04)<br>`TC-API09-013-S01` (AC-SEC-API-09-16) in `backend/tests/security/test_no_live_data_in_test_env.py` (card ST-API09-013-IN-05) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.13 file table row (no steps table for this card) |
| OWASP | A05 · AC-SEC-API-09-16 · Test and preview environments hold only synthetic or agreed test data; no live key or tenant (EnvironmentPolicy.assert_no_live_data) |
| Done when | the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-API-09-16` passes, and `@owasp A05 AC-SEC-API-09-16` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-013-IN-01 - Not changed; the new test calls it

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/data/seed_test_data.py` - Keep (exists in skeleton) |
| Classes and methods | Not changed; the new test calls it |
| What to do | 1. Keep `backend/tests/data/seed_test_data.py`.<br>2. Build what the LLD names: Not changed; the new test calls it. |
| Depends on | none inside this epic; skeleton files only |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a check that the file loads{/blue} that carries US-API09-013; the story's cases are closed in ST-API09-013-IN-05. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.13 file table row (no steps table for this card) |
| Done when | pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-013-IN-02 - TestEnvironmentPolicy

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/deployment/policies/test_environment_policy.py` - New |
| Classes and methods | `TestEnvironmentPolicy`: `test_live_key_refused_in_staging`, `test_synthetic_data_allowed` |
| What to do | 1. Create `backend/libs/deployment/policies/test_environment_policy.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. **Register DR-21:** `libs/deployment` is a new library (layer 1) with one line in `structure.config.json` (DR-21). EPIC-API-08 owns the door `__init__.py`; this card adds files under `policies/` only. |
| Depends on | ST-API09-013-BE-02 (EnvironmentPolicy) |
| Test first | This card holds the tests; write them first. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.13 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-013-IN-03 - TestEnvironmentReady

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_environment_ready.py` - New |
| Classes and methods | `TestEnvironmentReady`: `test_each_environment_answers_ready_from_same_release` |
| What to do | 1. Create `backend/tests/api/test_environment_ready.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-013-P01` (AC-API-09-18): `test_each_environment_answers_ready_from_same_release` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.13 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-013-IN-04 - TestEnvironmentStart

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/e2e/test_environment_start.py` - New |
| Classes and methods | `TestEnvironmentStart`: `test_four_environments_start_from_one_release` |
| What to do | 1. Create `backend/tests/e2e/test_environment_start.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-013-E01` (AC-API-09-18): `test_four_environments_start_from_one_release` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.13 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-013-IN-05 - TestNoLiveDataInTestEnv

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_no_live_data_in_test_env.py` - New |
| Classes and methods | `TestNoLiveDataInTestEnv`: `test_no_live_keys_or_tenants` |
| What to do | 1. Create `backend/tests/security/test_no_live_data_in_test_env.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-013-S01` (AC-SEC-API-09-16): `test_no_live_keys_or_tenants`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.13 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-API09-013-P01, TC-API09-013-E01, TC-API09-013-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-API09-013-BE-01 | AC-API09-013-01 | TC-API09-013-P01, TC-API09-013-E01 | `deploy/environments/environments.yml` | EPIC-API-09 LLD 6.13 |
| ST-API09-013-BE-02 | AC-API09-013-01, AC-API09-013-02 | TC-API09-013-P01, TC-API09-013-E01, TC-API09-013-S01 | `backend/libs/deployment/policies/environment_policy.py` | EPIC-API-09 LLD 6.13 |
| ST-API09-013-IN-01 | - | - | `backend/tests/data/seed_test_data.py` | EPIC-API-09 LLD 6.13 |
| ST-API09-013-IN-02 | - | - | `backend/libs/deployment/policies/test_environment_policy.py` | EPIC-API-09 LLD 6.13 |
| ST-API09-013-IN-03 | AC-API09-013-01 | TC-API09-013-P01, TC-API09-013-E01 | `backend/tests/api/test_environment_ready.py` | EPIC-API-09 LLD 6.13 |
| ST-API09-013-IN-04 | AC-API09-013-01 | TC-API09-013-P01, TC-API09-013-E01 | `backend/tests/e2e/test_environment_start.py` | EPIC-API-09 LLD 6.13 |
| ST-API09-013-IN-05 | AC-API09-013-02 | TC-API09-013-S01 | `backend/tests/security/test_no_live_data_in_test_env.py` | EPIC-API-09 LLD 6.13 |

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
| 1 | ST-API09-013-BE-01: register DR-21 applied. | {blue}Path `deploy/environments/environments.yml` is in the new top-level folder `deploy/environments/` (DR-21).{/blue} | Register DR-21 (decided) |
| 2 | ST-API09-013-BE-02: register DR-21 applied. | {blue}`libs/deployment` is a new library (layer 1) with one line in `structure.config.json` (DR-21). EPIC-API-08 owns the door `__init__.py`; this card adds files under `policies/` only.{/blue} | Register DR-21 (decided) |
| 3 | ST-API09-013-IN-02: register DR-21 applied. | {blue}`libs/deployment` is a new library (layer 1) with one line in `structure.config.json` (DR-21). EPIC-API-08 owns the door `__init__.py`; this card adds files under `policies/` only.{/blue} | Register DR-21 (decided) |
| 4 | TBD-API09-B03: environment names (Appendix B B-03) | {blue}Use the Suggested stand-in of the LLD (section 8); change by setting only{/blue} | Open |
| 5 | LLD point B-03: Environments list (FRD against HLD 7.7). | {blue}One list; staging means Test/UAT.{/blue} | Open |
| 6 | LLD point Q3 (design): `libs/deployment` is created by EPIC-API-08; this epic adds two policy files. | {blue}EPIC-API-08 owns the door; this epic adds files under `policies/` only.{/blue} | Open |
| 7 | LLD point Q5 (design): Acceptance on the on-premise server is not described (B-15). | {blue}Same suites, run by the customer with Deepmindz; figures reported for that hardware.{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
