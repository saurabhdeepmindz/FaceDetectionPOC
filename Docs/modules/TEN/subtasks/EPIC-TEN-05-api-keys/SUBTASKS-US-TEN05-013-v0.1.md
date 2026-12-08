# Sub-tasks US-TEN05-013 Terminal hand-off: a key in use, then revoked, then over its limit

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Text in {blue}blue{/blue} is Suggested by Deepmindz for ABC to confirm; black is stated in the FRD, HLD or a workflow, or agreed.

## 1. Purpose and status

As a Terminal operator I know the key works, stops when revoked, and is limited per minute, checked end to end. This document breaks the story into small sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The IDs come from the LLD and are not changed.

| Item | Value |
|---|---|
| Story | US-TEN05-013 Terminal hand-off: a key in use, then revoked, then over its limit |
| Epic | EPIC-TEN-05 API keys |
| Story type and size | INT (integration or test pack), size Medium |
| Actor and trigger | Terminal operator. A terminal (or a test client standing in for it) calls the service with a new key. |
| Built from | `stories.json` (US-TEN05-013); LLD `LLD-EPIC-TEN-05-api-keys-v0.1.md` (6.6 Slice F); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Contracts | owns none; uses C-TEN05-01 |
| FRD | FR-008.2, FR-008.3 |
| Sub-tasks | 1 (IN-01 to IN-01) |
| Acceptance criteria | 4 (2 functional, 2 security) |
| Version | v0.1, 5 December 2026, draft |

Pseudo-code does not exist yet (pass 2 of the LLD comes later). Each card points to the LLD steps table of its method; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Test case ids follow `TC-TEN05-013-<letter><nn>`. P = API test (pytest), E = end-to-end journey; S = security test (one per security criterion, counted separately, run in the security suite, results under `test-results/security/`). The numbers J, P and E count only the functional criteria, the same as the story page.

| Story criterion | Epic criterion | Meaning (Given / When / Then) | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN05-013-AC01 | AC-TEN-12-09 | Given a terminal using key K, when the admin revokes K, then the terminal's next call is refused at once and the row shows Revoked. | TC-TEN05-013-P01, TC-TEN05-013-E01 | IN-01 |
| TEN05-013-AC02 | AC-TEN-12-10 | Given a terminal makes an accepted call with key K, when the admin reloads API Keys, then Last used of K shows that time. | TC-TEN05-013-P02, TC-TEN05-013-E02 | IN-01 |
| TEN05-013-AC03 | AC-SEC-TEN-12-08 | Given a revoked key held in the key cache, when the next call arrives, then it is refused at once. | TC-TEN05-013-S01 (security) | IN-01 |
| TEN05-013-AC04 | AC-SEC-TEN-12-11 | Given a key with a limit of 120 per minute, when the 121st call arrives in the same minute, then it is refused with RATE_LIMITED and the key is not revoked. | TC-TEN05-013-S02 (security) | IN-01 |

Contract checks (C): the LLD test plan counts 1 for this story, named `TC-TEN05-013-C01` and on; they check the reply shape against the contract and are written in the test-pack card ST-TEN05-013-IN-01. LLD counts for this story: J 0, P 2, E 2, C 1, S 2.

## 3. What must exist first

This epic reserves no foundation sub-task (story number 000). What every slice stands on is the thin foundation of LLD section 6.0. Each item is built by another epic, so it is not a card here; until it exists the stand-in below is used in the tests.

| Item | Owner | Stand-in until it exists |
|---|---|---|
| `ApiKeyAuthenticationService`, `api_key_dependency`, `rate_limit_dependency`, `RateLimitService` | EPIC-SEC-01 (US-SEC01-001, 011) | Fake caller and in-memory counter |

Cards of other stories of this epic that these cards build on:

| Sub-task | What it is |
|---|---|
| ST-TEN05-003-BE-05 | KeyService (file `backend/libs/api_keys/services/key_service.py`) |

## 4. Work order (test first)

Step 1 is the test-pack card ST-TEN05-013-IN-01: it writes every test case of section 2 as a failing test. Each later card starts from those tests and writes only what makes its own cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN05-013-IN-01 (test pack) | all cases of section 2 (J, P or E, S and C), as failing tests | none yet |
| 2 | ST-TEN05-013-IN-01 | TC-TEN05-013-E01, TC-TEN05-013-E02, TC-TEN05-013-P01, TC-TEN05-013-P02, TC-TEN05-013-S01, TC-TEN05-013-S02 | `backend/tests/e2e/test_key_terminal_handoff.py`: test_key_in_use_revoked_over_limit |

## 5. The sub-tasks

### ST-TEN05-013-IN-01 test_key_in_use_revoked_over_limit

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/e2e/test_key_terminal_handoff.py` (New) |
| Classes and methods | test_key_in_use_revoked_over_limit |
| What to do | Create the file named above. Create, accepted calls, Last used, 121st call RATE_LIMITED, revoke, refusal at once. Uses a stand-in device client until EPIC-API-05 exists.<br>Write the test code only; it adds no production class.<br>This is the test-pack card of the story: it holds the failing tests of section 2 (J, P or E, S and C cases) and closes the story when they all pass. |
| Depends on | ST-TEN05-003-BE-05 |
| Test first | All cases: TC-TEN05-013-P01, TC-TEN05-013-E01, TC-TEN05-013-P02, TC-TEN05-013-E02, TC-TEN05-013-S01, TC-TEN05-013-S02; contract checks TC-TEN05-013-C01. Unit cases (J) beside the code, API cases (P) in `backend/tests/api/`, end-to-end (E) in `backend/tests/e2e/`, security cases (S) in `backend/tests/security/` (results under `test-results/security/`); each written first as a failing test and made real as the control cards are built. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 Slice F, file table row (no steps table for this method) |
| OWASP | A04 · AC-SEC-TEN-12-08 · the test proves a revoked key is refused at once although it was in the cache (control built in ST-TEN05-003-BE-05); A04 · AC-SEC-TEN-12-11 · the test proves the 121st call in a minute is RATE_LIMITED and the key stays active (control: RateLimitService of EPIC-SEC-01) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | every case of section 2 is written first and seen to fail, then passes as the other cards are built; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S01` of `AC-SEC-TEN-12-08`, `S02` of `AC-SEC-TEN-12-11` passes, and `@owasp A04 AC-SEC-TEN-12-08`, `@owasp A04 AC-SEC-TEN-12-11` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that; the results are saved under `test-results/`. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN05-013-IN-01 | TEN05-013-AC01, TEN05-013-AC02, TEN05-013-AC03, TEN05-013-AC04 | TC-TEN05-013-E01, TC-TEN05-013-E02, TC-TEN05-013-P01, TC-TEN05-013-P02, TC-TEN05-013-S01, TC-TEN05-013-S02 | `backend/tests/e2e/test_key_terminal_handoff.py` | 6.6 Slice F |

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
| B-10 | How the secret reaches the terminal | Copy by hand in Phase 1; ask ABC (Q-002) | Open |
| P-1 | Pseudo-code (pass 2 of the LLD) does not exist yet | Cards point to the LLD steps tables; add the pseudo-code file path to each card when pass 2 is accepted. | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of the story, written from the LLD v0.1 and the decision register. | Deepmindz |
