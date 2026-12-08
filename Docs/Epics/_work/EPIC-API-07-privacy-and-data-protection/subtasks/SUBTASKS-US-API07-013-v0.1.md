# Sub-tasks US-API07-013: Privacy demonstration pack for ABC

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Colour: black is stated or agreed; {blue}blue{/blue} is Suggested, to confirm.

## 1. Purpose and status

This document lists the sub-tasks of story US-API07-013. Each card names the file, class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD): the card's steps come from the LLD steps table.

| Item | Value |
|---|---|
| Story | US-API07-013 Privacy demonstration pack for ABC (INT) |
| Epic | EPIC-API-07 |
| Built from | `LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md` (slice 6.13), `stories.json`, decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22) |
| Sub-task count | 2 |
| Criteria | 1 (1 functional, 0 security) |
| Register decisions applied | none changed a card in this story |
| Version | v0.1 |
| Status | Draft for review, pass 1 (no pseudo-code yet) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-API07-013-<letter><nn>`. Letters: P = API test (pytest and httpx), E = end-to-end journey (pytest, DR-19), S = security test (`tests/security`). Security criteria have one `S` case; the J, P and E numbers count only the other criteria.

| Story criterion | Epic criterion | Meaning | Given, when, then | Test cases | Test file and class | Made to pass by |
|---|---|---|---|---|---|---|
| AC-API07-013-01 | AC-API-07-16 | What Phase 1 already provides | Given the Phase 1 release, when ABC asks what data protection is in place, then deletion (AC-API-07-01 to 04), memory-only handling (AC-API-07-07 to 09) and template-only storage (AC-API-07-10 to 15) are demonstrated. | TC-API07-013-P01 and TC-API07-013-E01 | `test_privacy_pack.py` `TestPrivacyPack` (013-IN-02) and `test_privacy_pack.py` `TestPrivacyPack` (013-IN-02) | ST-API07-013-IN-01, ST-API07-013-IN-02 |

The test-pack card of the story is **ST-API07-013-IN-02** (`backend/tests/e2e/test_privacy_pack.py`). It lists every case above as a placeholder before any code is written. Supporting tests without their own case id (for example contract checks of the routes) carry the story id and the criterion.

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (section 6.0): the shared items below are built by the epic named, and this story reuses them, never rebuilds them (DR-01).

| Needed item | Owner | Used by cards | Stand-in until it exists |
|---|---|---|---|
| None beyond the other cards of this story | - | - | - |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code to write |
|---|---|---|---|
| 1 | ST-API07-013-IN-02 | P01, E01 | Nothing yet: this card only holds the tests of the whole story. |
| 2 | ST-API07-013-IN-01 | P01, E01 | `build_privacy_pack.py` (PrivacyPackBuilder) |

## 5. The sub-tasks

### ST-API07-013-IN-01 PrivacyPackBuilder (build_privacy_pack.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/scripts/build_privacy_pack.py` - New (the folder holds `check_structure.py` only) |
| Classes and methods | `PrivacyPackBuilder`: `collect_reports`, `render`. Reads the test results of deletion (AC-API-07-01 to 04), memory-only (07 to 09) and template-only (10 to 15); stops when a proof failed |
| What to do | 1. Create `backend/scripts/build_privacy_pack.py` (the folder holds `check_structure.py` only).<br>2. Write: `PrivacyPackBuilder`: `collect_reports`, `render`.<br>3. Rule from the LLD: Reads the test results of deletion (AC-API-07-01 to 04), memory-only (07 to 09) and template-only (10 to 15); stops when a proof failed.<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-013-IN-02 (the story's tests are written first) |
| Test first | Write first, from ST-API07-013-IN-02 (`backend/tests/e2e/test_privacy_pack.py`): TC-API07-013-P01, TC-API07-013-E01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.13 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-013-IN-02 Tests TestPrivacyPack

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/e2e/test_privacy_pack.py` - New |
| Classes and methods | `TestPrivacyPack`: `test_pack_lists_all_proofs`, `test_failed_proof_stops_the_pack` |
| What to do | 1. Create `backend/tests/e2e/test_privacy_pack.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_pack_lists_all_proofs`: pack lists all proofs.<br>3. Write `test_failed_proof_stops_the_pack`: failed proof stops the pack.<br>4. This is the test-pack card of the story: record every test case id of section 2 here (P01, E01) as a placeholder, so each other card starts from it.<br>5. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | None |
| Test first | This card is a test file. Cases it holds: TC-API07-013-P01, TC-API07-013-E01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.13 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API07-013-IN-01 | AC-API07-013-01 | P01, E01 | `backend/scripts/build_privacy_pack.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.13 |
| ST-API07-013-IN-02 | AC-API07-013-01 | P01, E01 | `backend/tests/e2e/test_privacy_pack.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.13 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists each card gains the path of its pseudo-code file.
- Test first: open ST-API07-013-IN-02, take your cases, write them red, then write the code.
- Update the LLD with the code in the same change; `@status` moves pseudo -> elaborated -> built, and a control card is not `built` before its security test passes.
- Reuse the platform classes named in Depends on; do not rebuild them (DR-01). Platform method names are LLD suggestions until the EPIC-SEC-01 LLD fixes them.
- No secret, key, image or template in a log, a reply or a test fixture. Keep to the secure coding baseline (`SECURITY-BASELINE-v0.1.md`).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| OP-013-01 | None raised for this story. | - | Open |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First draft of the sub-tasks (pass 1, no pseudo-code). |
