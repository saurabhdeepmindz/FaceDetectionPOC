# Sub-tasks US-TEN06-014 Security test pack for match strictness and policy

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Text in {blue}blue{/blue} is Suggested by Deepmindz for ABC to confirm; black is stated in the FRD, HLD or a workflow, or agreed.

## 1. Purpose and status

As a Security reviewer I run one pack that proves the policy rules against the whole path. This document breaks the story into small sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The IDs come from the LLD and are not changed.

| Item | Value |
|---|---|
| Story | US-TEN06-014 Security test pack for match strictness and policy |
| Epic | EPIC-TEN-06 Match strictness and policy |
| Story type and size | INT (integration or test pack), size - |
| Actor and trigger | Security reviewer. Before a sprint release of the policy screen and calls. |
| Built from | `stories.json` (US-TEN06-014); LLD `LLD-EPIC-TEN-06-match-strictness-and-policy-v0.1.md` (6.4 Slice D); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Contracts | owns none |
| FRD | FR-009.1, FR-009.3, FR-009.4 |
| Sub-tasks | 2 (IN-01 to IN-02) |
| Acceptance criteria | 4 (0 functional, 4 security) |
| Version | v0.1, 5 December 2026, draft |

Pseudo-code does not exist yet (pass 2 of the LLD comes later). Each card points to the LLD steps table of its method; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Test case ids follow `TC-TEN06-014-<letter><nn>`. P = API test (pytest), E = end-to-end journey; S = security test (one per security criterion, counted separately, run in the security suite, results under `test-results/security/`). The numbers J, P and E count only the functional criteria, the same as the story page.

| Story criterion | Epic criterion | Meaning (Given / When / Then) | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN06-014-AC01 | AC-SEC-TEN-13-01 | Given a signed-in administrator of tenant A, when they read or save the policy and put another tenant's identifier or site in the request, then the server returns nothing of tenant B, changes nothing, refuses with the standard error and records the attempt; the tenant is always taken from the session. | TC-TEN06-014-S01 (security) | IN-01 |
| TEN06-014-AC02 | AC-SEC-TEN-13-03 | Given a Platform Super Admin or Platform Support user, when they call the tenant policy read or save, then the server refuses it with the standard error until a decision gives them a right (Appendix B point 5). | TC-TEN06-014-S02 (security) | IN-01 |
| TEN06-014-AC03 | AC-SEC-TEN-13-09 | Given a saved change, when the audit log is read, then it holds an entry with who, when, source address, old value and new value; and given a refused change, then the refusal is also logged; no entry can be edited or removed by a tenant user or by the application. | TC-TEN06-014-S03 (security) | IN-01 |
| TEN06-014-AC04 | AC-SEC-TEN-13-11 | Given the build of this epic, when the dependency audit runs, then no new library is added by this epic and critical findings with a fix stop the build. | TC-TEN06-014-S04 (security) | IN-02 |

Contract checks (C): the LLD test plan counts 0 for this story, named `TC-TEN06-014-C01` and on; they check the reply shape against the contract and are written in the test-pack card ST-TEN06-014-IN-01. LLD counts for this story: J 0, P 0, E 0, C 0, S 4.

## 3. What must exist first

This epic reserves no foundation sub-task (story number 000). What every slice stands on is the thin foundation of LLD section 6.0. Each item is built by another epic, so it is not a card here; until it exists the stand-in below is used in the tests.

| Item | Owner | Stand-in until it exists |
|---|---|---|

## 4. Work order (test first)

Step 1 is the test-pack card ST-TEN06-014-IN-01: it writes every test case of section 2 as a failing test. Each later card starts from those tests and writes only what makes its own cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN06-014-IN-01 (test pack) | all cases of section 2 (J, P or E, S and C), as failing tests | none yet |
| 2 | ST-TEN06-014-IN-01 | TC-TEN06-014-S01, TC-TEN06-014-S02, TC-TEN06-014-S03 | `backend/tests/security/test_policy_security.py`: PolicySecurityTests |
| 3 | ST-TEN06-014-IN-02 | TC-TEN06-014-S04 | `backend/tests/security/test_policy_dependencies.py`: PolicyDependencyAuditTest |

## 5. The sub-tasks

### ST-TEN06-014-IN-01 PolicySecurityTests

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_policy_security.py` (New) (folder has only `.gitkeep`) |
| Classes and methods | PolicySecurityTests: `test_cross_tenant_refused`, `test_platform_user_refused`, `test_audit_entry_and_refusal` |
| What to do | Create the file named above. Two tenants, all four roles (S).<br>Write the test code only; it adds no production class.<br>This is the test-pack card of the story: it holds the failing tests of section 2 (J, P or E, S and C cases) and closes the story when they all pass. |
| Depends on | none |
| Test first | All cases: TC-TEN06-014-S01, TC-TEN06-014-S02, TC-TEN06-014-S03, TC-TEN06-014-S04. Unit cases (J) beside the code, API cases (P) in `backend/tests/api/`, end-to-end (E) in `backend/tests/e2e/`, security cases (S) in `backend/tests/security/` (results under `test-results/security/`); each written first as a failing test and made real as the control cards are built. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 Slice D, file table row (no steps table for this method) |
| OWASP | A01 · AC-SEC-TEN-13-01 · test_cross_tenant_refused: tenant A cannot read or save with tenant B's identifier; A01 · AC-SEC-TEN-13-03 · test_platform_user_refused: roles 10001 and 10002 are refused on read and save; A09 · AC-SEC-TEN-13-09 · test_audit_entry_and_refusal: a saved change and a refused change both leave an audit entry |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | every case of section 2 is written first and seen to fail, then passes as the other cards are built; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S01` of `AC-SEC-TEN-13-01`, `S02` of `AC-SEC-TEN-13-03`, `S03` of `AC-SEC-TEN-13-09` passes, and `@owasp A01 AC-SEC-TEN-13-01`, `@owasp A01 AC-SEC-TEN-13-03`, `@owasp A09 AC-SEC-TEN-13-09` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that; the results are saved under `test-results/`. |

### ST-TEN06-014-IN-02 PolicyDependencyAuditTest

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_policy_dependencies.py` (New) |
| Classes and methods | PolicyDependencyAuditTest: `test_no_new_library` |
| What to do | Create the file named above. Checks that `pyproject.toml` and the front-end lock file gain no library from this epic.<br>Write the test code only; it adds no production class. |
| Depends on | Reuse Pipeline gates (EPIC-SEC-01) |
| Test first | TC-TEN06-014-S04; supporting tests without their own id carry story US-TEN06-014 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 Slice D, file table row (no steps table for this method) |
| OWASP | A06 · AC-SEC-TEN-13-11 · No library added by this epic; dependency audit stops the build on a critical finding with a fix |
| Prevention checks | Branch table (answer class -> test id): another tenant's id: nothing returned -> TC-TEN06-014-S01; 403 FORBIDDEN -> TC-TEN06-014-S02; 503 SERVICE_UNAVAILABLE and late call: refused with the standard body -> supporting test. Other prevention rows: not applicable to this card. |
| Done when | tests TC-TEN06-014-S04 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S04` of `AC-SEC-TEN-13-11` passes, and `@owasp A06 AC-SEC-TEN-13-11` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN06-014-IN-01 | TEN06-014-AC01, TEN06-014-AC02, TEN06-014-AC03 | TC-TEN06-014-S01, TC-TEN06-014-S02, TC-TEN06-014-S03 | `backend/tests/security/test_policy_security.py` | 6.4 Slice D |
| ST-TEN06-014-IN-02 | TEN06-014-AC04 | TC-TEN06-014-S04 | `backend/tests/security/test_policy_dependencies.py` | 6.4 Slice D |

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
| B5 | Platform users on tenant policy | No access (tenant data stays with the tenant) | Open |
| P-1 | Pseudo-code (pass 2 of the LLD) does not exist yet | Cards point to the LLD steps tables; add the pseudo-code file path to each card when pass 2 is accepted. | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of the story, written from the LLD v0.1 and the decision register. | Deepmindz |
