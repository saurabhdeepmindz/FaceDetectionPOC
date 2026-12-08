# Tasks R10 / S20 - EPIC-SEC-01 security baseline: stories 005, 016

Version 0.2 - re-cut 6 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLD: `docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` v0.1 and the change list `LLD-CHANGE-LIST-R1-S01.md`. Status: **Built** (6 December 2026).

- [x] Task 1: Baseline: run every test of S01 to S19 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Result (6 Dec 2026): baseline 1118 passed, 2 xfailed (Vitest 66), the closing run of S19; `test-results/regression/2026-12-06_baseline/`.
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: SecretCipherService (P0)  [ST-SEC01-016-BE-01]
  - Result (6 Dec 2026): `SecretCipherService` built: AES-256-GCM with a random nonce per call, blob `v1.<base64>`, optional context (for example the user id) checked on decrypt; any damaged, foreign or moved blob gives one error `cannot decrypt`; a missing or wrong-size key stops start-up without echoing the key. 20 unit tests, written first. New dependency `cryptography` (change item 27).
  - Story / criterion: US-SEC01-016 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/common/services/test_secret_cipher_service.py` (supporting, no TC id; carries US-SEC01-016 and the criterion).
  - Files: `backend/libs/common/services/secret_cipher_service.py` - New; `backend/libs/common/services/test_secret_cipher_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/services/secret_cipher_service.py`; `backend/libs/common/services/test_secret_cipher_service.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: MfaFactorModel, MfaFactorRepository (P0)  [ST-SEC01-016-BE-02]
  - Result (6 Dec 2026): `MfaFactorModel` (table `mfa_factors`, seed only as `secret_encrypted`, one factor per user) and repository (`get`, `save`, `confirm`, `mark_used`): `mark_used` is one atomic UPDATE that only moves the step forward, so a code works once. 7 unit tests, written first. SQL against PostgreSQL runs when migration 0002 exists (DEF-SEC-001).
  - Story / criterion: US-SEC01-016 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-016; the story's cases are closed in ST-SEC01-016-BE-07.
  - Files: `backend/libs/accounts/models/mfa_factor_model.py` - New (class owned by EPIC-LGN-01, DR-05); `backend/libs/accounts/repositories/mfa_factor/contract.py` - New (class owned by EPIC-LGN-01, DR-05); `backend/libs/accounts/repositories/mfa_factor/database.py` - New (class owned by EPIC-LGN-01, DR-05); `backend/libs/accounts/repositories/mfa_factor/__init__.py` - New (class owned by EPIC-LGN-01, DR-05)
  - Pseudo-code: `backend/libs/accounts/models/mfa_factor_model.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: MfaRequirementPolicy (P0)  [ST-SEC01-016-BE-03]
  - Result (6 Dec 2026): `MfaRequirementPolicy.is_required(role)` built: true for 10001 and 20001 by default (AC-SEC01-016-02); the list is the setting `mfa_required_roles` (open point B-10, in `.env.example`); an unclear role is treated as required. 14 unit tests, written first.
  - Story / criterion: US-SEC01-016 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/accounts/policies/test_mfa_requirement_policy.py` (supporting, no TC id; carries US-SEC01-016 and the criterion).
  - Files: `backend/libs/accounts/policies/mfa_requirement_policy.py` - New; `backend/libs/accounts/policies/test_mfa_requirement_policy.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/accounts/policies/mfa_requirement_policy.py`; `backend/libs/accounts/policies/test_mfa_requirement_policy.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: ChallengeCacheService (P0)  [ST-SEC01-016-BE-05]
  - Result (6 Dec 2026): `ChallengeCacheService` built: `put` (time limit held to 1..300 s, id format checked) and `take` (read and delete in one store call; `CacheStorePort.take` added, change item 28); a store failure is raised, never a pass. 16 unit tests, written first.
  - Story / criterion: US-SEC01-016 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/cache/services/test_challenge_cache_service.py` (supporting, no TC id; carries US-SEC01-016 and the criterion).
  - Files: `backend/libs/cache/services/challenge_cache_service.py` - New; `backend/libs/cache/services/test_challenge_cache_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/cache/services/challenge_cache_service.py`; `backend/libs/cache/services/test_challenge_cache_service.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: AuthService (P0)  [ST-SEC01-016-FE-01]
  - Result (6 Dec 2026): `AuthService` (front end) built over an injected request function: `signIn`, `verifyMfa`, `signOut`, `refresh`; every failure shows the one message `SIGN_IN_FAILED` (or `MFA_FAILED` for the code); sign-out clears the state even when the server is down; with `signInSchema`, `signInMessages` and `sessionStore` (only user, role, tenant, expiry; frozen; a token in the input is dropped). 22 unit tests, written first.
  - Story / criterion: US-SEC01-016 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a Vitest unit test beside the file that carries US-SEC01-016; the story's cases are closed in ST-SEC01-016-BE-07.
  - Files: `frontend/src/features/auth/services/auth.service.ts` - New; `frontend/src/features/auth/schemas/signInSchema.ts` - New; `frontend/src/features/auth/constants/signInMessages.ts` - New; `frontend/src/store/sessionStore.ts` - New
  - Pseudo-code: `frontend/src/features/auth/constants/signInMessages.ts`; `frontend/src/features/auth/schemas/signInSchema.ts`; `frontend/src/features/auth/services/auth.service.ts`; `frontend/src/store/sessionStore.ts`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; no UX state of its own; the screen epic proves the states. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 7: StrictRequestModel (P0)  [ST-SEC01-005-BE-01]
  - Result (6 Dec 2026): `StrictRequestModel` built: `extra=forbid`, trimmed text, strings up to 1024 characters, control, format and separator characters refused (also inside lists and objects). Exported through `libs/common`. 22 unit tests, written first.
  - Story / criterion: US-SEC01-005 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/common/models/test_strict_request_model.py` (supporting, no TC id; carries US-SEC01-005 and the criterion).
  - Files: `backend/libs/common/models/strict_request_model.py` - New; `backend/libs/common/models/test_strict_request_model.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/models/strict_request_model.py`; `backend/libs/common/models/test_strict_request_model.py`
  - Depends on: ST-SEC01-005-BE-03 (IdentifierPolicy)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 8: Regression and close of the sprint: re-run every test of S01 to S20, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Result (6 Dec 2026): closing 1200 passed, 2 xfailed, 0 failed (Vitest 88 passed); 82 new back-end and 22 new front-end tests, none lost; `test-results/regression/2026-12-06_closing/`, `summary.md`.
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.

- [x] Task 9: Release gate R10: regression of all earlier releases and of this release, save to `releases/R10/test-results/regression/<date>_release/`, write the result and go / no-go into `RELEASE.md` (P0)  [none]
  - Result (6 Dec 2026): release gate R10 run: 1200 passed, 2 expected xfail, 0 failed (R1 to R10); Vitest 88; `releases/R10/test-results/regression/2026-12-06_release/`; go / no-go written into `RELEASE.md`.
  - Acceptance: no open S1 or S2 defect; S-series cases pass; go / no-go written. A failure blocks the next release until fixed or accepted in writing by the owner.
