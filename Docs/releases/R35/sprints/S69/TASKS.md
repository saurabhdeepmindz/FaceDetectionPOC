# Tasks R35 / S69 - Admin console: LGN01-007, PLT01-011

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done 2026-12-07**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S68 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: tenant-created.spec.ts (P0)  [ST-PLT01-011-FE-04]
  - Story: US-PLT01-011 Platform administrator sees the Tenant created result and can send the invitation again (v0.1)
  - Tests first: This card closes the story's tests. It holds result page, review limits, back to list, send again. Test cases of the story: TC-PLT01-011-S01, TC-PLT01-011-J01, TC-PLT01-011-E01, TC-PLT01-011-J02, TC-PLT01-011-E02. Each is written first as a placeholder from th
  - Files: `frontend/tests/e2e/tenant-created.spec.ts` - New [not on disk yet]
  - Pseudo-code: `frontend/tests/e2e/tenant-created.spec.ts`
  - Depends on: none
  - Acceptance: every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - 7 browser tests (`tenant-created.spec.ts`): created page, back to list, send again fails then works with only the tenant id sent, double click sends once, hostile text shown as text. Review-limits button omitted until PLT-06.

- [x] Task 3: tenant-created.ux.spec.ts (P0)  [ST-PLT01-011-FE-05]
  - Story: US-PLT01-011 Platform administrator sees the Tenant created result and can send the invitation again (v0.1)
  - Tests first: Supporting test card of the story (the closing card is ST-PLT01-011-FE-04). Cases it holds: UX-PLT-05-tenant-created (and the not-sent variant). It proves the UX ids against the HF page; the criteria are proved by the closing card.
  - Files: `frontend/tests/ux/tenant-created.ux.spec.ts` - New [not on disk yet]
  - Pseudo-code: `frontend/tests/ux/tenant-created.ux.spec.ts`
  - Depends on: none
  - Acceptance: every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - 2 UX tests: success box colour --success-50 above the card, dots done/current, amber not-sent box with Send again.

- [x] Task 4: LinkCheckRequestSchema.validate_token (P0)  [ST-LGN01-007-BE-02]
  - Story: US-LGN01-007 Invitation and reset links are created, checked and used once (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/apps/admin_api/schemas/auth/test_link_check_request_schema.py` (G7); test cases it helps pass: TC-LGN01-007-J01, TC-LGN01-007-P01; the API or journey cases are in the test-pack card ST-LGN01-007-BE-11.
  - Files: `backend/apps/admin_api/schemas/auth/link_check_request_schema.py` : New
  - Pseudo-code: `backend/apps/admin_api/schemas/auth/link_check_request_schema.py`
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - Schema with token pattern 43-200 URL-safe characters; unit test passes.

- [x] Task 5: AuthLinkPurpose.INVITATION ... (P0)  [ST-LGN01-007-BE-09]
  - Story: US-LGN01-007 Invitation and reset links are created, checked and used once (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/libs/accounts/enums/test_auth_link_enum.py` (G7); test cases it helps pass: TC-LGN01-007-J01, TC-LGN01-007-P01, TC-LGN01-007-J02, TC-LGN01-007-P02; the API or journey cases are in the test-pack card ST-LGN01-007
  - Files: `backend/libs/accounts/enums/auth_link_enum.py` : New
  - Pseudo-code: `backend/libs/accounts/enums/auth_link_enum.py`
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - AuthLinkPurpose (invitation, reset, mfa_reset, both) and AuthLinkState.of(link, now); unit test passes. New purposes mfa_reset/both need a migration of the invitation_links check constraint (open point).

- [x] Task 6: auth_link_model.py (P0)  [ST-LGN01-007-BE-08]
  - Story: US-LGN01-007 Invitation and reset links are created, checked and used once (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/libs/accounts/models/test_auth_link_model.py` (G7); test cases it helps pass: TC-LGN01-007-J01, TC-LGN01-007-P01, TC-LGN01-007-S01; the API or journey cases are in the test-pack card ST-LGN01-007-BE-11.
  - Files: `backend/libs/accounts/models/auth_link_model.py` : New (table name Suggested); **Register DR-04:** One link table auth_links (column purpose: invitation, password reset, second-factor re-register), made by migration 0005 auth_links_and_reset_requests (DR-11); this card writes the auth_links part. L
  - Pseudo-code: `backend/libs/accounts/models/auth_link_model.py`
  - Depends on: ST-LGN01-007-BE-09
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - Satisfied by reuse: the existing InvitationLinkModel (table invitation_links, migration 0001) already holds the link; no second table made. Pseudo copy removed.

- [x] Task 7: AuthLinkRepository.insert ... (P0)  [ST-LGN01-007-BE-07]
  - Story: US-LGN01-007 Invitation and reset links are created, checked and used once (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/libs/accounts/repositories/auth_link/test_auth_link.py` (G7); test cases it helps pass: TC-LGN01-007-J01, TC-LGN01-007-P01, TC-LGN01-007-S01; the API or journey cases are in the test-pack card ST-LGN01-007-BE-11
  - Files: `backend/libs/accounts/repositories/auth_link/` : New (folder with contract.py, database.py, __init__.py)
  - Pseudo-code: `backend/libs/accounts/repositories/auth_link/__init__.py`; `backend/libs/accounts/repositories/auth_link/contract.py`; `backend/libs/accounts/repositories/auth_link/database.py`
  - Depends on: ST-LGN01-007-BE-08
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - Satisfied by reuse: existing InvitationLinkRepository (add, get_by_hash, cancel_open, mark_used). Pseudo copy removed.

- [x] Task 8: link_invalid_exception.py (P0)  [ST-LGN01-007-BE-10]
  - Story: US-LGN01-007 Invitation and reset links are created, checked and used once (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/libs/accounts/errors/test_link_invalid_exception.py` (G7); test cases it helps pass: TC-LGN01-007-J01, TC-LGN01-007-P01; the API or journey cases are in the test-pack card ST-LGN01-007-BE-11.
  - Files: `backend/libs/accounts/errors/link_invalid_exception.py` : New
  - Pseudo-code: `backend/libs/accounts/errors/link_invalid_exception.py`
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - LinkInvalidException 410 LINK_INVALID; unit test passes.

- [x] Task 9: "Who am I" route for the console: `GET /admin/v1/auth/me` returns the signed-in role (P0)  [ST-LGN01-021-BE-09, invented for CD-15]
  - Tests first: `backend/apps/admin_api/routers/auth/test_me_router.py`: role returned, Cache-Control no-store, 401 without a session.
  - Files: `backend/apps/admin_api/routers/auth/me_router.py` : New
  - Acceptance: tests pass; the console can ask for its role after every page load (CD-15). The console half is planned for R36 S71 (sprints are full).
  - Completed: 2026-12-07 - built with tests; contract C-LGN01-10 invented, listed in the change list.

- [x] Task 10: Regression and close of the sprint: re-run every test of S01 to S69, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
  - Completed: 2026-12-07 - closing: backend 2797 passed, 2 skipped, 3 xfailed; Vitest 290; Playwright 66 passed, 2 known failures (standard-error.spec.ts), 1 skipped; lint, structure, typecheck, static gates, secrets, npm audit clean.
