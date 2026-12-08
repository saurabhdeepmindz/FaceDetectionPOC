# S82 test summary (2026-12-08)

| Suite | Baseline (closing S81) | Closing S82 |
|---|---|---|
| Backend pytest | 3059 passed | 3059 passed (no back-end file changed) |
| Vitest | 464 | 536 passed in 79 files (72 new) |
| Playwright | 104 passed, 2 known failures, 1 skipped | 115 passed, 2 known failures (standard-error.spec.ts), 1 skipped (11 new) |
| PostgreSQL gate | 37 passed | 37 passed |

Gates: lint, structure, typecheck, npm audit (0 vulnerabilities) — all clean.

## New tests
Vitest 72 (536 less 464): reading the list, service, hook, page, route and page file for Reset Requests, and hook, page, route and page file for the tenant list. Playwright 11 (115 less 104): Reset Requests 4 + 1 look-and-layout, Tenant List 5 + 1 look-and-layout. Screenshots in `source-code/frontend/tests/screenshots/`.

## Found while running
A hook test that built a new service on every render re-loaded forever and ran Node out of memory; the service is now built once. The console-shell browser spec and the menu mirror needed the sixth menu item.

Result: no test lost. Go.
