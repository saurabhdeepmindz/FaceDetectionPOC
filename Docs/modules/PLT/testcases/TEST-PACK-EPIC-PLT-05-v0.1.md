# Test pack EPIC-PLT-05 - Tenant parameters with approval

Version 0.1 - written 9 December 2026 from the test cases that exist in the code (a case is named by an `@tc` tag or a `// @tc` comment in its test). Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI).

## How to read this
Each row is a story. The columns count the distinct test cases that name the story, the kinds of test that cover it (route or journey, security, PostgreSQL, hook, service, browser), the security cases, and the first test files. A story with no case is listed under **Gaps**.

## Coverage by story
| Story | Cases | Kinds | Security cases | Test files |
|---|---|---|---|---|
| US-PLT05-001 | 5 | PostgreSQL, journey or route | 0 | backend/libs/parameters/services/test_parameter_services.py, backend/tests/postgres/test_parameters_on_postgres.py |
| US-PLT05-002 | 9 | browser, journey or route, security | 3 | backend/apps/admin_api/routers/parameters/test_parameters_router.py, backend/libs/parameters/services/test_parameter_services.py |
| US-PLT05-003 | 8 | constants, hook or helper, journey or route, service or reader | 0 | backend/libs/parameters/services/test_parameter_services.py, frontend/src/features/parameters/components/ParametersRoute/ParametersRoute.test.tsx, frontend/src/features/parameters/constants/parameters.constants.test.ts ... |
| US-PLT05-004 | 2 | journey or route | 0 | backend/libs/parameters/services/test_parameter_services.py, frontend/tests/e2e/parameters.spec.ts |
| US-PLT05-005 | 11 | PostgreSQL, browser, journey or route, security | 1 | backend/apps/admin_api/routers/parameters/test_parameters_router.py, backend/libs/parameters/services/test_parameter_services.py, backend/tests/postgres/test_parameters_on_postgres.py ... |
| US-PLT05-006 | 4 | hook or helper, journey or route | 0 | backend/libs/parameters/services/test_parameter_services.py, frontend/src/features/parameters/components/ApprovalsRoute/ApprovalsRoute.test.tsx, frontend/src/features/parameters/hooks/useApprovals.test.tsx ... |
| US-PLT05-007 | 1 | journey or route | 0 | backend/libs/parameters/services/test_parameter_services.py |
| US-PLT05-008 | 8 | browser, hook or helper, journey or route | 0 | backend/apps/admin_api/routers/parameters/test_parameters_router.py, backend/libs/parameters/services/test_parameter_services.py, frontend/src/features/parameters/components/HistoryRoute/HistoryRoute.test.tsx ... |
| US-PLT05-009 | 2 | PostgreSQL, journey or route | 0 | backend/libs/parameters/services/test_parameter_services.py, backend/tests/postgres/test_parameters_on_postgres.py |
| US-PLT05-010 | 0 | - | 0 |  |
| US-PLT05-011 | 0 | - | 0 |  |
| US-PLT05-012 | 0 | - | 0 |  |
| US-PLT05-013 | 0 | - | 0 |  |
| US-PLT05-014 | 0 | - | 0 |  |
| US-PLT05-015 | 0 | - | 0 |  |
| US-PLT05-020 | 5 | PostgreSQL, journey or route, service or reader | 0 | backend/apps/admin_api/routers/workspace/test_policy_router.py, backend/libs/parameters/services/test_parameter_services.py, backend/tests/postgres/test_parameters_on_postgres.py ... |

Total: **55** distinct test cases for 16 stories.

## Gaps
No test case names these stories: US-PLT05-010, US-PLT05-011, US-PLT05-012, US-PLT05-013, US-PLT05-014, US-PLT05-015. They are either not built yet or covered only through the cases of a neighbouring story; each needs a decision or a case.

## Cases by story
- **US-PLT05-001:** TC-PLT05-001-J01, TC-PLT05-001-J02, TC-PLT05-001-J03, TC-PLT05-001-J04, TC-PLT05-001-P01
- **US-PLT05-002:** TC-PLT05-002-E01, TC-PLT05-002-E02, TC-PLT05-002-E03, TC-PLT05-002-E20, TC-PLT05-002-J01, TC-PLT05-002-J20, TC-PLT05-002-S01, TC-PLT05-002-S02, TC-PLT05-002-S20
- **US-PLT05-003:** TC-PLT05-003-C01, TC-PLT05-003-F01, TC-PLT05-003-F02, TC-PLT05-003-H01, TC-PLT05-003-H02, TC-PLT05-003-J01, TC-PLT05-003-J30, TC-PLT05-003-J31
- **US-PLT05-004:** TC-PLT05-004-J01, TC-PLT05-004-J30
- **US-PLT05-005:** TC-PLT05-005-E01, TC-PLT05-005-E02, TC-PLT05-005-J01, TC-PLT05-005-J02, TC-PLT05-005-J03, TC-PLT05-005-J20, TC-PLT05-005-J21, TC-PLT05-005-J30, TC-PLT05-005-P01, TC-PLT05-005-P02, TC-PLT05-005-S01
- **US-PLT05-006:** TC-PLT05-006-H01, TC-PLT05-006-J01, TC-PLT05-006-J30, TC-PLT05-006-J31
- **US-PLT05-007:** TC-PLT05-007-J01
- **US-PLT05-008:** TC-PLT05-008-E01, TC-PLT05-008-H01, TC-PLT05-008-H02, TC-PLT05-008-J01, TC-PLT05-008-J02, TC-PLT05-008-J20, TC-PLT05-008-J30, TC-PLT05-008-J31
- **US-PLT05-009:** TC-PLT05-009-J01, TC-PLT05-009-P01
- **US-PLT05-020:** TC-PLT05-020-F01, TC-PLT05-020-J01, TC-PLT05-020-J02, TC-PLT05-020-J30, TC-PLT05-020-P01

## Where the results are
The results of every run are in the release folders under `Docs/releases/R<n>/test-results/` (backend, Vitest, Playwright and the PostgreSQL run). The newest release gate is the current result of this pack.

## Not covered by a test in the code (owner action or manual)
- Reading the screens with a real mailbox (the SMTP login is refused with 535, so mail links are printed on the host console).
- A walk-through of the wording by ABC (all wording marked `[S]` is suggested).

## R133 addendum

US-PLT05-030 (five photo-quality limits in the catalogue): 6 cases, all in code: TC-PLT05-030-P01, TC-PLT05-030-P02, TC-PLT05-030-P03, TC-PLT05-030-P04, TC-PLT05-030-P05, TC-PLT05-030-C01. Details: `TEST-PACK-EPIC-PLT-05-R133-v0.1.md`. The live-person floor cases are listed under US-API03-030.
