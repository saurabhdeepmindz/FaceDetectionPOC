# S87 test summary (2026-12-08)

| Suite | Baseline (R43 gate) | Closing S87 |
|---|---|---|
| Backend pytest | 3084 passed, 0 skipped, 3 xfailed | 3103 passed, 0 skipped, 3 xfailed (19 new) |
| Vitest | 634 | 634 (no screen changed in this sprint) |
| Playwright | 131 passed, 2 known failures, 1 skipped | same |
| PostgreSQL gate | 37 passed | 37 passed (the journey also covers the refused sign-in of a suspended tenant, Disable ending a session and Enable not bringing it back) |

Gates: static rules (libs, apps, scripts), secrets scan, structure, bandit (0 issues of medium or higher), ruff (I, F) — all pass.

## New tests (19)
Closed tenant and disabled account at sign-in step one (3 + 2), step two (2 + 1), at every request (3), the disable and enable routes (8); the count is the difference of the two full runs.

## Found while running
- The sign-in service the admin console uses is `LoginFlowService` and `CodeStepService`; `SignInService` is an older class that no route calls. The check was put on the ones in use.
- Two older enum tests pinned the exact list of account states and audit events; they now list the new values (`disabled`; `disabled`, `enabled`).
- The step-one limit is five tries a minute per name; the PostgreSQL journey was planned so its sign-ins stay inside it.
- The tenant state is now read on every console request of a tenant person (one short query). It is listed as an open point if the load shows it matters.

Result: no test lost. Go.
