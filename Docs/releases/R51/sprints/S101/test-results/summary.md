# S101 test summary (2026-12-08)

| Suite | Baseline (R50 gate) | Closing S101 |
|---|---|---|
| Backend pytest | 3238 passed, 0 skipped, 3 xfailed | 3256 passed, 0 skipped, 3 xfailed (18 new) |
| Vitest | 937 | see S102 |
| Playwright | 169 passed, 2 known failures, 1 skipped | see S102 |
| PostgreSQL gate | 37 passed | 37 passed (migration 0021; a job with a list problem, a formula cell, a photo with no row; sealed slots with no readable photo; a platform person refused; the worker with the real store; the report; every slot gone; the audit holds the start and the end; the same key gives the same job) |

Gates: static rules (libs, apps, scripts), secrets scan, structure, bandit (0 issues of medium or higher), ruff (I, F) — all pass.

## New tests (18)
17 route and worker tests (start, row problems, 500 limit, bad lists and photos, line ends and quotes, key and roles, jobs with no runnable row; the worker, a refused photo, a failing photo, no pipeline, two tenants, run-forever; the report, other tenants, shape) and the new tests of the start-up hook and the migration list.

## Found while building
- 500 photos of 12 MB do not fit in the 50 MB request limit (story limits disagree).
- A photo whose row was refused for its list is not also reported as a photo with no row.

Result: no test lost. Go.
