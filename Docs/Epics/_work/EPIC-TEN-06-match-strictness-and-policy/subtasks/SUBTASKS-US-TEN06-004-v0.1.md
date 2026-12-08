# Sub-tasks US-TEN06-004 Record every policy change with who, when, old and new value

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Text in {blue}blue{/blue} is Suggested by Deepmindz for ABC to confirm; black is stated in the FRD, HLD or a workflow, or agreed.

## 1. Purpose and status

As the platform, keep an unalterable record of every policy change so it can be explained later. This document breaks the story into small sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The IDs come from the LLD and are not changed.

| Item | Value |
|---|---|
| Story | US-TEN06-004 Record every policy change with who, when, old and new value |
| Epic | EPIC-TEN-06 Match strictness and policy |
| Story type and size | BE (back end), size Medium |
| Actor and trigger | Tenant Administrator (through the console). A save changes at least one value. |
| Built from | `stories.json` (US-TEN06-004); LLD `LLD-EPIC-TEN-06-match-strictness-and-policy-v0.1.md` (6.2 Slice B); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Contracts | owns C-TEN06-03 |
| FRD | FR-009.4 |
| Sub-tasks | 1 (BE-01 to BE-01) |
| Acceptance criteria | 4 (2 functional, 2 security) |
| Version | v0.1, 5 December 2026, draft |

Pseudo-code does not exist yet (pass 2 of the LLD comes later). Each card points to the LLD steps table of its method; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Test case ids follow `TC-TEN06-004-<letter><nn>`. J = unit test (pytest), P = API test (pytest); S = security test (one per security criterion, counted separately, run in the security suite, results under `test-results/security/`). The numbers J, P and E count only the functional criteria, the same as the story page.

| Story criterion | Epic criterion | Meaning (Given / When / Then) | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN06-004-AC01 | AC-TEN-13-09 | {blue}Given a saved change, when the save is answered, then the reply names the user, the date and time, the old value and the new value, and the same four facts are stored. | TC-TEN06-004-J01, TC-TEN06-004-P01 | BE-01 |
| TEN06-004-AC02 | AC-TEN-13-10 | {blue}Given a save in which no value differs from the stored one, when it is made, then no change record is written. | TC-TEN06-004-J02, TC-TEN06-004-P02 | BE-01 |
| TEN06-004-AC03 | AC-SEC-TEN-13-09 | Given a saved change, when the audit log is read, then it holds an entry with who, when, source address, old value and new value; and given a refused change, then the refusal is also logged; no entry can be edited or removed by a tenant user or by the application. | TC-TEN06-004-S01 (security) | BE-01 |
| TEN06-004-AC04 | AC-SEC-TEN-13-07 | {blue}Given Save changes sent twice or the same request replayed, when the second arrives, then no second change record results. | TC-TEN06-004-S02 (security) | BE-01 |

Contract checks (C): the LLD test plan counts 1 for this story, named `TC-TEN06-004-C01` and on; they check the reply shape against the contract and are written in the test-pack card ST-TEN06-004-BE-01. LLD counts for this story: J 2, P 2, E 0, C 1, S 2.

## 3. What must exist first

This epic reserves no foundation sub-task (story number 000). What every slice stands on is the thin foundation of LLD section 6.0. Each item is built by another epic, so it is not a card here; until it exists the stand-in below is used in the tests.

| Item | Owner | Stand-in until it exists |
|---|---|---|
| `AuditService` (record), audit log model and repository | EPIC-SEC-01 (US-SEC01-018) | `FakeAuditService` in the policy tests |

Cards of other stories of this epic that these cards build on:

| Sub-task | What it is |
|---|---|
| ST-TEN06-002-BE-05 | PolicyService (file `backend/libs/policy/services/policy_service.py`) |

## 4. Work order (test first)

Step 1 is the test-pack card ST-TEN06-004-BE-01: it writes every test case of section 2 as a failing test. Each later card starts from those tests and writes only what makes its own cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN06-004-BE-01 (test pack) | all cases of section 2 (J, P or E, S and C), as failing tests | none yet |
| 2 | ST-TEN06-004-BE-01 | TC-TEN06-004-J01, TC-TEN06-004-J02, TC-TEN06-004-P01, TC-TEN06-004-P02, TC-TEN06-004-S01, TC-TEN06-004-S02 | `backend/libs/policy/services/policy_change_service.py`: PolicyChangeService |

## 5. The sub-tasks

### ST-TEN06-004-BE-01 PolicyChangeService

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/policy/services/policy_change_service.py` (New) |
| Classes and methods | PolicyChangeService: `diff`, `build_records`, `record`, `record_refusal` |
| What to do | Create the file named above. Builds one record per changed field and writes through the shared `AuditService`.<br>Method steps (from the LLD, plain words):<br>1. (diff) Compare each new value to the stored one.<br>2. (diff) Return the list of (field, old, new). Empty list means no change.<br>3. (record) Build one record per change: actor, tenant, action `policy.change`, target `policy:<field>`, detail old and new, source address (C-TEN06-03).<br>4. (record) `AuditService.record` in the same unit of work.<br>5. (record) Return who and when for the reply.<br>6. (record_refusal) Build one record with action `policy.change.refused`, reason code, the value sent.<br>7. (record_refusal) Write it (own transaction, so the refusal is kept after the rollback).<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7).<br>This is the test-pack card of the story: it holds the failing tests of section 2 (J, P or E, S and C cases) and closes the story when they all pass. |
| Depends on | Reuse AuditService (EPIC-SEC-01); Reuse AuditService.record (EPIC-SEC-01); ST-TEN06-002-BE-05; stand-in until it exists: `FakeAuditService` in the policy tests |
| Test first | All cases: TC-TEN06-004-J01, TC-TEN06-004-P01, TC-TEN06-004-J02, TC-TEN06-004-P02, TC-TEN06-004-S01, TC-TEN06-004-S02; contract checks TC-TEN06-004-C01. Unit cases (J) beside the code, API cases (P) in `backend/tests/api/`, end-to-end (E) in `backend/tests/e2e/`, security cases (S) in `backend/tests/security/` (results under `test-results/security/`); each written first as a failing test and made real as the control cards are built. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 Slice B, steps table `PolicyChangeService.diff, PolicyChangeService.record, PolicyChangeService.record_refusal` |
| OWASP | A09 · AC-SEC-TEN-13-09 · Saved change: who, when, source address, old and new value written; no edit or delete by a tenant user or the application; A09 · AC-SEC-TEN-13-09 · Refused change (out of range, Viewer, platform user, other tenant) also logged; A04 · AC-SEC-TEN-13-07 · one Idempotency-Key gives one change record per changed field: a replayed save writes no second record (the helper is called in ST-TEN06-002-BE-05) |
| Prevention checks | Rollback test: `test_records_rolled_back_with_the_save` makes the second write fail and shows the first is undone (change records and the saved value); supporting test carrying story US-TEN06-004, case S01; Date rule: the change time is read from the shared clock in UTC; test with the clock at 23:00 local time. Other prevention rows: not applicable to this card. |
| Done when | every case of section 2 is written first and seen to fail, then passes as the other cards are built; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S02` of `AC-SEC-TEN-13-07`, `S01` of `AC-SEC-TEN-13-09` passes, and `@owasp A09 AC-SEC-TEN-13-09`, `@owasp A09 AC-SEC-TEN-13-09`, `@owasp A04 AC-SEC-TEN-13-07` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that; the results are saved under `test-results/`. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN06-004-BE-01 | TEN06-004-AC01, TEN06-004-AC02, TEN06-004-AC03, TEN06-004-AC04 | TC-TEN06-004-J01, TC-TEN06-004-J02, TC-TEN06-004-P01, TC-TEN06-004-P02, TC-TEN06-004-S01, TC-TEN06-004-S02 | `backend/libs/policy/services/policy_change_service.py` | 6.2 Slice B |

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
| B6 | No screen for administrator audit entries; retention | Add a policy-change section to the Audit Log Viewer (EPIC-TEN-07), 12 months | Open |
| T-3 | The LLD file table lets `last_change` come from `AuditService.latest_for_target` (suggested name) while open point D2 suggests storing it on the row | Follow D2: store `updated_by`, `updated_at` and a short `last_changes` text on the row; this card only writes the records. | Open |
| P-1 | Pseudo-code (pass 2 of the LLD) does not exist yet | Cards point to the LLD steps tables; add the pseudo-code file path to each card when pass 2 is accepted. | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of the story, written from the LLD v0.1 and the decision register. | Deepmindz |
