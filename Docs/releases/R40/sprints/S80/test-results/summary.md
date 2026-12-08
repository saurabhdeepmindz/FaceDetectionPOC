# S80 test summary (2026-12-08)

| Suite | Baseline (closing S79) | Closing S80 |
|---|---|---|
| Backend pytest | 3034 passed, 0 skipped, 3 xfailed | same (no back-end file changed) |
| Vitest | 437 | 464 (27 new: schema, hook, page, route, page file) |
| Playwright | 95 passed, 2 known failures, 1 skipped | 104 passed (9 new: 7 browser, 2 look and layout), same 2 known failures, 1 skipped |
| PostgreSQL gate | 37 passed | 37 passed |

Gates: lint, structure, typecheck, npm audit (0) — all pass.

The 2 known failures are the ones of `standard-error.spec.ts` carried since earlier releases (the screen client's standard failure body); they are not new.

Result: no test lost. Go.
