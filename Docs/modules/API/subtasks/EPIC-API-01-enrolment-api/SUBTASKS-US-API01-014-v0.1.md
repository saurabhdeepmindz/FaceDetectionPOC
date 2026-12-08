# Sub-tasks US-API01-014: Security reviewer runs the key, tenant and input tests on the enrolment call

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: no screen, so no HF reference row.

## 1. Purpose and status

This document is the work list of one story. It names, for each reserved sub-task, the file, the class and method, what to do, what it needs, the test written first and when it is done. IDs come from the LLD and are not changed. Where the decision register (`docs/foundation/DECISIONS-LLD-v0.1.md`) differs from the LLD, the register wins and the card says so. The story: *As a security reviewer, I want a fixed test pack for the enrolment route, so that the key, tenant, input and concurrency controls are proved before release.*

| Item | Value |
|---|---|
| Story | US-API01-014 Security reviewer runs the key, tenant and input tests on the enrolment call (INT) |
| Epic | EPIC-API-01 Enrolment API |
| Built from | LLD-EPIC-API-01-enrolment-api-v0.1.md; stories.json (v0.1); decision register DR-01..DR-22 |
| Contracts | none owned; uses C-API01-01 |
| Sub-tasks (cards) | 2 (IN-01, IN-02) |
| Test-pack card | ST-API01-014-IN-01 |
| Version | v0.1, 5 December 2026, draft for review |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD method steps instead. |

## 2. Acceptance criteria and tests

Test case id form: `TC-API01-014-<letter><nn>`. J = unit test (pytest, beside the code), P = API test (pytest and httpx), E = end-to-end journey (pytest and httpx in `backend/tests/e2e`, per DR-19), S = security test (one per security criterion, in `backend/tests/security`). The J, P and E numbers count the functional criteria only; the S numbers count the security criteria.

| Criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API01-014-01 | AC-SEC-API-01-03 | Given two tenants with a key each, when tenant A enrols with the name, a group or an ID of tenant B in the body, then the employee is created only inside tenant A and nothing of tenant B is read, changed or described. | TC-API01-014-S01 (security test, `backend/tests/security/test_tenant_boundary_enroll.py`, `backend/tests/security/test_enroll_input_security.py`) | ST-API01-014-IN-01 |
| AC-US-API01-014-02 | AC-SEC-API-01-16 | Given a query that forgets the tenant, when the tenant tests run against two tenants, then every table returns nothing across tenants. | TC-API01-014-S02 (security test, `backend/tests/security/test_tenant_boundary_enroll.py`, `backend/tests/security/test_enroll_input_security.py`) | ST-API01-014-IN-01 |
| AC-US-API01-014-03 | AC-SEC-API-01-01 | Given no key, an unknown key, a revoked key or only a console cookie, when enrolment is called, then 401 is returned and a security-log entry is written. | TC-API01-014-S03 (security test, `backend/tests/security/test_tenant_boundary_enroll.py`, `backend/tests/security/test_enroll_input_security.py`) | ST-API01-014-IN-01 |
| AC-US-API01-014-04 | AC-SEC-API-01-04 | Given wrong types, lengths, ranges and hostile text in every text field, when the call is made, then 400 names the field and nothing is saved. | TC-API01-014-S04 (security test, `backend/tests/security/test_tenant_boundary_enroll.py`, `backend/tests/security/test_enroll_input_security.py`) | ST-API01-014-IN-02, ST-API01-014-IN-01 |
| AC-US-API01-014-05 | AC-SEC-API-01-15 | Given two enrolment calls for the same new ID at the same moment, when both are processed, then exactly one employee exists afterwards. | TC-API01-014-S05 (security test, `backend/tests/security/test_tenant_boundary_enroll.py`, `backend/tests/security/test_enroll_input_security.py`) | ST-API01-014-IN-02, ST-API01-014-IN-01 |

## 3. What must exist first

This epic reserves no foundation sub-tasks with story number 000. Its thin foundation is slice 6.0 of the LLD; those cards carry their own story numbers and are listed here when this story needs them.

No card of another story is needed first.

Stand-ins: the presence gate, the live-person check, the tenant policy, the check log and the usage counter are other epics. They are reached through ports and stand-ins of the LLD (section 8); a stand-in is bound only when `PIPELINE_STAND_INS=true` and never in the production profile.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API01-014-IN-01 | all cases of the story as placeholders: TC-API01-014-S01, TC-API01-014-S02, TC-API01-014-S03, TC-API01-014-S04, TC-API01-014-S05 | tests of backend/tests/security/test_tenant_boundary_enroll.py |
| 2 | ST-API01-014-IN-02 | TC-API01-014-S04, TC-API01-014-S05 | backend/tests/security/test_enroll_input_security.py |

## 5. The sub-tasks

### ST-API01-014-IN-01 TestTenantBoundaryEnroll

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_tenant_boundary_enroll.py` (New) |
| Classes and methods | TestTenantBoundaryEnroll (two tenants, same face, RLS check) |
| What to do | Write the tests named in Class and methods first. They fail until the cards they cover are built, and then they pass.<br>**Per DR-11:** The row-level security check refers to migration 0004 row_level_security (EPIC-SEC-01). |
| Depends on | None to start (written first). |
| Test first | Writes all cases of the story first: TC-API01-014-S01, TC-API01-014-S02, TC-API01-014-S03, TC-API01-014-S04, TC-API01-014-S05; named tests: TestTenantBoundaryEnroll (two tenants, same face, RLS check) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this card) |
| OWASP | A01 · AC-SEC-API-01-03 · Proved by security test TC-API01-014-S01: given two tenants with a key each, when tenant A enrols with the name, a group or an ID of tenant B in the body, then the employee is created only inside tenant A and nothing of tenant B is read, changed or described. ; A01 · AC-SEC-API-01-16 · Proved by security test TC-API01-014-S02: given a query that forgets the tenant, when the tenant tests run against two tenants, then every table returns nothing across tenants. ; A01, A07 · AC-SEC-API-01-01 · Proved by security test TC-API01-014-S03: given no key, an unknown key, a revoked key or only a console cookie, when enrolment is called, then 401 is returned and a security-log entry is written. |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the security test `S01` of `AC-SEC-API-01-03` and `S02` of `AC-SEC-API-01-16` and `S03` of `AC-SEC-API-01-01` is real, runs in the security suite and passes; every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-11 value above is used, not the LLD value. |

### ST-API01-014-IN-02 TestEnrollInputSecurity

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_enroll_input_security.py` (New) |
| Classes and methods | TestEnrollInputSecurity (hostile text, oversize, URL, replay, race) |
| What to do | Write the tests named in Class and methods first. They fail until the cards they cover are built, and then they pass. |
| Depends on | None to start (written first). |
| Test first | TC-API01-014-S04, TC-API01-014-S05 (written first in ST-API01-014-IN-01) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this card) |
| OWASP | A03 · AC-SEC-API-01-04 · Proved by security test TC-API01-014-S04: given wrong types, lengths, ranges and hostile text in every text field, when the call is made, then 400 names the field and nothing is saved. ; A04 · AC-SEC-API-01-15 · Proved by security test TC-API01-014-S05: given two enrolment calls for the same new ID at the same moment, when both are processed, then exactly one employee exists afterwards. |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the security test `S04` of `AC-SEC-API-01-04` and `S05` of `AC-SEC-API-01-15` is real, runs in the security suite and passes; the tests named in Class and methods are written first, run and fail for the right reason, then pass when the covered cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API01-014-IN-01 | AC-US-API01-014-01, AC-US-API01-014-02, AC-US-API01-014-03 | TC-API01-014-S01, TC-API01-014-S02, TC-API01-014-S03 | backend/tests/security/test_tenant_boundary_enroll.py | 6.6 |
| ST-API01-014-IN-02 | AC-US-API01-014-04, AC-US-API01-014-05 | TC-API01-014-S04, TC-API01-014-S05 | backend/tests/security/test_enroll_input_security.py | 6.6 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2 gives the file; until then use the LLD method steps named on the card). `@status` moves pseudo -> elaborated -> built; `/dev` does not mark a class built before its security test passes.
- Test first: the test-pack card writes every case of the story as a placeholder; each other card starts by making its own cases real.
- Update the LLD with the code when a name, path or step changes; the register of decisions wins over the LLD.
- A method stays under 30 lines and a service under 250 lines; split as the card says.
- No secrets, photos, templates or vectors in logs, errors or replies (secure coding baseline). Reuse the platform classes; do not copy them.
- The routes have no identifier in the path; the credential question (forms) and the late call after a sign-out do not apply to this API-only story.
- Sizes are relative; hours are shared out at sprint planning.

## 8. Open points

| # | Open point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | ST-API01-014-IN-01: LLD says migration 0006. The register (DR-11) is used on the card. | {blue}Fold DR-11 into LLD v0.2{/blue} | |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First draft of the sub-tasks (written from LLD v0.1, stories v0.1 and the decision register). |
