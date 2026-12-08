# Sub-tasks US-API05-013 Optional signed webhook after a matched check (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Colour rule: black is stated or agreed; {blue}blue is Suggested, to confirm{/blue}. Paths are relative to `source-code/`. Tests: J unit (pytest, beside the code), P API test in `tests/api`, E journey (pytest with httpx in `tests/e2e`, DR-19), C contract, S security (`tests/security`).

## 1. Purpose and status

As a Tenant Admin I want FDAPI to post a signed message to my HTTPS address after a matched check, so that ABC's attendance system can receive the result without the terminal passing it on.

| Item | Value |
|---|---|
| Story | US-API05-013 Optional signed webhook after a matched check |
| Epic | EPIC-API-05 REST contract and terminal link |
| Story type | BE (back end; no screen) |
| Built from | LLD EPIC-API-05 v0.1 (slices L), stories v0.1, decision register DR-01 to DR-22 (the register wins where it differs) |
| Contracts | C-API05-12, C-API05-13, C-API05-14 |
| Sub-tasks | 26 (ST-API05-013-BE-01 to ST-API05-013-BE-26) |
| Criteria | 2 (1 functional, 1 security) |
| Version and status | v0.1, draft. Pass 1: pseudo-code is not yet written (pass 2 follows the LLD acceptance). |

## 2. Acceptance criteria and tests

Each criterion has its tests named; the card that makes it pass is in the last column. Every test is written first. A criterion that no card names on its own is made to pass by the card that closes the story's tests (**ST-API05-013-BE-16**).

| Story criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API05-013-01 | AC-API-05-23 | {blue}Given ABC chooses the webhook way (Q-009), when a check ends matched, then a signed `check.completed` message is posted to ABC's HTTPS address with no photo or template, retried with back-off for 24 hours and recorded in a delivery log the tenant can read (Annex D.6). | `TC-API05-013-J01`, `TC-API05-013-P01` | ST-API05-013-BE-16 |
| SC-API05-013-02 | AC-SEC-API-05-15 (security) | {blue}Given a webhook address set by a tenant, when a delivery is made, then only an HTTPS address chosen by the Tenant Admin (never by a device call) and not an internal address is used; the message is signed (HMAC-SHA256 with timestamp) and holds no photo or template; the call times out and failures are retried with growing wait. | `TC-API05-013-S01` | ST-API05-013-BE-11, ST-API05-013-BE-13, ST-API05-013-BE-14, ST-API05-013-BE-16 |

Contract tests of the story (letter C):

| Contract | Test case | Written in | Made to pass by |
|---|---|---|---|
| C-API05-12 | `TC-API05-013-C12` | `backend/tests/api/test_webhook_contract.py` | ST-API05-013-BE-16 |
| C-API05-13 | `TC-API05-013-C13` | `backend/tests/api/test_webhook_contract.py` | ST-API05-013-BE-16 |
| C-API05-14 | `TC-API05-013-C14` | `backend/tests/api/test_webhook_contract.py` | ST-API05-013-BE-16 |

Test layers: J is a pytest unit test beside the code; P an API test in `backend/tests/api`; E a pytest journey with httpx in `backend/tests/e2e` (DR-19); C a contract check through the API client; S a security test in `backend/tests/security`, saved under `.../test-results/security/`. Supporting tests without a case id of their own are allowed; they carry the story and the criterion.

## 3. What must exist first

The LLD of EPIC-API-05 reserves no foundation sub-tasks (no story number 000). What this story needs is already built, is built by another epic, or has a stand-in.

| Needed first | Used by cards | If it is not built yet |
|---|---|---|
| Reuse OutsideCallService.call (EPIC-SEC-01) | ST-API05-013-BE-18 | build it in its own epic first, or use the stand-in below |
| Reuse `AuditService.record` (EPIC-SEC-01) | ST-API05-013-BE-15 | build it in its own epic first, or use the stand-in below |
| Reuse `JobNamesService` (EPIC-SEC-01) | ST-API05-013-BE-16 | build it in its own epic first, or use the stand-in below |
| Reuse `JobNamesService` as built in EPIC-SEC-01 | ST-API05-013-BE-21 | build it in its own epic first, or use the stand-in below |

Stand-ins from the LLD (section 8.1) for the slices of this story:

| Needs | From | Stand-in until it exists |
|---|---|---|
| Key guard, tenant filter, rate limit, body cap, request id, exception handler, validator, image check, repeat protection, log filter, audit, outside-call client, pipeline gates | EPIC-SEC-01 | fakes in `tests/api/support` |
| Check pipeline, verify and identify routers, usage counter | EPIC-API-01, -02, -03, -04 | fake routers that return the envelope in the contract tests |
| TBD-Future: Q-009 decided; webhook way and address of ABC's attendance system (Appendix B 6) | ABC (INT-02) | the slice is built but dormant: no setting row, no job; the simulator receives test deliveries |

## 4. Work order (test first)

Step 1 writes the failing tests of the whole story. After that every card starts by writing its own tests from that list, then writes its code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-API05-013-BE-16 | `TC-API05-013-C12`, `TC-API05-013-C13`, `TC-API05-013-C14`, `TC-API05-013-J01`, `TC-API05-013-P01`, `TC-API05-013-S01` (the full list of the story) | service `webhook_dispatch_service.py` (WebhookDispatchService) |
| 2 | ST-API05-013-BE-01 | supporting test (no case id) | json `structure.config.json` |
| 3 | ST-API05-013-BE-02 | supporting test (no case id) | init `__init__.py` |
| 4 | ST-API05-013-BE-03 | supporting test (no case id) | model `webhook_setting_model.py` (WebhookSettingModel) |
| 5 | ST-API05-013-BE-04 | supporting test (no case id) | model `webhook_delivery_model.py` (WebhookDeliveryModel) |
| 6 | ST-API05-013-BE-05 | supporting test (no case id) | repo `contract.py` (WebhookSettingRepository) |
| 7 | ST-API05-013-BE-06 | supporting test (no case id) | repo `database.py` (DatabaseWebhookSettingRepository) |
| 8 | ST-API05-013-BE-07 | supporting test (no case id) | init `__init__.py` |
| 9 | ST-API05-013-BE-08 | supporting test (no case id) | repo `contract.py` (WebhookDeliveryRepository) |
| 10 | ST-API05-013-BE-09 | supporting test (no case id) | repo `database.py` (DatabaseWebhookDeliveryRepository) |
| 11 | ST-API05-013-BE-10 | supporting test (no case id) | init `__init__.py` |
| 12 | ST-API05-013-BE-11 | `TC-API05-013-S01` | policy `webhook_address_policy.py` (WebhookAddressPolicy) |
| 13 | ST-API05-013-BE-12 | supporting test (no case id) | policy `webhook_retry_policy.py` (WebhookRetryPolicy) |
| 14 | ST-API05-013-BE-13 | `TC-API05-013-S01` | service `webhook_signing_service.py` (WebhookSigningService) |
| 15 | ST-API05-013-BE-14 | `TC-API05-013-S01` | service `secret_cipher_service.py` (SecretCipherService) |
| 16 | ST-API05-013-BE-15 | supporting test (no case id) | service `webhook_setting_service.py` (WebhookSettingService) |
| 17 | ST-API05-013-BE-17 | supporting test (no case id) | port `webhook_sender_port.py` (WebhookSenderPort) |
| 18 | ST-API05-013-BE-18 | supporting test (no case id) | service `outside_call_sender_service.py` (OutsideCallSenderService) |
| 19 | ST-API05-013-BE-19 | supporting test (no case id) | exception `webhook_address_rejected_exception.py` (WebhookAddressRejectedException) |
| 20 | ST-API05-013-BE-20 | supporting test (no case id) | task `webhook_delivery_task.py` (WebhookDeliveryTask) |
| 21 | ST-API05-013-BE-21 | supporting test (no case id) | service `job_names_service.py` (JobNamesService) |
| 22 | ST-API05-013-BE-22 | supporting test (no case id) | router `webhook_router.py` (WebhookRouter) |
| 23 | ST-API05-013-BE-23 | supporting test (no case id) | schema `webhook_setting_schema.py` (WebhookSettingSchema) |
| 24 | ST-API05-013-BE-24 | supporting test (no case id) | schema `webhook_delivery_schema.py` (WebhookDeliverySchema) |
| 25 | ST-API05-013-BE-25 | supporting test (no case id) | presenter `webhook_presenter.py` (WebhookPresenter) |
| 26 | ST-API05-013-BE-26 | supporting test (no case id) | migration `<revision>_webhooks.py` (WebhooksMigration) |

## 5. The sub-tasks

### ST-API05-013-BE-01 structure.config.json (json, extend)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/structure.config.json` (Extend) |
| Classes and methods | configuration, no class |
| What to do | 1. Add `webhooks` to the domain layer of `backend/structure.config.json` (rule B3: every library is in a layer).<br>2. Run the two structure checks of `scripts/check.sh`. |
| Depends on | ST-API05-013-BE-16 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/tests/api/test_webhook_contract.py` (no case id of its own; carries US-API05-013). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 slice L |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-013-BE-02 __init__.py (init, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/webhooks/__init__.py` (New) |
| Classes and methods | public door (rule B17) |
| What to do | 1. Create `libs/webhooks/__init__.py` as the public door (rule B17): export only what other parts may use (the dispatch service, the setting service, the repository contracts, the address policy).<br>2. Nothing else is imported from outside the library. |
| Depends on | ST-API05-013-BE-16 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/webhooks/test___init__.py` (no case id of its own; carries US-API05-013). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 slice L |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-013-BE-03 WebhookSettingModel (model, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/webhooks/models/webhook_setting_model.py` (New) |
| Classes and methods | `WebhookSettingModel` |
| What to do | 1. `WebhookSettingModel` for table `webhook_settings`: `tenant_id` (key), `url`, `secret_enc`, `enabled`, `updated_by`, `updated_at`.<br>2. Carries `tenant_id`; covered by row-level security (Annex C.3).<br>3. Database tools are imported only in `models/` and `repositories/<entity>/database.py` (rule B5). |
| Depends on | ST-API05-013-BE-16 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/webhooks/models/test_webhook_setting_model.py` (no case id of its own; carries US-API05-013). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 slice L |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-013-BE-04 WebhookDeliveryModel (model, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/webhooks/models/webhook_delivery_model.py` (New) |
| Classes and methods | `WebhookDeliveryModel` |
| What to do | 1. `WebhookDeliveryModel` for table `webhook_deliveries`: `id`, `tenant_id`, `request_id`, `event`, `status` (queued, sending, sent, retrying, failed), `attempts`, `next_attempt_at`, `last_http_status`, `last_error_code`, `created_at`, `finished_at`.<br>2. Index `(tenant_id, created_at desc)`; carries `tenant_id`; covered by row-level security.<br>3. {blue}Rows are kept 3 months, like the check log (open: Requires Customer Input).{/blue} |
| Depends on | ST-API05-013-BE-16 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/webhooks/models/test_webhook_delivery_model.py` (no case id of its own; carries US-API05-013). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 slice L |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-013-BE-05 WebhookSettingRepository (repo, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/webhooks/repositories/webhook_setting/contract.py` (New) |
| Classes and methods | `WebhookSettingRepository`: `get`, `save` |
| What to do | 1. Write the contract `WebhookSettingRepository` with `get(tenant)` and `save(setting)`.<br>2. It is an interface only: no database import. |
| Depends on | ST-API05-013-BE-03 (model); ST-API05-013-BE-04 (model); ST-API05-013-BE-16 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/webhooks/repositories/webhook_setting/test_contract.py` (no case id of its own; carries US-API05-013). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 slice L |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-013-BE-06 DatabaseWebhookSettingRepository (repo, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/webhooks/repositories/webhook_setting/database.py` (New) |
| Classes and methods | `DatabaseWebhookSettingRepository`: `get`, `save` |
| What to do | 1. Implement `DatabaseWebhookSettingRepository.get` and `.save` against `webhook_settings`.<br>2. The tenant filter comes from the credential, never from a parameter of the caller. |
| Depends on | ST-API05-013-BE-05 (same repository folder); ST-API05-013-BE-03 (model); ST-API05-013-BE-04 (model); ST-API05-013-BE-16 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/webhooks/repositories/webhook_setting/test_database.py` (no case id of its own; carries US-API05-013). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 slice L |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-013-BE-07 __init__.py (init, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/webhooks/repositories/webhook_setting/__init__.py` (New) |
| Classes and methods | exports the contract and the database version |
| What to do | 1. Export the contract and the database version from `repositories/webhook_setting/__init__.py`. |
| Depends on | ST-API05-013-BE-05 (same repository folder); ST-API05-013-BE-06 (same repository folder); ST-API05-013-BE-03 (model); ST-API05-013-BE-04 (model); ST-API05-013-BE-16 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/webhooks/repositories/webhook_setting/test___init__.py` (no case id of its own; carries US-API05-013). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 slice L |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-013-BE-08 WebhookDeliveryRepository (repo, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/webhooks/repositories/webhook_delivery/contract.py` (New) |
| Classes and methods | `WebhookDeliveryRepository`: `add`, `mark`, `list_for_tenant` |
| What to do | 1. Write the contract `WebhookDeliveryRepository` with `add`, `mark` (status, attempts, next attempt, last answer) and `list_for_tenant` (paged, newest first).<br>2. Interface only: no database import. |
| Depends on | ST-API05-013-BE-03 (model); ST-API05-013-BE-04 (model); ST-API05-013-BE-16 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/webhooks/repositories/webhook_delivery/test_contract.py` (no case id of its own; carries US-API05-013). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 slice L |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-013-BE-09 DatabaseWebhookDeliveryRepository (repo, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/webhooks/repositories/webhook_delivery/database.py` (New) |
| Classes and methods | `DatabaseWebhookDeliveryRepository`: `add`, `mark`, `list_for_tenant` |
| What to do | 1. Implement `DatabaseWebhookDeliveryRepository.add`, `.mark` and `.list_for_tenant` against `webhook_deliveries`.<br>2. The tenant filter comes from the credential; `list_for_tenant` uses the index `(tenant_id, created_at desc)`. |
| Depends on | ST-API05-013-BE-08 (same repository folder); ST-API05-013-BE-03 (model); ST-API05-013-BE-04 (model); ST-API05-013-BE-16 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/webhooks/repositories/webhook_delivery/test_database.py` (no case id of its own; carries US-API05-013). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 slice L |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-013-BE-10 __init__.py (init, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/webhooks/repositories/webhook_delivery/__init__.py` (New) |
| Classes and methods | exports the contract and the database version |
| What to do | 1. Export the contract and the database version from `repositories/webhook_delivery/__init__.py`. |
| Depends on | ST-API05-013-BE-08 (same repository folder); ST-API05-013-BE-09 (same repository folder); ST-API05-013-BE-03 (model); ST-API05-013-BE-04 (model); ST-API05-013-BE-16 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/webhooks/repositories/webhook_delivery/test___init__.py` (no case id of its own; carries US-API05-013). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 slice L |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-013-BE-11 WebhookAddressPolicy (policy, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/webhooks/policies/webhook_address_policy.py` (New) |
| Classes and methods | `WebhookAddressPolicy`: `check`, `_is_public_address` |
| What to do | **`WebhookAddressPolicy.check`**<br>1. Control (A10, AC-SEC-API-05-15): the address must be https, have no user info, port 443 {blue}(or 8443){/blue}, and a host name, not an IP literal.<br>2. `_is_public_address`: resolve the host; refuse if any answer is private, loopback, link-local, multicast or reserved (10/8, 172.16/12, 192.168/16, 127/8, 169.254/16, ::1, fc00::/7, fe80::/10).<br>3. The same check runs again at every delivery (against name changes after saving). Redirects are never followed. |
| Depends on | ST-API05-013-BE-16 (the story's tests are written first) |
| Test first | `TC-API05-013-S01` in `backend/tests/security/test_contract_security.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 slice L, steps table |
| OWASP | A10 · AC-SEC-API-05-15 · {blue}A webhook address must be https, chosen by the Tenant Admin, and not internal; delivery has timeout, retry and breaker{/blue} |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S01 of AC-SEC-API-05-15 passes, and `@owasp A10 AC-SEC-API-05-15` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-013-BE-12 WebhookRetryPolicy (policy, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/webhooks/policies/webhook_retry_policy.py` (New) |
| Classes and methods | `WebhookRetryPolicy`: `next_delay`, `is_expired` |
| What to do | 1. `next_delay(attempts)`: {blue}1 min, 5 min, 15 min, 1 h, 3 h, then every 6 h until 24 h after the first try{/blue}.<br>2. `is_expired(first_try_at, now)`: true when 24 hours have passed since the first try; the row is then `failed` and an operator may replay it (HLD 13.4).<br>3. Time comes from the shared clock helper, never from a direct call to the system clock. |
| Depends on | ST-API05-013-BE-16 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/webhooks/policies/test_webhook_retry_policy.py` (no case id of its own; carries US-API05-013). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 slice L |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: shared clock and day helper; a test with the clock at 23:00 local time (24-hour expiry); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-013-BE-13 WebhookSigningService (service, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/webhooks/services/webhook_signing_service.py` (New) |
| Classes and methods | `WebhookSigningService`: `sign` |
| What to do | 1. `sign(timestamp, body, secret)` returns HMAC-SHA256 over the timestamp, a dot and the body ({blue}headers `X-FDAPI-Timestamp` and `X-FDAPI-Signature: sha256=<hex>`{/blue}).<br>2. The secret is the decrypted webhook secret; it is never logged or returned.<br>3. The message holds no photo and no template. |
| Depends on | ST-API05-013-BE-16 (the story's tests are written first) |
| Test first | `TC-API05-013-S01` in `backend/tests/security/test_contract_security.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 slice L |
| OWASP | A08 · AC-SEC-API-05-15 · {blue}A webhook message is signed (HMAC-SHA256 with timestamp) and holds no photo or template{/blue} |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S01 of AC-SEC-API-05-15 passes, and `@owasp A08 AC-SEC-API-05-15` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-013-BE-14 SecretCipherService (service, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/common/services/secret_cipher_service.py` (Reuse (EPIC-SEC-01, per DR-10)) |
| Classes and methods | `SecretCipherService`: `encrypt`, `decrypt` |
| What to do | 1. `SecretCipherService` belongs to EPIC-SEC-01 (DR-10). Confirm that `encrypt` and `decrypt` exist in `libs/common/services/`; the key comes from settings, never from source.<br>2. If EPIC-SEC-01 has not built it yet, it is built there, in its order; no copy is made here.<br>3. This card only proves that `WebhookSettingService` stores the secret encrypted and that no read path returns it. |
| Depends on | ST-API05-013-BE-16 (the story's tests are written first) |
| Test first | `TC-API05-013-S01` in `backend/tests/security/test_contract_security.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 slice L |
| OWASP | A02 · AC-SEC-API-05-15 · {blue}The webhook secret is stored encrypted and never returned or logged{/blue} |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S01 of AC-SEC-API-05-15 passes, and `@owasp A02 AC-SEC-API-05-15` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the register rule DR-10 is applied; class under 250 lines, method under 30 |

### ST-API05-013-BE-15 WebhookSettingService (service, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/webhooks/services/webhook_setting_service.py` (New) |
| Classes and methods | `WebhookSettingService`: `save`, `get` |
| What to do | **`WebhookSettingService.save`**<br>1. Only a Tenant Admin session reaches it (route guard; the address is chosen by the admin, never by a device call).<br>2. Call `WebhookAddressPolicy.check`; refused address gives 400 naming the field.<br>3. Control (A02): `SecretCipherService.encrypt` the secret before it is stored; the secret is never returned or logged.<br>4. Save the setting and an audit entry in one transaction. |
| Depends on | ST-API05-013-BE-11 `WebhookAddressPolicy`; ST-API05-013-BE-14 `SecretCipherService`; Reuse `AuditService.record` (EPIC-SEC-01); ST-API05-013-BE-16 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/webhooks/services/test_webhook_setting_service.py` (no case id of its own; carries US-API05-013). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 slice L, steps table |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: make the audit write fail; the saved setting is undone; Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-013-BE-16 WebhookDispatchService (service, new)

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/webhooks/services/webhook_dispatch_service.py` (New) |
| Classes and methods | `WebhookDispatchService`: `enqueue`, `deliver`, `_record` |
| What to do | **`WebhookDispatchService.enqueue`**<br>1. Called after a matched check commits (hook in `CheckPipelineService`, EPIC-API-02).<br>2. If the tenant has no enabled setting, return (no row, no job).<br>3. Build the message: `event` `check.completed`, `request_id`, `tenant`, `group_id`, `outcome`, `employee_id`, `similarity`, `occurred_at`. No photo, no template.<br>4. Write the delivery row `queued`; queue the job `webhook_delivery` (plain data, schema in `JobNamesService`).<br>**`WebhookDispatchService.deliver`**<br>1. Re-check the address; decrypt the secret with `SecretCipherService.decrypt`.<br>2. Control (A08, AC-SEC-API-05-15): `WebhookSigningService.sign` computes HMAC-SHA256 over timestamp, a dot and the body {blue}(headers `X-FDAPI-Timestamp` and `X-FDAPI-Signature: sha256=<hex>`){/blue}.<br>3. Post through `WebhookSenderPort.post` (adapter over `OutsideCallService`: timeout, back-off, breaker).<br>4. `_record`: mark the row sent, or retrying with `next_attempt_at` from `WebhookRetryPolicy.next_delay`, or failed when `is_expired` (24 hours). |
| Depends on | ST-API05-013-BE-08 `WebhookDeliveryRepository`; Reuse `JobNamesService` (EPIC-SEC-01); ST-API05-013-BE-11 `WebhookAddressPolicy`; ST-API05-013-BE-13 `WebhookSigningService`; ST-API05-013-BE-17 `WebhookSenderPort`; ST-API05-013-BE-12 `WebhookRetryPolicy`; this card writes the story's tests first |
| Test first | `TC-API05-013-C12` in `backend/tests/api/test_webhook_contract.py`; `TC-API05-013-C13` in `backend/tests/api/test_webhook_contract.py`; `TC-API05-013-C14` in `backend/tests/api/test_webhook_contract.py`; `TC-API05-013-J01` in `backend/libs/webhooks/services/test_webhook_services.py`; `TC-API05-013-P01` in `backend/tests/api/test_webhook_contract.py`; `TC-API05-013-S01` in `backend/tests/security/test_contract_security.py`<br>This card closes the story's tests: every other card of the story starts from this list. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 slice L, steps table |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: next attempt and expiry use the shared helper; test at 23:00 local time; Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-013-BE-17 WebhookSenderPort (port, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/webhooks/ports/webhook_sender_port.py` (New) |
| Classes and methods | `WebhookSenderPort`: `post` |
| What to do | 1. Write the port `WebhookSenderPort` with `post(url, headers, body)` returning the HTTP status or a failure class.<br>2. The dispatch service depends on the port only; the real adapter is `OutsideCallSenderService`. |
| Depends on | ST-API05-013-BE-16 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/webhooks/ports/test_webhook_sender_port.py` (no case id of its own; carries US-API05-013). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 slice L |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-013-BE-18 OutsideCallSenderService (service, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/webhooks/services/outside_call_sender_service.py` (New) |
| Classes and methods | `OutsideCallSenderService`: `post` |
| What to do | **`OutsideCallSenderService.post`**<br>1. Control (A10): `OutsideCallService.call` with a connect timeout of {blue}3 s and a read timeout of 5 s{/blue}, growing retry, breaker and call cap (AC-SEC-PLT-52, 53); no redirect; the reply body is not stored. |
| Depends on | Reuse OutsideCallService.call (EPIC-SEC-01); ST-API05-013-BE-16 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/webhooks/services/test_outside_call_sender_service.py` (no case id of its own; carries US-API05-013). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 slice L, steps table |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-013-BE-19 WebhookAddressRejectedException (exception, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/webhooks/errors/webhook_address_rejected_exception.py` (New) |
| Classes and methods | `WebhookAddressRejectedException` |
| What to do | 1. `WebhookAddressRejectedException`: raised when the address policy refuses a URL; carries the field name.<br>2. The console route turns it into a 400 that names the field. |
| Depends on | ST-API05-013-BE-16 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/webhooks/errors/test_webhook_address_rejected_exception.py` (no case id of its own; carries US-API05-013). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 slice L |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-013-BE-20 WebhookDeliveryTask (task, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/worker/tasks/webhook_delivery_task.py` (New) |
| Classes and methods | `WebhookDeliveryTask`: `run` |
| What to do | 1. `WebhookDeliveryTask.run`: read the plain-data job `webhook_delivery` (delivery id and tenant id only).<br>2. Call `WebhookDispatchService.deliver`; no business rule lives in the task.<br>3. A job with any other field is refused (job contract of EPIC-SEC-01). |
| Depends on | ST-API05-013-BE-16 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/apps/worker/tasks/test_webhook_delivery_task.py` (no case id of its own; carries US-API05-013). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 slice L |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-013-BE-21 JobNamesService (service, extend)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/queues/services/job_names_service.py` (Extend) |
| Classes and methods | `JobNamesService` |
| What to do | 1. Add the job name `webhook_delivery` to `JobNamesService` with its plain-data schema {blue}(delivery id and tenant id; to confirm with EPIC-SEC-01){/blue}.<br>2. The schema holds no photo, template or secret. |
| Depends on | Reuse `JobNamesService` as built in EPIC-SEC-01; ST-API05-013-BE-16 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/queues/services/test_job_names_service.py` (no case id of its own; carries US-API05-013). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 slice L |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-013-BE-22 WebhookRouter (router, new)

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/apps/admin_api/routers/workspace/webhook_router.py` (New) |
| Classes and methods | `WebhookRouter`: `put_webhook`, `get_webhook`, `list_deliveries` |
| What to do | 1. `WebhookRouter` in `admin_api`: `put_webhook` (PUT `/admin/v1/webhook`), `get_webhook`, `list_deliveries` (GET `/admin/v1/webhook-deliveries`); paths are suggested (Annex D is silent).<br>2. Each handler is thin: Tenant Admin session guard, schema check, one service call, presenter.<br>3. The secret is never in a reply. |
| Depends on | ST-API05-013-BE-16 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/apps/admin_api/routers/workspace/test_webhook_router.py` (no case id of its own; carries US-API05-013). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 slice L |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-013-BE-23 WebhookSettingSchema (schema, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/webhook/webhook_setting_schema.py` (New) |
| Classes and methods | `WebhookSettingSchema`: `check_url` |
| What to do | 1. `WebhookSettingSchema`: `url`, `secret`, `enabled`; `check_url` refuses a value that is not text, too long or not an `https` address, naming the field.<br>2. The deeper address check is the policy's (`WebhookAddressPolicy.check`). |
| Depends on | ST-API05-013-BE-16 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/apps/admin_api/schemas/webhook/test_webhook_setting_schema.py` (no case id of its own; carries US-API05-013). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 slice L |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-013-BE-24 WebhookDeliverySchema (schema, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/webhook/webhook_delivery_schema.py` (New) |
| Classes and methods | `WebhookDeliverySchema` |
| What to do | 1. `WebhookDeliverySchema`: id, request id, event, status, attempts, next attempt, last HTTP status, last error code, created, finished.<br>2. No message body and no secret. |
| Depends on | ST-API05-013-BE-16 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/apps/admin_api/schemas/webhook/test_webhook_delivery_schema.py` (no case id of its own; carries US-API05-013). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 slice L |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-013-BE-25 WebhookPresenter (presenter, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/presenters/webhook_presenter.py` (New) |
| Classes and methods | `WebhookPresenter`: `present_setting`, `present_delivery` |
| What to do | 1. `WebhookPresenter.present_setting`: url and enabled, never the secret (a flag that a secret is set is allowed).<br>2. `present_delivery`: the fields of `WebhookDeliverySchema` only (allow-list). |
| Depends on | ST-API05-013-BE-16 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/apps/admin_api/presenters/test_webhook_presenter.py` (no case id of its own; carries US-API05-013). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 slice L |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-013-BE-26 WebhooksMigration (migration, new)

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/migrations/versions/0020_webhooks.py` (New); LLD says `backend/migrations/versions/<revision>_webhooks.py` |
| Classes and methods | `WebhooksMigration`: `upgrade`, `downgrade` |
| What to do | 1. Create `backend/migrations/versions/0020_webhooks.py` (number from DR-11) with tables `webhook_settings` and `webhook_deliveries`, their `tenant_id` columns, the index `(tenant_id, created_at desc)` and the row-level security policy.<br>2. `upgrade` creates them; `downgrade` drops them.<br>3. The migration is optional: it is applied only when ABC chooses the webhook (Q-009). |
| Depends on | ST-API05-013-BE-16 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/migrations/versions/test_<revision>_webhooks.py` (no case id of its own; carries US-API05-013). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 slice L |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the register rule DR-11 is applied; class under 250 lines, method under 30 |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-API05-013-BE-01 | - | supporting | `backend/structure.config.json` | 6.12 slice L |
| ST-API05-013-BE-02 | - | supporting | `backend/libs/webhooks/__init__.py` | 6.12 slice L |
| ST-API05-013-BE-03 | - | supporting | `backend/libs/webhooks/models/webhook_setting_model.py` | 6.12 slice L |
| ST-API05-013-BE-04 | - | supporting | `backend/libs/webhooks/models/webhook_delivery_model.py` | 6.12 slice L |
| ST-API05-013-BE-05 | - | supporting | `backend/libs/webhooks/repositories/webhook_setting/contract.py` | 6.12 slice L |
| ST-API05-013-BE-06 | - | supporting | `backend/libs/webhooks/repositories/webhook_setting/database.py` | 6.12 slice L |
| ST-API05-013-BE-07 | - | supporting | `backend/libs/webhooks/repositories/webhook_setting/__init__.py` | 6.12 slice L |
| ST-API05-013-BE-08 | - | supporting | `backend/libs/webhooks/repositories/webhook_delivery/contract.py` | 6.12 slice L |
| ST-API05-013-BE-09 | - | supporting | `backend/libs/webhooks/repositories/webhook_delivery/database.py` | 6.12 slice L |
| ST-API05-013-BE-10 | - | supporting | `backend/libs/webhooks/repositories/webhook_delivery/__init__.py` | 6.12 slice L |
| ST-API05-013-BE-11 | AC-SEC-API-05-15 | TC-API05-013-S01 | `backend/libs/webhooks/policies/webhook_address_policy.py` | 6.12 slice L |
| ST-API05-013-BE-12 | - | supporting | `backend/libs/webhooks/policies/webhook_retry_policy.py` | 6.12 slice L |
| ST-API05-013-BE-13 | AC-SEC-API-05-15 | TC-API05-013-S01 | `backend/libs/webhooks/services/webhook_signing_service.py` | 6.12 slice L |
| ST-API05-013-BE-14 | AC-SEC-API-05-15 | TC-API05-013-S01 | `backend/libs/common/services/secret_cipher_service.py` | 6.12 slice L |
| ST-API05-013-BE-15 | - | supporting | `backend/libs/webhooks/services/webhook_setting_service.py` | 6.12 slice L |
| ST-API05-013-BE-16 | AC-API-05-23, AC-SEC-API-05-15 | TC-API05-013-C12, TC-API05-013-C13, TC-API05-013-C14, TC-API05-013-J01, TC-API05-013-P01, TC-API05-013-S01 | `backend/libs/webhooks/services/webhook_dispatch_service.py` | 6.12 slice L |
| ST-API05-013-BE-17 | - | supporting | `backend/libs/webhooks/ports/webhook_sender_port.py` | 6.12 slice L |
| ST-API05-013-BE-18 | - | supporting | `backend/libs/webhooks/services/outside_call_sender_service.py` | 6.12 slice L |
| ST-API05-013-BE-19 | - | supporting | `backend/libs/webhooks/errors/webhook_address_rejected_exception.py` | 6.12 slice L |
| ST-API05-013-BE-20 | - | supporting | `backend/apps/worker/tasks/webhook_delivery_task.py` | 6.12 slice L |
| ST-API05-013-BE-21 | - | supporting | `backend/libs/queues/services/job_names_service.py` | 6.12 slice L |
| ST-API05-013-BE-22 | - | supporting | `backend/apps/admin_api/routers/workspace/webhook_router.py` | 6.12 slice L |
| ST-API05-013-BE-23 | - | supporting | `backend/apps/admin_api/schemas/webhook/webhook_setting_schema.py` | 6.12 slice L |
| ST-API05-013-BE-24 | - | supporting | `backend/apps/admin_api/schemas/webhook/webhook_delivery_schema.py` | 6.12 slice L |
| ST-API05-013-BE-25 | - | supporting | `backend/apps/admin_api/presenters/webhook_presenter.py` | 6.12 slice L |
| ST-API05-013-BE-26 | - | supporting | `backend/migrations/versions/<revision>_webhooks.py` | 6.12 slice L |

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
| 1 | ST-API05-013-BE-14: the register DR-10 differs from the LLD. LLD says: new here, suggested for the platform set. | Follow the register: `SecretCipherService` belongs to EPIC-SEC-01 and other epics list it as Reuse. | Decided (DR-10) |
| 2 | ST-API05-013-BE-26: the register DR-11 differs from the LLD. LLD says: `<revision>_webhooks.py`, revision id set when the file is created. | Follow the register: migration number 0020 `webhooks` (API-05, optional): `backend/migrations/versions/0020_webhooks.py`. | Decided (DR-11) |
| 3 | Webhook versus the baseline statement 'no callbacks' (LLD point 6) | {blue}If Q-009 chooses the webhook, switch the baseline controls on (A08, A10) and keep AC-SEC-API-05-15.{/blue} | Open: suggested answer applies |
| 4 | Who may create test keys or set the webhook (LLD point 15) | {blue}Tenant Admin only; Viewer and Platform Support none.{/blue} | Open: suggested answer applies |
| 5 | `libs/webhooks` as a new library in the domain layer (LLD point 18) | {blue}Yes; add it to `structure.config.json` (module M009; B14 says a new module area gets a new library).{/blue} | Open: suggested answer applies |
| 6 | A console page for the webhook address and delivery log (LLD point 19) | {blue}Not in the stories; add a story to EPIC-TEN-05 or EPIC-TEN-07 if ABC chooses the webhook.{/blue} | Open: suggested answer applies |
| 7 | Where `SecretCipherService` belongs (LLD point 20) | {blue}Add it to the platform set of EPIC-SEC-01 (key from settings, not from source); here it is listed as new.{/blue} | Open: suggested answer applies |
| 8 | LLD names no P or C file for the webhook cases (only the unit file `test_webhook_services.py` is reserved, by ST-API05-015-IN-07). | {blue}Suggested: P and C cases go in a new file `backend/tests/api/test_webhook_contract.py`, no sub-task id; add it to LLD v0.2.{/blue} | Open: suggested answer applies |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task id of the LLD; pseudo-code not yet written (pass 2) | Deepmindz |
