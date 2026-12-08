# Tasks R11 / S22 - EPIC-SEC-01 security baseline: stories 009, 010, 011, 012

Version 0.2 - re-cut 6 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLD: `docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` v0.1 and the change list `LLD-CHANGE-LIST-R1-S01.md`. Status: **Built** (7 December 2026).

- [x] Task 1: Baseline: run every test of S01 to S21 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Result (7 Dec 2026): baseline 1367 passed, 3 xfailed (Vitest 88, Playwright 2), the closing run of S21; `test-results/regression/2026-12-07_baseline/`.
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: (migration) (P0)  [ST-SEC01-009-BE-06]
  - Result (7 Dec 2026): Migration `0000_tenants_base.py` built: table `tenants` (id, name, status, created_at) with a database check on the three statuses (active, suspended, offboarded) and an index on status; revision `0000`, no parent. Upgrade, downgrade, upgrade passes on an empty database (SQLite); a status outside the three is refused by the database. 11 tests, written first. The same chain on PostgreSQL 16 still needs the container (DEF-SEC-001/002).
  - Story / criterion: US-SEC01-009 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): an upgrade, downgrade, upgrade check on an empty database that carries US-SEC01-009; the story's cases are closed in ST-SEC01-009-BE-05.
  - Files: `backend/migrations/versions/0000_tenants_base.py` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-002-BE-09 (Alembic set-up) - story 002
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: IdempotencyService (P0)  [ST-SEC01-010-BE-01]
  - Result (7 Dec 2026): `IdempotencyService` built (`begin`, `complete`, `fail`, `purge`): the first request claims the key and runs; a repeat with the same body gets the stored first result; another body or a request still running is a 409; a failed run frees the key; keys are per tenant (platform actions in a fixed platform namespace) and expire after 24 hours; a row that vanishes between the two calls is taken again. `InMemoryIdempotencyRepository` added for tests. 28 unit tests, written first. `TC-SEC01-010-S01` passes (Task 4).
  - Story / criterion: US-SEC01-010 / AC-SEC01-010-01
  - Tests first: TC-SEC01-010-S01; Unit test beside the class: `backend/libs/database/services/test_idempotency_service.py` (supporting, no TC id; carries US-SEC01-010 and the criterion).; `TC-SEC01-010-S01` (AC-SEC-PLT-20) in `backend/tests/security/test_idempoten
  - Files: `backend/libs/database/services/idempotency_service.py` - New; `backend/libs/database/services/test_idempotency_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/database/services/idempotency_service.py`; `backend/libs/database/services/test_idempotency_service.py`
  - Security: A04 AC-SEC-PLT-20
  - Depends on: ST-SEC01-009-BE-04 (ConflictException) - story 009; ST-SEC01-010-BE-02 (IdempotencyKeyRepository)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-20` passes, and `@owasp A04 AC-SEC-PLT-20` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: MultiStepActionRegister, TestIdempotency, TestRollback (P0)  [ST-SEC01-010-BE-06]
  - Result (7 Dec 2026): `MultiStepActionRegister` (add, actions, default with framework self-check actions of 2, 3 and 5 writes), `TestIdempotency` and `TestRollback`. `TC-SEC01-010-S01`: the same create request sent 6 times runs once, ten at the same time run once, another body is a 409, a failed first run frees the key, a missing or bad key is a 400, tenants do not meet, a key works again after 24 hours. `TC-SEC01-010-S02`: every registered action is run with no failure and then with a failure forced at every step: nothing stays committed, one rollback, the standard error without the inner text; the real `UnlockAccountCommand` on the real unit of work writes no audit entry when its write fails. Epics add their own actions (offboarding, bulk enrolment, deletion) to the register.
  - Story / criterion: US-SEC01-010 / AC-SEC01-010-01, AC-SEC01-010-02
  - Tests first: TC-SEC01-010-S01, TC-SEC01-010-S02; This card holds the tests; write them first.; `TC-SEC01-010-S01` (AC-SEC-PLT-20): `test_second_request_has_no_second_effect`; `TC-SEC01-010-S02` (AC-SEC-PLT-24): `test_forced_failure_at_each_step_undoes_all`; This is the test-pack
  - Files: `backend/tests/security/multi_step_actions_register.py` - New; `backend/tests/security/test_idempotency.py` - New; `backend/tests/security/test_rollback.py` - New
  - Pseudo-code: `backend/tests/security/multi_step_actions_register.py`; `backend/tests/security/test_idempotency.py`; `backend/tests/security/test_rollback.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-010-S01, TC-SEC01-010-S02; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: RequestLimitService (P0)  [ST-SEC01-011-BE-01]
  - Result (7 Dec 2026): `RequestLimitService` built: `check_content_length` (413 over the cap, 400 for a header that is not a plain number), `counting_stream` and `acounting_stream` (stop at the cap, the rest is never read), `cap_decompressed` (gzip or zlib; a 50 MB bomb of about 50 KB is stopped at the cap; damaged data is a 400), `cap_page_size` (held to the new setting `max_page_size`, 100; in `.env.example`). 28 unit tests, written first.
  - Story / criterion: US-SEC01-011 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/common/services/test_request_limit_service.py` (supporting, no TC id; carries US-SEC01-011 and the criterion).; `TC-SEC01-008-S01` (AC-SEC-PLT-15, story of the criterion owner) runs in the
  - Files: `backend/libs/common/services/request_limit_service.py` - New; `backend/libs/common/services/test_request_limit_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/services/request_limit_service.py`; `backend/libs/common/services/test_request_limit_service.py`
  - Security: A04 AC-SEC-PLT-15
  - Depends on: ST-SEC01-008-BE-03 (PayloadTooLargeException) - story 008
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-15` passes, and `@owasp A04 AC-SEC-PLT-15` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: RateLimitService, RateLimitedException (P0)  [ST-SEC01-011-BE-04]
  - Result (7 Dec 2026): `RateLimitService` built (`hit`, `enforce`): one atomic counter per bucket and window through the new `CacheStorePort.incr`; the answer says allowed, remaining and the seconds to wait; `enforce` raises `RateLimitedException` (429, Retry-After, limit headers); with the store down a key limit counts in this process (bounded to 10,000 buckets, refuses when full) and a sign-in limit refuses with 503. `RateLimitedException` was built in S18. 22 unit tests, written first (change item 37).
  - Story / criterion: US-SEC01-011 / AC-SEC01-011-01
  - Tests first: TC-SEC01-011-S01; Unit test beside the class: `backend/libs/cache/services/test_rate_limit_service.py` (supporting, no TC id; carries US-SEC01-011 and the criterion).; `TC-SEC01-011-S01` (AC-SEC-PLT-21) in `backend/tests/security/test_limits.py` (c
  - Files: `backend/libs/cache/services/rate_limit_service.py` - New; `backend/libs/cache/errors/rate_limited_exception.py` - New; `backend/libs/cache/services/test_rate_limit_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/cache/errors/rate_limited_exception.py`; `backend/libs/cache/services/rate_limit_service.py`; `backend/libs/cache/services/test_rate_limit_service.py`
  - Security: A04 AC-SEC-PLT-21
  - Depends on: ST-SEC01-011-BE-06 (RateLimitDependency); ST-SEC01-020-BE-01 (SecuritySettings) - story 020
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-21` passes, and `@owasp A04 AC-SEC-PLT-21` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 7: TestLimits (P0)  [ST-SEC01-011-BE-07]
  - Result (7 Dec 2026): `TestLimits`: `TC-SEC01-011-S01` passes on both apps: a body one byte over the cap is a 413 in the standard error body whether declared or sent in pieces and the route does not run, a body at the cap is served; a page size over the cap is held to 100 and zero, negative or text is a 400; with a limit of 3 the fourth request of a key is a 429 with Retry-After and the limit headers, another key is not affected, the key works after the window, and with the store down the limit still holds; the sign-in limit refuses with 503 when the store is down. The real list routes use the same service when they are built (S24, S25).
  - Story / criterion: US-SEC01-011 / AC-SEC01-011-01
  - Tests first: TC-SEC01-011-S01; This card holds the tests; write them first.; `TC-SEC01-011-S01` (AC-SEC-PLT-21): `test_oversize_body_413`, `test_page_size_capped`, `test_rate_limit_429_with_retry_after`; This is the test-pack card of the story: it closes the st
  - Files: `backend/tests/security/test_limits.py` - New
  - Pseudo-code: `backend/tests/security/test_limits.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-011-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 8: TestJobPayloads (P0)  [ST-SEC01-012-BE-02]
  - Result (7 Dec 2026): `TestJobPayloads` was built in S18 (`TC-SEC01-012-S01`); no change was needed. Run again in this sprint: 3 passed; the whole of `tests/security` passes.
  - Story / criterion: US-SEC01-012 / AC-SEC01-012-01
  - Tests first: TC-SEC01-012-S01; This card holds the tests; write them first.; `TC-SEC01-012-S01` (AC-SEC-PLT-46): `test_crafted_payload_refused`; This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started
  - Files: `backend/tests/security/test_job_payloads.py` - New
  - Pseudo-code: `backend/tests/security/test_job_payloads.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-012-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S22, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Result (7 Dec 2026): closing 1483 passed, 3 expected xfail, 0 failed; Vitest 88 passed, Playwright 2 passed; 116 new back-end tests, none lost; `test-results/regression/2026-12-07_closing/`, `summary.md`.
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.

- [x] Task 10: Release gate R11: regression of all earlier releases and of this release, save to `releases/R11/test-results/regression/<date>_release/`, write the result and go / no-go into `RELEASE.md` (P0)  [none]
  - Result (7 Dec 2026): release gate R11 run: 1483 passed, 3 expected xfail, 0 failed (R1 to R11); Vitest 88; Playwright 2; `releases/R11/test-results/regression/2026-12-07_release/`; go / no-go written into `RELEASE.md`.
  - Acceptance: no open S1 or S2 defect; S-series cases pass; go / no-go written. A failure blocks the next release until fixed or accepted in writing by the owner.
