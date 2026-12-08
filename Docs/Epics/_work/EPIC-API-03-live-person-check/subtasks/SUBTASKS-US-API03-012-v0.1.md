# Sub-tasks US-API03-012 Integrator developer gets safe replies, secure transport and failures that never allow a check

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: this story has no screen.

## 1. Purpose and status

As an integrator developer, I want replies, logs and errors free of secrets and any failure to end in a refusal or 503, so that nothing leaks and nothing is allowed by mistake.

This document breaks the story into sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are never changed here. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API03-012 Integrator developer gets safe replies, secure transport and failures that never allow a check |
| Epic | EPIC-API-03 Live-person check |
| Story type | BE (back end) |
| Built from | LLD-EPIC-API-03-live-person-check-v0.1.md (sections 6, 7a, 8, 10); stories.json v0.1; epic.json v0.1; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01..DR-22; the register wins where it differs) |
| Contracts | owns: none; uses: C-API03-01, C-API03-02 |
| Sub-tasks | 4 (`ST-API03-012-BE-01` to `ST-API03-012-BE-04`) |
| Test cases | 5 (C, S) |
| Test-pack card | `ST-API03-012-BE-01` closes the story's tests |
| Version | v0.1, 5 Dec 2026, draft (pass 1: pseudo-code does not exist yet; it comes in pass 2 of the LLD) |

## 2. Acceptance criteria and tests

Test case id form: `TC-API03-012-<letter><nn>`. Letters: J unit test (pytest, beside the code), P API test (pytest with httpx), E journey (pytest with httpx, DR-19: no Playwright in an API-only epic), C contract test, S security test. Security criteria are counted apart: S01, S02, ... The J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API03-012-01 | AC-SEC-API-03-08 | it holds no photo, no face template, no key secret, no token and no stack, query, path or library name; the log scan of the pipeline finds none. | `TC-API03-012-S01` security (pytest) | `ST-API03-012-BE-01` |
| AC-US-API03-012-02 | AC-SEC-API-03-09 | it is refused or redirected and no image is read; the database, cache and outside connections use secure transport. | `TC-API03-012-S02` security (pytest) | `ST-API03-012-BE-02` |
| AC-US-API03-012-03 | AC-SEC-API-03-11 | it is refused or answered 503 with the standard failure body and is never allowed; a multi-step write is undone completely. | `TC-API03-012-S03` security (pytest) | `ST-API03-012-BE-03`, `ST-API03-012-BE-04` |
| Contract of the story | C-API03-01, C-API03-02 | Reply and errors match the OpenAPI file | `TC-API03-012-C01` contract (pytest) | `ST-API03-001-BE-09` |
| Contract of the story | C-API03-01, C-API03-02 | Reply and errors match the OpenAPI file | `TC-API03-012-C02` contract (pytest) | `ST-API03-001-BE-09` |

Each security criterion is tested by one S case and is made true by the cards that carry an OWASP row.

## 3. What must exist first

The LLD reserves no foundation id with story number 000 for this epic. The thin foundation of slice 6.0 is reserved under story numbers (see the LLD file tables); the cards of this story need the items below. Platform classes are reused, never rebuilt.

| Needed | From | Why this story needs it |
|---|---|---|
| `ST-API03-008-BE-03` Wire CallRecordService for every live-person call | this epic, slice 6.5 (story US-API03-008) | Built first so the cards below can call it and the tests can run |
| Reuse BaseApiException (EPIC-SEC-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |
| Reuse AppSettings (EPIC-SEC-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |
| Reuse api_key_dependency (EPIC-SEC-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |
| Reuse UnitOfWork (EPIC-SEC-01; name suggested) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |

## 4. Work order (test first)

Step 1 writes every test case of the story as a failing placeholder from the criteria (the test-pack card). Every later card starts by making its own tests real, then writes the code. The test-pack card is closed last, when all cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-API03-012-BE-01` | all test cases of the story: TC-API03-012-C01, TC-API03-012-C02, TC-API03-012-S01, TC-API03-012-S02, TC-API03-012-S03 | no production code yet: placeholders only |
| 2 | `ST-API03-012-BE-01` | `TC-API03-012-S01` | BaseApiException.to_failure_body |
| 3 | `ST-API03-012-BE-02` | `TC-API03-012-S02` | AppSettings.require_secure_transport |
| 4 | `ST-API03-012-BE-03` | `TC-API03-012-S03` | api_key_dependency.require_api_key |
| 5 | `ST-API03-012-BE-04` | `TC-API03-012-S03` | UnitOfWork.run |

## 5. The sub-tasks

### ST-API03-012-BE-01 Wire the standard failure body

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | No new file (reuse). Built by: backend/libs/common/errors/base_exception.py (EPIC-SEC-01). Wired in: main.create_app handler. Action: reuse and wire |
| Classes and methods | BaseApiException.to_failure_body |
| What to do | Reuse `BaseApiException.to_failure_body` (backend/libs/common/errors/base_exception.py (EPIC-SEC-01)). Do not rebuild it. Call it where the LLD says: main.create_app handler. Write the test that proves the behaviour: One standard failure body; no stack, query, path or library name.<br>**Per DR-10:** the error body is built by `ErrorBodyService` and `ErrorPresenter` (EPIC-SEC-01). |
| Depends on | Reuse BaseApiException (EPIC-SEC-01) |
| Test first | Write first, from the criteria, as failing placeholders: `TC-API03-012-C01`, `TC-API03-012-C02`, `TC-API03-012-S01`, `TC-API03-012-S02`, `TC-API03-012-S03`. Files: S cases in {blue}`backend/tests/security/test_liveness_controls.py` (Suggested file: the LLD reserves no security test file for this story){/blue}, saved under `test-results/security/`; C case in `backend/tests/api/test_liveness_contract.py` (ST-API03-001-BE-09). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this method) |
| OWASP | A05 · AC-SEC-API-03-08 · One standard failure body; no stack, query, path or library name |
| Done when | every test case of the story is real and passes, and the results are saved under `test-results/` (security cases under `test-results/security/`); the security test S01 of AC-SEC-API-03-08 passes, and `@owasp A05 AC-SEC-API-03-08` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Branch table: every answer class has the same safe body, no stack, query, path or library name. Test: TC-API03-012-S01. |

### ST-API03-012-BE-02 Wire secure transport

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | No new file (reuse). Built by: backend/config/ (EPIC-SEC-01, Settings). Wired in: main.create_app. Action: reuse and wire |
| Classes and methods | AppSettings.require_secure_transport |
| What to do | Reuse `AppSettings.require_secure_transport` (backend/config/ (EPIC-SEC-01, Settings)). Do not rebuild it. Call it where the LLD says: main.create_app. Write the test that proves the behaviour: Plain HTTP is refused or redirected before any image is read; the cache and database links use secure transport. |
| Depends on | Reuse AppSettings (EPIC-SEC-01) |
| Test first | `TC-API03-012-S02` (AC-US-API03-012-02). Written in the files named by the test-pack card `ST-API03-012-BE-01` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this method) |
| OWASP | A02 · AC-SEC-API-03-09 · Plain HTTP is refused or redirected before any image is read; the cache and database links use secure transport |
| Done when | the cases TC-API03-012-S02 pass; the security test S02 of AC-SEC-API-03-09 passes, and `@owasp A02 AC-SEC-API-03-09` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-012-BE-03 Wire fail-closed handling in the key guard

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | No new file (reuse). Built by: backend/apps/recognition_api/dependencies/ (EPIC-SEC-01). Wired in: both routers (an error inside a security check refuses; it never allows). Action: reuse and wire |
| Classes and methods | api_key_dependency.require_api_key |
| What to do | Reuse `api_key_dependency.require_api_key` (backend/apps/recognition_api/dependencies/ (EPIC-SEC-01)). Do not rebuild it. Call it where the LLD says: both routers (an error inside a security check refuses; it never allows). Write the test that proves the behaviour: An error inside the key, scope or cache check refuses or answers 503; it never allows the call. |
| Depends on | Reuse api_key_dependency (EPIC-SEC-01) |
| Test first | `TC-API03-012-S03` (AC-US-API03-012-03). Written in the files named by the test-pack card `ST-API03-012-BE-01` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this method) |
| OWASP | A05 · AC-SEC-API-03-11 · An error inside the key, scope or cache check refuses or answers 503; it never allows the call |
| Done when | the cases TC-API03-012-S03 pass; the security test S03 of AC-SEC-API-03-11 passes, and `@owasp A05 AC-SEC-API-03-11` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Branch table: an error inside the key, scope or cache check refuses or answers 503; it never allows. Test: TC-API03-012-S03. |

### ST-API03-012-BE-04 Wire the unit of work around the log row

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | No new file (reuse). Built by: backend/libs/database/services/ (EPIC-SEC-01; name suggested). Wired in: CallRecordService.record (the log row is the only write; undone completely on failure). Action: reuse and wire |
| Classes and methods | UnitOfWork.run |
| What to do | Reuse `UnitOfWork.run` (backend/libs/database/services/ (EPIC-SEC-01; name suggested)). Do not rebuild it. Call it where the LLD says: CallRecordService.record (the log row is the only write; undone completely on failure). Write the test that proves the behaviour: The log row is the only write; a failed write is undone completely. |
| Depends on | Reuse UnitOfWork (EPIC-SEC-01; name suggested); `ST-API03-008-BE-03` |
| Test first | `TC-API03-012-S03` (AC-US-API03-012-03). Written in the files named by the test-pack card `ST-API03-012-BE-01` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this method) |
| OWASP | A04 · AC-SEC-API-03-11 · The log row is the only write; a failed write is undone completely |
| Done when | the cases TC-API03-012-S03 pass; the security test S03 of AC-SEC-API-03-11 passes, and `@owasp A04 AC-SEC-API-03-11` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Rollback test: make the log write fail and show that nothing is left behind (the log row is the only write); test TC-API03-012-S03. Others: not applicable. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-API03-012-BE-01` | AC-US-API03-012-01 | TC-API03-012-S01 | BaseApiException.to_failure_body | LLD 6.6 |
| `ST-API03-012-BE-02` | AC-US-API03-012-02 | TC-API03-012-S02 | AppSettings.require_secure_transport | LLD 6.6 |
| `ST-API03-012-BE-03` | AC-US-API03-012-03 | TC-API03-012-S03 | api_key_dependency.require_api_key | LLD 6.6 |
| `ST-API03-012-BE-04` | AC-US-API03-012-03 | TC-API03-012-S03 | UnitOfWork.run | LLD 6.6 |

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
| 1 | Method names of the EPIC-SEC-01 classes are suggestions until its LLD is written. | {blue}Align when published.{/blue} | - |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First sub-task document from LLD v0.1 (pass 1, no pseudo-code yet) and the decision register v0.1. |
