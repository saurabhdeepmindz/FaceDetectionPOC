# Sub-tasks US-TEN08-007 Tenant usage equals the platform usage report

{blue}Text in blue is Suggested by Deepmindz for ABC to confirm; black text is stated in the story, the LLD, the decision register or agreed.{/blue}

## 1. Purpose and status

This document gives the developer one card for every sub-task the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test to write first and when it is done. IDs are fixed by the LLD and are not changed here.

| Item | Value |
|---|---|
| Story | US-TEN08-007 Tenant usage equals the platform usage report (integration and test pack) |
| Epic | EPIC-TEN-08 Tenant usage (screen TEN-15, module M002) |
| Built from | `LLD-EPIC-TEN-08-tenant-usage-v0.1.md` (slices 6.6); `stories.json` of the epic; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Sub-tasks | 2 (`ST-TEN08-007-IN-01` to `ST-TEN08-007-IN-02`) |
| Acceptance criteria | 2 (1 security) |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD table its method steps come from |
| Closing card (test pack) | `ST-TEN08-007-IN-02` |
| Version | v0.1 draft, 5 December 2026 |

## 2. Acceptance criteria and tests

Test letters: P = pytest API test; E = Playwright or httpx journey; S = security test (one per security criterion); C = contract test (one per story, listed on the closing card). Test-case id form `TC-TEN08-007-<letter><nn>`.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN08-007.1 | AC-TEN-15-08 | {blue}Given the same tenant and the same period, when the tenant page and the platform usage report are compared, then the checks, the photos and the day totals are equal. | TC-TEN08-007-P01, TC-TEN08-007-E01 | `ST-TEN08-007-IN-01`, `ST-TEN08-007-IN-02` |
| TEN08-007.2 | AC-SEC-TEN-15-04 | {blue}Given a Platform Super Admin or Platform Support user, when they call the tenant usage route and then the platform usage route, then the first is refused and the second answers for all tenants. | TC-TEN08-007-S01 | `ST-TEN08-007-IN-01` |

Each security test (S) is written first from the criterion's Given / When / Then as a placeholder that becomes real as the control cards are built. It runs in the security suite and saves under `.../test-results/security/`.

## 3. What must exist first

**Sub-tasks of other stories this story builds on**

None. This story starts from its own cards and the platform pieces below.

**Platform and other-epic pieces (reuse, never rebuilt here)**

None named in this story's cards.

This epic reserves no foundation sub-task (`ST-TEN08-000-..` does not exist in the LLD); the thin foundation of LLD 6.0 is reuse of platform and shared pieces.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-TEN08-007-IN-02` | all: E01, P01, S01 (red) | Playwright: tenant page equals platform report for the same period |
| 2 | `ST-TEN08-007-IN-01` | E01, P01, S01 | `TestUsageEqualsPlatformReport` (P, S: same day rows, midnight IST edge, three-photo ... |

## 5. The sub-tasks

### ST-TEN08-007-IN-01 TestUsageEqualsPlatformReport

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/usage/test_usage_equals_platform_report_api.py` - New |
| Classes and methods | `TestUsageEqualsPlatformReport` (P, S: same day rows, midnight IST edge, three-photo check, role split) |
| What to do | 1. Write the test file named in the class row with one case per test-case id of the story.<br>2. Cases are written first from the Given / When / Then of the criteria and fail until the code exists. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: E01 in `frontend/tests/e2e/tenant-usage/equals-platform-report.spec.ts`; P01 in `backend/tests/api/usage/test_usage_equals_platform_report_api.py`; S01 in `backend/tests/api/usage/test_usage_equals_platform_report_api.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 (S6 Equality with the platform report and the epic test pack), file table row of `ST-TEN08-007-IN-01` |
| OWASP | A01 · AC-SEC-TEN-15-04 · the platform usage route, then the first is refused and the second answers for all tenants (built here for this story; the LLD 7a row sits on another card) |
| Done when | the tests E01, P01, S01 of story 007 pass; the security test S01 of AC-SEC-TEN-15-04 passes, and `@owasp A01 AC-SEC-TEN-15-04` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-007-IN-02 equals-platform-report.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/tenant-usage/equals-platform-report.spec.ts` - New |
| Classes and methods | Playwright: tenant page equals platform report for the same period |
| What to do | 1. Write the Playwright spec named in the class row; one test per test-case id of the story.<br>2. Use the mock reply of the contract until the real route exists. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Closing card: write all test cases of this story first, red: E01, P01, S01. P in `backend/tests/api/usage/test_usage_equals_platform_report_api.py`. E in `frontend/tests/e2e/tenant-usage/equals-platform-report.spec.ts`. S in `backend/tests/api/usage/test_usage_equals_platform_report_api.py`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 (S6 Equality with the platform report and the epic test pack), file table row of `ST-TEN08-007-IN-02` |
| Done when | the tests E01, P01 of story 007 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

## 6. Trace

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-TEN08-007-IN-01` | TEN08-007.1, TEN08-007.2 | E01, P01, S01 | `test_usage_equals_platform_report_api.py` | 6.6 |
| `ST-TEN08-007-IN-02` | TEN08-007.1 | E01, P01 | `equals-platform-report.spec.ts` | 6.6 |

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
| 1 | Appendix B point 5: one day rule (IST) and the same columns in both reports; EPIC-PLT-03 story set owns the platform call | {blue}`IstDayService` is the one day rule; same columns as the platform report.{/blue} | Open |
| 2 | The platform report double: until EPIC-PLT-03 exists the test uses a double of the platform report. | {blue}Swap the double for the real route when EPIC-PLT-03 is built.{/blue} | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task, pseudo-code pending (pass 2) | Deepmindz |
