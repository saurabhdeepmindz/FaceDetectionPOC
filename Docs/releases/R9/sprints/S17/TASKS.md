# Tasks R9 / S17 - EPIC-SEC-01 security baseline: stories 005, 006, 007, 008, 009

Version 0.2 - re-cut 6 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLD: `docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` v0.1 and the change list `LLD-CHANGE-LIST-R1-S01.md`. Status: **Built** (6 December 2026).

- [x] Task 1: Baseline: run every test of S01 to S16 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Result (6 Dec 2026): baseline 957 passed, 2 xfailed (Vitest 14 passed), equal to the closing counts of S16; `test-results/regression/2026-12-06_baseline/`.
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: InvalidRequestException (P0)  [ST-SEC01-005-BE-05]
  - Result (6 Dec 2026): `InvalidRequestException` built (INVALID_REQUEST, 400; carries `issues` as field and rule, never the value); 3 unit tests; `@status built`; exported from `libs.common`.
  - Story / criterion: US-SEC01-005 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-005; the story's cases are closed in ST-SEC01-005-BE-07.
  - Files: `backend/libs/common/errors/invalid_request_exception.py` - New
  - Pseudo-code: `backend/libs/common/errors/invalid_request_exception.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: MailHeaderService (P0)  [ST-SEC01-006-BE-03]
  - Result (6 Dec 2026): `MailHeaderService.build(to, subject)` built: one plain address only (a line break, a second recipient, a display name or an over-long address gives `InvalidRequestException`, value not echoed); subject loses control characters and is capped at 200. 111 unit tests, written first.
  - Story / criterion: US-SEC01-006 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/common/services/test_mail_header_service.py` (supporting, no TC id; carries US-SEC01-006 and the criterion).
  - Files: `backend/libs/common/services/mail_header_service.py` - New; `backend/libs/common/services/test_mail_header_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/services/mail_header_service.py`; `backend/libs/common/services/test_mail_header_service.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: SafeText, SafeLink (P0)  [ST-SEC01-007-FE-01]
  - Result (6 Dec 2026): `SafeText` and `SafeLink` built (text node only; Cc, line separators and bidi characters removed; SafeLink allows https, http, mailto, anything else is plain text). 22 unit tests, written first; `@owasp A03 AC-SEC-PLT-14` in the class blocks. The browser case TC-SEC01-007-S01 stays with ST-SEC01-007-FE-04 (a later sprint), so the cards are `built` for their unit tests.
  - Story / criterion: US-SEC01-007 / AC-SEC01-007-01
  - Tests first: TC-SEC01-007-S01; Unit test beside the class: `frontend/src/components/ui/SafeText/SafeText.test.tsx` (supporting, no TC id; carries US-SEC01-007 and the criterion).; `TC-SEC01-007-S01` (AC-SEC-PLT-14) in `frontend/tests/e2e/script-strings.spec.ts`
  - Files: `frontend/src/components/ui/SafeText/SafeText.tsx` - New; `frontend/src/components/ui/SafeText/index.ts` - New; `frontend/src/components/ui/SafeText/SafeText.test.tsx` - New (unit test beside the class); `frontend/src/components/ui/SafeLink/SafeLink.tsx` - New; `frontend/src/components/ui/SafeLink/index.ts` - New; `frontend/src/components/ui/SafeLink/SafeLink.test.tsx` - New (unit test beside the class)
  - Pseudo-code: `frontend/src/components/ui/SafeLink/SafeLink.tsx`; `frontend/src/components/ui/SafeText/SafeText.tsx`
  - Security: A03 AC-SEC-PLT-14
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-14` passes, and `@owasp A03 AC-SEC-PLT-14` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes; no UX state of its own; the screen epic proves the states. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: escapeCsvCell (P0)  [ST-SEC01-007-FE-02]
  - Result (6 Dec 2026): `escapeCsvCell` built (leading quote for `=`, `+`, `-`, `@`, tab, CR; quotes doubled; cells with a comma, quote or line break wrapped; numbers written as they are). 6 unit tests, written first.
  - Story / criterion: US-SEC01-007 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `frontend/src/lib/csv-safe.test.ts` (supporting, no TC id; carries US-SEC01-007 and the criterion).
  - Files: `frontend/src/lib/csv-safe.ts` - New; `frontend/src/lib/csv-safe.test.ts` - New (unit test beside the class)
  - Pseudo-code: `frontend/src/lib/csv-safe.ts`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; no UX state of its own; the screen epic proves the states. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: (lint rules) (P0)  [ST-SEC01-007-FE-03]
  - Result (6 Dec 2026): `eslint.config.mjs` written (no-eval, no-new-func, no-restricted-properties for innerHTML, outerHTML, insertAdjacentHTML, no-restricted-syntax for dangerouslySetInnerHTML). ESLint is not installed (it broke the SBOM generator in S15), so `npm run lint` runs `scripts/lint-unsafe-html.mjs`, which carries the same three rules with no extra package; 11 unit tests; `src` is clean. Owner decision open: add ESLint later, or keep the script.
  - Story / criterion: US-SEC01-007 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a Vitest unit test beside the file that carries US-SEC01-007; the story's cases are closed in ST-SEC01-007-FE-04.
  - Files: `frontend/eslint.config.mjs` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; no UX state of its own; the screen epic proves the states. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 7: PayloadTooLargeException, InvalidImageException (P0)  [ST-SEC01-008-BE-03]
  - Result (6 Dec 2026): `PayloadTooLargeException` (PAYLOAD_TOO_LARGE, 413) and `InvalidImageException` (INVALID_IMAGE, 400) built; 2 unit tests; exported from their libraries.
  - Story / criterion: US-SEC01-008 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-008; the story's cases are closed in ST-SEC01-008-BE-04.
  - Files: `backend/libs/common/errors/payload_too_large_exception.py` - New; `backend/libs/ml_runtime/errors/invalid_image_exception.py` - New
  - Pseudo-code: `backend/libs/common/errors/payload_too_large_exception.py`; `backend/libs/ml_runtime/errors/invalid_image_exception.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 8: TenantStatusPolicy (P0)  [ST-SEC01-009-BE-02]
  - Result (6 Dec 2026): `TenantStatusPolicy` built: active to suspended and back, active or suspended to offboarded; offboarded is final (LLD decision 11, confirmed by EPIC-PLT-01). 13 unit tests cover every pair.
  - Story / criterion: US-SEC01-009 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/tenants/policies/test_tenant_status_policy.py` (supporting, no TC id; carries US-SEC01-009 and the criterion).
  - Files: `backend/libs/tenants/policies/tenant_status_policy.py` - New; `backend/libs/tenants/policies/test_tenant_status_policy.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/tenants/policies/tenant_status_policy.py`; `backend/libs/tenants/policies/test_tenant_status_policy.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S17, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Result (6 Dec 2026): closing 991 passed, 2 xfailed, 0 failed (Vitest 58 passed); 34 backend and 44 front-end tests are new, none lost; `test-results/regression/2026-12-06_closing/`, `summary.md`.
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
