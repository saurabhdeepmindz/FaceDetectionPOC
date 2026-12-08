# Tasks R13 / S25 - EPIC-SEC-01 security baseline: stories 005, 006, 010, 011, 014, 015

Version 0.2 - re-cut 6 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLD: `docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` v0.1 and the change list `LLD-CHANGE-LIST-R1-S01.md`. Status: **Built** (7 December 2026); `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S24 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Result (7 Dec 2026): baseline 1676 passed, 2 skipped (S26), 3 xfailed (Vitest 88, Playwright 13), the closing run of S24; `test-results/regression/2026-12-07_baseline/`.
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: (door) (P0)  [ST-SEC01-011-BE-08]
  - Result (7 Dec 2026): `libs/cache` door built (every name in `__all__` resolves; `test_cache_door.py`).
  - Story / criterion: US-SEC01-011 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): an import check that every name in `__all__` resolves that carries US-SEC01-011; the story's cases are closed in ST-SEC01-011-BE-07.
  - Files: `backend/libs/cache/__init__.py` - Extend (exists in skeleton)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-011-BE-04 (RateLimitService); ST-SEC01-011-BE-05 (KeyCacheService); ST-SEC01-016-BE-05 (ChallengeCacheService) - story 016
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: PasswordService (P0)  [ST-SEC01-014-BE-08]
  - Result (7 Dec 2026): `PasswordService` built (`set_password`, `request_reset`, `change_password`); 9 tests written first. A refused password does not cost the link; a reset request gives one answer for every account; an unknown account and a wrong old password give the same refusal; the replaced hash goes to the history. Added `InvitationLinkService.peek` and `UserRepository.set_password` (change list items 55, 56).
  - Story / criterion: US-SEC01-014 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/accounts/services/test_password_service.py` (supporting, no TC id; carries US-SEC01-014 and the criterion).
  - Files: `backend/libs/accounts/services/password_service.py` - New (class owned by EPIC-LGN-01, DR-05); `backend/libs/accounts/services/test_password_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/accounts/services/password_service.py`; `backend/libs/accounts/services/test_password_service.py`
  - Depends on: ST-SEC01-014-BE-07 (InvitationLinkService)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: TestLockout, TestPasswordPolicy, TestResetLinks (P0)  [ST-SEC01-014-BE-10]
  - Result (7 Dec 2026): three security test files written first, 13 tests pass and 1 named skip owned by S26. TC-SEC01-014-S01 (`test_fifth_wrong_attempt_locks_until_admin_unlocks`: four wrong tries leave the account open, the fifth locks it, time does not unlock it, a reset does; the database counts and locks in one statement); S02 (`test_link_once_7_days_resend_cancels` with a fake clock; `test_short_repeat_and_common_refused`); S03 (common list, any letter case, the 400 names the rule and never the password). Skip: the policy-level lock check waits for `AccountLockPolicy` (S26).
  - Story / criterion: US-SEC01-014 / AC-SEC01-014-01, AC-SEC01-014-02, AC-SEC01-014-03
  - Tests first: TC-SEC01-014-S01, TC-SEC01-014-S02, TC-SEC01-014-S03; This card holds the tests; write them first.; `TC-SEC01-014-S01` (AC-SEC-PLT-36): `test_fifth_wrong_attempt_locks_until_admin_unlocks`; `TC-SEC01-014-S02` (AC-SEC-PLT-37): `test_link_once_7_days_resend_cancels`; `TC-SEC01-014-S03`
  - Files: `backend/tests/security/test_lockout.py` - New; `backend/tests/security/test_password_policy.py` - New; `backend/tests/security/test_reset_links.py` - New
  - Pseudo-code: `backend/tests/security/test_lockout.py`; `backend/tests/security/test_password_policy.py`; `backend/tests/security/test_reset_links.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028; ST-SEC01-014-BE-04 (PasswordPolicy)
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-014-S01, TC-SEC01-014-S02, TC-SEC01-014-S03; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: ApiClient (P0)  [ST-SEC01-015-FE-01]
  - Result (7 Dec 2026): `ApiClient` (`request`) and `ApiError` built; 14 Vitest tests. Same-site paths only, cookie always sent, no token and no storage use, console header on POST/PUT/PATCH/DELETE, `Idempotency-Key` when given, every failure becomes `ApiError` (text cut short, bad code dropped, a non-standard body gives a plain message).
  - Story / criterion: US-SEC01-015 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a Vitest unit test beside the file that carries US-SEC01-015; the story's cases are closed in ST-SEC01-015-BE-06.
  - Files: `frontend/src/lib/api-client.ts` - New; `frontend/src/lib/api-error.ts` - New
  - Pseudo-code: `frontend/src/lib/api-client.ts`; `frontend/src/lib/api-error.ts`
  - Depends on: ST-SEC01-021-BE-03 (OriginAllowListMiddleware) - story 021
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; no UX state of its own; the screen epic proves the states. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: PageQuerySchema (P0)  [ST-SEC01-005-BE-06]
  - Result (7 Dec 2026): `PageQuerySchema` built (extends `ListQueryModel`); 3 tests.
  - Story / criterion: US-SEC01-005 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-005; the story's cases are closed in ST-SEC01-005-BE-07.
  - Files: `backend/apps/admin_api/schemas/common/page_query_schema.py` - New
  - Pseudo-code: `backend/apps/admin_api/schemas/common/page_query_schema.py`
  - Depends on: ST-SEC01-005-BE-02 (ListQueryModel)
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 7: (door) (P0)  [ST-SEC01-005-BE-08]
  - Result (7 Dec 2026): `libs/common` door extended with ErrorBodyModel, ListQueryModel, NoStorePolicy, RetryPolicy and OutsideSystemPort; `test_common_door.py`.
  - Story / criterion: US-SEC01-005 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): an import check that every name in `__all__` resolves that carries US-SEC01-005; the story's cases are closed in ST-SEC01-005-BE-07.
  - Files: `backend/libs/common/__init__.py` - Extend (exists in skeleton)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-002-BE-01 (TenantScope) - story 002; ST-SEC01-001-BE-01 (Principal) - story 001; ST-SEC01-003-BE-01 (RoleCode) - story 003; ST-SEC01-005-BE-01 (StrictRequestModel); ST-SEC01-005-BE-02 (ListQueryModel); ST-SEC01-005-BE-03 (IdentifierPolicy); ST-SEC01-005-BE-04 (ValidationErrorService); ST-SEC01-005-BE-05 (InvalidRequestException); ST-SEC01-006-BE-02 (LineBreakSanitizerService) - story 006; ST-SEC01-006-BE-03 (MailHeaderService) - story 006; ST-SEC01-008-BE-03 (PayloadTooLargeException) - story 008; ST-SEC01-009-BE-01 (StatusTransitionPolicy) - story 009; ST-SEC01-009-BE-04 (ConflictException) - story 009; ST-SEC01-011-BE-01 (RequestLimitService) - story 011; ST-SEC01-013-BE-01 (SecureTokenService) - story 013; ST-SEC01-016-BE-01 (SecretCipherService) - story 016; ST-SEC01-014-BE-01 (ClockService) - story 014; ST-SEC01-017-BE-01 (SensitiveFieldPolicy) - story 017; ST-SEC01-020-BE-02 (TransportGuardService) - story 020; ST-SEC01-021-BE-01 (SecurityHeaderService) - story 021; ST-SEC01-026-BE-02 (BaseApiException) - story 026; ST-SEC01-026-BE-03 (ErrorBodyModel) - story 026; ST-SEC01-027-BE-01 (OutsideCallService) - story 027; ST-SEC01-027-BE-02 (CircuitBreakerService) - story 027; ST-SEC01-027-BE-03 (OutsideSystemPort) - story 027
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 8: SafeQueryService (P0)  [ST-SEC01-006-BE-01]
  - Result (7 Dec 2026): `SafeQueryService` built (`like_pattern`, `order_by`); 7 unit tests and TC-SEC01-006-S01 for every printable hostile string in `test_injection.py`: text is one bound value with `%`, `_` and the escape character escaped; a sort name is looked up in the allowed map, never used as a column. Exported through `libs.database`.
  - Story / criterion: US-SEC01-006 / AC-SEC01-006-01
  - Tests first: TC-SEC01-006-S01; Unit test beside the class: `backend/libs/database/services/test_safe_query_service.py` (supporting, no TC id; carries US-SEC01-006 and the criterion).; `TC-SEC01-006-S01` (AC-SEC-PLT-13) in `backend/tests/security/test_injection.
  - Files: `backend/libs/database/services/safe_query_service.py` - New; `backend/libs/database/services/test_safe_query_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/database/services/safe_query_service.py`; `backend/libs/database/services/test_safe_query_service.py`
  - Security: A03 AC-SEC-PLT-13
  - Depends on: ST-SEC01-005-BE-02 (ListQueryModel) - story 005
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-13` passes, and `@owasp A03 AC-SEC-PLT-13` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 9: ConfirmWithReason (P0)  [ST-SEC01-010-FE-01]
  - Result (7 Dec 2026): `ConfirmWithReason` built; 7 Vitest tests and a stories file. The reason is required (blank does not count, 500 characters at most); the button is off while sending so a double click makes one call; one key per open dialog, kept for a retry; a failure shows only message and hint.
  - Story / criterion: US-SEC01-010 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `frontend/src/components/console/ConfirmWithReason/ConfirmWithReason.test.tsx` (supporting, no TC id; carries US-SEC01-010 and the criterion).
  - Files: `frontend/src/components/console/ConfirmWithReason/ConfirmWithReason.tsx` - New; `frontend/src/components/console/ConfirmWithReason/index.ts` - New; `frontend/src/components/console/ConfirmWithReason/ConfirmWithReason.test.tsx` - New (unit test beside the class); `frontend/stories/console/ConfirmWithReason.stories.tsx` - New
  - Pseudo-code: `frontend/src/components/console/ConfirmWithReason/ConfirmWithReason.tsx`; `frontend/stories/console/ConfirmWithReason.stories.tsx`
  - Depends on: ST-SEC01-015-FE-01 (ApiClient) - story 015
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; no UX state of its own; the screen epic proves the states. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 10: Regression and close of the sprint: re-run every test of S01 to S25, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Result (7 Dec 2026): closing run 1740 passed, 3 skipped, 3 xfailed, 0 failed (back end); Vitest 120; Playwright 13 passed. None lost (+64 back-end tests, +32 Vitest). See `test-results/summary.md`.
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
