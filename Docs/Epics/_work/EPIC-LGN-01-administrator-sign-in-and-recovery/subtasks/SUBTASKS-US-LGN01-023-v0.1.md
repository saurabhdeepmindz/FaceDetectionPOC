# Sub-tasks US-LGN01-023 Sign-in security test pack: no demo accounts, no unguarded route (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed.

## 1. Purpose and status

One card per sub-task id that the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids are fixed by the LLD and are not changed here. Hours are shared out at sprint planning, never here.

| Item | Value |
|---|---|
| Story | US-LGN01-023 Sign-in security test pack: no demo accounts, no unguarded route (INT) |
| Epic | EPIC-LGN-01 Administrator sign-in and recovery |
| Built from | Story set v0.1 (`stories.json`), LLD EPIC-LGN-01 v0.1 (slice S11), decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where it differs from the LLD) |
| Sub-task count | 3 |
| Criteria | 2 (1 security) |
| Story size (from the story) | none (test pack, no build hours) |
| Pseudo-code | Not yet written (pass 2). Each card names the LLD table its steps come from. |
| Version | v0.1, 5 December 2026 |
| Status | Draft for review |

## 2. Acceptance criteria and tests

Test case ids use the form `TC-LGN01-023-<letter><nn>`. Letters for this story: P = API chain test (pytest); E = Journey test (Playwright); S = security test (one per security criterion, in the security suite). Security criteria are counted separately.

| Criterion | Epic criterion | What it says | Test case(s) | Test name or file | Sub-tasks that make it pass |
|---|---|---|---|---|---|
| {blue}AC-US-LGN01-023-01{/blue} | AC-LGN-01-20 | {blue}Given the review page of the mock-up, when the product is built, then the Demo accounts panel and the demo codes do not exist in the product.{/blue} | TC-LGN01-023-P01 (P); TC-LGN01-023-E01 (E) | P: `test_no_demo_accounts_or_codes`; E: no-demo-panel.spec.ts: product build has no Demo accounts panel | `ST-LGN01-023-IN-01`, `ST-LGN01-023-IN-03`, `ST-LGN01-023-IN-02` (test pack) |
| AC-US-LGN01-023-02 | AC-SEC-LGN-01-18 | Given the production system, when it is inspected, then there are no demo accounts, no demo codes and no default credentials, and the sign-in routes are the only routes open without a session besides the health check and the set-password, forgot-password and second-factor routes. | TC-LGN01-023-S01 (S) | `test_ac_sec_lgn_01_18` in `backend/tests/security/test_sign_in_surface.py and test_sign_in_controls.py`; also: `test_public_routes_equal_written_list` | `ST-LGN01-023-IN-01`, `ST-LGN01-023-IN-02` |

The test-pack card of this story is `ST-LGN01-023-IN-02`. It is not done last: every other card starts by writing its own tests from it.

## 3. What must exist first

No foundation sub-tasks `ST-LGN01-000-..` are reserved in the LLD (section 6.0 lists no ids). What the cards of this story need that is not built by this story:

| Needs | Owner | Stand-in until it exists |
|---|---|---|

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 0 | `ST-LGN01-023-IN-02` | All cases of section 2, as failing tests (S cases as placeholders) | Closes last; written first |
| 1 | `ST-LGN01-023-IN-01` | Unit test of the card; TC-LGN01-023-P01, TC-LGN01-023-S01 | test_sign_in_surface.py |
| 2 | `ST-LGN01-023-IN-03` | Unit test of the card; TC-LGN01-023-P01 | no-demo-panel.spec.ts |

## 5. The sub-tasks

Each card has the rows: Relative size, Files, Classes and methods, What to do, Depends on, Test first, Pseudo-code, OWASP (only where the LLD control table gives the card a control), Done when, Prevention checks. Cards follow the LLD order.

### ST-LGN01-023-IN-01 test_sign_in_surface.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_sign_in_surface.py` : New |
| Classes and methods | test_no_demo_accounts_or_codes, test_no_default_credentials, test_public_routes_equal_written_list, test_first_super_admin_has_no_preset_password |
| What to do | This is the test-pack card of the story (it closes the story's tests). Write every case below first, each from the Given / When / Then of its criterion (section 2), as a failing test; the case turns green as the other cards of the story are built.<br>Cases named in the LLD: `test_no_demo_accounts_or_codes`; `test_no_default_credentials`; `test_public_routes_equal_written_list`; `test_first_super_admin_has_no_preset_password`. |
| Depends on | No other card of this epic |
| Test first | Test card of an INT or test-support file; its cases are in section 2 of this document and in the test-pack card ST-LGN01-023-IN-02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S11, file table row ST-LGN01-023-IN-01 (no steps table for this item; the 'Classes and methods' text is the brief) |
| OWASP | A05 · AC-SEC-LGN-01-18 · The product build has no Demo accounts panel and does not load the demo scripts of the HF pages |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-023-S01 of `AC-SEC-LGN-01-18` passes, and `@owasp A05 AC-SEC-LGN-01-18` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-023-IN-02 test_sign_in_controls.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_sign_in_controls.py` : New |
| Classes and methods | one test per AC-SEC-LGN-01-nn (see section 10) |
| What to do | This is the test-pack card of the story (it closes the story's tests). Write every case below first, each from the Given / When / Then of its criterion (section 2), as a failing test; the case turns green as the other cards of the story are built.<br>Cases named in the LLD: one test per AC-SEC-LGN-01-nn (see section 10).<br>Security tests: S01 (`test_ac_sec_lgn_01_18`). Each is written first as a placeholder from the criterion's Given / When / Then, runs in the security suite and saves under `.../test-results/security/`. |
| Depends on | No other card of this epic |
| Test first | All cases of the story, in file `backend/tests/security/test_sign_in_controls.py`: TC-LGN01-023-P01, TC-LGN01-023-E01, TC-LGN01-023-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S11, file table row ST-LGN01-023-IN-02 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-023-IN-03 no-demo-panel.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/no-demo-panel.spec.ts` : New |
| Classes and methods | product build has no Demo accounts panel and no demo codes |
| What to do | This is the test-pack card of the story (it closes the story's tests). Write every case below first, each from the Given / When / Then of its criterion (section 2), as a failing test; the case turns green as the other cards of the story are built.<br>Cases named in the LLD: product build has no Demo accounts panel and no demo codes. |
| Depends on | No other card of this epic |
| Test first | Test card of an INT or test-support file; its cases are in section 2 of this document and in the test-pack card ST-LGN01-023-IN-02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S11, file table row ST-LGN01-023-IN-03 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-LGN01-023-IN-01` | AC-LGN-01-20, AC-SEC-LGN-01-18 | TC-LGN01-023-P01, TC-LGN01-023-S01 | `backend/tests/security/test_sign_in_surface.py` | LLD S11 |
| `ST-LGN01-023-IN-02` | all | all | `backend/tests/security/test_sign_in_controls.py` | LLD S11 |
| `ST-LGN01-023-IN-03` | AC-LGN-01-20 | TC-LGN01-023-P01 | `frontend/tests/e2e/no-demo-panel.spec.ts` | LLD S11 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2). Until it exists, build from the 'What to do' steps of the card.
- Test first: write the tests of the card before the code; the test-pack card holds the cases of the story.
- Update the LLD with the code: if the build differs, change the LLD file table and tell the owner.
- Status values in the class block: pseudo, then elaborated, then built. A card with an OWASP row is not marked built until its security test passes and `@owasp` is in the class block.
- No secrets in logs: a password, a code, a link value or a secret never reaches a log line, an address, a body or an audit entry.
- Reuse the EPIC-SEC-01 classes; do not copy them. Where the decision register (DR-nn) and the LLD differ, the register applies.
- Limits: no file over 250 lines, no method over 30 lines.

## 8. Open points

| # | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | DR-15: no default credentials; the host-run command is the only way to a first Super Administrator. | {blue}As the register states{/blue} | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-task cards (pass 1; pseudo-code not yet written) | Deepmindz |
