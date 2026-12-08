# Sub-tasks US-API05-015 Contract conformance test pack (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Colour rule: black is stated or agreed; {blue}blue is Suggested, to confirm{/blue}. Paths are relative to `source-code/`. Tests: J unit (pytest, beside the code), P API test in `tests/api`, E journey (pytest with httpx in `tests/e2e`, DR-19), C contract, S security (`tests/security`).

## 1. Purpose and status

As a Security reviewer I want one test pack that checks the envelope, codes, statuses, headers, versions, gzip and tenant isolation on every listed route, so that the contract stays stable between releases.

| Item | Value |
|---|---|
| Story | US-API05-015 Contract conformance test pack |
| Epic | EPIC-API-05 REST contract and terminal link |
| Story type | INT (integration; no screen) |
| Built from | LLD EPIC-API-05 v0.1 (slices L, M), stories v0.1, decision register DR-01 to DR-22 (the register wins where it differs) |
| Contracts | none owned (test, document or integration story) |
| Sub-tasks | 7 (ST-API05-015-IN-01 to ST-API05-015-IN-07) |
| Criteria | 5 (5 functional, 0 security) |
| Version and status | v0.1, draft. Pass 1: pseudo-code is not yet written (pass 2 follows the LLD acceptance). |

## 2. Acceptance criteria and tests

Each criterion has its tests named; the card that makes it pass is in the last column. Every test is written first. A criterion that no card names on its own is made to pass by the card that closes the story's tests (**ST-API05-015-IN-01**).

| Story criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API05-015-01 | AC-API-05-01 | Given the endpoint list of FR-031.1, when the OpenAPI description is read, then each listed method and path is present under `/v1` and answers with the standard reply shape. | `TC-API05-015-P01`, `TC-API05-015-E01` | ST-API05-015-IN-01 |
| SC-API05-015-02 | AC-API-05-02 | Given a valid `X-API-Key: <key_id>.<secret>`, when a listed call is made, then the tenant and the scope (`device` or `admin`) come from the key and the call is processed for that tenant only. | `TC-API05-015-P02`, `TC-API05-015-E02` | ST-API05-015-IN-01 |
| SC-API05-015-03 | AC-API-05-06 | Given a refused check, when the reply is read, then `error.code` is one of the fixed codes of Annex D.5 (the FR-031.3 list plus the spoof codes of FR-017 to FR-019), with `message` and `hint`, and the code text is the same in every release. | `TC-API05-015-P03`, `TC-API05-015-E03` | ST-API05-015-IN-01 |
| SC-API05-015-04 | AC-API-05-07 | Given a completed check that does not match, when the reply is read, then it is HTTP 200 with `matched` false: a non-match is a normal result, not an error. | `TC-API05-015-P04`, `TC-API05-015-E04` | ST-API05-015-IN-01 |
| SC-API05-015-05 | AC-API-05-08 | Given a key that is wrong, a body over the size cap, or a key over its limit, when the call is made, then the reply is 401, 413 or 429 (with `Retry-After`) and a fixed code from the list. | `TC-API05-015-P05`, `TC-API05-015-E05` | ST-API05-015-IN-01 |

Contract tests of the story (letter C):

| Contract | Test case | Written in | Made to pass by |
|---|---|---|---|
| C-API05-01 | `TC-API05-015-C01` | `backend/tests/api/test_contract_*.py (by contract)` | ST-API05-015-IN-01 |
| C-API05-02 | `TC-API05-015-C02` | `backend/tests/api/test_contract_*.py (by contract)` | ST-API05-015-IN-01 |
| C-API05-03 | `TC-API05-015-C03` | `backend/tests/api/test_contract_*.py (by contract)` | ST-API05-015-IN-01 |
| C-API05-04 | `TC-API05-015-C04` | `backend/tests/api/test_contract_*.py (by contract)` | ST-API05-015-IN-01 |
| C-API05-05 | `TC-API05-015-C05` | `backend/tests/api/test_contract_*.py (by contract)` | ST-API05-015-IN-01 |
| C-API05-06 | `TC-API05-015-C06` | `backend/tests/api/test_contract_*.py (by contract)` | ST-API05-015-IN-01 |
| C-API05-07 | `TC-API05-015-C07` | `backend/tests/api/test_contract_*.py (by contract)` | ST-API05-015-IN-01 |
| C-API05-08 | `TC-API05-015-C08` | `backend/tests/api/test_contract_*.py (by contract)` | ST-API05-015-IN-01 |
| C-API05-09 | `TC-API05-015-C09` | `backend/tests/api/test_contract_*.py (by contract)` | ST-API05-015-IN-01 |

Test layers: J is a pytest unit test beside the code; P an API test in `backend/tests/api`; E a pytest journey with httpx in `backend/tests/e2e` (DR-19); C a contract check through the API client; S a security test in `backend/tests/security`, saved under `.../test-results/security/`. Supporting tests without a case id of their own are allowed; they carry the story and the criterion.

## 3. What must exist first

The LLD of EPIC-API-05 reserves no foundation sub-tasks (no story number 000). What this story needs is already built, is built by another epic, or has a stand-in.

| Needed first | Used by cards | If it is not built yet |
|---|---|---|
| none outside this story | - | - |

Stand-ins from the LLD (section 8.1) for the slices of this story:

| Needs | From | Stand-in until it exists |
|---|---|---|
| Key guard, tenant filter, rate limit, body cap, request id, exception handler, validator, image check, repeat protection, log filter, audit, outside-call client, pipeline gates | EPIC-SEC-01 | fakes in `tests/api/support` |
| Check pipeline, verify and identify routers, usage counter | EPIC-API-01, -02, -03, -04 | fake routers that return the envelope in the contract tests |
| TBD-Future: Q-009 decided; webhook way and address of ABC's attendance system (Appendix B 6) | ABC (INT-02) | the slice is built but dormant: no setting row, no job; the simulator receives test deliveries |
| TBD-Future: Q-002, Q-008, Q-009 answered by ABC; terminal make, model, photos per check (Appendix B 10) | ABC (INT-01) | `TerminalSimulator` for burst and single-photo terminals |

## 4. Work order (test first)

Step 1 writes the failing tests of the whole story. After that every card starts by writing its own tests from that list, then writes its code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-API05-015-IN-01 | `TC-API05-015-C01`, `TC-API05-015-C02`, `TC-API05-015-C03`, `TC-API05-015-C04`, `TC-API05-015-C05`, `TC-API05-015-C06`, `TC-API05-015-C07`, `TC-API05-015-C08`, `TC-API05-015-C09`, `TC-API05-015-E01`, `TC-API05-015-E02`, `TC-API05-015-E03`, `TC-API05-015-E04`, `TC-API05-015-E05`, `TC-API05-015-P01`, `TC-API05-015-P02`, `TC-API05-015-P03`, `TC-API05-015-P04`, `TC-API05-015-P05` (the full list of the story) | test `test_contract_envelope.py` |
| 2 | ST-API05-015-IN-02 | supporting test (no case id) | test `test_contract_codes.py` |
| 3 | ST-API05-015-IN-03 | supporting test (no case id) | test `test_contract_headers.py` |
| 4 | ST-API05-015-IN-04 | supporting test (no case id) | test `test_contract_versions.py` |
| 5 | ST-API05-015-IN-05 | supporting test (no case id) | test `test_contract_idempotency_paging.py` |
| 6 | ST-API05-015-IN-06 | supporting test (no case id) | test `test_contract_security.py` |
| 7 | ST-API05-015-IN-07 | supporting test (no case id) | test `test_webhook_services.py` |

## 5. The sub-tasks

### ST-API05-015-IN-01 test_contract_envelope.py (test, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_contract_envelope.py` (New) |
| Classes and methods | test file |
| What to do | 1. Create `backend/tests/api/test_contract_envelope.py`: every listed route answers with the standard reply shape; a refused check is 422 with a fixed code; a non-match is 200 with `matched` false; 401, 413 and 429 carry fixed codes.<br>2. Create the shared fakes in `backend/tests/api/support` (fake routers that return the envelope; fakes of the platform guards) used by all contract files.<br>3. This is the card that closes the story's tests: it lists every test case and the other contract files fill in from it. |
| Depends on | this card writes the story's tests first |
| Test first | `TC-API05-015-C01` in `backend/tests/api/test_contract_*.py (by contract)`; `TC-API05-015-C02` in `backend/tests/api/test_contract_*.py (by contract)`; `TC-API05-015-C03` in `backend/tests/api/test_contract_*.py (by contract)`; `TC-API05-015-C04` in `backend/tests/api/test_contract_*.py (by contract)`; `TC-API05-015-C05` in `backend/tests/api/test_contract_*.py (by contract)`; `TC-API05-015-C06` in `backend/tests/api/test_contract_*.py (by contract)`; `TC-API05-015-C07` in `backend/tests/api/test_contract_*.py (by contract)`; `TC-API05-015-C08` in `backend/tests/api/test_contract_*.py (by contract)`; `TC-API05-015-C09` in `backend/tests/api/test_contract_*.py (by contract)`; `TC-API05-015-E01` in `backend/tests/e2e/test_terminal_link.py`; `TC-API05-015-E02` in `backend/tests/e2e/test_terminal_link.py`; `TC-API05-015-E03` in `backend/tests/e2e/test_terminal_link.py`; `TC-API05-015-E04` in `backend/tests/e2e/test_terminal_link.py`; `TC-API05-015-E05` in `backend/tests/e2e/test_terminal_link.py`; `TC-API05-015-P01` in `backend/tests/api/test_contract_*.py (by contract)`; `TC-API05-015-P02` in `backend/tests/api/test_contract_*.py (by contract)`; `TC-API05-015-P03` in `backend/tests/api/test_contract_*.py (by contract)`; `TC-API05-015-P04` in `backend/tests/api/test_contract_*.py (by contract)`; `TC-API05-015-P05` in `backend/tests/api/test_contract_*.py (by contract)`<br>This card closes the story's tests: every other card of the story starts from this list. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.13 slice M |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-015-IN-02 test_contract_codes.py (test, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_contract_codes.py` (New) |
| Classes and methods | test file |
| What to do | 1. Create `backend/tests/api/test_contract_codes.py`: the list of reason codes is pinned (none renamed, new ones added); each code has its status and fixed text; photo-input rules of `PhotoInputsSchema` (frame counts, links, tier). |
| Depends on | ST-API05-015-IN-01 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/tests/api/test_contract_*.py (by contract)` (no case id of its own; carries US-API05-015). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.13 slice M |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-015-IN-03 test_contract_headers.py (test, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_contract_headers.py` (New) |
| Classes and methods | test file |
| What to do | 1. Create `backend/tests/api/test_contract_headers.py`: key header sign-in and tenant scope; request-id and idempotency-key safety; body size and gzip; rate-limit headers; HTTPS only. |
| Depends on | ST-API05-015-IN-01 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/tests/api/test_contract_*.py (by contract)` (no case id of its own; carries US-API05-015). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.13 slice M |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-015-IN-04 test_contract_versions.py (test, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_contract_versions.py` (New) |
| Classes and methods | test file |
| What to do | 1. Create `backend/tests/api/test_contract_versions.py`: every path of FR-031.1 and Annex D.3 is in the OpenAPI file under `/v1`; the committed file equals a fresh export; `/docs` follows `docs_mode`. |
| Depends on | ST-API05-015-IN-01 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/tests/api/test_contract_*.py (by contract)` (no case id of its own; carries US-API05-015). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.13 slice M |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-015-IN-05 test_contract_idempotency_paging.py (test, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_contract_idempotency_paging.py` (New) |
| Classes and methods | test file |
| What to do | 1. Create `backend/tests/api/test_contract_idempotency_paging.py`: a repeated `Idempotency-Key` returns the first result; paging default 50, maximum 200, opaque cursor; key routes need an admin-scope key; test-key rules (not counted, marked as test). |
| Depends on | ST-API05-015-IN-01 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/tests/api/test_contract_*.py (by contract)` (no case id of its own; carries US-API05-015). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.13 slice M |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-015-IN-06 test_contract_security.py (test, new)

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/security/test_contract_security.py` (New) |
| Classes and methods | test file (S tests of the 18 criteria) |
| What to do | 1. Create `backend/tests/security/test_contract_security.py` with one `S` test for each security criterion of the epic (AC-SEC-API-05-01 to -18).<br>2. Each test is written first from the criterion's Given / When / Then as a placeholder that becomes real as the control cards are built.<br>3. Results are saved under `.../test-results/security/`. |
| Depends on | ST-API05-015-IN-01 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/tests/api/test_contract_*.py (by contract)` (no case id of its own; carries US-API05-015). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.13 slice M |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-015-IN-07 test_webhook_services.py (test, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/webhooks/services/test_webhook_services.py` (New) |
| Classes and methods | test file |
| What to do | 1. Create `backend/libs/webhooks/services/test_webhook_services.py` with the unit cases of the webhook slice: address policy (private, loopback, link-local, IP literal, redirect), signing, retry plan, expiry after 24 hours, setting save (secret encrypted), enqueue (no setting gives no row and no job).<br>2. The cases are written first by the sub-tasks of story 013 (their J, P, C, S cases); this card reserves the file. |
| Depends on | ST-API05-015-IN-01 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/tests/api/test_contract_*.py (by contract)` (no case id of its own; carries US-API05-015). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 slice L |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-API05-015-IN-01 | AC-API-05-01, AC-API-05-02, AC-API-05-06, AC-API-05-07, AC-API-05-08 | TC-API05-015-C01, TC-API05-015-C02, TC-API05-015-C03, TC-API05-015-C04, TC-API05-015-C05, TC-API05-015-C06, TC-API05-015-C07, TC-API05-015-C08, TC-API05-015-C09, TC-API05-015-E01, TC-API05-015-E02, TC-API05-015-E03, TC-API05-015-E04, TC-API05-015-E05, TC-API05-015-P01, TC-API05-015-P02, TC-API05-015-P03, TC-API05-015-P04, TC-API05-015-P05 | `backend/tests/api/test_contract_envelope.py` | 6.13 slice M |
| ST-API05-015-IN-02 | - | supporting | `backend/tests/api/test_contract_codes.py` | 6.13 slice M |
| ST-API05-015-IN-03 | - | supporting | `backend/tests/api/test_contract_headers.py` | 6.13 slice M |
| ST-API05-015-IN-04 | - | supporting | `backend/tests/api/test_contract_versions.py` | 6.13 slice M |
| ST-API05-015-IN-05 | - | supporting | `backend/tests/api/test_contract_idempotency_paging.py` | 6.13 slice M |
| ST-API05-015-IN-06 | - | supporting | `backend/tests/security/test_contract_security.py` | 6.13 slice M |
| ST-API05-015-IN-07 | - | supporting | `backend/libs/webhooks/services/test_webhook_services.py` | 6.12 slice L |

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
| 1 | Endpoint list of FR-031.1 differs from Annex D.3 (challenge, series, parameters, evaluations; `{external_user_id}`) (LLD point 1) | {blue}Annex D.3 is the list; update FR-031.1 in the next FRD version.{/blue} | Open: suggested answer applies |
| 2 | Independent security testing not included (LLD point 17) | {blue}Keep as written (CR-baseline).{/blue} | Open: suggested answer applies |
| 3 | The E cases of this story have no reserved file, and the LLD file table puts the S tests of all 18 criteria in ST-API05-015-IN-06 while this story has no security criterion of its own. | {blue}Suggested: write the E cases as five contract journeys in `backend/tests/e2e/test_terminal_link.py` (ST-API05-014-IN-02); the S cases are named in stories 001 to 013 and collected in the security file.{/blue} | Open: suggested answer applies |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task id of the LLD; pseudo-code not yet written (pass 2) | Deepmindz |
