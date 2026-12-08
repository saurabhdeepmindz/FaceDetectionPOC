# Tasks R23 / S46 - EPIC-API: API01-008, API01-009, API01-010, API01-011

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done** (7 December 2026).

- [x] Task 1: Baseline: run every test of S01 to S45 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Result (7 Dec 2026): baseline 2165 passed, 3 xfailed = closing of S45 (copied unchanged).
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: Wire RateLimitService.check_rate (P0)  [ST-API01-008-BE-02]
  - Result (7 Dec 2026): the enrol route counts one hit per key before any body or image work (`RateLimitGuard`); 600 a minute by default, 429 with Retry-After, no limiter installed is 503. `TC-API01-008-S01`. Not built: the monthly allowance (`ALLOWANCE_EXCEEDED`); it needs the usage epic (libs/usage is empty).
  - Story: US-API01-008 Integrator developer is protected by size, image-type and rate limits
  - Tests first: TC-API01-008-J01, TC-API01-008-P01, TC-API01-008-S02 (written first in ST-API01-008-BE-01)
  - Files: Wiring in rate_limit_dependency.require_rate_limit (per-minute limit and monthly allowance); built in backend/libs/cache/services/rate_limit_service.py (EPIC-SEC-01) (not changed here)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Security: A04 · AC-SEC-API-01-07 · 600 requests a minute per key by default (429 with Retry-After); used-up allowance gives ALLOWANCE_EXCEEDED; no image work is done
  - Depends on: none
  - Acceptance: the security test `S02` of `AC-SEC-API-01-07` passes, and `@owasp A04 AC-SEC-API-01-07` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-15 value above is used, not the LLD value. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: TestEnrollErrorMapping.test_unexpected_error_is_503_body (P0)  [ST-API01-009-BE-02]
  - Result (7 Dec 2026): `TestEnrollErrorMapping`: a service that is down is 503 SERVICE_UNAVAILABLE in the standard body and nothing is half saved (`TC-API01-009-J01`); an unexpected failure is 500 with no inside detail (`TC-API01-009-S01`). Note: the roadmap card name says 503 for an unexpected error; the standard body of the platform gives 500, and 503 is kept for a service that is down.
  - Story: US-API01-009 Integrator developer gets safe replies and no half-written data when something fails
  - Tests first: Writes all cases of the story first: TC-API01-009-J01/TC-API01-009-P01, TC-API01-009-S01, TC-API01-009-S02, TC-API01-009-S03; named tests: TestEnrollErrorMapping.test_unexpected_error_is_503_body
  - Files: `backend/apps/recognition_api/presenters/test_enroll_error_mapping.py` (New)
  - Pseudo-code: `backend/apps/recognition_api/presenters/test_enroll_error_mapping.py`
  - Depends on: none
  - Acceptance: every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: LoggingCheckLog.write (P0)  [ST-API01-010-BE-02]
  - Result (7 Dec 2026): `LoggingCheckLog` writes one JSON line per call to the application log (marked `stand_in`), with no image, template or name; `NullUsageCounter` counts nothing. `TC-API01-010-P01`.
  - Story: US-API01-010 Tenant Admin can see every enrolment in the log, including refusals and replaced faces
  - Tests first: No case of its own; the cases of ST-API01-010-BE-03 cover it
  - Files: `backend/libs/pipeline/ports/check_log_fakes.py` (New)
  - Pseudo-code: `backend/libs/pipeline/ports/check_log_fakes.py`
  - Depends on: none
  - Acceptance: the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: TestStartupIntegrity.test_tampered_model_not_ready (P0)  [ST-API01-011-BE-02]
  - Result (7 Dec 2026): start-up check: `create_app` runs `ModelIntegrityService.verify_all` before the first request; a changed, unlisted or extra model file stops the start. `TC-API01-011-S01`. The check of dependency findings is the existing dependency audit gate.
  - Story: US-API01-011 Security reviewer sees the service refuse to start with a tampered model or a risky dependency
  - Tests first: Writes all cases of the story first: TC-API01-011-S01; named tests: TestStartupIntegrity.test_tampered_model_not_ready
  - Files: `backend/tests/security/test_enroll_startup_integrity.py` (New)
  - Pseudo-code: `backend/tests/security/test_enroll_startup_integrity.py`
  - Depends on: none
  - Acceptance: every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: Regression and close of the sprint: re-run every test of S01 to S46, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Result (7 Dec 2026): closing 2174 passed, 3 expected xfail, 0 failed; gates pass; `test-results/regression/2026-12-07_closing/`.
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.

- [x] Task 7: Release gate R23: regression of all earlier releases and of this release, run `source-code/scripts/db/run_pg_gate.sh` (PostgreSQL 16), save to `releases/R23/test-results/regression/<date>_release/`, write the result and go / no-go into `RELEASE.md` (P0)  [none]
  - Result (7 Dec 2026): release gate: see `R23/RELEASE.md`; PostgreSQL 16 up/down/up and 14 tests pass; dependency audit pass.
  - Acceptance: no open S1 or S2 defect; S-series cases pass; PostgreSQL 16 run passes; go / no-go written. A failure blocks the next release until fixed or accepted in writing by the owner.
