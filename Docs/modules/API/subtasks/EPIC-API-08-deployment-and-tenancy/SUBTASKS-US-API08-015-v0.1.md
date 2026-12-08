# Sub-tasks US-API08-015: Hosting-mode test pack

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Colour: black is stated or agreed; {blue}blue{/blue} is Suggested, to confirm.

## 1. Purpose and status

This document lists the sub-tasks of story US-API08-015. Each card names the file, class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD): the card's steps come from the LLD steps table.

| Item | Value |
|---|---|
| Story | US-API08-015 Hosting-mode test pack (INT) |
| Epic | EPIC-API-08 |
| Built from | `LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md` (slice 6.15), `stories.json`, decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22) |
| Sub-task count | 3 |
| Criteria | 2 (2 functional, 0 security) |
| Register decisions applied | none changed a card in this story |
| Version | v0.1 |
| Status | Draft for review, pass 1 (no pseudo-code yet) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-API08-015-<letter><nn>`. Letters: P = API test (pytest and httpx), E = end-to-end journey (pytest, DR-19), S = security test (`tests/security`). Security criteria have one `S` case; the J, P and E numbers count only the other criteria.

| Story criterion | Epic criterion | Meaning | Given, when, then | Test cases | Test file and class | Made to pass by |
|---|---|---|---|---|---|---|
| AC-API08-015-01 | AC-API-08-03 | Scale with load | Given the service runs on about 2 instances, when load rises to the rush level in a load test, then more instances start (up to 6 or 8) and checks continue without failures, and when load falls the number returns to about 2. | TC-API08-015-P01 and TC-API08-015-E01 | `test_contracts_api08.py` `TestContractsApi08` (015-IN-01) and `test_hosting_mode_pack.py` `TestHostingModePack` (015-IN-02) | ST-API08-015-IN-01, ST-API08-015-IN-02 |
| AC-API08-015-02 | AC-API-08-06 | One-command install | Given a clean customer server of the reference size (8 cores, 16 GB), when the install command is run once, then all services start and `/health/ready` reports ready. | TC-API08-015-P02 and TC-API08-015-E02 | `test_contracts_api08.py` `TestContractsApi08` (015-IN-01) and `test_hosting_mode_pack.py` `TestHostingModePack` (015-IN-02) | ST-API08-015-IN-01, ST-API08-015-IN-02, ST-API08-015-IN-03 |

The test-pack card of the story is **ST-API08-015-IN-01** (`backend/tests/api/test_contracts_api08.py`). It lists every case above as a placeholder before any code is written. Supporting tests without their own case id (for example contract checks of the routes) carry the story id and the criterion.

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (section 6.0): the shared items below are built by the epic named, and this story reuses them, never rebuilds them (DR-01).

| Needed item | Owner | Used by cards | Stand-in until it exists |
|---|---|---|---|
| None beyond the other cards of this story | - | - | - |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code to write |
|---|---|---|---|
| 1 | ST-API08-015-IN-01 | P01, P02, E01, E02 | Nothing yet: this card only holds the tests of the whole story. |
| 2 | ST-API08-015-IN-02 | E01, E02 | The test file itself (see Test first). |
| 3 | ST-API08-015-IN-03 | P01, P02 | The test file itself (see Test first). |

## 5. The sub-tasks

### ST-API08-015-IN-01 Tests TestContractsApi08

| Row | Content |
|---|---|
| Relative size | Large |
| Files | `backend/tests/api/test_contracts_api08.py` - New |
| Classes and methods | `TestContractsApi08`: `test_c_api08_01_live`, `test_c_api08_02_ready`, `test_c_api08_03_metrics`, `test_c_api08_04_build_key`, `test_c_api08_05_load_settings`, `test_c_api08_06_verify_bundle` |
| What to do | 1. Create `backend/tests/api/test_contracts_api08.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_c_api08_01_live`: c api08 01 live.<br>3. Write `test_c_api08_02_ready`: c api08 02 ready.<br>4. Write `test_c_api08_03_metrics`: c api08 03 metrics.<br>5. Write `test_c_api08_04_build_key`: c api08 04 build key.<br>6. Write `test_c_api08_05_load_settings`: c api08 05 load settings.<br>7. Write `test_c_api08_06_verify_bundle`: c api08 06 verify bundle.<br>8. This is the test-pack card of the story: record every test case id of section 2 here (P01, P02, E01, E02) as a placeholder, so each other card starts from it.<br>9. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | None |
| Test first | This card is a test file. Cases it holds: TC-API08-015-P01, TC-API08-015-P02, TC-API08-015-E01, TC-API08-015-E02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.15 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-015-IN-02 Tests TestHostingModePack

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/e2e/test_hosting_mode_pack.py` - New |
| Classes and methods | `TestHostingModePack`: `test_cloud_mode_reports_meet_criteria`, `test_onprem_mode_reports_meet_criteria` |
| What to do | 1. Create `backend/tests/e2e/test_hosting_mode_pack.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_cloud_mode_reports_meet_criteria`: cloud mode reports meet criteria.<br>3. Write `test_onprem_mode_reports_meet_criteria`: onprem mode reports meet criteria.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API08-015-IN-01 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API08-015-E01, TC-API08-015-E02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.15 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-015-IN-03 Tests TestPackCollectsReports

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_pack_collects_reports.py` - New |
| Classes and methods | `TestPackCollectsReports`: `test_all_stories_reports_present` |
| What to do | 1. Create `backend/tests/api/test_pack_collects_reports.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_all_stories_reports_present`: all stories reports present.<br>3. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API08-015-IN-01 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API08-015-P01, TC-API08-015-P02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.15 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API08-015-IN-01 | AC-API08-015-01, AC-API08-015-02 | P01, P02, E01, E02 | `backend/tests/api/test_contracts_api08.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.15 |
| ST-API08-015-IN-02 | AC-API08-015-01, AC-API08-015-02 | E01, E02 | `backend/tests/e2e/test_hosting_mode_pack.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.15 |
| ST-API08-015-IN-03 | AC-API08-015-02 | P01, P02 | `backend/tests/api/test_pack_collects_reports.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.15 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists each card gains the path of its pseudo-code file.
- Test first: open ST-API08-015-IN-01, take your cases, write them red, then write the code.
- Update the LLD with the code in the same change; `@status` moves pseudo -> elaborated -> built, and a control card is not `built` before its security test passes.
- Reuse the platform classes named in Depends on; do not rebuild them (DR-01). Platform method names are LLD suggestions until the EPIC-SEC-01 LLD fixes them.
- No secret, key, image or template in a log, a reply or a test fixture. Keep to the secure coding baseline (`SECURITY-BASELINE-v0.1.md`).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| OP-015-01 | None raised for this story. | - | Open |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First draft of the sub-tasks (pass 1, no pseudo-code). |
