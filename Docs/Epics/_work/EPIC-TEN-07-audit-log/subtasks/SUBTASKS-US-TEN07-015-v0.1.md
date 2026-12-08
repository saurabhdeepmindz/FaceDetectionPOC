# Sub-tasks US-TEN07-015 Security test pack for the audit log

{blue}Text in blue is Suggested by Deepmindz for ABC to confirm; black text is stated in the story, the LLD, the decision register or agreed.{/blue}

## 1. Purpose and status

This document gives the developer one card for every sub-task the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test to write first and when it is done. IDs are fixed by the LLD and are not changed here.

| Item | Value |
|---|---|
| Story | US-TEN07-015 Security test pack for the audit log (integration and test pack) |
| Epic | EPIC-TEN-07 Audit log (screen TEN-14, module M007) |
| Built from | `LLD-EPIC-TEN-07-audit-log-v0.1.md` (slices 6.7); `stories.json` of the epic; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Sub-tasks | 2 (`ST-TEN07-015-IN-01` to `ST-TEN07-015-IN-02`) |
| Acceptance criteria | 5 (5 security) |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD table its method steps come from |
| Closing card (test pack) | `ST-TEN07-015-IN-01` |
| Version | v0.1 draft, 5 December 2026 |

## 2. Acceptance criteria and tests

Test letters: P = pytest API test; E = Playwright or httpx journey; S = security test (one per security criterion); C = contract test (one per story, listed on the closing card). Test-case id form `TC-TEN07-015-<letter><nn>`.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN07-015-AC01 | AC-SEC-TEN-14-01 | Given a signed-in user of tenant A, when they change a check identifier, filter value or tenant identifier in a request to the log or detail call, then nothing of tenant B is returned, the standard error is returned and the attempt is recorded. | TC-TEN07-015-S01 | `ST-TEN07-015-IN-01` |
| TEN07-015-AC02 | AC-SEC-TEN-14-03 | Given a Platform Super Admin or Platform Support user, when they call the tenant log, then the server refuses it until a decision gives them a right (Appendix B). | TC-TEN07-015-S02 | `ST-TEN07-015-IN-01` |
| TEN07-015-AC03 | AC-SEC-TEN-14-07 | Given hostile strings (quote, comment, statement separator) in the Employee ID or Reason code filter, when they are sent, then they are treated as plain text and return no extra rows. | TC-TEN07-015-S03 | `ST-TEN07-015-IN-01` |
| TEN07-015-AC04 | AC-SEC-TEN-14-14 | Given an existing entry, when anyone tries to change or remove it through the application, then the attempt is refused and any change made behind the application is detected; only the retention job removes entries. | TC-TEN07-015-S04 | `ST-TEN07-015-IN-01` |
| TEN07-015-AC05 | AC-SEC-TEN-14-17 | Given the build of this epic, when the dependency audit runs, then critical and high findings with a fix stop the build; no new library is added for the table or the export. | TC-TEN07-015-S05 | `ST-TEN07-015-IN-02` |

Each security test (S) is written first from the criterion's Given / When / Then as a placeholder that becomes real as the control cards are built. It runs in the security suite and saves under `.../test-results/security/`.

## 3. What must exist first

**Sub-tasks of other stories this story builds on**

None. This story starts from its own cards and the platform pieces below.

**Platform and other-epic pieces (reuse, never rebuilt here)**

| Piece | Owner | Used by | If not built yet |
|---|---|---|---|
| `DependencyAuditGate` | EPIC-SEC-01 | `IN-02` | Stand-in of LLD section 8 (fake in `tests/`) |

This epic reserves no foundation sub-task (`ST-TEN07-000-..` does not exist in the LLD); the thin foundation of LLD 6.0 is reuse of platform and shared pieces.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-TEN07-015-IN-01` | all: S01, S02, S03, S04, S05 (red) | cross-tenant, platform user, hostile strings, tamper attempts |
| 2 | `ST-TEN07-015-IN-02` | S05 | `DependencyAuditGate.run` (platform gate; no library added by this epic) |

## 5. The sub-tasks

### ST-TEN07-015-IN-01 test_audit_log_security.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_audit_log_security.py` - New |
| Classes and methods | cross-tenant, platform user, hostile strings, tamper attempts |
| What to do | 1. Cross-tenant list, detail and export: nothing of the other tenant, standard error, attempt recorded.<br>2. Platform-user attempts refused; hostile strings are plain text.<br>3. Attempts to change or remove an entry: a direct UPDATE as the application role fails; a change made as an owner is found by `verify_day`. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Closing card: write all test cases of this story first, red: S01, S02, S03, S04, S05. S in `backend/tests/security/test_audit_log_security.py`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 (Slice G: integration and security packs), file table row of `ST-TEN07-015-IN-01` (steps written for this card from the LLD text below the tables) |
| OWASP | A01 · AC-SEC-TEN-14-01 · nothing of tenant B is returned, the standard error is returned and the attempt is recorded (built here for this story; the LLD 7a row sits on another card) / A01 · AC-SEC-TEN-14-03 · the server refuses it until a decision gives them a right (Appendix B) (built here for this story; the LLD 7a row sits on another card) / A03 · AC-SEC-TEN-14-07 · they are treated as plain text and return no extra rows (built here for this story; the LLD 7a row sits on another card) / A08 · AC-SEC-TEN-14-14 · the attempt is refused and any change made behind the application is detected; only the retention job removes entries (built here for this story; the LLD 7a row sits on another card) |
| Done when | the tests S01, S02, S03, S04 of story 015 pass; the security test S01 of AC-SEC-TEN-14-01 and S02 of AC-SEC-TEN-14-03 and S03 of AC-SEC-TEN-14-07 and S04 of AC-SEC-TEN-14-14 passes, and `@owasp A01 AC-SEC-TEN-14-01 @owasp A01 AC-SEC-TEN-14-03 @owasp A03 AC-SEC-TEN-14-07 @owasp A08 AC-SEC-TEN-14-14` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-015-IN-02 DependencyAuditGate.run

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `scripts/check.sh` - Keep (exists; `make check` runs the dependency audit of EPIC-SEC-01) |
| Classes and methods | `DependencyAuditGate.run` (platform gate; no library added by this epic) |
| What to do | 1. No new code: confirm `make check` runs the dependency audit of EPIC-SEC-01 and stops on a critical or high finding that has a fix.<br>2. Confirm this epic adds no library. |
| Depends on | Reuse DependencyAuditGate (EPIC-SEC-01) |
| Test first | Write first: S05 in `backend/tests/security/test_audit_log_security.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 (Slice G: integration and security packs), file table row of `ST-TEN07-015-IN-02` (steps written for this card from the LLD text below the tables) |
| OWASP | A06 · AC-SEC-TEN-14-17 · Dependency audit stops the build on critical or high findings; no new library |
| Done when | the tests S05 of story 015 pass; the security test S05 of AC-SEC-TEN-14-17 passes, and `@owasp A06 AC-SEC-TEN-14-17` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

## 6. Trace

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-TEN07-015-IN-01` | TEN07-015-AC01, TEN07-015-AC02, TEN07-015-AC03, TEN07-015-AC04 | S01, S02, S03, S04 | `test_audit_log_security.py` | 6.7 |
| `ST-TEN07-015-IN-02` | TEN07-015-AC05 | S05 | `check.sh` | 6.7 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2 is not written yet: until it is, build the method from the steps named in the card).
- Test first: write the story's tests (closing card) and the card's own tests before the code, and see them fail.
- Update the LLD with the code in the same change; the LLD and the code never drift.
- Status values of a class block: pseudo -> elaborated -> built. A control class is not marked built before its security test passes and its `@owasp` tag is in the block.
- No secret, photo, template, password or token in a log line, a reply or a test fixture.
- Reuse platform classes by name (EPIC-SEC-01); do not write a second copy. Where the decision register and the LLD differ, the register applies and the card says so.
- Classes stay within 250 lines and methods within 30 lines; routers hold no query and no business rule.

## 8. Open points

| No. | Open point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | None beyond the LLD open points | - | - |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task, pseudo-code pending (pass 2) | Deepmindz |
