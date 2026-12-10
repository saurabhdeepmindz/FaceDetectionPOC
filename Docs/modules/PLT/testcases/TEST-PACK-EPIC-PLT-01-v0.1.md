# Test pack EPIC-PLT-01 - Tenant onboarding and lifecycle

Version 0.1 - written 9 December 2026 from the test cases that exist in the code (a case is named by an `@tc` tag or a `// @tc` comment in its test). Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI).

## How to read this
Each row is a story. The columns count the distinct test cases that name the story, the kinds of test that cover it (route or journey, security, PostgreSQL, hook, service, browser), the security cases, and the first test files. A story with no case is listed under **Gaps**.

## Coverage by story
| Story | Cases | Kinds | Security cases | Test files |
|---|---|---|---|---|
| US-PLT01-001 | 10 | PostgreSQL, browser, journey or route, security | 1 | backend/apps/admin_api/dependencies/test_platform_role_dependency.py, backend/apps/admin_api/presenters/tenants/test_tenant_presenter.py, backend/apps/admin_api/routers/tenants/test_tenants_router.py ... |
| US-PLT01-002 | 17 | PostgreSQL, browser, journey or route, security | 7 | backend/apps/admin_api/composition/test_tenant_composition.py, backend/apps/admin_api/dependencies/test_platform_role_dependency.py, backend/apps/admin_api/presenters/tenants/test_tenant_presenter.py ... |
| US-PLT01-003 | 6 | PostgreSQL, browser, journey or route, security | 2 | backend/apps/admin_api/composition/test_tenant_composition.py, backend/apps/admin_api/routers/tenants/test_tenants_router.py, backend/apps/admin_api/utils/test_first_admin_adapter_util.py ... |
| US-PLT01-004 | 45 | browser, journey or route, security | 4 | backend/apps/admin_api/routers/tenants/test_tenants_router.py, frontend/src/app/(console)/platform/tenants/[id]/page.test.tsx, frontend/src/features/tenants/components/TenantDetailPage/TenantDetailPage.test.tsx ... |
| US-PLT01-005 | 0 | - | 0 |  |
| US-PLT01-006 | 0 | - | 0 |  |
| US-PLT01-007 | 22 | browser, journey or route | 0 | frontend/src/app/(console)/platform/tenants/page.test.tsx, frontend/src/features/tenants/components/TenantListPage/TenantListPage.test.tsx, frontend/src/features/tenants/components/TenantListRoute/TenantListRoute.test.tsx ... |
| US-PLT01-008 | 2 | journey or route | 0 | backend/apps/admin_api/routers/tenants/test_tenants_router.py, frontend/src/features/tenants/components/TenantDetailPage/TenantDetailPage.test.tsx |
| US-PLT01-009 | 1 | journey or route | 0 | frontend/src/features/tenants/components/TenantDetailPage/TenantDetailPage.test.tsx |
| US-PLT01-010 | 13 | browser, journey or route, security | 2 | frontend/src/components/ui/Select/Select.test.tsx, frontend/src/features/tenants/components/CreateTenantPage/CreateTenantPage.test.tsx, frontend/src/features/tenants/components/CreateTenantRoute/CreateTenantRoute.test.tsx ... |
| US-PLT01-011 | 5 | browser, journey or route, security | 1 | frontend/src/features/tenants/components/TenantCreatedResult/TenantCreatedResult.test.tsx, frontend/src/features/tenants/hooks/useResendInvitation.test.tsx, frontend/src/features/tenants/services/tenants.service.test.ts ... |
| US-PLT01-012 | 0 | - | 0 |  |
| US-PLT01-013 | 0 | - | 0 |  |
| US-PLT01-014 | 0 | - | 0 |  |

Total: **121** distinct test cases for 14 stories.

## Gaps
No test case names these stories: US-PLT01-005, US-PLT01-006, US-PLT01-012, US-PLT01-013, US-PLT01-014. They are either not built yet or covered only through the cases of a neighbouring story; each needs a decision or a case.

## Cases by story
- **US-PLT01-001:** TC-PLT01-001-E01, TC-PLT01-001-J01, TC-PLT01-001-J02, TC-PLT01-001-J03, TC-PLT01-001-J05, TC-PLT01-001-P01, TC-PLT01-001-P02, TC-PLT01-001-P03, TC-PLT01-001-P05, TC-PLT01-001-S01
- **US-PLT01-002:** TC-PLT01-002-E01, TC-PLT01-002-E02, TC-PLT01-002-J01, TC-PLT01-002-J02, TC-PLT01-002-J03, TC-PLT01-002-P01, TC-PLT01-002-P02, TC-PLT01-002-P03, TC-PLT01-002-P04, TC-PLT01-002-P05, TC-PLT01-002-S01, TC-PLT01-002-S02, TC-PLT01-002-S03, TC-PLT01-002-S04, TC-PLT01-002-S05, TC-PLT01-002-S06, TC-PLT01-002-S07
- **US-PLT01-003:** TC-PLT01-003-E01, TC-PLT01-003-J01, TC-PLT01-003-P01, TC-PLT01-003-P02, TC-PLT01-003-S01, TC-PLT01-003-S02
- **US-PLT01-004:** TC-PLT01-004-E01, TC-PLT01-004-E02, TC-PLT01-004-E03, TC-PLT01-004-E04, TC-PLT01-004-E05, TC-PLT01-004-E06, TC-PLT01-004-E10, TC-PLT01-004-E11, TC-PLT01-004-E12, TC-PLT01-004-E13, TC-PLT01-004-E14, TC-PLT01-004-E15, TC-PLT01-004-E16, TC-PLT01-004-E17, TC-PLT01-004-E18, TC-PLT01-004-E19, TC-PLT01-004-E20, TC-PLT01-004-E21, TC-PLT01-004-E22, TC-PLT01-004-E30, TC-PLT01-004-E31, TC-PLT01-004-E32, TC-PLT01-004-J01, TC-PLT01-004-J02, TC-PLT01-004-J03, TC-PLT01-004-J04, TC-PLT01-004-J10, TC-PLT01-004-J11, TC-PLT01-004-J12, TC-PLT01-004-J13, TC-PLT01-004-J14, TC-PLT01-004-J15, TC-PLT01-004-J16, TC-PLT01-004-J19, TC-PLT01-004-J20, TC-PLT01-004-J21, TC-PLT01-004-J30, TC-PLT01-004-J31, TC-PLT01-004-J32, TC-PLT01-004-J33, TC-PLT01-004-J34, TC-PLT01-004-S01, TC-PLT01-004-S10, TC-PLT01-004-S11, TC-PLT01-004-S12
- **US-PLT01-007:** TC-PLT01-007-E01, TC-PLT01-007-E10, TC-PLT01-007-E11, TC-PLT01-007-E12, TC-PLT01-007-E13, TC-PLT01-007-E14, TC-PLT01-007-E15, TC-PLT01-007-E16, TC-PLT01-007-E20, TC-PLT01-007-J01, TC-PLT01-007-J10, TC-PLT01-007-J11, TC-PLT01-007-J12, TC-PLT01-007-J13, TC-PLT01-007-J14, TC-PLT01-007-J15, TC-PLT01-007-J16, TC-PLT01-007-J17, TC-PLT01-007-J20, TC-PLT01-007-J21, TC-PLT01-007-J22, TC-PLT01-007-J23
- **US-PLT01-008:** TC-PLT01-008-J01, TC-PLT01-008-J17
- **US-PLT01-009:** TC-PLT01-009-J18
- **US-PLT01-010:** TC-PLT01-010-E01, TC-PLT01-010-E02, TC-PLT01-010-E03, TC-PLT01-010-E04, TC-PLT01-010-E05, TC-PLT01-010-E06, TC-PLT01-010-J01, TC-PLT01-010-J02, TC-PLT01-010-J04, TC-PLT01-010-J05, TC-PLT01-010-J06, TC-PLT01-010-S01, TC-PLT01-010-S02
- **US-PLT01-011:** TC-PLT01-011-E01, TC-PLT01-011-E02, TC-PLT01-011-J01, TC-PLT01-011-J02, TC-PLT01-011-S01

## Where the results are
The results of every run are in the release folders under `Docs/releases/R<n>/test-results/` (backend, Vitest, Playwright and the PostgreSQL run). The newest release gate is the current result of this pack.

## Not covered by a test in the code (owner action or manual)
- Reading the screens with a real mailbox (the SMTP login is refused with 535, so mail links are printed on the host console).
- A walk-through of the wording by ABC (all wording marked `[S]` is suggested).
