# Sub-tasks US-PLT03-014 Test pack: platform routes refuse the wrong roles and the wrong tenants

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026

## 1. Purpose and status

This document turns story US-PLT03-014 into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD comes later), so each card points to the LLD steps table of its method.

| Item | Value |
|---|---|
| Story | US-PLT03-014 Test pack: platform routes refuse the wrong roles and the wrong tenants (INT) |
| Epic | EPIC-PLT-03 Platform overview and usage |
| Goal | As a Security reviewer, I want a repeatable set of direct-call tests on the overview and usage routes, so that access rules are proven and not assumed. |
| Built from | `LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md` (sections 6, 7a, 8, 10); `stories.json` US-PLT03-014; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22); skeleton `source-code` (path check only) |
| Contracts | owns: none; uses: none |
| Sub-tasks | 1 cards (014-IN-01) |
| Security criteria | 4 of 4 |
| Version | v0.1, 5 December 2026, draft for review. Blue text is Suggested - to confirm. |

## 2. Acceptance criteria and tests

The full test case id is `TC-PLT03-014-<letter><nn>`. J and P (or J and E, or P and E) count the non-security criteria in order; S counts the security criteria separately.

| Criterion | Epic criterion | Meaning | API test P (pytest) | End-to-end E | Security test S | Made to pass by |
|---|---|---|---|---|---|---|
| AC-US-PLT03-014-01 | AC-SEC-PLT-02-01 | Given a tenant administrator, a tenant viewer, or a person with no session, when they call the overview or platform usage routes directly, then the server refuses with the standard error and writes an audit entry; no tenant's figures are returned to them. | - | - | `TC-PLT03-014-S01` | `ST-PLT03-014-IN-01` |
| AC-US-PLT03-014-02 | AC-SEC-PLT-02-03 | Given a View-only Support user, when they call a Create tenant or Limits change from the overview directly, then the server refuses it (the hidden button is not the control). | - | - | `TC-PLT03-014-S02` | `ST-PLT03-014-IN-01` |
| AC-US-PLT03-014-03 | AC-SEC-PLT-07-01 | Given a tenant administrator or tenant viewer who calls the platform usage route, or the own-tenant usage route with another tenant's identifier, when it is sent, then only their own tenant's figures are returned on the tenant route, nothing on the platform route, and the refusal is logged; the tenant comes from the credential, never from the request. | - | - | `TC-PLT03-014-S03` | `ST-PLT03-014-IN-01` |
| AC-US-PLT03-014-04 | AC-SEC-PLT-07-07 | Given the usage figures, when a View-only Support user tries to change any count or setting through the usage routes, then the routes accept reads only. | - | - | `TC-PLT03-014-S04` | `ST-PLT03-014-IN-01` |

Where the tests live (file names marked Suggested are not in the LLD):

| Letter | File | Note |
|---|---|---|
| S | `backend/tests/security/test_platform_usage_access.py` | |

## 3. What must exist first

Sub-tasks of other stories of this epic that these cards use (build them first, or use the stand-in named on the card):

| Sub-task | What | Needed by |
|---|---|---|
| `ST-PLT03-003-BE-12` | `backend/apps/admin_api/routers/usage/usage_router.py` (usage_router) | `ST-PLT03-014-IN-01` |
| `ST-PLT03-005-BE-05` | `backend/apps/admin_api/routers/usage/overview_router.py` (overview_router) | `ST-PLT03-014-IN-01` |

Platform and other-epic classes reused (not rebuilt here; each card names what it calls):

- Reuse RolePermissionPolicy (EPIC-SEC-01)
- Tenant-scope handler of EPIC-TEN-08 (C-TEN08-01), or its stand-in

The test database, the fixed clock and the security test kit of EPIC-SEC-01 must be available before the first test is run.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 0 | `ST-PLT03-014-IN-01` | every test case of this story as a placeholder: S01, S02, S03, S04 | tests only (`backend/tests/security/test_platform_usage_access.py` and the files of section 2) |
| 1 | `ST-PLT03-014-IN-01` | all placeholders turn real and green | closes the story's tests |

## 5. The sub-tasks

The test-pack card of this story (the card that closes its tests) is `ST-PLT03-014-IN-01`. The card order below is the LLD order.

### ST-PLT03-014-IN-01 TestPlatformRouteAccess

| Row | Detail |
|---|---|
| Relative size | Large (many cases for one story) |
| Files | `backend/tests/security/test_platform_usage_access.py` - New (not in the skeleton) |
| Classes and methods | TestPlatformRouteAccess.test_support_cannot_change_tenants, .test_tenant_roles_refused, .test_reads_only, .test_each_refusal_audited |
| What to do | 1. Write `test_platform_usage_access.py` with the test methods `test_support_cannot_change_tenants, test_tenant_roles_refused, test_reads_only, test_each_refusal_audited`. Role matrix of callers.<br>2. Each method starts as a placeholder from the Given/When/Then of its criterion and turns real as the other cards of story US-PLT03-014 are built.<br>3. Use the shared test kit (fixed clock, test database, role matrix); write nothing to a shared fixture. |
| Depends on | `ST-PLT03-003-BE-12`; `ST-PLT03-005-BE-05`; Reuse RolePermissionPolicy (EPIC-SEC-01); Tenant-scope handler of EPIC-TEN-08 (C-TEN08-01), or its stand-in |
| Test first | This card closes the story's tests. Written first, as placeholders from the Given/When/Then of each criterion: S: `TC-PLT03-014-S01`, `TC-PLT03-014-S02`, `TC-PLT03-014-S03`, `TC-PLT03-014-S04` in `backend/tests/security/test_platform_usage_access.py` (security suite, saves under `test-results/security/`) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 file table (row ST-PLT03-014-IN-01); no separate steps table |
| OWASP | A01 · AC-SEC-PLT-02-03 · View-only Support cannot call Create tenant or Limits change; the hidden button is not the control; A01, A09 · AC-SEC-PLT-02-01 · tested here (built in ST-PLT03-005-BE-05): Platform routes refuse tenant roles, tenant viewers and no session; tenant never taken from the request; A01 · AC-SEC-PLT-07-01 · tested here (built in ST-PLT03-003-BE-12): Same refusal on the platform usage route and the CSV; tenant credentials get nothing; A01 · AC-SEC-PLT-07-07 · tested here (built in ST-PLT03-003-BE-12): Usage routes accept reads only; no write handler exists |
| Done when | the tests S01, S02, S03, S04 pass; the security test `TC-PLT03-014-S02` of `AC-SEC-PLT-02-03` passes, and `@owasp A01 AC-SEC-PLT-02-03` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT03-014-S01` of `AC-SEC-PLT-02-01` passes, and `@owasp A01 AC-SEC-PLT-02-01`, `@owasp A09 AC-SEC-PLT-02-01` are in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT03-014-S03` of `AC-SEC-PLT-07-01` passes, and `@owasp A01 AC-SEC-PLT-07-01` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT03-014-S04` of `AC-SEC-PLT-07-07` passes, and `@owasp A01 AC-SEC-PLT-07-07` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-PLT03-014-IN-01` | AC-US-PLT03-014-01, AC-US-PLT03-014-02, AC-US-PLT03-014-03, AC-US-PLT03-014-04 | S01, S02, S03, S04 | `backend/tests/security/test_platform_usage_access.py` | 6.8 Slice H - Test packs (US-PLT03-012, 013, 014, integration) |

## 7. Rules for the developer

- Start each card from the copied pseudo-code once pass 2 exists; until then build from the LLD steps table named on the card.
- Test first: write the card's tests from the test pack, see them fail, then write the code.
- Update the LLD with the code: a changed file, class or method is written back to `LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md` (next version) in the same change.
- Status values of the pseudo-code header: pseudo, elaborated, built. A security card is not built until its `S` test passes and `@owasp` is in the class block.
- No secret, password, link, personal value or full e-mail address in a log, a test name or a failure body (mask e-mail addresses).
- Classes stay under 250 lines and methods under 30; only repositories touch the database; read settings only through `config/`.
- One owner per class and per route (DR-01): where a card says Reuse, call the owner's class; never copy it.

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | The tenant-scope half of AC-SEC-PLT-07-01 (own-tenant route refuses another tenant) is built in EPIC-TEN-08; this pack checks only the hand-off. | {blue}Run the tenant case against the TEN-08 handler or its stand-in.{/blue} | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft of the sub-tasks from the LLD v0.1 (pass 1) and decision register v0.1 |
