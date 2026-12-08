# Sub-tasks US-API05-007 Key routes need an admin-scope key (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Colour rule: black is stated or agreed; {blue}blue is Suggested, to confirm{/blue}. Paths are relative to `source-code/`. Tests: J unit (pytest, beside the code), P API test in `tests/api`, E journey (pytest with httpx in `tests/e2e`, DR-19), C contract, S security (`tests/security`).

## 1. Purpose and status

As a Tenant Admin I want key management to be refused to a terminal key, so that a stolen device key cannot create more keys.

| Item | Value |
|---|---|
| Story | US-API05-007 Key routes need an admin-scope key |
| Epic | EPIC-API-05 REST contract and terminal link |
| Story type | BE (back end; no screen) |
| Built from | LLD EPIC-API-05 v0.1 (slices G), stories v0.1, decision register DR-01 to DR-22 (the register wins where it differs) |
| Contracts | C-API05-07 |
| Sub-tasks | 2 (ST-API05-007-BE-01 to ST-API05-007-BE-02) |
| Criteria | 1 (0 functional, 1 security) |
| Version and status | v0.1, draft. Pass 1: pseudo-code is not yet written (pass 2 follows the LLD acceptance). |

## 2. Acceptance criteria and tests

Each criterion has its tests named; the card that makes it pass is in the last column. Every test is written first. A criterion that no card names on its own is made to pass by the card that closes the story's tests (**ST-API05-007-BE-01**).

| Story criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API05-007-01 | AC-SEC-API-05-03 (security) | Given a device-scope key, when it calls the key-management routes (`/v1/api-keys`), then 403 `FORBIDDEN` and a log entry; only an admin-scope key may call them (Annex D.3). | `TC-API05-007-S01` | ST-API05-007-BE-01 |

Contract tests of the story (letter C):

| Contract | Test case | Written in | Made to pass by |
|---|---|---|---|
| C-API05-07 | `TC-API05-007-C07` | `backend/tests/api/test_contract_idempotency_paging.py` | ST-API05-007-BE-01 |

Test layers: J is a pytest unit test beside the code; P an API test in `backend/tests/api`; E a pytest journey with httpx in `backend/tests/e2e` (DR-19); C a contract check through the API client; S a security test in `backend/tests/security`, saved under `.../test-results/security/`. Supporting tests without a case id of their own are allowed; they carry the story and the criterion.

## 3. What must exist first

The LLD of EPIC-API-05 reserves no foundation sub-tasks (no story number 000). What this story needs is already built, is built by another epic, or has a stand-in.

| Needed first | Used by cards | If it is not built yet |
|---|---|---|
| Reuse `AuditService.record` (EPIC-SEC-01) | ST-API05-007-BE-01 | build it in its own epic first, or use the stand-in below |

Stand-ins from the LLD (section 8.1) for the slices of this story:

| Needs | From | Stand-in until it exists |
|---|---|---|
| Key guard, tenant filter, rate limit, body cap, request id, exception handler, validator, image check, repeat protection, log filter, audit, outside-call client, pipeline gates | EPIC-SEC-01 | fakes in `tests/api/support` |
| TBD-Future: EPIC-TEN-05 delivered; key creation, key services and test keys (Appendix B 7) | EPIC-TEN-05 | test route and a seeded sandbox key from `SeedDemoCommand` |

## 4. Work order (test first)

Step 1 writes the failing tests of the whole story. After that every card starts by writing its own tests from that list, then writes its code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-API05-007-BE-01 | `TC-API05-007-C07`, `TC-API05-007-S01` (the full list of the story) | dependency `key_scope_dependency.py` (KeyScopeDependency) |
| 2 | ST-API05-007-BE-02 | supporting test (no case id) | router `keys_router.py` (KeysRouter) |

## 5. The sub-tasks

### ST-API05-007-BE-01 KeyScopeDependency (dependency, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/dependencies/key_scope_dependency.py` (New) |
| Classes and methods | `KeyScopeDependency`: `require_admin` |
| What to do | **`KeyScopeDependency.require_admin`**<br>1. Read the scope from the key context.<br>2. Control (A01, AC-SEC-API-05-03): a `device` scope gets 403 `FORBIDDEN`, and a security-log entry through `AuditService.record`; only `admin` passes.<br>3. The key services of EPIC-TEN-05 are called only after this check. |
| Depends on | Reuse `AuditService.record` (EPIC-SEC-01); this card writes the story's tests first |
| Test first | `TC-API05-007-C07` in `backend/tests/api/test_contract_idempotency_paging.py`; `TC-API05-007-S01` in `backend/tests/security/test_contract_security.py`<br>This card closes the story's tests: every other card of the story starts from this list. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 slice G, steps table |
| OWASP | A01 · AC-SEC-API-05-03 · A device-scope key cannot call the key-management routes (403 and a log entry) |
| Prevention checks | Branch table: 403 for `device`, pass for `admin`, each with its own case (ids under Test first); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S01 of AC-SEC-API-05-03 passes, and `@owasp A01 AC-SEC-API-05-03` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-007-BE-02 KeysRouter (router, extend)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/routers/keys/keys_router.py` (Extend) |
| Classes and methods | `KeysRouter` |
| What to do | 1. Add `KeyScopeDependency.require_admin` to the dependencies of `KeysRouter` (the stub already exists with no handler).<br>2. The handlers (key create, revoke) are built in EPIC-TEN-05 (C-TEN05-05); this card adds no handler.<br>3. Until EPIC-TEN-05 is delivered, a test route in the contract tests sits behind the same dependency (stand-in). |
| Depends on | ST-API05-007-BE-01 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/apps/recognition_api/routers/keys/test_keys_router.py` (no case id of its own; carries US-API05-007). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 slice G |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-API05-007-BE-01 | AC-SEC-API-05-03 | TC-API05-007-C07, TC-API05-007-S01 | `backend/apps/recognition_api/dependencies/key_scope_dependency.py` | 6.7 slice G |
| ST-API05-007-BE-02 | - | supporting | `backend/apps/recognition_api/routers/keys/keys_router.py` | 6.7 slice G |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD steps; when pass 2 of the LLD exists the card gains the file path, and `@status` moves pseudo -> elaborated -> built.
- Test first: write the failing test of the card from the criterion's Given / When / Then, then the code, then run it green.
- Reuse the platform classes of EPIC-SEC-01 (and the owners named by the decision register); never build a copy.
- Limits: 250 lines a class, 30 lines a method; one job per class; the router stays thin.
- Update the LLD with the code when a file, class or method changes; the sub-task id never changes.
- No secret, key, image, template or token in a log line, a reply or a test fixture; use test values only.
- A control card is not marked built until its security test passes and `@owasp <code> <criterion>` is in the class block.

## 8. Open points

| # | Question | Suggested answer | Decision made |
|---|---|---|---|
| 1 | Who may create test keys or set the webhook (LLD point 15) | {blue}Tenant Admin only; Viewer and Platform Support none.{/blue} | Open: suggested answer applies |
| 2 | Method names of the platform classes (`authenticate`, `hit`, `invalidate`, `record`, `mask`) (LLD point 22) | {blue}Align this LLD with the LLD of EPIC-SEC-01 when it is published.{/blue} | Open: suggested answer applies |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task id of the LLD; pseudo-code not yet written (pass 2) | Deepmindz |
