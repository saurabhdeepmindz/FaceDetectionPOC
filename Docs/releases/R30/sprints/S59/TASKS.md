# Tasks R30 / S59 - Admin console: LGN01-004, LGN01-013, LGN01-014, LGN01-015

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Planned**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S58 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: SessionLifecycleService.refresh ... (P0)  [ST-LGN01-004-BE-02]
  - Story: US-LGN01-004 Session is refreshed, ended after idle time and ended at sign-out (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/libs/accounts/services/test_session_lifecycle_service.py` (G7); test cases it helps pass: TC-LGN01-004-S01; the API or journey cases are in the test-pack card ST-LGN01-004-BE-04.
  - Files: `backend/libs/accounts/services/session_lifecycle_service.py` : New
  - Pseudo-code: `backend/libs/accounts/services/session_lifecycle_service.py`
  - Security: A07 · AC-SEC-LGN-01-09 · An idle or signed-out session is refused on the server; the refresh value is replaced on every use
  - Depends on: ST-LGN01-002-BE-09; ST-LGN01-004-BE-03; ST-LGN01-002-BE-13; ST-LGN01-006-BE-01
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-004-S01 of `AC-SEC-LGN-01-09` passes, and `@owasp A07 AC-SEC-LGN-01-09` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: PublicRouteList.paths ... (P0)  [ST-LGN01-013-BE-02]
  - Story: US-LGN01-013 Server refuses every protected request without a session, and any check that fails (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/apps/admin_api/dependencies/test_public_routes.py` (G7). Supporting test, no case id of its own: it carries the story and the first criterion (AC-US-LGN01-013-01). The full cases are in the test-pack card ST-LGN
  - Files: `backend/apps/admin_api/dependencies/public_routes.py` : New; **Register DR-04:** The public redeem route is added to the public route list of EPIC-SEC-01 (now six routes); the written list here must equal that list (open point). LLD lists eight paths.
  - Pseudo-code: `backend/apps/admin_api/dependencies/public_routes.py`
  - Security: A01 · AC-SEC-LGN-01-18 · Every route is on the written public list or needs a session; a route added without a guard fails the build
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the security test of `AC-SEC-LGN-01-18` (test_ac_sec_lgn_01_18) passes, and `@owasp A01 AC-SEC-LGN-01-18` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves ps Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: test_route_inventory_admin_api.py (P0)  [ST-LGN01-013-BE-04]
  - Story: US-LGN01-013 Server refuses every protected request without a session, and any check that fails (v0.1)
  - Tests first: All cases of the story, in file `backend/tests/security/test_route_inventory_admin_api.py`: TC-LGN01-013-S01, TC-LGN01-013-S02.
  - Files: `backend/tests/security/test_route_inventory_admin_api.py` : New
  - Pseudo-code: `backend/tests/security/test_route_inventory_admin_api.py`
  - Depends on: none
  - Acceptance: Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: CreateSuperAdminCommand.run ... (P0)  [ST-LGN01-014-BE-01]
  - Story: US-LGN01-014 First Super Administrator is created by a command, with no default credentials (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/apps/control_panel/commands/test_create_super_admin_command.py` (G7); test cases it helps pass: TC-LGN01-014-S01; the API or journey cases are in the test-pack card ST-LGN01-014-BE-04.
  - Files: `backend/apps/control_panel/commands/create_super_admin_command.py` : New (planned in structure)
  - Pseudo-code: `backend/apps/control_panel/commands/create_super_admin_command.py`
  - Security: A05 · AC-SEC-LGN-01-18 · The production system has no demo account, no demo code and no default credential; the first Super Administrator holds no preset password
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-014-S01 of `AC-SEC-LGN-01-18` passes, and `@owasp A05 AC-SEC-LGN-01-18` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: main.register_commands (P0)  [ST-LGN01-014-BE-02]
  - Story: US-LGN01-014 First Super Administrator is created by a command, with no default credentials (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/apps/control_panel/test_main.py` (G7); test cases it helps pass: TC-LGN01-014-S01; the API or journey cases are in the test-pack card ST-LGN01-014-BE-04.
  - Files: `backend/apps/control_panel/main.py` : Extend (skeleton, `create_app` raises NotImplementedError)
  - Pseudo-code: `backend/apps/control_panel/main.py`
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 7: test_create_super_admin_command.py (P0)  [ST-LGN01-014-BE-04]
  - Story: US-LGN01-014 First Super Administrator is created by a command, with no default credentials (v0.1)
  - Tests first: All cases of the story, in file `backend/tests/security/test_create_super_admin_command.py`: TC-LGN01-014-S01.
  - Files: `backend/tests/security/test_create_super_admin_command.py` : New
  - Pseudo-code: `backend/tests/security/test_create_super_admin_command.py`
  - Depends on: none
  - Acceptance: Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 8: PublicLayout.render (P0)  [ST-LGN01-015-FE-02]
  - Story: US-LGN01-015 Administrator enters username and password on the sign-in page (v0.1)
  - Tests first: Write first: unit test beside the code: `frontend/src/app/(public)/layout.test.tsx` (G7); test cases it helps pass: TC-LGN01-015-J03, TC-LGN01-015-E03; the API or journey cases are in the test-pack card ST-LGN01-015-FE-23.
  - Files: `frontend/src/app/(public)/layout.tsx` : New
  - Pseudo-code: `frontend/src/app/(public)/layout.tsx`
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 9: ROUTES.login ... (P0)  [ST-LGN01-015-FE-03]
  - Story: US-LGN01-015 Administrator enters username and password on the sign-in page (v0.1)
  - Tests first: Write first: unit test beside the code: `frontend/src/constants/addressMap.test.ts` (G7); test cases it helps pass: TC-LGN01-015-J03, TC-LGN01-015-E03; the API or journey cases are in the test-pack card ST-LGN01-015-FE-23.
  - Files: `frontend/src/constants/addressMap.ts` : New (first front-end epic; PLT-01 and others extend)
  - Pseudo-code: `frontend/src/constants/addressMap.ts`
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 10: Regression and close of the sprint: re-run every test of S01 to S59, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.

Sprint closed 2026-12-07: all tasks done. Closing run backend 2657 passed, 2 skipped, 3 xfailed; Vitest 127 passed (see test-results/summary.md). The pseudo file public_routes.py was replaced by public_routes_dependency.py (structure rule).
