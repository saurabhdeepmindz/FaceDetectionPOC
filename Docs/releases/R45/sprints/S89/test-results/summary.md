# S89 test summary (2026-12-08)

| Suite | Baseline (R44 gate) | Closing S89 |
|---|---|---|
| Backend pytest | 3103 passed, 0 skipped, 3 xfailed | 3113 passed, 0 skipped, 3 xfailed (10 new) |
| Vitest | 650 | 650 (no screen changed in this sprint) |
| Playwright | 133 passed, 2 known failures, 1 skipped | same |
| PostgreSQL gate | 37 passed | 37 passed (the journey also covers the invite, the mail, a duplicate, a failed mail, a role change and the cross-side refusal) |

Gates: static rules (libs, apps, scripts), secrets scan, structure, bandit (0 issues of medium or higher), ruff (I, F) — all pass.

## New tests (10)
Invite (5 route tests), role change (5), the two audit events (the enum tests now list 14 events), and the strict bodies; the count is the difference of the two full runs.

## Found while running
- The older `UserService.change_role` (security baseline) is not wired to any route and uses a different rule (permission codes); the new `AccountRoleService` follows rule L-D3 like Unlock and Disable. `UserService` can go in the clean-up with `SignInService`.
- The in-memory account store had no `create`; it now has one that refuses a duplicate address like the database does.

Result: no test lost. Go.
