# Sub-tasks US-API03-016 Security reviewer runs the key, tenant and probing tests on the live-person routes

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: this story has no screen.

## 1. Purpose and status

As a security reviewer, I want a fixed test pack for the liveness and challenge routes, so that the key, tenant and probing controls are proved before release.

This document breaks the story into sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are never changed here. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API03-016 Security reviewer runs the key, tenant and probing tests on the live-person routes |
| Epic | EPIC-API-03 Live-person check |
| Story type | INT (integration or test) |
| Built from | LLD-EPIC-API-03-live-person-check-v0.1.md (sections 6, 7a, 8, 10); stories.json v0.1; epic.json v0.1; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01..DR-22; the register wins where it differs) |
| Contracts | owns: none; uses: C-API03-01, C-API03-02 |
| Sub-tasks | 1 (`ST-API03-016-IN-01` to `ST-API03-016-IN-01`) |
| Test cases | 7 (C, S) |
| Test-pack card | `ST-API03-016-IN-01` closes the story's tests |
| Version | v0.1, 5 Dec 2026, draft (pass 1: pseudo-code does not exist yet; it comes in pass 2 of the LLD) |

## 2. Acceptance criteria and tests

Test case id form: `TC-API03-016-<letter><nn>`. Letters: J unit test (pytest, beside the code), P API test (pytest with httpx), E journey (pytest with httpx, DR-19: no Playwright in an API-only epic), C contract test, S security test. Security criteria are counted apart: S01, S02, ... The J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API03-016-01 | AC-SEC-API-03-01 | 401 is returned, no image is processed and a security-log entry is written. | `TC-API03-016-S01` security (pytest) | `ST-API03-016-IN-01` |
| AC-US-API03-016-02 | AC-SEC-API-03-02 | 403 is returned and no image is processed. | `TC-API03-016-S02` security (pytest) | `ST-API03-016-IN-01` |
| AC-US-API03-016-03 | AC-SEC-API-03-03 | the tenant is taken from the key only and nothing of tenant B is described. | `TC-API03-016-S03` security (pytest) | `ST-API03-016-IN-01` |
| AC-US-API03-016-04 | AC-SEC-API-03-12 | the calls are limited, the reply does not say whether the key ID exists and an alert goes to the operations list. | `TC-API03-016-S04` security (pytest) | `ST-API03-016-IN-01` |
| AC-US-API03-016-05 | AC-SEC-API-03-16 | the replies look the same and hold no employee ID, similarity or candidate. | `TC-API03-016-S05` security (pytest) | `ST-API03-016-IN-01` |
| Contract of the story | C-API03-01, C-API03-02 | Reply and errors match the OpenAPI file | `TC-API03-016-C01` contract (pytest) | `ST-API03-001-BE-09` |
| Contract of the story | C-API03-01, C-API03-02 | Reply and errors match the OpenAPI file | `TC-API03-016-C02` contract (pytest) | `ST-API03-001-BE-09` |

Each security criterion is tested by one S case and is made true by the cards that carry an OWASP row.

## 3. What must exist first

The LLD reserves no foundation id with story number 000 for this epic. The thin foundation of slice 6.0 is reserved under story numbers (see the LLD file tables); the cards of this story need the items below. Platform classes are reused, never rebuilt.

| Needed | From | Why this story needs it |
|---|---|---|
| `ST-API03-001-BE-06` Standalone live-person pipeline | this epic, slice 6.1 (story US-API03-001) | Built first so the cards below can call it and the tests can run |
| `ST-API03-009-BE-01` Wire the key guard on both routes | this epic, slice 6.6 (story US-API03-009) | Built first so the cards below can call it and the tests can run |
| `ST-API03-009-BE-02` Wire the scope check on the route | this epic, slice 6.6 (story US-API03-009) | Built first so the cards below can call it and the tests can run |
| `ST-API03-009-BE-03` Wire the tenant scope from the key | this epic, slice 6.6 (story US-API03-009) | Built first so the cards below can call it and the tests can run |
| `ST-API03-009-BE-04` Wire the failed-key limit | this epic, slice 6.6 (story US-API03-009) | Built first so the cards below can call it and the tests can run |

## 4. Work order (test first)

Step 1 writes every test case of the story as a failing placeholder from the criteria (the test-pack card). Every later card starts by making its own tests real, then writes the code. The test-pack card is closed last, when all cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-API03-016-IN-01` | all test cases of the story: TC-API03-016-C01, TC-API03-016-C02, TC-API03-016-S01, TC-API03-016-S02, TC-API03-016-S03, TC-API03-016-S04, TC-API03-016-S05 | no production code yet: placeholders only |

## 5. The sub-tasks

### ST-API03-016-IN-01 Security test: key, tenant and probing

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_tenant_boundary_liveness.py` (New) |
| Classes and methods | TestTenantBoundaryLiveness (two tenants, probing, same reply for unknown and enrolled person) |
| What to do | Write `TestTenantBoundaryLiveness`: two tenants, probing and the same reply for an unknown and an enrolled person. Cases: no key, unknown key, revoked key and console cookie (401); key of another scope (403); a tenant named in the body (ignored); repeated wrong keys (limited, reply never says whether the key id exists). |
| Depends on | `ST-API03-009-BE-01`; `ST-API03-009-BE-02`; `ST-API03-009-BE-03`; `ST-API03-009-BE-04`; `ST-API03-001-BE-06` |
| Test first | Write first, from the criteria, as failing placeholders: `TC-API03-016-C01`, `TC-API03-016-C02`, `TC-API03-016-S01`, `TC-API03-016-S02`, `TC-API03-016-S03`, `TC-API03-016-S04`, `TC-API03-016-S05`. Files: S cases in `backend/tests/security/test_tenant_boundary_liveness.py` (ST-API03-016-IN-01); C cases in `backend/tests/api/test_liveness_contract.py` (ST-API03-001-BE-09). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table (no steps table for this method) |
| OWASP | A01, A02, A07, A09 · AC-SEC-API-03-01, AC-SEC-API-03-02, AC-SEC-API-03-03, AC-SEC-API-03-12, AC-SEC-API-03-16 · the boundary tests prove the key, scope, tenant, failed-key limit and no-probing rules (the controls themselves are built by the cards of stories 001 and 009) |
| Done when | every test case of the story is real and passes, and the results are saved under `test-results/` (security cases under `test-results/security/`); the security test S01 of AC-SEC-API-03-01, S02 of AC-SEC-API-03-02, S03 of AC-SEC-API-03-03, S04 of AC-SEC-API-03-12, S05 of AC-SEC-API-03-16 passes, and `@owasp A01, A02, A07, A09 AC-SEC-API-03-01`; `@owasp A01, A02, A07, A09 AC-SEC-API-03-02`; `@owasp A01, A02, A07, A09 AC-SEC-API-03-03`; `@owasp A01, A02, A07, A09 AC-SEC-API-03-12`; `@owasp A01, A02, A07, A09 AC-SEC-API-03-16` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Branch table: 401, 403, 429 and the identical 200 reply for unknown and enrolled person; each has a test (TC-API03-016-S01 to S05). Others: not applicable. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-API03-016-IN-01` | AC-US-API03-016-01, AC-US-API03-016-02, AC-US-API03-016-03, AC-US-API03-016-04, AC-US-API03-016-05 | TC-API03-016-S01, TC-API03-016-S02, TC-API03-016-S03, TC-API03-016-S04, TC-API03-016-S05 | backend/tests/security/test_tenant_boundary_liveness.py | LLD 6.7 |

## 7. Rules for the developer

- Start from the pseudo-code once pass 2 exists: copy it into the class, then write the code. Until then use the numbered steps of the card (taken from the LLD).
- Test first: write the card's test cases from the test-pack card before the code. A test that cannot fail is not a test.
- Update the LLD with the code: if the real method differs from the LLD, change the LLD in the same pull request.
- Status values in the class block: `pseudo` -> `elaborated` -> `built`. Do not mark `built` before the card's Done when is true.
- No secrets in logs, replies or tests: no photo, key secret, token, threshold or model name. Images stay in memory.
- Reuse the platform classes of EPIC-SEC-01 and the classes of the other epics named in the cards. Do not write a second copy (DR-01).
- Stand-ins (fake gate, default policy reader) are bound only when `PIPELINE_STAND_INS=true`; the production profile refuses them (DR-17).
- Write "secure coding baseline" in comments and documents, and say only what the tests show.

## 8. Open points

| # | Open point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | Test cards of an integration story carry the OWASP row for the criteria they prove (the controls themselves are built by other cards). | {blue}Keep the row on `ST-API03-016-IN-01` and `ST-API03-015-IN-01`.{/blue} | - |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First sub-task document from LLD v0.1 (pass 1, no pseudo-code yet) and the decision register v0.1. |
