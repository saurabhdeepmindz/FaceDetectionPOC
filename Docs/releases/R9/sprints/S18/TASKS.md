# Tasks R9 / S18 - EPIC-SEC-01 security baseline: stories 010, 011, 012

Version 0.2 - re-cut 6 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLD: `docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` v0.1 and the change list `LLD-CHANGE-LIST-R1-S01.md`. Status: **Built** (6 December 2026).

- [x] Task 1: Baseline: run every test of S01 to S17 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Result (6 Dec 2026): baseline 991 passed, 2 xfailed (Vitest 58 passed), taken from the closing run of S17 because no code changed between the two; `test-results/regression/2026-12-06_baseline/`.
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: IdempotencyKeyModel, IdempotencyKeyRepository (P0)  [ST-SEC01-010-BE-02]
  - Result (6 Dec 2026): `IdempotencyKeyModel` (table `idempotency_keys`: unique tenant and key, request hash, stored result, 24-hour expiry) and the repository (contract, PostgreSQL version, door): `get`, `insert_if_absent` (ON CONFLICT DO NOTHING), `finish`, `purge_expired`, and `release` (frees an in-progress key after a failure, see change item 19). 7 unit tests, written first; statements checked, the SQL against PostgreSQL runs when migration 0002 exists (DEF-SEC-001).
  - Story / criterion: US-SEC01-010 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-010; the story's cases are closed in ST-SEC01-010-BE-06.
  - Files: `backend/libs/database/models/idempotency_key_model.py` - New; `backend/libs/database/repositories/idempotency_key/contract.py` - New; `backend/libs/database/repositories/idempotency_key/database.py` - New; `backend/libs/database/repositories/idempotency_key/__init__.py` - New
  - Pseudo-code: `backend/libs/database/models/idempotency_key_model.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: IdempotencyDependency (P0)  [ST-SEC01-010-BE-05]
  - Result (6 Dec 2026): Admin `IdempotencyDependency` built: changing methods need an `Idempotency-Key` of 8 to 255 safe characters (else INVALID_REQUEST, value not echoed); the service gets scope, key and a SHA-256 of method, path and body with length-prefixed parts; a CONFLICT of the service goes up unchanged. 14 unit tests, written first. The service itself (ST-SEC01-010-BE-01) belongs to a later sprint; the dependency takes it as an argument.
  - Story / criterion: US-SEC01-010 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/admin_api/dependencies/test_idempotency_dependency.py` (supporting, no TC id; carries US-SEC01-010 and the criterion).
  - Files: `backend/apps/admin_api/dependencies/idempotency_dependency.py` - New; `backend/apps/admin_api/dependencies/test_idempotency_dependency.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/admin_api/dependencies/idempotency_dependency.py`; `backend/apps/admin_api/dependencies/test_idempotency_dependency.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: BodySizeMiddleware (P0)  [ST-SEC01-011-BE-02]
  - Result (6 Dec 2026): `BodySizeMiddleware` (device API) built: a declared length above the cap is refused (413, standard error body) before the body is read; a bad length header gives 400; a body streamed without a length is counted and stopped at the cap. Cap = image setting as base64 plus 64 KiB. 12 unit tests, written first. It is not yet added to `create_app` (see change item 20).
  - Story / criterion: US-SEC01-011 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/recognition_api/middleware/test_body_size_middleware.py` (supporting, no TC id; carries US-SEC01-011 and the criterion).
  - Files: `backend/apps/recognition_api/middleware/body_size_middleware.py` - New; `backend/apps/recognition_api/middleware/test_body_size_middleware.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/recognition_api/middleware/body_size_middleware.py`; `backend/apps/recognition_api/middleware/test_body_size_middleware.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: AdminBodySizeMiddleware (P0)  [ST-SEC01-011-BE-03]
  - Result (6 Dec 2026): `AdminBodySizeMiddleware` built, same rule, own cap `max_request_megabytes` (50 MiB, bulk upload). 12 unit tests, written first. Not yet added to `create_app` (change item 20).
  - Story / criterion: US-SEC01-011 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/admin_api/middleware/test_admin_body_size_middleware.py` (supporting, no TC id; carries US-SEC01-011 and the criterion).
  - Files: `backend/apps/admin_api/middleware/admin_body_size_middleware.py` - New; `backend/apps/admin_api/middleware/test_admin_body_size_middleware.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/admin_api/middleware/admin_body_size_middleware.py`; `backend/apps/admin_api/middleware/test_admin_body_size_middleware.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: RateLimitDependency (P0)  [ST-SEC01-011-BE-06]
  - Result (6 Dec 2026): `RateLimitDependency` built: one bucket per key and tenant, limit from `rate_limit_per_minute` (600), sets `X-RateLimit-Limit` and `X-RateLimit-Remaining`; over the limit it raises `RateLimitedException` (RATE_LIMITED, 429) with `Retry-After`; no principal gives 401; a failing counter is not swallowed (fails closed). 8 unit tests, written first. To carry the headers on the refusal, `RateLimitedException` (file of ST-SEC01-011-BE-04) was built now with 6 tests, and both error presenters now keep the rate limit headers of a deliberate refusal (2 tests); the service `RateLimitService` stays with BE-04 (change item 21).
  - Story / criterion: US-SEC01-011 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/recognition_api/dependencies/test_rate_limit_dependency.py` (supporting, no TC id; carries US-SEC01-011 and the criterion).
  - Files: `backend/apps/recognition_api/dependencies/rate_limit_dependency.py` - New; `backend/apps/recognition_api/dependencies/test_rate_limit_dependency.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/recognition_api/dependencies/rate_limit_dependency.py`; `backend/apps/recognition_api/dependencies/test_rate_limit_dependency.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 7: JobQueuePort, JobNamesService (P0)  [ST-SEC01-012-BE-01]
  - Result (6 Dec 2026): `JobNamesService` (fixed registry; `json.loads` only; schema must forbid extra fields; repeated keys, NaN, depth above 20, size above 1 MiB and non-object JSON refused; the refusal never carries the payload) and `JobQueuePort` (`enqueue`, `dequeue`, `register`, `parse`) built; 16 unit tests. The security case TC-SEC01-012-S01 (AC-SEC-PLT-46) is built in `tests/security/test_job_payloads.py` (3 tests, 17 hostile samples, mutation checked: dropping strict validation made it fail) and passes; `@owasp A08 AC-SEC-PLT-46` is in the class blocks.
  - Story / criterion: US-SEC01-012 / AC-SEC01-012-01
  - Tests first: TC-SEC01-012-S01; Unit test beside the class: `backend/libs/queues/ports/test_job_queue_port.py` (supporting, no TC id; carries US-SEC01-012 and the criterion).; `TC-SEC01-012-S01` (AC-SEC-PLT-46) in `backend/tests/security/test_job_payloads.py` (c
  - Files: `backend/libs/queues/ports/job_queue_port.py` - New; `backend/libs/queues/services/job_names_service.py` - New; `backend/libs/queues/ports/test_job_queue_port.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/queues/ports/job_queue_port.py`; `backend/libs/queues/ports/test_job_queue_port.py`; `backend/libs/queues/services/job_names_service.py`
  - Security: A08 AC-SEC-PLT-46
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-46` passes, and `@owasp A08 AC-SEC-PLT-46` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 8: Regression and close of the sprint: re-run every test of S01 to S18, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Result (6 Dec 2026): closing 1071 passed, 2 xfailed, 0 failed (Vitest 58 passed); 80 new backend tests, none lost; `test-results/regression/2026-12-06_closing/`, `summary.md`.
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.

- [x] Task 9: Release gate R9: regression of all earlier releases and of this release, save to `releases/R9/test-results/regression/<date>_release/`, write the result and go / no-go into `RELEASE.md` (P0)  [none]
  - Result (6 Dec 2026): release gate R9: full regression 1071 passed, 2 xfailed, 0 failed; Vitest 58; see `RELEASE.md`; `releases/R9/test-results/regression/2026-12-06_release/`.
  - Acceptance: no open S1 or S2 defect; S-series cases pass; go / no-go written. A failure blocks the next release until fixed or accepted in writing by the owner.
