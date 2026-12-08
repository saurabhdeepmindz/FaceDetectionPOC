# Sub-tasks US-API08-007: Confirm the hosting provider and region

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Colour: black is stated or agreed; {blue}blue{/blue} is Suggested, to confirm.

## 1. Purpose and status

This document lists the sub-tasks of story US-API08-007. Each card names the file, class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD): the card's steps come from the LLD steps table.

| Item | Value |
|---|---|
| Story | US-API08-007 Confirm the hosting provider and region (INT) |
| Epic | EPIC-API-08 |
| Built from | `LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md` (slice 6.7), `stories.json`, decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22) |
| Sub-task count | 3 |
| Criteria | 1 (1 functional, 0 security) |
| Register decisions applied | none changed a card in this story |
| Version | v0.1 |
| Status | Draft for review, pass 1 (no pseudo-code yet) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-API08-007-<letter><nn>`. Letters: P = API test (pytest and httpx), E = end-to-end journey (pytest, DR-19), S = security test (`tests/security`). Security criteria have one `S` case; the J, P and E numbers count only the other criteria.

| Story criterion | Epic criterion | Meaning | Given, when, then | Test cases | Test file and class | Made to pass by |
|---|---|---|---|---|---|---|
| AC-API08-007-01 | AC-API-08-05 | {blue}Provider and region confirmed | Given the production go-live is planned, when ABC's answer to Q-011 (country and preferred cloud) is on file, then the provider and region used equal that answer; otherwise the assumption is recorded as open. | TC-API08-007-P01 and TC-API08-007-E01 | `test_decision_record_present.py` `TestDecisionRecordPresent` (007-IN-02) and `test_region_matches_decision.py` `TestRegionMatchesDecision` (007-IN-03) | ST-API08-007-IN-01, ST-API08-007-IN-02, ST-API08-007-IN-03 |

The test-pack card of the story is **ST-API08-007-IN-02** (`backend/tests/api/test_decision_record_present.py`). It lists every case above as a placeholder before any code is written. Supporting tests without their own case id (for example contract checks of the routes) carry the story id and the criterion.

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (section 6.0): the shared items below are built by the epic named, and this story reuses them, never rebuilds them (DR-01).

| Needed item | Owner | Used by cards | Stand-in until it exists |
|---|---|---|---|
| None beyond the other cards of this story | - | - | - |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code to write |
|---|---|---|---|
| 1 | ST-API08-007-IN-02 | P01, E01 | Nothing yet: this card only holds the tests of the whole story. |
| 2 | ST-API08-007-IN-03 | E01 | The test file itself (see Test first). |
| 3 | ST-API08-007-IN-01 | P01, E01 | `DR-API08-01-hosting-provider-and-region.md` |

## 5. The sub-tasks

### ST-API08-007-IN-01 DR-API08-01-hosting-provider-and-region.md

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `docs/modules/API/decisions/DR-API08-01-hosting-provider-and-region.md` - New (folder `docs/modules/API/` exists: `MODULE-HOME.md`, `epics`, `stories`) |
| Classes and methods | Document: provider, region, account owner, date of ABC's answer; or 'open, assumed AWS ap-south-1' |
| What to do | 1. Create `docs/modules/API/decisions/DR-API08-01-hosting-provider-and-region.md` (folder `docs/modules/API/` exists: `MODULE-HOME.md`, `epics`, `stories`).<br>2. Write: Document: provider, region, account owner, date of ABC's answer; or 'open, assumed AWS ap-south-1'. |
| Depends on | ST-API08-007-IN-02 (the story's tests are written first) |
| Test first | Write first, from ST-API08-007-IN-02 (`backend/tests/api/test_decision_record_present.py`): TC-API08-007-P01, TC-API08-007-E01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 / file table row of this card |
| Done when | the document is written and read by the test of its story; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-007-IN-02 Tests TestDecisionRecordPresent

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_decision_record_present.py` - New |
| Classes and methods | `TestDecisionRecordPresent`: `test_record_exists_and_names_region_or_open` |
| What to do | 1. Create `backend/tests/api/test_decision_record_present.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_record_exists_and_names_region_or_open`: record exists and names region or open.<br>3. This is the test-pack card of the story: record every test case id of section 2 here (P01, E01) as a placeholder, so each other card starts from it.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | None |
| Test first | This card is a test file. Cases it holds: TC-API08-007-P01, TC-API08-007-E01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-007-IN-03 Tests TestRegionMatchesDecision

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/e2e/test_region_matches_decision.py` - New |
| Classes and methods | `TestRegionMatchesDecision`: `test_production_region_equals_recorded_answer`. Fails when the region in the plan differs from the record; passes with a note while the record says 'open' |
| What to do | 1. Create `backend/tests/e2e/test_region_matches_decision.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_production_region_equals_recorded_answer`: production region equals recorded answer.<br>3. LLD note: Fails when the region in the plan differs from the record; passes with a note while the record says 'open'.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API08-007-IN-02 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API08-007-E01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API08-007-IN-01 | AC-API08-007-01 | P01, E01 | `docs/modules/API/decisions/DR-API08-01-hosting-provider-and-region.md` | LLD-EPIC-API-08-deployment-and-tenancy section 6.7 |
| ST-API08-007-IN-02 | AC-API08-007-01 | P01, E01 | `backend/tests/api/test_decision_record_present.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.7 |
| ST-API08-007-IN-03 | AC-API08-007-01 | E01 | `backend/tests/e2e/test_region_matches_decision.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.7 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists each card gains the path of its pseudo-code file.
- Test first: open ST-API08-007-IN-02, take your cases, write them red, then write the code.
- Update the LLD with the code in the same change; `@status` moves pseudo -> elaborated -> built, and a control card is not `built` before its security test passes.
- Reuse the platform classes named in Depends on; do not rebuild them (DR-01). Platform method names are LLD suggestions until the EPIC-SEC-01 LLD fixes them.
- No secret, key, image or template in a log, a reply or a test fixture. Keep to the secure coding baseline (`SECURITY-BASELINE-v0.1.md`).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| OP-007-01 | TBD-API08-B01: Q-011 not yet answered | Stand-in: AWS `ap-south-1` assumed, marked 'to confirm'. Resolved when: ABC answers Q-011. | Open |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First draft of the sub-tasks (pass 1, no pseudo-code). |
