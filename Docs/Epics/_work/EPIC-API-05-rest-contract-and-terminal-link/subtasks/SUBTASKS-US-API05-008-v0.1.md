# Sub-tasks US-API05-008 Test keys: sample data only, not counted, marked as test (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Colour rule: black is stated or agreed; {blue}blue is Suggested, to confirm{/blue}. Paths are relative to `source-code/`. Tests: J unit (pytest, beside the code), P API test in `tests/api`, E journey (pytest with httpx in `tests/e2e`, DR-19), C contract, S security (`tests/security`).

## 1. Purpose and status

As an Integrator developer I want a test key that works on sample data, is not counted and is marked as a test, so that I can try the API without touching live data or the allowance.

| Item | Value |
|---|---|
| Story | US-API05-008 Test keys: sample data only, not counted, marked as test |
| Epic | EPIC-API-05 REST contract and terminal link |
| Story type | BE (back end; no screen) |
| Built from | LLD EPIC-API-05 v0.1 (slices H), stories v0.1, decision register DR-01 to DR-22 (the register wins where it differs) |
| Contracts | C-API05-08 |
| Sub-tasks | 3 (ST-API05-008-BE-01 to ST-API05-008-BE-03) |
| Criteria | 3 (2 functional, 1 security) |
| Version and status | v0.1, draft. Pass 1: pseudo-code is not yet written (pass 2 follows the LLD acceptance). |

## 2. Acceptance criteria and tests

Each criterion has its tests named; the card that makes it pass is in the last column. Every test is written first. A criterion that no card names on its own is made to pass by the card that closes the story's tests (**ST-API05-008-BE-02**).

| Story criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API05-008-01 | AC-API-05-17 | {blue}Given a Tenant Admin (20001), when it creates a test key (`sk_test_...`), then the key works on separate sample data only; it is shown once, like a live key. | `TC-API05-008-J01`, `TC-API05-008-P01` | ST-API05-008-BE-02 |
| SC-API05-008-02 | AC-API-05-18 | {blue}Given a call made with a test key, when usage and logs are read, then the call is not counted in usage (FR-004) and its log row is marked as test. | `TC-API05-008-J02`, `TC-API05-008-P02` | ST-API05-008-BE-02 |
| SC-API05-008-03 | AC-SEC-API-05-14 (security) | {blue}Given a test key, when it names a live employee or group, and a live key names sample data, then each is refused as not found; test and live data never mix. | `TC-API05-008-S01` | ST-API05-008-BE-02 |

Contract tests of the story (letter C):

| Contract | Test case | Written in | Made to pass by |
|---|---|---|---|
| C-API05-07 | `TC-API05-008-C07` | `backend/tests/api/test_contract_idempotency_paging.py` | ST-API05-008-BE-02 |
| C-API05-08 | `TC-API05-008-C08` | `backend/tests/api/test_contract_idempotency_paging.py` | ST-API05-008-BE-02 |

Test layers: J is a pytest unit test beside the code; P an API test in `backend/tests/api`; E a pytest journey with httpx in `backend/tests/e2e` (DR-19); C a contract check through the API client; S a security test in `backend/tests/security`, saved under `.../test-results/security/`. Supporting tests without a case id of their own are allowed; they carry the story and the criterion.

## 3. What must exist first

The LLD of EPIC-API-05 reserves no foundation sub-tasks (no story number 000). What this story needs is already built, is built by another epic, or has a stand-in.

| Needed first | Used by cards | If it is not built yet |
|---|---|---|
| Reuse `ApiKeyAuthenticationService` as built in EPIC-SEC-01 | ST-API05-008-BE-01 | build it in its own epic first, or use the stand-in below |
| Reuse `TenantScopeService.scope_for` (EPIC-SEC-01) | ST-API05-008-BE-02 | build it in its own epic first, or use the stand-in below |

Stand-ins from the LLD (section 8.1) for the slices of this story:

| Needs | From | Stand-in until it exists |
|---|---|---|
| Key guard, tenant filter, rate limit, body cap, request id, exception handler, validator, image check, repeat protection, log filter, audit, outside-call client, pipeline gates | EPIC-SEC-01 | fakes in `tests/api/support` |
| TBD-Future: EPIC-TEN-05 delivered; key creation, key services and test keys (Appendix B 7) | EPIC-TEN-05 | test route and a seeded sandbox key from `SeedDemoCommand` |
| TBD-Future: EPIC-TEN-05 delivered and Appendix B 7 decided; sandbox flag and `is_test` log column | EPIC-TEN-05, EPIC-PLT-01, EPIC-TEN-07 | recording fake of the log writer; flag read from the test tenant |

## 4. Work order (test first)

Step 1 writes the failing tests of the whole story. After that every card starts by writing its own tests from that list, then writes its code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-API05-008-BE-02 | `TC-API05-008-C07`, `TC-API05-008-C08`, `TC-API05-008-J01`, `TC-API05-008-J02`, `TC-API05-008-P01`, `TC-API05-008-P02`, `TC-API05-008-S01` (the full list of the story) | policy `sandbox_traffic_policy.py` (SandboxTrafficPolicy) |
| 2 | ST-API05-008-BE-01 | supporting test (no case id) | service `api_key_authentication_service.py` (ApiKeyAuthenticationService) |
| 3 | ST-API05-008-BE-03 | supporting test (no case id) | command `seed_demo_command.py` (SeedDemoCommand) |

## 5. The sub-tasks

### ST-API05-008-BE-01 ApiKeyAuthenticationService (service, extend)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/access/services/api_key_authentication_service.py` (Extend) |
| Classes and methods | `ApiKeyAuthenticationService`: `authenticate` |
| What to do | **`ApiKeyAuthenticationService.authenticate`**<br>1. As in slice B, plus: set `is_test` in the key context from the tenant's sandbox flag (not from the key text). |
| Depends on | Reuse `ApiKeyAuthenticationService` as built in EPIC-SEC-01; ST-API05-008-BE-02 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/access/services/test_api_key_authentication_service.py` (no case id of its own; carries US-API05-008). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 slice H, steps table |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-008-BE-02 SandboxTrafficPolicy (policy, new)

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/access/policies/sandbox_traffic_policy.py` (New) |
| Classes and methods | `SandboxTrafficPolicy`: `is_test`, `counts_in_usage`, `log_marker` |
| What to do | **`SandboxTrafficPolicy.is_test`**<br>1. Return the `is_test` flag of the key context.<br>**`SandboxTrafficPolicy.counts_in_usage`**<br>1. Return false for a test key. The pipeline of EPIC-API-02 skips the usage increment (AC-API-05-18).<br>**`SandboxTrafficPolicy.log_marker`**<br>1. Return the marker `is_test = true` that `CheckLogService.write` stores; the log read of EPIC-TEN-07 shows it. Control (A01, AC-SEC-API-05-14): live and sample data never mix because the sandbox tenant has its own rows; a test key that names a live employee gets `NOT_FOUND`, and the reverse. |
| Depends on | Reuse `TenantScopeService.scope_for` (EPIC-SEC-01); this card writes the story's tests first |
| Test first | `TC-API05-008-C07` in `backend/tests/api/test_contract_idempotency_paging.py`; `TC-API05-008-C08` in `backend/tests/api/test_contract_idempotency_paging.py`; `TC-API05-008-J01` in `backend/libs/access/policies/test_sandbox_traffic_policy.py`; `TC-API05-008-J02` in `backend/libs/access/policies/test_sandbox_traffic_policy.py`; `TC-API05-008-P01` in `backend/tests/api/test_contract_idempotency_paging.py`; `TC-API05-008-P02` in `backend/tests/api/test_contract_idempotency_paging.py`; `TC-API05-008-S01` in `backend/tests/security/test_contract_security.py`<br>This card closes the story's tests: every other card of the story starts from this list. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 slice H, steps table |
| OWASP | A01 · AC-SEC-API-05-14 · {blue}Test and live data never mix: each is NOT_FOUND to the other kind of key{/blue} |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S01 of AC-SEC-API-05-14 passes, and `@owasp A01 AC-SEC-API-05-14` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-008-BE-03 SeedDemoCommand (command, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/control_panel/commands/seed_demo_command.py` (New) |
| Classes and methods | `SeedDemoCommand`: `seed_sandbox` |
| What to do | **`SeedDemoCommand.seed_sandbox`**<br>1. Create the sandbox tenant (if absent), synthetic employees and one `sk_test_` key; print the secret once. Idempotent; refuses to run with the production profile. |
| Depends on | ST-API05-008-BE-02 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/apps/control_panel/commands/test_seed_demo_command.py` (no case id of its own; carries US-API05-008). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 slice H, steps table |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: fail the key step; no tenant, employee or key is left half made; Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-API05-008-BE-01 | - | supporting | `backend/libs/access/services/api_key_authentication_service.py` | 6.8 slice H |
| ST-API05-008-BE-02 | AC-API-05-17, AC-API-05-18, AC-SEC-API-05-14 | TC-API05-008-C07, TC-API05-008-C08, TC-API05-008-J01, TC-API05-008-J02, TC-API05-008-P01, TC-API05-008-P02, TC-API05-008-S01 | `backend/libs/access/policies/sandbox_traffic_policy.py` | 6.8 slice H |
| ST-API05-008-BE-03 | - | supporting | `backend/apps/control_panel/commands/seed_demo_command.py` | 6.8 slice H |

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
| 1 | Test keys: a flag on a key in the tenant, or a sandbox tenant (LLD point 7) | {blue}A sandbox tenant created by Platform Super Admin; `sk_test_` keys belong to it; `tenants.is_sandbox` and `verification_logs.is_test` are the two new fields. Then fix Annex D.3.{/blue} | Open: suggested answer applies |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task id of the LLD; pseudo-code not yet written (pass 2) | Deepmindz |
