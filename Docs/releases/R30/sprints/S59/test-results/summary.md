# S59 test results (2026-12-07)

| Item | Baseline (copy of S58 closing) | Closing |
|---|---|---|
| Backend pytest | 2614 passed, 2 skipped, 3 xfailed | **2657 passed, 2 skipped, 3 xfailed** |
| Front-end unit tests (Vitest) | 120 passed | **127 passed** |
| Playwright | 13 passed, 3 failed (need a running console, as since S24) | 13 passed, 3 failed (same three) |
| Security and static gates | pass | pass (static rules, secrets, structure, lock files, dependency audit, bandit, front-end lint, structure and type check) |

Built: SessionLifecycleService (refresh, idle end with minutes, sign-out, account and tenant check), IdleSessionException, PublicRouteList, the admin API route inventory test, CreateSuperAdminCommand, `register_commands`, PublicLayout, the address map `ROUTES`.
Also done: `AdminUserRepository.create`, `SessionService.find_by_refresh`, `AuthAuditService.record_sign_out`.
Tool changes: the front-end type check (`scripts/typecheck.mjs`) and the structure check now leave out files marked `@status pseudo`, like the test runners; one typing error in `auth.service.test.ts` (S-series, SEC-01) fixed.
Plan correction: see change list item 97 (the card list for R30 onward was re-planned from what is really built).
