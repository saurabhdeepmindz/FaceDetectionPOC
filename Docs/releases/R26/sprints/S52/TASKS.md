# Tasks R26 / S52 - EPIC-API: API02-010, API02-011, API02-012, API02-014, API02-015

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Planned**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S51 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: Wire ImageCheckService.check_image (P0)  [ST-API02-010-BE-04]
  - Story: US-API02-010 Integrator developer gets clean validation of every field and image
  - Tests first: TC-API02-010-S02 (written first in ST-API02-010-BE-03)
  - Files: Wiring in OpenCvImageDecoderService.decode (EPIC-API-01); built in backend/libs/ml_runtime/ (EPIC-SEC-01, Image check) (not changed here)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Security: A03 · AC-SEC-API-02-05 · An image is accepted only by content (JPEG, PNG, WebP), within 12 MB and undamaged; INVALID_IMAGE otherwise
  - Depends on: none
  - Acceptance: the security test `S02` of `AC-SEC-API-02-05` passes, and `@owasp A03 AC-SEC-API-02-05` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: Wire PhotoInput.check_photos (P0)  [ST-API02-010-BE-05]
  - Story: US-API02-010 Integrator developer gets clean validation of every field and image
  - Tests first: TC-API02-010-S03 (written first in ST-API02-010-BE-03)
  - Files: Wiring in VerifyRequest and IdentifyRequest extend PhotoInput; built in backend/apps/recognition_api/schemas/common/photo_input_schema.py (EPIC-API-01) (not changed here)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Security: A10 · AC-SEC-API-02-06 · A web address where an image is expected is refused INVALID_IMAGE; the server never fetches an image address
  - Depends on: none
  - Acceptance: the security test `S03` of `AC-SEC-API-02-06` passes, and `@owasp A10 AC-SEC-API-02-06` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: Wire RateLimitService.check_rate (P0)  [ST-API02-011-BE-01]
  - Story: US-API02-011 Integrator developer is limited by a per-minute rate and a monthly allowance
  - Tests first: Writes all cases of the story first: TC-API02-011-S01
  - Files: Wiring in rate_limit_dependency.require_rate_limit on both routers; built in backend/libs/cache/services/rate_limit_service.py (EPIC-SEC-01) (not changed here); also New (Suggested, the LLD names no test file for this story): `backend/tests/security/test_recognition_rate_limit.py`
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Security: A04 · AC-SEC-API-02-07 · 600 requests a minute per key by default (429 with Retry-After); used-up allowance gives ALLOWANCE_EXCEEDED; no image work is done
  - Depends on: none
  - Acceptance: the security test `S01` of `AC-SEC-API-02-07` passes, and `@owasp A04 AC-SEC-API-02-07` is in the class block of the pseudo-code; every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/se Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: Wire api_key_dependency.require_api_key (P0)  [ST-API02-012-BE-03]
  - Story: US-API02-012 Integrator developer gets safe replies, secure transport and failures that never allow a check
  - Tests first: TC-API02-012-S03 (written first in ST-API02-012-BE-01)
  - Files: Wiring in both routers (an error inside a security check refuses; it never allows); built in backend/apps/recognition_api/dependencies/ (EPIC-SEC-01) (not changed here)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Security: A05 · AC-SEC-API-02-11 · An error inside the key, scope or cache check refuses or answers 503; it never allows the check
  - Depends on: none
  - Acceptance: the security test `S03` of `AC-SEC-API-02-11` passes, and `@owasp A05 AC-SEC-API-02-11` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: Wire PipelineGates.dependency_audit (P0)  [ST-API02-014-BE-03]
  - Story: US-API02-014 Security reviewer sees the service refuse to start with a tampered model or a risky dependency
  - Tests first: TC-API02-014-S01 (written first in ST-API02-014-BE-02)
  - Files: Wiring in the build; built in build pipeline gate of make check (EPIC-SEC-01; name suggested) (not changed here)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Security: A06 · AC-SEC-API-02-13 · The build stops on a critical or high dependency finding that has a fix
  - Depends on: none
  - Acceptance: the security test `S01` of `AC-SEC-API-02-13` passes, and `@owasp A06 AC-SEC-API-02-13` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 7: TestVerifyIdentifyApi (P0)  [ST-API02-015-IN-01]
  - Story: US-API02-015 Terminal operator gets the result at the gate and ABC's attendance stays in ABC's system
  - Tests first: Writes all cases of the story first: TC-API02-015-P01/TC-API02-015-E01, TC-API02-015-P02/TC-API02-015-E02; named tests: TestVerifyIdentifyApi (both routes, tiers, refusals, same-call decision)
  - Files: `backend/tests/api/test_verify_identify.py` (New)
  - Pseudo-code: `backend/tests/api/test_verify_identify.py`
  - Depends on: none
  - Acceptance: every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 8: Regression and close of the sprint: re-run every test of S01 to S52, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.

- [x] Task 9: Release gate R26: regression of all earlier releases and of this release, run `source-code/scripts/db/run_pg_gate.sh` (PostgreSQL 16), save to `releases/R26/test-results/regression/<date>_release/`, write the result and go / no-go into `RELEASE.md` (P0)  [none]
  - Acceptance: no open S1 or S2 defect; S-series cases pass; PostgreSQL 16 run passes; go / no-go written. A failure blocks the next release until fixed or accepted in writing by the owner.
