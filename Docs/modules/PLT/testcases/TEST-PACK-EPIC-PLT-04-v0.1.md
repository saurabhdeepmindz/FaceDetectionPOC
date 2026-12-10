# Test pack EPIC-PLT-04 - Platform administrators

Version 0.1 - written 9 December 2026 from the test cases that exist in the code (a case is named by an `@tc` tag or a `// @tc` comment in its test). Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI).

## How to read this
Each row is a story. The columns count the distinct test cases that name the story, the kinds of test that cover it (route or journey, security, PostgreSQL, hook, service, browser), the security cases, and the first test files. A story with no case is listed under **Gaps**.

## Coverage by story
| Story | Cases | Kinds | Security cases | Test files |
|---|---|---|---|---|
| US-PLT04-001 | 0 | - | 0 |  |
| US-PLT04-002 | 1 | journey or route | 0 | backend/apps/admin_api/routers/users/test_users_router.py |
| US-PLT04-003 | 0 | - | 0 |  |
| US-PLT04-004 | 0 | - | 0 |  |
| US-PLT04-005 | 2 | journey or route | 0 | backend/apps/admin_api/routers/users/test_users_router.py, frontend/tests/e2e/users.spec.ts |
| US-PLT04-006 | 10 | PostgreSQL, journey or route, security | 2 | backend/apps/admin_api/routers/users/test_users_removal_router.py, backend/tests/postgres/test_people_on_postgres.py |
| US-PLT04-007 | 17 | PostgreSQL, hook or helper, journey or route, security, service or reader | 3 | backend/apps/admin_api/routers/users/test_platform_audit_router.py, backend/libs/audit/services/test_platform_audit_read_service.py, backend/tests/postgres/test_people_on_postgres.py ... |
| US-PLT04-008 | 0 | - | 0 |  |
| US-PLT04-009 | 0 | - | 0 |  |
| US-PLT04-010 | 0 | - | 0 |  |
| US-PLT04-011 | 0 | - | 0 |  |
| US-PLT04-012 | 0 | - | 0 |  |
| US-PLT04-013 | 9 | journey or route, security | 1 | frontend/src/features/users/components/UsersPage/UsersPage.test.tsx, frontend/src/features/users/hooks/useUsers.test.tsx, frontend/src/features/users/services/users.service.test.ts ... |
| US-PLT04-014 | 6 | journey or route, security | 1 | backend/apps/admin_api/routers/users/test_users_router.py, frontend/src/features/users/components/UsersPage/UsersPage.test.tsx, frontend/src/features/users/services/users.service.test.ts ... |
| US-PLT04-015 | 0 | - | 0 |  |
| US-PLT04-016 | 0 | - | 0 |  |

Total: **45** distinct test cases for 16 stories.

## Gaps
No test case names these stories: US-PLT04-001, US-PLT04-003, US-PLT04-004, US-PLT04-008, US-PLT04-009, US-PLT04-010, US-PLT04-011, US-PLT04-012, US-PLT04-015, US-PLT04-016. They are either not built yet or covered only through the cases of a neighbouring story; each needs a decision or a case.

## Cases by story
- **US-PLT04-002:** TC-PLT04-002-J10
- **US-PLT04-005:** TC-PLT04-005-J10, TC-PLT04-005-J44
- **US-PLT04-006:** TC-PLT04-006-J10, TC-PLT04-006-J11, TC-PLT04-006-J12, TC-PLT04-006-J13, TC-PLT04-006-P01, TC-PLT04-006-P02, TC-PLT04-006-P03, TC-PLT04-006-P04, TC-PLT04-006-S10, TC-PLT04-006-S11
- **US-PLT04-007:** TC-PLT04-007-F01, TC-PLT04-007-H01, TC-PLT04-007-J01, TC-PLT04-007-J10, TC-PLT04-007-J11, TC-PLT04-007-J12, TC-PLT04-007-J13, TC-PLT04-007-J14, TC-PLT04-007-J15, TC-PLT04-007-J16, TC-PLT04-007-J30, TC-PLT04-007-J31, TC-PLT04-007-J32, TC-PLT04-007-P01, TC-PLT04-007-S10, TC-PLT04-007-S11, TC-PLT04-007-S12
- **US-PLT04-013:** TC-PLT04-013-J20, TC-PLT04-013-J21, TC-PLT04-013-J22, TC-PLT04-013-J23, TC-PLT04-013-J30, TC-PLT04-013-J31, TC-PLT04-013-J32, TC-PLT04-013-J33, TC-PLT04-013-S20
- **US-PLT04-014:** TC-PLT04-014-J10, TC-PLT04-014-J20, TC-PLT04-014-J21, TC-PLT04-014-J22, TC-PLT04-014-J30, TC-PLT04-014-S10

## Where the results are
The results of every run are in the release folders under `Docs/releases/R<n>/test-results/` (backend, Vitest, Playwright and the PostgreSQL run). The newest release gate is the current result of this pack.

## Not covered by a test in the code (owner action or manual)
- Reading the screens with a real mailbox (the SMTP login is refused with 535, so mail links are printed on the host console).
- A walk-through of the wording by ABC (all wording marked `[S]` is suggested).
