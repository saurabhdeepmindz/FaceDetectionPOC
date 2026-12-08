# Sub-tasks US-TEN08-008 Usage epic test pack: tenant isolation, roles and build checks

{blue}Text in blue is Suggested by Deepmindz for ABC to confirm; black text is stated in the story, the LLD, the decision register or agreed.{/blue}

## 1. Purpose and status

This document gives the developer one card for every sub-task the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test to write first and when it is done. IDs are fixed by the LLD and are not changed here.

| Item | Value |
|---|---|
| Story | US-TEN08-008 Usage epic test pack: tenant isolation, roles and build checks (integration and test pack) |
| Epic | EPIC-TEN-08 Tenant usage (screen TEN-15, module M002) |
| Built from | `LLD-EPIC-TEN-08-tenant-usage-v0.1.md` (slices 6.6); `stories.json` of the epic; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Sub-tasks | 1 (`ST-TEN08-008-IN-01` to `ST-TEN08-008-IN-01`) |
| Acceptance criteria | 3 (3 security) |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD table its method steps come from |
| Closing card (test pack) | `ST-TEN08-008-IN-01` |
| Version | v0.1 draft, 5 December 2026 |

## 2. Acceptance criteria and tests

Test letters: P = pytest API test; E = Playwright or httpx journey; S = security test (one per security criterion); C = contract test (one per story, listed on the closing card). Test-case id form `TC-TEN08-008-<letter><nn>`.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN08-008.1 | AC-SEC-TEN-15-01 | Given users of two tenants, when each tries the other's usage through changed parameters, then nothing of the other tenant is returned and every attempt is recorded. | TC-TEN08-008-S01 | `ST-TEN08-008-IN-01` |
| TEN08-008.2 | AC-SEC-TEN-15-03 | {blue}Given a Viewer, when every write method is tried on the usage route, then every one is refused and reading and exporting work. | TC-TEN08-008-S02 | `ST-TEN08-008-IN-01` |
| TEN08-008.3 | AC-SEC-TEN-15-11 | {blue}Given the build of this epic, when the dependency audit runs, then critical and high findings with a fix stop the build. | TC-TEN08-008-S03 | `ST-TEN08-008-IN-01` |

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
| 1 | `ST-TEN08-008-IN-01` | all: S01, S02, S03 (red) | `TestTenantIsolation`, `TestViewerWrites`, `TestUsageDependencyAudit` (two tenants, every ... |

## 5. The sub-tasks

### ST-TEN08-008-IN-01 TestTenantIsolation

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/usage/test_tenant_usage_security.py` - New |
| Classes and methods | `TestTenantIsolation`, `TestViewerWrites`, `TestUsageDependencyAudit` (two tenants, every write method, audit result) |
| What to do | 1. Write the test file named in the class row with one case per test-case id of the story.<br>2. Cases are written first from the Given / When / Then of the criteria and fail until the code exists. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Closing card: write all test cases of this story first, red: S01, S02, S03. S in `backend/tests/security/usage/test_tenant_usage_security.py`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 (S6 Equality with the platform report and the epic test pack), file table row of `ST-TEN08-008-IN-01` |
| OWASP | A06 · AC-SEC-TEN-15-11 · Dependency audit stops the build on a critical or high finding with a fix; no new library in this epic / A01 · AC-SEC-TEN-15-01 · nothing of the other tenant is returned and every attempt is recorded (built here for this story; the LLD 7a row sits on another card) / A01 · AC-SEC-TEN-15-03 · every one is refused and reading and exporting work (built here for this story; the LLD 7a row sits on another card) |
| Done when | the tests S01, S02, S03 of story 008 pass; the security test S01 of AC-SEC-TEN-15-01 and S02 of AC-SEC-TEN-15-03 and S03 of AC-SEC-TEN-15-11 passes, and `@owasp A06 AC-SEC-TEN-15-11 @owasp A01 AC-SEC-TEN-15-01 @owasp A01 AC-SEC-TEN-15-03` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

## 6. Trace

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-TEN08-008-IN-01` | TEN08-008.1, TEN08-008.2, TEN08-008.3 | S01, S02, S03 | `test_tenant_usage_security.py` | 6.6 |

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
