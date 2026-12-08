# Sub-tasks US-API02-016: Security reviewer runs the key, tenant and search-boundary tests on verify and identify

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: no screen, so no HF reference row.

## 1. Purpose and status

This document is the work list of one story. It names, for each reserved sub-task, the file, the class and method, what to do, what it needs, the test written first and when it is done. IDs come from the LLD and are not changed. Where the decision register (`docs/foundation/DECISIONS-LLD-v0.1.md`) differs from the LLD, the register wins and the card says so. The story: *As a security reviewer, I want a fixed test pack for the two recognition routes, so that the key, tenant and search-boundary controls are proved before release.*

| Item | Value |
|---|---|
| Story | US-API02-016 Security reviewer runs the key, tenant and search-boundary tests on verify and identify (INT) |
| Epic | EPIC-API-02 Recognition API |
| Built from | LLD-EPIC-API-02-recognition-api-v0.1.md; stories.json (v0.1); decision register DR-01..DR-22 |
| Contracts | none owned; uses C-API02-01, C-API02-02 |
| Sub-tasks (cards) | 1 (IN-01) |
| Test-pack card | ST-API02-016-IN-01 |
| Version | v0.1, 5 December 2026, draft for review |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD method steps instead. |

## 2. Acceptance criteria and tests

Test case id form: `TC-API02-016-<letter><nn>`. J = unit test (pytest, beside the code), P = API test (pytest and httpx), E = end-to-end journey (pytest and httpx in `backend/tests/e2e`, per DR-19), S = security test (one per security criterion, in `backend/tests/security`). The J, P and E numbers count the functional criteria only; the S numbers count the security criteria.

| Criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API02-016-01 | AC-SEC-API-02-01 | Given no key, an unknown key, a revoked key or only a console cookie, when verify or identify is called, then 401 is returned, no image is processed and no search is made. | TC-API02-016-S01 (security test, `backend/tests/security/test_tenant_boundary_recognition.py`) | ST-API02-016-IN-01 |
| AC-US-API02-016-02 | AC-SEC-API-02-02 | Given a key of another scope, when either route is called, then 403 is returned and no image is processed. | TC-API02-016-S02 (security test, `backend/tests/security/test_tenant_boundary_recognition.py`) | ST-API02-016-IN-01 |
| AC-US-API02-016-03 | AC-SEC-API-02-03 | Given two tenants, when tenant A names a group or an ID of tenant B in the body, then only tenant A's faces are searched or compared and nothing of tenant B is described. | TC-API02-016-S03 (security test, `backend/tests/security/test_tenant_boundary_recognition.py`) | ST-API02-016-IN-01 |
| AC-US-API02-016-04 | AC-SEC-API-02-15 | Given any reply of verify or identify, when it is read, then it names only employees of the caller's tenant and group, holds no template and no vector, and the similarity is within 0.0 to 1.0. | TC-API02-016-S04 (security test, `backend/tests/security/test_tenant_boundary_recognition.py`) | ST-API02-016-IN-01 |
| AC-US-API02-016-05 | AC-SEC-API-02-16 | Given an ID that exists only in tenant B, when tenant A verifies it, then the reply is identical to the reply for an ID that exists nowhere. | TC-API02-016-S05 (security test, `backend/tests/security/test_tenant_boundary_recognition.py`) | ST-API02-016-IN-01 |
| AC-US-API02-016-06 | AC-SEC-API-02-20 | Given a search with the tenant filter left out by a defect, when run with two tenants and an identical embedding in each, then row-level security still returns only that tenant's faces. | TC-API02-016-S06 (security test, `backend/tests/security/test_tenant_boundary_recognition.py`) | ST-API02-016-IN-01 |

## 3. What must exist first

This epic reserves no foundation sub-tasks with story number 000. Its thin foundation is slice 6.0 of the LLD; those cards carry their own story numbers and are listed here when this story needs them.

No card of another story is needed first.

Stand-ins: the presence gate, the live-person check, the tenant policy, the check log and the usage counter are other epics. They are reached through ports and stand-ins of the LLD (section 8); a stand-in is bound only when `PIPELINE_STAND_INS=true` and never in the production profile.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API02-016-IN-01 | all cases of the story as placeholders: TC-API02-016-S01, TC-API02-016-S02, TC-API02-016-S03, TC-API02-016-S04, TC-API02-016-S05, TC-API02-016-S06 | tests of backend/tests/security/test_tenant_boundary_recognition.py |

## 5. The sub-tasks

### ST-API02-016-IN-01 TestTenantBoundaryRecognition

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_tenant_boundary_recognition.py` (New) |
| Classes and methods | TestTenantBoundaryRecognition (two tenants, identical embedding, RLS check, ID probing) |
| What to do | Write the tests named in Class and methods first. They fail until the cards they cover are built, and then they pass.<br>**Per DR-11:** The row-level security check refers to migration 0004 row_level_security (EPIC-SEC-01); the tables come from migration 0011 biometrics (EPIC-API-01). |
| Depends on | None to start (written first). |
| Test first | Writes all cases of the story first: TC-API02-016-S01, TC-API02-016-S02, TC-API02-016-S03, TC-API02-016-S04, TC-API02-016-S05, TC-API02-016-S06; named tests: TestTenantBoundaryRecognition (two tenants, identical embedding, RLS check, ID probing) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this card) |
| OWASP | A01, A07 · AC-SEC-API-02-01 · Proved by security test TC-API02-016-S01: given no key, an unknown key, a revoked key or only a console cookie, when verify or identify is called, then 401 is returned, no image is processed and no search is made. ; A01 · AC-SEC-API-02-02 · Proved by security test TC-API02-016-S02: given a key of another scope, when either route is called, then 403 is returned and no image is processed. ; A01 · AC-SEC-API-02-03 · Proved by security test TC-API02-016-S03: given two tenants, when tenant A names a group or an ID of tenant B in the body, then only tenant A's faces are searched or compared and nothing of tenant B is described. ; A01, A02 · AC-SEC-API-02-15 · Proved by security test TC-API02-016-S04: given any reply of verify or identify, when it is read, then it names only employees of the caller's tenant and group, holds no template and no vector, and the similarity is within 0.0 to 1.0. ; A01 · AC-SEC-API-02-16 · Proved by security test TC-API02-016-S05: given an ID that exists only in tenant B, when tenant A verifies it, then the reply is identical to the reply for an ID that exists nowhere. ; A01 · AC-SEC-API-02-20 · Proved by security test TC-API02-016-S06: given a search with the tenant filter left out by a defect, when run with two tenants and an identical embedding in each, then row-level security still returns only that tenant's faces. |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the security test `S01` of `AC-SEC-API-02-01` and `S02` of `AC-SEC-API-02-02` and `S03` of `AC-SEC-API-02-03` and `S04` of `AC-SEC-API-02-15` and `S05` of `AC-SEC-API-02-16` and `S06` of `AC-SEC-API-02-20` is real, runs in the security suite and passes; every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-11 value above is used, not the LLD value. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API02-016-IN-01 | AC-US-API02-016-01, AC-US-API02-016-02, AC-US-API02-016-03, AC-US-API02-016-04, AC-US-API02-016-05, AC-US-API02-016-06 | TC-API02-016-S01, TC-API02-016-S02, TC-API02-016-S03, TC-API02-016-S04, TC-API02-016-S05, TC-API02-016-S06 | backend/tests/security/test_tenant_boundary_recognition.py | 6.6 |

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
| 1 | ST-API02-016-IN-01: LLD says migration 0004 for the tables. The register (DR-11) is used on the card. | {blue}Fold DR-11 into LLD v0.2{/blue} | |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First draft of the sub-tasks (written from LLD v0.1, stories v0.1 and the decision register). |
