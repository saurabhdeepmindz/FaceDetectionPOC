# Sub-tasks US-API07-012: State what Phase 1 does not include and keep the compliance questions open

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Colour: black is stated or agreed; {blue}blue{/blue} is Suggested, to confirm.

## 1. Purpose and status

This document lists the sub-tasks of story US-API07-012. Each card names the file, class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD): the card's steps come from the LLD steps table.

| Item | Value |
|---|---|
| Story | US-API07-012 State what Phase 1 does not include and keep the compliance questions open (INT) |
| Epic | EPIC-API-07 |
| Built from | `LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md` (slice 6.12), `stories.json`, decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22) |
| Sub-task count | 3 |
| Criteria | 4 (2 functional, 2 security) |
| Register decisions applied | none changed a card in this story |
| Version | v0.1 |
| Status | Draft for review, pass 1 (no pseudo-code yet) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-API07-012-<letter><nn>`. Letters: P = API test (pytest and httpx), E = end-to-end journey (pytest, DR-19), S = security test (`tests/security`). Security criteria have one `S` case; the J, P and E numbers count only the other criteria.

| Story criterion | Epic criterion | Meaning | Given, when, then | Test cases | Test file and class | Made to pass by |
|---|---|---|---|---|---|---|
| AC-API07-012-01 | AC-API-07-17 | Later features are not in Phase 1 | Given the Phase 1 release, when the route list and the console are checked, then there is no route or screen for consent recording, retention policy per tenant, deletion certificate, data-access export or a record of data events. | TC-API07-012-P01 and TC-API07-012-E01 | `test_q015_on_file.py` `TestQ015OnFile` (012-IN-02) and `test_q015_on_file.py` `TestQ015OnFile` (012-IN-02) | ST-API07-012-BE-01, ST-API07-012-IN-01 |
| AC-API07-012-02 | AC-API-07-18 | {blue}Phase and scope agreed before work starts | Given the compliance work is to be planned, when planning starts, then ABC's written answer to Q-015 (phase, scope, legal review) is on file. | TC-API07-012-P02 and TC-API07-012-E02 | `test_q015_on_file.py` `TestQ015OnFile` (012-IN-02) and `test_q015_on_file.py` `TestQ015OnFile` (012-IN-02) | ST-API07-012-IN-02 |
| AC-API07-012-03 | AC-SEC-API-07-22 | {blue}No compliance claim | Given any document, screen or reply of Phase 1, when it is read, then it makes no claim of legal compliance or certification. | TC-API07-012-S01 | `test_phase_one_boundary.py` `TestPhaseOneBoundary` (012-IN-01) | ST-API07-012-IN-01 |
| AC-API07-012-04 | AC-SEC-API-07-23 | {blue}Consent data does not exist yet | Given the Phase 1 database, when it is inspected, then no consent table is in use; when consent arrives in a later phase, its security criteria are written then. | TC-API07-012-S02 | `test_phase_one_boundary.py` `TestPhaseOneBoundary` (012-IN-01) | ST-API07-012-IN-01 |

The test-pack card of the story is **ST-API07-012-IN-02** (`backend/tests/api/test_q015_on_file.py`). It lists every case above as a placeholder before any code is written. Supporting tests without their own case id (for example contract checks of the routes) carry the story id and the criterion.

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (section 6.0): the shared items below are built by the epic named, and this story reuses them, never rebuilds them (DR-01).

| Needed item | Owner | Used by cards | Stand-in until it exists |
|---|---|---|---|
| None beyond the other cards of this story | - | - | - |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code to write |
|---|---|---|---|
| 1 | ST-API07-012-IN-02 | P01, P02, E01, E02, S01, S02 | Nothing yet: this card only holds the tests of the whole story. |
| 2 | ST-API07-012-IN-01 | S01, S02 | The test file itself (see Test first). |
| 3 | ST-API07-012-BE-01 | P01, E01 | `dpdp_roadmap_port.py` (ConsentRecorderPort, RetentionPolicyPort) |

## 5. The sub-tasks

### ST-API07-012-BE-01 ConsentRecorderPort (dpdp_roadmap_port.py)

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/privacy/ports/dpdp_roadmap_port.py` - New |
| Classes and methods | `ConsentRecorderPort`: `record`; `RetentionPolicyPort`: `period_for`; `DeletionCertificatePort`: `issue`; `DataExportPort`: `export_for`. Protocols only, no implementation and no caller (TBD-Future). Stand-in: none needed; the routes simply do not exist |
| What to do | 1. Create `backend/libs/privacy/ports/dpdp_roadmap_port.py`.<br>2. Write: `ConsentRecorderPort`: `record`; `RetentionPolicyPort`: `period_for`; `DeletionCertificatePort`: `issue`; `DataExportPort`: `export_for`.<br>3. Rule from the LLD: Protocols only, no implementation and no caller (TBD-Future). Stand-in: none needed; the routes simply do not exist.<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-012-IN-02 (the story's tests are written first) |
| Test first | Write first, from ST-API07-012-IN-02 (`backend/tests/api/test_q015_on_file.py`): TC-API07-012-P01, TC-API07-012-E01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-012-IN-01 Tests TestPhaseOneBoundary

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_phase_one_boundary.py` - New |
| Classes and methods | `TestPhaseOneBoundary`: `test_no_compliance_routes_or_screens`, `test_no_consent_table_in_use`; `TestNoComplianceClaim`: `test_no_claim_in_documents_or_replies`. Compares the route list with a written list; searches documents and replies for claims of compliance or certification |
| What to do | 1. Create `backend/tests/security/test_phase_one_boundary.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_no_compliance_routes_or_screens`: no compliance routes or screens.<br>3. Write `test_no_consent_table_in_use`: no consent table in use.<br>4. Write `test_no_claim_in_documents_or_replies`: no claim in documents or replies.<br>5. LLD note: Compares the route list with a written list; searches documents and replies for claims of compliance or certification.<br>6. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API07-012-IN-02 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API07-012-S01, TC-API07-012-S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 / file table row of this card |
| OWASP | A02 · AC-SEC-API-07-23 · {blue}No consent table is in use in Phase 1{/blue}; A09 · AC-SEC-API-07-22 · {blue}No claim of legal compliance or certification in any Phase 1 document, screen or reply{/blue} |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); the security test `S02` (TC-API07-012-S02) of `AC-SEC-API-07-23` passes, and `@owasp A02 AC-SEC-API-07-23` is in the class block of the pseudo-code; the security test `S01` (TC-API07-012-S01) of `AC-SEC-API-07-22` passes, and `@owasp A09 AC-SEC-API-07-22` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-012-IN-02 Tests TestQ015OnFile

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_q015_on_file.py` - New |
| Classes and methods | `TestQ015OnFile`: `test_planning_blocked_without_written_answer`. {blue}Suggested{/blue}: reads `docs/privacy/Q-015-answer.md`; fails the planning check when absent |
| What to do | 1. Create `backend/tests/api/test_q015_on_file.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_planning_blocked_without_written_answer`: planning blocked without written answer.<br>3. LLD note: {blue}Suggested{/blue}: reads `docs/privacy/Q-015-answer.md`; fails the planning check when absent.<br>4. This is the test-pack card of the story: record every test case id of section 2 here (P01, P02, E01, E02, S01, S02) as a placeholder, so each other card starts from it.<br>5. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | None |
| Test first | This card is a test file. Cases it holds: TC-API07-012-P01, TC-API07-012-P02, TC-API07-012-E01, TC-API07-012-E02, TC-API07-012-S01, TC-API07-012-S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API07-012-BE-01 | AC-API07-012-01 | P01, E01 | `backend/libs/privacy/ports/dpdp_roadmap_port.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.12 |
| ST-API07-012-IN-01 | AC-API07-012-01, AC-API07-012-03, AC-API07-012-04 | S01, S02 | `backend/tests/security/test_phase_one_boundary.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.12 |
| ST-API07-012-IN-02 | AC-API07-012-02 | P01, P02, E01, E02, S01, S02 | `backend/tests/api/test_q015_on_file.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.12 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists each card gains the path of its pseudo-code file.
- Test first: open ST-API07-012-IN-02, take your cases, write them red, then write the code.
- Update the LLD with the code in the same change; `@status` moves pseudo -> elaborated -> built, and a control card is not `built` before its security test passes.
- Reuse the platform classes named in Depends on; do not rebuild them (DR-01). Platform method names are LLD suggestions until the EPIC-SEC-01 LLD fixes them.
- No secret, key, image or template in a log, a reply or a test fixture. Keep to the secure coding baseline (`SECURITY-BASELINE-v0.1.md`).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| OP-012-01 | TBD-Future: compliance features of FR-030.2; Q-015 (Appendix B B-13) | See LLD section 8.3. | Open |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First draft of the sub-tasks (pass 1, no pseudo-code). |
