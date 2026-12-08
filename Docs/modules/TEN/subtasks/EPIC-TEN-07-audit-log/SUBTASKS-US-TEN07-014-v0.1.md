# Sub-tasks US-TEN07-014 From a check to the log to both read routes

{blue}Text in blue is Suggested by Deepmindz for ABC to confirm; black text is stated in the story, the LLD, the decision register or agreed.{/blue}

## 1. Purpose and status

This document gives the developer one card for every sub-task the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test to write first and when it is done. IDs are fixed by the LLD and are not changed here.

| Item | Value |
|---|---|
| Story | US-TEN07-014 From a check to the log to both read routes (integration and test pack) |
| Epic | EPIC-TEN-07 Audit log (screen TEN-14, module M007) |
| Built from | `LLD-EPIC-TEN-07-audit-log-v0.1.md` (slices 6.7); `stories.json` of the epic; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Sub-tasks | 2 (`ST-TEN07-014-IN-01` to `ST-TEN07-014-IN-02`) |
| Acceptance criteria | 3 (0 security) |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD table its method steps come from |
| Closing card (test pack) | `ST-TEN07-014-IN-02` |
| Version | v0.1 draft, 5 December 2026 |

## 2. Acceptance criteria and tests

Test letters: P = pytest API test; E = Playwright or httpx journey; S = security test (one per security criterion); C = contract test (one per story, listed on the closing card). Test-case id form `TC-TEN07-014-<letter><nn>`.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN07-014-AC01 | AC-TEN-14-01 | Given a check is made through the recognition API, when the administrator opens the Audit Log Viewer, then the check is one row with the facts of the check. | TC-TEN07-014-P01, TC-TEN07-014-E01 | `ST-TEN07-014-IN-01`, `ST-TEN07-014-IN-02` |
| TEN07-014-AC02 | AC-TEN-14-06 | Given a tenant's checks, when the log is read through the console and through `GET /v1/telemetry/logs`, then both return the same rows and only that tenant's. | TC-TEN07-014-P02, TC-TEN07-014-E02 | `ST-TEN07-014-IN-01`, `ST-TEN07-014-IN-02` |
| TEN07-014-AC03 | AC-TEN-14-14 | {blue}Given an employee is deleted (EPIC-API-07), when earlier rows are read, then they remain, hold the employee ID only and no face data. | TC-TEN07-014-P03, TC-TEN07-014-E03 | `ST-TEN07-014-IN-01`, `ST-TEN07-014-IN-02` |

This story has no security criterion of its own (end-to-end read comparison; the security rules are tested in the stories of each route and in the security pack). No S test is listed.

## 3. What must exist first

**Sub-tasks of other stories this story builds on**

None. This story starts from its own cards and the platform pieces below.

**Platform and other-epic pieces (reuse, never rebuilt here)**

None named in this story's cards.

This epic reserves no foundation sub-task (`ST-TEN07-000-..` does not exist in the LLD); the thin foundation of LLD 6.0 is reuse of platform and shared pieces.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-TEN07-014-IN-02` | all: E01, E02, E03, P01, P02, P03 (red) | Playwright: rows on the page match the API |
| 2 | `ST-TEN07-014-IN-01` | E01, E02, E03, P01, P02, P03 | journey: three checks, both routes, delete employee, compare rows, two tenants |

## 5. The sub-tasks

### ST-TEN07-014-IN-01 test_audit_log_journey.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_audit_log_journey.py` - New |
| Classes and methods | journey: three checks, both routes, delete employee, compare rows, two tenants |
| What to do | 1. Make a verified, a refused and a spoof-blocked check for tenant 1 and one check for tenant 2 through a fake pipeline that calls `write`.<br>2. Read through both routes (console and key-based) and compare the rows.<br>3. Delete the employee (EPIC-API-07, EPIC-TEN-02); read again: the ID stays, no face data.<br>4. Confirm tenant 2 sees none of tenant 1. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: E01, E02, E03 in `frontend/tests/e2e/audit-log-journey.spec.ts`; P01, P02, P03 in `backend/tests/api/test_audit_log_journey.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 (Slice G: integration and security packs), file table row of `ST-TEN07-014-IN-01` (steps written for this card from the LLD text below the tables) |
| Done when | the tests E01, E02, E03, P01, P02, P03 of story 014 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-014-IN-02 audit-log-journey.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/audit-log-journey.spec.ts` - New |
| Classes and methods | Playwright: rows on the page match the API |
| What to do | 1. Playwright: the rows shown on the page match the API rows for the same filter.<br>2. Use the sample data of the journey in `ST-TEN07-014-IN-01`. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Closing card: write all test cases of this story first, red: E01, E02, E03, P01, P02, P03. P in `backend/tests/api/test_audit_log_journey.py`. E in `frontend/tests/e2e/audit-log-journey.spec.ts`. C in `backend/tests/contract/audit/test_check_log_write_contract.py`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 (Slice G: integration and security packs), file table row of `ST-TEN07-014-IN-02` (steps written for this card from the LLD text below the tables) |
| Done when | the tests E01, E02, E03, P01, P02, P03 of story 014 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

## 6. Trace

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-TEN07-014-IN-01` | TEN07-014-AC01, TEN07-014-AC02, TEN07-014-AC03 | E01, E02, E03, P01, P02, P03 | `test_audit_log_journey.py` | 6.7 |
| `ST-TEN07-014-IN-02` | TEN07-014-AC01, TEN07-014-AC02, TEN07-014-AC03 | E01, E02, E03, P01, P02, P03 | `audit-log-journey.spec.ts` | 6.7 |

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
