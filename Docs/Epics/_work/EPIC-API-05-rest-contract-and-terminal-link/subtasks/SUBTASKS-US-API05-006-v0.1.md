# Sub-tasks US-API05-006 Idempotency-Key and paging on list calls (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Colour rule: black is stated or agreed; {blue}blue is Suggested, to confirm{/blue}. Paths are relative to `source-code/`. Tests: J unit (pytest, beside the code), P API test in `tests/api`, E journey (pytest with httpx in `tests/e2e`, DR-19), C contract, S security (`tests/security`).

## 1. Purpose and status

As an Integrator developer I want a repeated enrolment to return the first result and list calls to page in a fixed way, so that retries and large lists are safe.

| Item | Value |
|---|---|
| Story | US-API05-006 Idempotency-Key and paging on list calls |
| Epic | EPIC-API-05 REST contract and terminal link |
| Story type | BE (back end; no screen) |
| Built from | LLD EPIC-API-05 v0.1 (slices F), stories v0.1, decision register DR-01 to DR-22 (the register wins where it differs) |
| Contracts | C-API05-06 |
| Sub-tasks | 3 (ST-API05-006-BE-01 to ST-API05-006-BE-03) |
| Criteria | 2 (2 functional, 0 security) |
| Version and status | v0.1, draft. Pass 1: pseudo-code is not yet written (pass 2 follows the LLD acceptance). |

## 2. Acceptance criteria and tests

Each criterion has its tests named; the card that makes it pass is in the last column. Every test is written first. A criterion that no card names on its own is made to pass by the card that closes the story's tests (**ST-API05-006-BE-01**).

| Story criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API05-006-01 | AC-API-05-12 | Given the same `Idempotency-Key` on an enrolment or bulk call, when it is sent twice, then the second call returns the first result and creates nothing new (HLD 5.5). Rollback test: when the call fails after the marker is written, no marker is left and the retry runs again. | `TC-API05-006-J01`, `TC-API05-006-P01` | ST-API05-006-BE-01 |
| SC-API05-006-02 | AC-API-05-13 | Given a list call (`GET /v1/faces`, logs), when `limit` and `cursor` are used, then default 50 and maximum 200 per page; a `limit` above 200 is refused or cut to 200; the cursor is opaque (Annex D.1). | `TC-API05-006-J02`, `TC-API05-006-P02` | ST-API05-006-BE-01 |

Contract tests of the story (letter C):

| Contract | Test case | Written in | Made to pass by |
|---|---|---|---|
| C-API05-06 | `TC-API05-006-C06` | `backend/tests/api/test_contract_idempotency_paging.py` | ST-API05-006-BE-01 |

Test layers: J is a pytest unit test beside the code; P an API test in `backend/tests/api`; E a pytest journey with httpx in `backend/tests/e2e` (DR-19); C a contract check through the API client; S a security test in `backend/tests/security`, saved under `.../test-results/security/`. Supporting tests without a case id of their own are allowed; they carry the story and the criterion.

## 3. What must exist first

The LLD of EPIC-API-05 reserves no foundation sub-tasks (no story number 000). What this story needs is already built, is built by another epic, or has a stand-in.

| Needed first | Used by cards | If it is not built yet |
|---|---|---|
| Reuse repeat-protection helper (EPIC-SEC-01) | ST-API05-006-BE-01 | build it in its own epic first, or use the stand-in below |
| ST-API05-004-BE-04 `SafeHeaderService` (EPIC-API-05, per DR-10) | ST-API05-006-BE-01 | build that card first (LLD build order) |

Stand-ins from the LLD (section 8.1) for the slices of this story:

| Needs | From | Stand-in until it exists |
|---|---|---|
| Key guard, tenant filter, rate limit, body cap, request id, exception handler, validator, image check, repeat protection, log filter, audit, outside-call client, pipeline gates | EPIC-SEC-01 | fakes in `tests/api/support` |

## 4. Work order (test first)

Step 1 writes the failing tests of the whole story. After that every card starts by writing its own tests from that list, then writes its code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-API05-006-BE-01 | `TC-API05-006-C06`, `TC-API05-006-J01`, `TC-API05-006-J02`, `TC-API05-006-P01`, `TC-API05-006-P02` (the full list of the story) | dependency `idempotency_dependency.py` (IdempotencyDependency) |
| 2 | ST-API05-006-BE-02 | supporting test (no case id) | util `paging_util.py` (PagingUtil) |
| 3 | ST-API05-006-BE-03 | supporting test (no case id) | schema `page_schema.py` (PageQuerySchema, PageSchema) |

## 5. The sub-tasks

### ST-API05-006-BE-01 IdempotencyDependency (dependency, new)

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/apps/recognition_api/dependencies/idempotency_dependency.py` (New) |
| Classes and methods | `IdempotencyDependency`: `__call__`, `store_result` |
| What to do | **`IdempotencyDependency.__call__`**<br>1. Read `Idempotency-Key` through `SafeHeaderService.clean_idempotency_key`.<br>2. Call the platform repeat-protection helper `begin(tenant, route, key)`: a first call returns a token and the route runs; a repeat returns the stored result of the first call and creates nothing new (AC-API-05-12).<br>3. A repeat that arrives while the first is still running waits for it (no second effect).<br>**`IdempotencyDependency.store_result`**<br>1. After a good first call store status and body in the marker {blue}(24 hours){/blue}. The body is the envelope, which holds no template or image.<br>Per DR-11 the store behind the platform helper is the table `idempotency_records` (migration 0002, EPIC-SEC-01); LLD says a Redis marker. Call the helper only; it hides the store. |
| Depends on | ST-API05-004-BE-04 `SafeHeaderService` (EPIC-API-05, per DR-10); Reuse repeat-protection helper (EPIC-SEC-01); this card writes the story's tests first |
| Test first | `TC-API05-006-C06` in `backend/tests/api/test_contract_idempotency_paging.py`; `TC-API05-006-J01` in `backend/apps/recognition_api/dependencies/test_idempotency_dependency.py`; `TC-API05-006-J02` in `backend/apps/recognition_api/dependencies/test_idempotency_dependency.py`; `TC-API05-006-P01` in `backend/tests/api/test_contract_idempotency_paging.py`; `TC-API05-006-P02` in `backend/tests/api/test_contract_idempotency_paging.py`<br>This card closes the story's tests: every other card of the story starts from this list. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 slice F, steps table |
| Prevention checks | Branch table: first call, repeat, repeat while the first still runs, unsafe key (400), each with its own case (ids under Test first); Rollback test: fail the call after the marker is written; no marker is left and the retry runs again (AC-API-05-12); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the register rule DR-11 is applied; class under 250 lines, method under 30 |

### ST-API05-006-BE-02 PagingUtil (util, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/utils/paging_util.py` (New) |
| Classes and methods | `PagingUtil`: `clamp_limit`, `encode_cursor`, `decode_cursor` |
| What to do | **`PagingUtil.clamp_limit`**<br>1. Default 50; a `limit` above 200 is cut to 200 ({blue}or refused; Annex D.1 allows either; suggested: cut{/blue}); below 1 is refused.<br>**`PagingUtil.encode_cursor`**<br>1. Build an opaque cursor from the last key of the page, signed with the tenant id so a cursor of another tenant is refused (A01). `decode_cursor` checks the signature and gives 400 on a bad cursor. |
| Depends on | ST-API05-006-BE-01 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/apps/recognition_api/utils/test_paging_util.py` (no case id of its own; carries US-API05-006). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 slice F, steps table |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-006-BE-03 PageQuerySchema (schema, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/schemas/common/page_schema.py` (New) |
| Classes and methods | `PageQuerySchema`; `PageSchema` |
| What to do | 1. `PageQuerySchema`: `limit` (default 50; a value below 1 is refused) and `cursor` (opaque text).<br>2. `PageSchema`: the items of the page and the cursor of the next page, or none at the end.<br>3. The cursor is never built or read by the caller (Annex D.1). |
| Depends on | ST-API05-006-BE-01 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/apps/recognition_api/schemas/common/test_page_schema.py` (no case id of its own; carries US-API05-006). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 slice F |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-API05-006-BE-01 | AC-API-05-12, AC-API-05-13 | TC-API05-006-C06, TC-API05-006-J01, TC-API05-006-J02, TC-API05-006-P01, TC-API05-006-P02 | `backend/apps/recognition_api/dependencies/idempotency_dependency.py` | 6.6 slice F |
| ST-API05-006-BE-02 | - | supporting | `backend/apps/recognition_api/utils/paging_util.py` | 6.6 slice F |
| ST-API05-006-BE-03 | - | supporting | `backend/apps/recognition_api/schemas/common/page_schema.py` | 6.6 slice F |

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
| 1 | ST-API05-006-BE-01: the register DR-11 differs from the LLD. LLD says: a Redis marker in the platform store. | Follow the register: the repeat-protection store is the table `idempotency_records` (migration 0002, EPIC-SEC-01). | Decided (DR-11) |
| 2 | Idempotency on checks (LLD point 11) | {blue}Accept the header on checks too, or state the counting rule (Q-014); the helper already works for any route.{/blue} | Open: suggested answer applies |
| 3 | Plain value objects and the `utils/` folder in `apps/recognition_api` (LLD point 23) | {blue}Allowed by rule B1 (`utils`); confirm that the structure checker accepts `_util.py` there.{/blue} | Open: suggested answer applies |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task id of the LLD; pseudo-code not yet written (pass 2) | Deepmindz |
