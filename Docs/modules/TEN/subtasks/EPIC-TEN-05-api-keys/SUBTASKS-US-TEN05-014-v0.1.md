# Sub-tasks US-TEN05-014 Security test pack for API keys

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Text in {blue}blue{/blue} is Suggested by Deepmindz for ABC to confirm; black is stated in the FRD, HLD or a workflow, or agreed.

## 1. Purpose and status

As a Security reviewer I run one pack that proves the key rules against the whole path. This document breaks the story into small sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The IDs come from the LLD and are not changed.

| Item | Value |
|---|---|
| Story | US-TEN05-014 Security test pack for API keys |
| Epic | EPIC-TEN-05 API keys |
| Story type and size | INT (integration or test pack), size - |
| Actor and trigger | Security reviewer. Before a sprint release of the key screen and calls. |
| Built from | `stories.json` (US-TEN05-014); LLD `LLD-EPIC-TEN-05-api-keys-v0.1.md` (6.6 Slice F); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Contracts | owns none |
| FRD | FR-008.1, FR-008.2, FR-008.3 |
| Sub-tasks | 2 (IN-01 to IN-02) |
| Acceptance criteria | 4 (0 functional, 4 security) |
| Version | v0.1, 5 December 2026, draft |

Pseudo-code does not exist yet (pass 2 of the LLD comes later). Each card points to the LLD steps table of its method; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Test case ids follow `TC-TEN05-014-<letter><nn>`. P = API test (pytest), E = end-to-end journey; S = security test (one per security criterion, counted separately, run in the security suite, results under `test-results/security/`). The numbers J, P and E count only the functional criteria, the same as the story page.

| Story criterion | Epic criterion | Meaning (Given / When / Then) | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN05-014-AC01 | AC-SEC-TEN-12-02 | Given users of tenants A and B, when each sends the other's key identifier or prefix in list and revoke calls, then nothing of the other tenant is returned or changed. | TC-TEN05-014-S01 (security) | IN-01, IN-02 |
| TEN05-014-AC02 | AC-SEC-TEN-12-05 | Given keys were created, when the database, cache, logs, audit entries and error bodies are scanned, then the full secret is found nowhere; only the hash and the prefix are stored. | TC-TEN05-014-S02 (security) | IN-01, IN-02 |
| TEN05-014-AC03 | AC-SEC-TEN-12-07 | Given many keys created one after the other, when their secrets are compared, then they all differ, have the stated length and show no pattern of name, time or prefix. | TC-TEN05-014-S03 (security) | IN-01, IN-02 |
| TEN05-014-AC04 | AC-SEC-TEN-12-13 | Given repeated calls with a revoked or unknown key above the stated threshold, when the threshold is passed, then an alert goes to the named owner. | TC-TEN05-014-S04 (security) | IN-01, IN-02 |

Contract checks (C): the LLD test plan counts 0 for this story, named `TC-TEN05-014-C01` and on; they check the reply shape against the contract and are written in the test-pack card ST-TEN05-014-IN-02. LLD counts for this story: J 0, P 0, E 0, C 0, S 4.

## 3. What must exist first

This epic reserves no foundation sub-task (story number 000). What every slice stands on is the thin foundation of LLD section 6.0. Each item is built by another epic, so it is not a card here; until it exists the stand-in below is used in the tests.

| Item | Owner | Stand-in until it exists |
|---|---|---|

## 4. Work order (test first)

Step 1 is the test-pack card ST-TEN05-014-IN-02: it writes every test case of section 2 as a failing test. Each later card starts from those tests and writes only what makes its own cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN05-014-IN-02 (test pack) | all cases of section 2 (J, P or E, S and C), as failing tests | none yet |
| 2 | ST-TEN05-014-IN-01 | TC-TEN05-014-S01, TC-TEN05-014-S02, TC-TEN05-014-S03, TC-TEN05-014-S04 | `backend/tests/data/seed_test_data.py`: seed_test_data |
| 3 | ST-TEN05-014-IN-02 | TC-TEN05-014-S01, TC-TEN05-014-S02, TC-TEN05-014-S03, TC-TEN05-014-S04 | `backend/tests/security/test_api_keys_security.py`: test_cross_tenant, test_hash_only, test_secret_not_in_logs, test_refusal_alert |

## 5. The sub-tasks

### ST-TEN05-014-IN-01 seed_test_data

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/data/seed_test_data.py` (Extend) |
| Classes and methods | seed_test_data: set `two_tenants_with_keys` |
| What to do | Extend the file named above. Skeleton script exists (guard on `ENVIRONMENT`, `--dry-run`). Adds the set the three packs need: two tenants, each with an active, a revoked and an admin-scope key. Set added to `datasets.json`.<br>Write the test code only; it adds no production class. |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-014-IN-02 |
| Test first | TC-TEN05-014-S01, TC-TEN05-014-S02, TC-TEN05-014-S03, TC-TEN05-014-S04; supporting tests without their own id carry story US-TEN05-014 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 Slice F, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-014-S01, TC-TEN05-014-S02, TC-TEN05-014-S03, TC-TEN05-014-S04 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-014-IN-02 test_cross_tenant, test_hash_only, test_secret_not_in_logs, test_refusal_alert

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_api_keys_security.py` (New) |
| Classes and methods | test_cross_tenant, test_hash_only, test_secret_not_in_logs, test_refusal_alert |
| What to do | Create the file named above. The one pack of story 014: tenant boundary, hash only, secret in no log, audit entry, alert. `tests/security/` has `.gitkeep` today.<br>Write the test code only; it adds no production class.<br>This is the test-pack card of the story: it holds the failing tests of section 2 (J, P or E, S and C cases) and closes the story when they all pass. |
| Depends on | none |
| Test first | All cases: TC-TEN05-014-S01, TC-TEN05-014-S02, TC-TEN05-014-S03, TC-TEN05-014-S04. Unit cases (J) beside the code, API cases (P) in `backend/tests/api/`, end-to-end (E) in `backend/tests/e2e/`, security cases (S) in `backend/tests/security/` (results under `test-results/security/`); each written first as a failing test and made real as the control cards are built. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 Slice F, file table row (no steps table for this method) |
| OWASP | A01 · AC-SEC-TEN-12-02 · test_cross_tenant: tenants A and B send each other's key id or prefix in list and revoke calls; nothing crosses; A02 · AC-SEC-TEN-12-05 · test_hash_only and test_secret_not_in_logs: the database, cache, logs, audit entries and error bodies hold no secret; A02 · AC-SEC-TEN-12-07 · many created secrets all differ, have the stated length and cannot be guessed from name, time or prefix; A09 · AC-SEC-TEN-12-13 · test_refusal_alert: refusals above the threshold raise one alert |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | every case of section 2 is written first and seen to fail, then passes as the other cards are built; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S01` of `AC-SEC-TEN-12-02`, `S02` of `AC-SEC-TEN-12-05`, `S03` of `AC-SEC-TEN-12-07`, `S04` of `AC-SEC-TEN-12-13` passes, and `@owasp A01 AC-SEC-TEN-12-02`, `@owasp A02 AC-SEC-TEN-12-05`, `@owasp A02 AC-SEC-TEN-12-07`, `@owasp A09 AC-SEC-TEN-12-13` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that; the results are saved under `test-results/`. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN05-014-IN-01 | TEN05-014-AC01, TEN05-014-AC02, TEN05-014-AC03, TEN05-014-AC04 | TC-TEN05-014-S01, TC-TEN05-014-S02, TC-TEN05-014-S03, TC-TEN05-014-S04 | `backend/tests/data/seed_test_data.py` | 6.6 Slice F |
| ST-TEN05-014-IN-02 | TEN05-014-AC01, TEN05-014-AC02, TEN05-014-AC03, TEN05-014-AC04 | TC-TEN05-014-S01, TC-TEN05-014-S02, TC-TEN05-014-S03, TC-TEN05-014-S04 | `backend/tests/security/test_api_keys_security.py` | 6.6 Slice F |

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
| P-1 | Pseudo-code (pass 2 of the LLD) does not exist yet | Cards point to the LLD steps tables; add the pseudo-code file path to each card when pass 2 is accepted. | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of the story, written from the LLD v0.1 and the decision register. | Deepmindz |
