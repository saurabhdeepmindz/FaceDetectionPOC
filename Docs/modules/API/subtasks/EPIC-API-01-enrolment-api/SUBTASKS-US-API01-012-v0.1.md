# Sub-tasks US-API01-012: Integrator developer can try enrolment with a test key in a sandbox

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: no screen, so no HF reference row.

## 1. Purpose and status

This document is the work list of one story. It names, for each reserved sub-task, the file, the class and method, what to do, what it needs, the test written first and when it is done. IDs come from the LLD and are not changed. Where the decision register (`docs/foundation/DECISIONS-LLD-v0.1.md`) differs from the LLD, the register wins and the card says so. The story: *As an integrator developer, I want a test key (sk_test_...) to enrol employees into a sandbox tenant only, so that I can build and test my application without touching live data.*

| Item | Value |
|---|---|
| Story | US-API01-012 Integrator developer can try enrolment with a test key in a sandbox (BE) |
| Epic | EPIC-API-01 Enrolment API |
| Built from | LLD-EPIC-API-01-enrolment-api-v0.1.md; stories.json (v0.1); decision register DR-01..DR-22 |
| Contracts | none owned; uses C-API01-01 |
| Sub-tasks (cards) | 2 (BE-01, BE-02) |
| Test-pack card | ST-API01-012-BE-01 |
| Version | v0.1, 5 December 2026, draft for review |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD method steps instead. |

## 2. Acceptance criteria and tests

Test case id form: `TC-API01-012-<letter><nn>`. J = unit test (pytest, beside the code), P = API test (pytest and httpx), E = end-to-end journey (pytest and httpx in `backend/tests/e2e`, per DR-19), S = security test (one per security criterion, in `backend/tests/security`). The J, P and E numbers count the functional criteria only; the S numbers count the security criteria.

| Criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| {blue}AC-US-API01-012-01{/blue} | {blue}AC-API-01-18{/blue} | {blue}Given a test key (sk_test_...), when it enrols, then the employee is created in the sandbox tenant only and is never visible to a live key.{/blue} | TC-API01-012-J01 (unit, `backend/tests/api/test_enroll_sandbox.py`); TC-API01-012-P01 (API, `backend/tests/api/test_enroll_sandbox.py`) | ST-API01-012-BE-02, ST-API01-012-BE-01 |

## 3. What must exist first

This epic reserves no foundation sub-tasks with story number 000. Its thin foundation is slice 6.0 of the LLD; those cards carry their own story numbers and are listed here when this story needs them.

No card of another story is needed first.

Platform classes this story reuses and does not rebuild:

| Platform class | Used by |
|---|---|
| Reuse TenantScopeService.scope_for_key (EPIC-SEC-01) | ST-API01-012-BE-02 |

Stand-ins: the presence gate, the live-person check, the tenant policy, the check log and the usage counter are other epics. They are reached through ports and stand-ins of the LLD (section 8); a stand-in is bound only when `PIPELINE_STAND_INS=true` and never in the production profile.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API01-012-BE-01 | all cases of the story as placeholders: TC-API01-012-J01/TC-API01-012-P01 | tests of backend/tests/api/test_enroll_sandbox.py |
| 2 | ST-API01-012-BE-02 | TC-API01-012-J01, TC-API01-012-P01 | TenantScopeService.scope_for_key |

## 5. The sub-tasks

### ST-API01-012-BE-01 TestEnrollSandbox.test_test_key_stays_in_sandbox

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_enroll_sandbox.py` (New) |
| Classes and methods | TestEnrollSandbox.test_test_key_stays_in_sandbox |
| What to do | Write the tests named in Class and methods first. They fail until the cards they cover are built, and then they pass. |
| Depends on | None to start (written first). |
| Test first | Writes all cases of the story first: TC-API01-012-J01/TC-API01-012-P01; named tests: TestEnrollSandbox.test_test_key_stays_in_sandbox |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-012-BE-02 Wire TenantScopeService.scope_for_key

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Wiring in tenant_dependency.require_tenant; built in backend/libs/access/services/tenant_scope_service.py (EPIC-SEC-01; sandbox branch by key prefix sk_test_) (not changed here) |
| Classes and methods | TenantScopeService.scope_for_key (platform class; contract -) |
| What to do | Do not rebuild `TenantScopeService.scope_for_key`. Call it from tenant_dependency.require_tenant (built by backend/libs/access/services/tenant_scope_service.py (EPIC-SEC-01; sandbox branch by key prefix sk_test_)). The card is the wiring and the test that proves the control. |
| Depends on | Reuse TenantScopeService.scope_for_key (EPIC-SEC-01) |
| Test first | TC-API01-012-J01, TC-API01-012-P01 (written first in ST-API01-012-BE-01) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 reuse table (wiring row of TenantScopeService.scope_for_key) |
| Prevention checks | Branch table: 403 TENANT_SUSPENDED and foreign tenant or group: finds nothing; 401 before it; one case each (TC-API01-012-J01, TC-API01-012-P01). |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API01-012-BE-01 | supporting | covered by ST-API01-012-BE-01 | backend/tests/api/test_enroll_sandbox.py | 6.4 |
| ST-API01-012-BE-02 | AC-US-API01-012-01 | TC-API01-012-J01, TC-API01-012-P01 | TenantScopeService.scope_for_key | 6.4 |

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
| 1 | TBD-API01-04 (sandbox tenant and test keys; FR-033 is a suggestion) | {blue}Stand-in A test key bound to a flagged tenant; allowance not counted behind `TenantScopeService.scope_for_key` sandbox branch until: FR-033 confirmed{/blue} | |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First draft of the sub-tasks (written from LLD v0.1, stories v0.1 and the decision register). |
