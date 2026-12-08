# Tasks R22 / S43 - EPIC-API: API01-004

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done** (7 December 2026).

- [x] Task 1: Baseline: run every test of S01 to S42 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Result (7 Dec 2026): baseline 2119 passed, 4 xfailed = the closing run of S42 (copied unchanged); `test-results/regression/2026-12-07_baseline/`.
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: MlFactory.image_decoder (P0)  [ST-API01-004-BE-03]
  - Result (7 Dec 2026): `MlFactory.image_decoder()` builds `OpenCvImageDecoderService` with the `max_image_side` setting; nothing loads until first use. 4 tests in `libs/ml_runtime/test_ml_factory.py`.
  - Story: US-API01-004 Integrator developer can trust that only a face template is kept, never the photo
  - Tests first: No case of its own; the cases of ST-API01-004-BE-12 cover it
  - Files: `backend/libs/ml_runtime/factory.py` (New)
  - Pseudo-code: `backend/libs/ml_runtime/factory.py`
  - Depends on: none
  - Acceptance: the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: ModelSettings (P0)  [ST-API01-004-BE-05]
  - Result (7 Dec 2026): `ModelSettings` (prefix FDAPI_MODEL_: `embedder_path`, `embedder_version`, `max_image_side` 64..4096); `MlFactory.face_embedder()` also built. A missing model fails closed (503) only when used.
  - Story: US-API01-004 Integrator developer can trust that only a face template is kept, never the photo
  - Tests first: No case of its own; the cases of ST-API01-004-BE-12 cover it
  - Files: `backend/config/models.py` (New)
  - Pseudo-code: `backend/config/models.py`
  - Depends on: none
  - Acceptance: the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: FaceTemplateModel (P0)  [ST-API01-004-BE-07]
  - Result (7 Dec 2026): `FaceTemplateModel` (+ `EmployeeModel`, built early as the table needs it): vector(512) with a JSON variant for SQLite, `version`, `is_current`, partial unique index so one face is current per person; no photo column (tested).
  - Story: US-API01-004 Integrator developer can trust that only a face template is kept, never the photo
  - Tests first: TC-API01-004-J02, TC-API01-004-P02 (written first in ST-API01-004-BE-12)
  - Files: `backend/libs/employees/models/face_template_model.py` (New)
  - Pseudo-code: `backend/libs/employees/models/face_template_model.py`
  - Depends on: none
  - Acceptance: the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: FaceTemplateRepository.retire_current (P0)  [ST-API01-004-BE-08]
  - Result (7 Dec 2026): `FaceTemplateRepository` contract (Protocol): `retire_current`, `add_current`; matches the `TemplateWriter` port the enrolment service already uses.
  - Story: US-API01-004 Integrator developer can trust that only a face template is kept, never the photo
  - Tests first: No case of its own; the cases of ST-API01-004-BE-12 cover it
  - Files: `backend/libs/employees/repositories/face_template/contract.py` (New)
  - Pseudo-code: `backend/libs/employees/repositories/face_template/contract.py`
  - Depends on: none
  - Acceptance: the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: DatabaseFaceTemplateRepository.retire_current (P0)  [ST-API01-004-BE-09]
  - Result (7 Dec 2026): `DatabaseFaceTemplateRepository`: retire switches the current row off and returns its version; add reads the tenant from the employee row, takes the next version, refuses a vector that is not 512 numbers before any statement. 8 unit tests with fake session.
  - Story: US-API01-004 Integrator developer can trust that only a face template is kept, never the photo
  - Tests first: TC-API01-004-J01, TC-API01-004-P01, TC-API01-004-J02, TC-API01-004-P02, TC-API01-004-S02 (written first in ST-API01-004-BE-12)
  - Files: `backend/libs/employees/repositories/face_template/database.py` (New)
  - Pseudo-code: `backend/libs/employees/repositories/face_template/database.py`
  - Security: A01 · AC-SEC-API-01-16 · Tenant filter in every query plus row-level security as the second lock; two-tenant tests prove a template of tenant B is never read or replaced
  - Depends on: ST-API01-004-BE-08
  - Acceptance: the security test `S02` of `AC-SEC-API-01-16` passes, and `@owasp A01 AC-SEC-API-01-16` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-11 value above is used, not the LLD value. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 7: __init__.py (P0)  [ST-API01-004-BE-10]
  - Result (7 Dec 2026): repository door exports the contract and the database class.
  - Story: US-API01-004 Integrator developer can trust that only a face template is kept, never the photo
  - Tests first: No case of its own; the cases of ST-API01-004-BE-12 cover it
  - Files: `backend/libs/employees/repositories/face_template/__init__.py` (New)
  - Pseudo-code: `backend/libs/employees/repositories/face_template/__init__.py`
  - Depends on: none
  - Acceptance: the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 8: upgrade (P0)  [ST-API01-004-BE-11]
  - Result (7 Dec 2026): migration `0011_biometrics.py` (down 0004; the stale `0004_biometrics.py` skeleton removed): employees + face_templates, HNSW cosine index (m 16, ef_construction 64), grants and row-level security on PostgreSQL. SQLite up/down/up test; PostgreSQL gate: up, down, up and 14 tests pass, including `TC-API02-004-S01` (tenant sees only its faces even without the filter), which replaces the old expected-failure row.
  - Story: US-API01-004 Integrator developer can trust that only a face template is kept, never the photo
  - Tests first: TC-API01-004-J01, TC-API01-004-P01 (written first in ST-API01-004-BE-12)
  - Files: `backend/migrations/versions/0011_biometrics.py` (New; versions folder holds .gitkeep today). Register wins: LLD says backend/migrations/versions/0004_biometrics.py
  - Pseudo-code: `backend/migrations/versions/0004_biometrics.py`
  - Depends on: none
  - Acceptance: the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-11 value above is used, not the LLD value. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S43, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Result (7 Dec 2026): closing 2135 passed, 3 expected xfail (two owner rows, list route), 0 failed; gates pass; `test-results/regression/2026-12-07_closing/`, `summary.md`.
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
