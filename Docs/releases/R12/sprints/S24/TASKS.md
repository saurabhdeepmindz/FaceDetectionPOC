# Tasks R12 / S24 - EPIC-SEC-01 security baseline: stories 005, 008, 010, 016

Version 0.2 - re-cut 6 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLD: `docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` v0.1 and the change list `LLD-CHANGE-LIST-R1-S01.md`. Status: **Built** (7 December 2026).

- [x] Task 1: Baseline: run every test of S01 to S23 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Result (7 Dec 2026): baseline 1596 passed, 1 skipped (S26), 3 xfailed (Vitest 88, Playwright 2), the closing run of S23; `test-results/regression/2026-12-07_baseline/`.
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: MfaService (P0)  [ST-SEC01-016-BE-04]
  - Result (7 Dec 2026): `MfaService` built (begin_enrolment, confirm_enrolment, verify); 22 tests, written first. TC-SEC01-016-S02: a right code works once; one 30-second step either side is accepted and two are not; an older step after a newer one was used is refused; the seed is stored only sealed (the user id is part of the seal, so a copied row fails for another account); an unconfirmed factor does not pass; anything that is not six digits is refused. Helper `tests/security/helpers/memory_mfa_repository.py`.
  - Story / criterion: US-SEC01-016 / AC-SEC01-016-02
  - Tests first: TC-SEC01-016-S02; Unit test beside the class: `backend/libs/accounts/services/test_mfa_service.py` (supporting, no TC id; carries US-SEC01-016 and the criterion).; `TC-SEC01-016-S02` (AC-SEC-PLT-42) in `backend/tests/security/test_sign_in_messages.
  - Files: `backend/libs/accounts/services/mfa_service.py` - New (class owned by EPIC-LGN-01, DR-05); `backend/libs/accounts/services/test_mfa_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/accounts/services/mfa_service.py`; `backend/libs/accounts/services/test_mfa_service.py`
  - Security: A07 AC-SEC-PLT-42
  - Depends on: ST-SEC01-016-BE-01 (SecretCipherService); ST-SEC01-016-BE-02 (MfaFactorRepository)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-42` passes, and `@owasp A07 AC-SEC-PLT-42` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: TestSignInMessages, TestMfa (P0)  [ST-SEC01-016-BE-07]
  - Result (7 Dec 2026): `test_mfa.py` (9 tests) and `test_sign_in_messages.py` (5 tests + 1 named skip) pass. TC-SEC01-016-S02: the named roles need a fresh code at every sign-in, an odd role value never skips it, the roles come from the setting, no text-message or recovery path exists, the seed is never stored or logged in the open. TC-SEC01-016-S01: the sixth try is 429 with a wait, sign-in and reset count apart, an unknown name is counted like a real one, a broken store refuses (503) instead of allowing guesses. Skipped by name: one message for unknown, wrong and locked (SignInService, S26).
  - Story / criterion: US-SEC01-016 / AC-SEC01-016-01, AC-SEC01-016-02
  - Tests first: TC-SEC01-016-S01, TC-SEC01-016-S02; This card holds the tests; write them first.; `TC-SEC01-016-S01` (AC-SEC-PLT-39): `test_rate_limit_on_sign_in_and_reset`; `TC-SEC01-016-S02` (AC-SEC-PLT-42): `test_second_proof_for_named_roles_every_time`; This is the test-pack ca
  - Files: `backend/tests/security/test_sign_in_messages.py` - New; `backend/tests/security/test_mfa.py` - New
  - Pseudo-code: `backend/tests/security/test_mfa.py`; `backend/tests/security/test_sign_in_messages.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-016-S01, TC-SEC01-016-S02; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: SessionStorageSpec (P0)  [ST-SEC01-016-FE-02]
  - Result (7 Dec 2026): `tests/e2e/session-storage.spec.ts` built (11 Playwright tests, no server needed): after sign-in and after the second-factor step the screen state holds four fields and no token (even when a faulty server put tokens in the answer); no source file touches localStorage, sessionStorage, indexedDB or the cookie string; seven failure causes (unknown, wrong, locked, too many, server down, network failure, odd answer) all show the one fixed message. Front-end lint and structure check clean.
  - Story / criterion: US-SEC01-016 / supporting card (no criterion of its own; serves the story)
  - Tests first: This card holds the tests; write them first.
  - Files: `frontend/tests/e2e/session-storage.spec.ts` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; no UX state of its own; the screen epic proves the states. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: ListQueryModel (P0)  [ST-SEC01-005-BE-02]
  - Result (7 Dec 2026): `ListQueryModel` built; 53 tests of `libs/common/models` pass (this class: 7). TC-SEC01-005-S02 (unit level): only listed sort and filter names pass (`-name` for descending); an unlisted sort, an unlisted filter and an unknown name are 400 with the field name and never the value; limit 1 to 200, default 50, refused not clipped; `effective_limit` holds it to the `max_page_size` setting; opaque plain cursor; a repeated name is refused. The route-level case `test_unlisted_sort_or_filter_refused` stays an expected failure until a list route exists (S25).
  - Story / criterion: US-SEC01-005 / AC-SEC01-005-02
  - Tests first: TC-SEC01-005-S02; Unit test beside the class: `backend/libs/common/models/test_list_query_model.py` (supporting, no TC id; carries US-SEC01-005 and the criterion).; `TC-SEC01-005-S02` (AC-SEC-PLT-16) in `backend/tests/security/test_input_validation
  - Files: `backend/libs/common/models/list_query_model.py` - New; `backend/libs/common/models/test_list_query_model.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/models/list_query_model.py`; `backend/libs/common/models/test_list_query_model.py`
  - Security: A03 AC-SEC-PLT-16
  - Depends on: ST-SEC01-011-BE-01 (RequestLimitService) - story 011
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-16` passes, and `@owasp A03 AC-SEC-PLT-16` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: ImagePayloadSchema (P0)  [ST-SEC01-008-BE-01]
  - Result (7 Dec 2026): `ImagePayloadSchema` built; 25 tests, written first: `image_base64` is strict text, plain base64 in groups of four, at most 12 MB of picture as text; `declared_name` is a safe file name (all the unsafe names of the upload test set are refused); other fields refused; the 16-million-character text is not scanned character by character.
  - Story / criterion: US-SEC01-008 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-008; the story's cases are closed in ST-SEC01-008-BE-04.
  - Files: `backend/apps/recognition_api/schemas/common/image_payload_schema.py` - New
  - Pseudo-code: `backend/apps/recognition_api/schemas/common/image_payload_schema.py`
  - Depends on: ST-SEC01-005-BE-01 (StrictRequestModel) - story 005
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 7: (door) (P0)  [ST-SEC01-008-BE-05]
  - Result (7 Dec 2026): `libs/ml_runtime/__init__.py` header completed, `@status` -> built; supporting test `libs/ml_runtime/test_ml_runtime_door.py` (3 tests): every name resolves; the image and model checks are exported; the too-large refusal is reached from `libs.common`.
  - Story / criterion: US-SEC01-008 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): an import check that every name in `__all__` resolves that carries US-SEC01-008; the story's cases are closed in ST-SEC01-008-BE-04.
  - Files: `backend/libs/ml_runtime/__init__.py` - Extend (exists in skeleton)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-008-BE-02 (ImageCheckService); ST-SEC01-008-BE-03 (PayloadTooLargeException); ST-SEC01-024-BE-04 (ModelIntegrityService) - story 024
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 8: IdempotencyDependency (P0)  [ST-SEC01-010-BE-04]
  - Result (7 Dec 2026): `IdempotencyDependency` built; 8 tests, written first: first call runs and a repeat returns the stored answer; the same key with another body or on another route is 409; another tenant runs on its own; a missing header is 400 when required; a badly formed key is 400; a failed first run frees the key. The hash covers method, route template and body. Imports `IdempotencyService` through the `libs.database` door (rule B17, found and fixed by the structure check).
  - Story / criterion: US-SEC01-010 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/recognition_api/dependencies/test_idempotency_dependency.py` (supporting, no TC id; carries US-SEC01-010 and the criterion).
  - Files: `backend/apps/recognition_api/dependencies/idempotency_dependency.py` - New; `backend/apps/recognition_api/dependencies/test_idempotency_dependency.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/recognition_api/dependencies/idempotency_dependency.py`; `backend/apps/recognition_api/dependencies/test_idempotency_dependency.py`
  - Depends on: ST-SEC01-010-BE-01 (IdempotencyService)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S24, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Result (7 Dec 2026): closing 1675 passed, 2 skipped (both owned by S26), 3 xfailed, 0 failed; Vitest 88; Playwright 13 (11 new); `test-results/regression/2026-12-07_closing/`, `test-results/summary.md`. After the release-gate fix the same run gives 1676 passed.
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.

- [x] Task 10: Release gate R12: regression of all earlier releases and of this release, save to `releases/R12/test-results/regression/<date>_release/`, write the result and go / no-go into `RELEASE.md` (P0)  [none]
  - Result (7 Dec 2026): release gate R12 done: 1676 passed, 2 skipped, 3 xfailed, 0 failed (R1 to R11 are inside the run); tests/security 314 passed. DEF-SEC-006 (S2) was fixed first so no S1 or S2 stays open; go (see `releases/R12/RELEASE.md`).
  - Acceptance: no open S1 or S2 defect; S-series cases pass; go / no-go written. A failure blocks the next release until fixed or accepted in writing by the owner.
