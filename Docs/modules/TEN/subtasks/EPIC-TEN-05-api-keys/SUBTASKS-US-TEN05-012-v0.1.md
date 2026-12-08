# Sub-tasks US-TEN05-012 Console and key-management calls give the same result

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Text in {blue}blue{/blue} is Suggested by Deepmindz for ABC to confirm; black is stated in the FRD, HLD or a workflow, or agreed.

## 1. Purpose and status

As an integrator developer I can manage keys by API and the Tenant Admin sees the same result in the console. This document breaks the story into small sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The IDs come from the LLD and are not changed.

| Item | Value |
|---|---|
| Story | US-TEN05-012 Console and key-management calls give the same result |
| Epic | EPIC-TEN-05 API keys |
| Story type and size | INT (integration or test pack), size Medium |
| Actor and trigger | Integrator developer. A key is created or revoked by API. |
| Built from | `stories.json` (US-TEN05-012); LLD `LLD-EPIC-TEN-05-api-keys-v0.1.md` (6.6 Slice F); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Contracts | owns none; uses C-TEN05-04, C-TEN05-05, C-TEN05-06 |
| FRD | FR-008.4, FR-008.3 |
| Sub-tasks | 1 (IN-01 to IN-01) |
| Acceptance criteria | 3 (2 functional, 1 security) |
| Version | v0.1, 5 December 2026, draft |

Pseudo-code does not exist yet (pass 2 of the LLD comes later). Each card points to the LLD steps table of its method; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Test case ids follow `TC-TEN05-012-<letter><nn>`. P = API test (pytest), E = end-to-end journey; S = security test (one per security criterion, counted separately, run in the security suite, results under `test-results/security/`). The numbers J, P and E count only the functional criteria, the same as the story page.

| Story criterion | Epic criterion | Meaning (Given / When / Then) | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN05-012-AC01 | AC-TEN-12-12 | Given a device-scope key and an administrator-scope key, when each calls a key-management and a recognition call, then only an administrator-scope key reaches key management and a device-scope key is refused there. | TC-TEN05-012-P01, TC-TEN05-012-E01 | IN-01 |
| TEN05-012-AC02 | AC-TEN-12-13 | Given a key is created or revoked through the key-management calls, when the admin opens the console, then the key is listed or shown revoked there, and the same rules (limit, name, hash only, audit) applied as in the console. | TC-TEN05-012-P02, TC-TEN05-012-E02 | IN-01 |
| TEN05-012-AC03 | AC-SEC-TEN-12-03 | Given a key of device scope, when it calls create, list or revoke on both route groups, then it is refused with the standard error, and an administrator-scope key asking to revoke itself is refused. | TC-TEN05-012-S01 (security) | IN-01 |

Contract checks (C): the LLD test plan counts 3 for this story, named `TC-TEN05-012-C01` and on; they check the reply shape against the contract and are written in the test-pack card ST-TEN05-012-IN-01. LLD counts for this story: J 0, P 2, E 2, C 3, S 1.

## 3. What must exist first

This epic reserves no foundation sub-task (story number 000). What every slice stands on is the thin foundation of LLD section 6.0. Each item is built by another epic, so it is not a card here; until it exists the stand-in below is used in the tests.

| Item | Owner | Stand-in until it exists |
|---|---|---|

Cards of other stories of this epic that these cards build on:

| Sub-task | What it is |
|---|---|
| ST-TEN05-005-BE-01 | AdminScopeDependency (file `backend/apps/recognition_api/dependencies/admin_scope_dependency.py`) |

## 4. Work order (test first)

Step 1 is the test-pack card ST-TEN05-012-IN-01: it writes every test case of section 2 as a failing test. Each later card starts from those tests and writes only what makes its own cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN05-012-IN-01 (test pack) | all cases of section 2 (J, P or E, S and C), as failing tests | none yet |
| 2 | ST-TEN05-012-IN-01 | TC-TEN05-012-E01, TC-TEN05-012-E02, TC-TEN05-012-P01, TC-TEN05-012-P02, TC-TEN05-012-S01 | `backend/tests/api/test_keys_console_vs_api.py`: test_same_result_console_and_api |

## 5. The sub-tasks

### ST-TEN05-012-IN-01 test_same_result_console_and_api

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_keys_console_vs_api.py` (New) |
| Classes and methods | test_same_result_console_and_api (create, list, revoke) |
| What to do | Create the file named above. Same inputs through both routes; compares replies, stored rows and audit entries; repeats with wrong scope and wrong tenant.<br>Write the test code only; it adds no production class.<br>This is the test-pack card of the story: it holds the failing tests of section 2 (J, P or E, S and C cases) and closes the story when they all pass. |
| Depends on | ST-TEN05-005-BE-01 |
| Test first | All cases: TC-TEN05-012-P01, TC-TEN05-012-E01, TC-TEN05-012-P02, TC-TEN05-012-E02, TC-TEN05-012-S01; contract checks TC-TEN05-012-C01 to C03. Unit cases (J) beside the code, API cases (P) in `backend/tests/api/`, end-to-end (E) in `backend/tests/e2e/`, security cases (S) in `backend/tests/security/` (results under `test-results/security/`); each written first as a failing test and made real as the control cards are built. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 Slice F, file table row (no steps table for this method) |
| OWASP | A01 · AC-SEC-TEN-12-03 · the test proves a device-scope key is refused with the standard error on create, list and revoke of both route groups (control built in ST-TEN05-005-BE-01) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | every case of section 2 is written first and seen to fail, then passes as the other cards are built; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S01` of `AC-SEC-TEN-12-03` passes, and `@owasp A01 AC-SEC-TEN-12-03` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that; the results are saved under `test-results/`. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN05-012-IN-01 | TEN05-012-AC01, TEN05-012-AC02, TEN05-012-AC03 | TC-TEN05-012-E01, TC-TEN05-012-E02, TC-TEN05-012-P01, TC-TEN05-012-P02, TC-TEN05-012-S01 | `backend/tests/api/test_keys_console_vs_api.py` | 6.6 Slice F |

## 7. Rules for the developer

- Start each card from the copied pseudo-code of the LLD steps table named in the card (pass 2 files, when they exist); until then build from the numbered steps in the card.
- Test first: write the cases of section 2 from the test-pack card, see them fail, then write the code.
- Update the LLD with the code in the same change (class, method and file names must match).
- Status values of a class: pseudo -> elaborated -> built. A control class is not built until its security test passes.
- No secret, key, password or token in a log, an audit entry, an error body or a test report.
- Reuse the platform classes named in the cards (EPIC-SEC-01); never write a second copy. Stand-ins are used only in tests and local wiring.
- One owner per class and route: where this document and the LLD differ, the decision register applies.

## 8. Open points

| No. | Open point | Suggested answer | Decision made |
|---|---|---|---|
| B-09 | Console and `/v1/api-keys` manage keys | Confirmed by design: one `KeyService`, one `KeyView` | Open |
| P-1 | Pseudo-code (pass 2 of the LLD) does not exist yet | Cards point to the LLD steps tables; add the pseudo-code file path to each card when pass 2 is accepted. | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of the story, written from the LLD v0.1 and the decision register. | Deepmindz |
