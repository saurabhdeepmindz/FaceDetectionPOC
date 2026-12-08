# Tasks R18 / S35 - EPIC-API: API03-005, API03-006

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done (7 Dec 2026)**; `/dev` takes the first open task.

- [ ] Task 1: Baseline: run every test of S01 to S34 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: Infrared hook service (P0)  [ST-API03-005-BE-02]
  - Story: US-API03-005 Integrator developer can add an infrared image where the device has one
  - Tests first: `TC-API03-005-J01`, `TC-API03-005-P01`, `TC-API03-005-J02`, `TC-API03-005-P02`, `TC-API03-005-J03`, `TC-API03-005-P03` (AC-US-API03-005-01, AC-US-API03-005-02, AC-US-API03-005-03). Written in the files named by the test-pack card `ST-API03-005-BE-04` (see sect
  - Files: `backend/libs/liveness/services/infrared_hook_service.py` (New)
  - Pseudo-code: `backend/libs/liveness/services/infrared_hook_service.py`
  - Depends on: ST-API03-005-BE-01; ST-API03-005-BE-05; ST-API03-003-BE-03; ST-API03-001-BE-02
  - Acceptance: the cases TC-API03-005-J01, TC-API03-005-P01, TC-API03-005-J02, TC-API03-005-P02, TC-API03-005-J03, TC-API03-005-P03 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - InfraredHookService: check and combine; a failed infrared image overrides a pass, never the reverse

- [x] Task 3: InvalidChallengeException (P0)  [ST-API03-006-BE-01]
  - Story: US-API03-006 Integrator developer asks for a single-use challenge before a capture
  - Tests first: `TC-API03-006-J01`, `TC-API03-006-P01`, `TC-API03-006-S01` (AC-US-API03-006-01, AC-US-API03-006-02). Written in the files named by the test-pack card `ST-API03-006-BE-04` (see section 2)
  - Files: `backend/libs/liveness/errors/invalid_challenge_exception.py` (New)
  - Pseudo-code: `backend/libs/liveness/errors/invalid_challenge_exception.py`
  - Depends on: none
  - Acceptance: the cases TC-API03-006-J01, TC-API03-006-P01, TC-API03-006-S01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - InvalidChallengeException 422 INVALID_OR_REPLAYED_CHALLENGE, one text for every refused case

- [x] Task 4: Challenge store port (P0)  [ST-API03-006-BE-05]
  - Story: US-API03-006 Integrator developer asks for a single-use challenge before a capture
  - Tests first: `TC-API03-006-J01`, `TC-API03-006-P01` (AC-US-API03-006-01). A shape test with an in-memory fake used by the service tests. Supporting test.
  - Files: `backend/libs/liveness/ports/challenge_store_port.py` (New)
  - Pseudo-code: `backend/libs/liveness/ports/challenge_store_port.py`
  - Depends on: none
  - Acceptance: the cases TC-API03-006-J01, TC-API03-006-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - ChallengeStorePort (put, atomic take) + memory store for tests

- [x] Task 5: ChallengeService: issue and consume (P0)  [ST-API03-006-BE-04]
  - Story: US-API03-006 Integrator developer asks for a single-use challenge before a capture
  - Tests first: Write first, from the criteria, as failing placeholders: `TC-API03-006-C02`, `TC-API03-006-J01`, `TC-API03-006-P01`, `TC-API03-006-S01`, `TC-API03-006-S02`. Files: J cases in `backend/libs/liveness/services/test_challenge_service.py` (Suggested file: the LLD r
  - Files: `backend/libs/liveness/services/challenge_service.py` (New)
  - Pseudo-code: `backend/libs/liveness/services/challenge_service.py`
  - Security: A01 · AC-SEC-API-03-14 · A challenge works only for the tenant that asked for it
  - Depends on: ST-API03-006-BE-01; ST-API03-006-BE-05
  - Acceptance: every test case of the story is real and passes, and the results are saved under `test-results/` (security cases under `test-results/security/`); the security test S01 of AC-SEC-API-03-14 passes, and `@owasp A01 AC-SEC-API-03-14` is in the class block of the pseudo-code; pseudo-code copied from the  Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - ChallengeService: issue, consume, accepts; other tenant burns the challenge; 8-thread race has one winner

- [x] Task 6: Challenge reply schema (P0)  [ST-API03-006-BE-03]
  - Story: US-API03-006 Integrator developer asks for a single-use challenge before a capture
  - Tests first: `TC-API03-006-J01`, `TC-API03-006-P01` (AC-US-API03-006-01). Written in the files named by the test-pack card `ST-API03-006-BE-04` (see section 2)
  - Files: `backend/apps/recognition_api/schemas/liveness/challenge_response_schema.py` (New)
  - Pseudo-code: `backend/apps/recognition_api/schemas/liveness/challenge_response_schema.py`
  - Depends on: ST-API03-006-BE-04
  - Acceptance: the cases TC-API03-006-J01, TC-API03-006-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - ChallengeResponse schema

- [x] Task 7: Challenge route POST /v1/sessions/challenge (P0)  [ST-API03-006-BE-02]
  - Story: US-API03-006 Integrator developer asks for a single-use challenge before a capture
  - Tests first: `TC-API03-006-J01`, `TC-API03-006-P01` (AC-US-API03-006-01). Written in the files named by the test-pack card `ST-API03-006-BE-04` (see section 2)
  - Files: `backend/apps/recognition_api/routers/liveness/challenge_router.py` (New - folder routers/liveness exists)
  - Pseudo-code: `backend/apps/recognition_api/routers/liveness/challenge_router.py`
  - Depends on: ST-API03-006-BE-03; ST-API03-006-BE-04; ST-API03-006-BE-07; ST-API03-006-BE-08
  - Acceptance: the cases TC-API03-006-J01, TC-API03-006-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - POST /v1/sessions/challenge (guard challenge_guard, service on app.state.challenges, 503 when missing)

- [x] Task 8: Regression and close of the sprint: re-run every test of S01 to S35, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
  - Completed: 2026-12-07 - regression 1976 passed, 4 xfailed, 0 failed; gates pass
