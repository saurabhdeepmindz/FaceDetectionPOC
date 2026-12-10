# Test pack EPIC-TEN-09 - Tenant users and roles

Version 0.1 - written 9 December 2026 from the test cases that exist in the code (a case is named by an `@tc` tag or a `// @tc` comment in its test). Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI).

## How to read this
Each row is a story. The columns count the distinct test cases that name the story, the kinds of test that cover it (route or journey, security, PostgreSQL, hook, service, browser), the security cases, and the first test files. A story with no case is listed under **Gaps**.

## Coverage by story
| Story | Cases | Kinds | Security cases | Test files |
|---|---|---|---|---|
| US-TEN09-001 | 0 | - | 0 |  |
| US-TEN09-002 | 23 | browser, journey or route, security | 2 | backend/apps/admin_api/routers/users/test_users_router.py, frontend/src/features/users/components/UsersPage/UsersPage.test.tsx, frontend/src/features/users/components/UsersRoute/UsersRoute.test.tsx ... |
| US-TEN09-003 | 14 | browser, journey or route, security | 2 | backend/apps/admin_api/routers/users/test_users_router.py, frontend/src/features/users/components/UsersPage/UsersPage.test.tsx, frontend/src/features/users/components/UsersRoute/UsersRoute.test.tsx ... |
| US-TEN09-004 | 4 | browser, journey or route | 0 | backend/apps/admin_api/routers/users/test_users_router.py, frontend/src/features/users/components/UsersPage/UsersPage.test.tsx |
| US-TEN09-005 | 5 | journey or route, security | 1 | backend/apps/admin_api/routers/users/test_users_removal_router.py |
| US-TEN09-006 | 0 | - | 0 |  |
| US-TEN09-007 | 0 | - | 0 |  |
| US-TEN09-008 | 0 | - | 0 |  |
| US-TEN09-009 | 0 | - | 0 |  |
| US-TEN09-010 | 0 | - | 0 |  |
| US-TEN09-011 | 0 | - | 0 |  |
| US-TEN09-012 | 0 | - | 0 |  |
| US-TEN09-013 | 5 | journey or route | 0 | frontend/src/features/users/components/UsersPage/UsersPage.test.tsx, frontend/src/features/users/services/users.service.test.ts, frontend/tests/e2e/people.spec.ts |
| US-TEN09-014 | 1 | journey or route | 0 | frontend/src/features/users/components/UsersPage/UsersPage.test.tsx |

Total: **52** distinct test cases for 14 stories.

## Gaps
No test case names these stories: US-TEN09-001, US-TEN09-006, US-TEN09-007, US-TEN09-008, US-TEN09-009, US-TEN09-010, US-TEN09-011, US-TEN09-012. They are either not built yet or covered only through the cases of a neighbouring story; each needs a decision or a case.

## Cases by story
- **US-TEN09-002:** TC-TEN09-002-E10, TC-TEN09-002-E11, TC-TEN09-002-E12, TC-TEN09-002-E20, TC-TEN09-002-E21, TC-TEN09-002-E22, TC-TEN09-002-E23, TC-TEN09-002-E24, TC-TEN09-002-E43, TC-TEN09-002-J10, TC-TEN09-002-J11, TC-TEN09-002-J12, TC-TEN09-002-J20, TC-TEN09-002-J21, TC-TEN09-002-J22, TC-TEN09-002-J23, TC-TEN09-002-J24, TC-TEN09-002-J25, TC-TEN09-002-J26, TC-TEN09-002-J27, TC-TEN09-002-J43, TC-TEN09-002-S10, TC-TEN09-002-S11
- **US-TEN09-003:** TC-TEN09-003-E10, TC-TEN09-003-E11, TC-TEN09-003-E12, TC-TEN09-003-E20, TC-TEN09-003-E45, TC-TEN09-003-J10, TC-TEN09-003-J11, TC-TEN09-003-J20, TC-TEN09-003-J21, TC-TEN09-003-J22, TC-TEN09-003-J23, TC-TEN09-003-J45, TC-TEN09-003-S10, TC-TEN09-003-S20
- **US-TEN09-004:** TC-TEN09-004-E10, TC-TEN09-004-J10, TC-TEN09-004-J20, TC-TEN09-004-J21
- **US-TEN09-005:** TC-TEN09-005-J10, TC-TEN09-005-J11, TC-TEN09-005-J12, TC-TEN09-005-J13, TC-TEN09-005-S10
- **US-TEN09-013:** TC-TEN09-013-J20, TC-TEN09-013-J22, TC-TEN09-013-J23, TC-TEN09-013-J30, TC-TEN09-013-J31
- **US-TEN09-014:** TC-TEN09-014-J01

## Where the results are
The results of every run are in the release folders under `Docs/releases/R<n>/test-results/` (backend, Vitest, Playwright and the PostgreSQL run). The newest release gate is the current result of this pack.

## Not covered by a test in the code (owner action or manual)
- Reading the screens with a real mailbox (the SMTP login is refused with 535, so mail links are printed on the host console).
- A walk-through of the wording by ABC (all wording marked `[S]` is suggested).
