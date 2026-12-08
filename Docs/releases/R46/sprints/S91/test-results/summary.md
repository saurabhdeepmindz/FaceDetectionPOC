# S91 test summary (2026-12-08)

| Suite | Baseline (R45 gate) | Closing S91 |
|---|---|---|
| Backend pytest | 3113 passed, 0 skipped, 3 xfailed | 3121 passed, 0 skipped, 3 xfailed (8 new) |
| Vitest | 674 | 674 (no screen changed in this sprint) |
| Playwright | 136 passed, 2 known failures, 1 skipped | same |
| PostgreSQL gate | 37 passed | 37 passed (the journey also covers send again, a failed mail, the refusals and the cancel) |

Gates: static rules (libs, apps, scripts), secrets scan, structure, bandit (0 issues of medium or higher), ruff (I, F) — all pass.

## New tests (8)
Eight route tests for send again and cancel (the roles, the 409 cases, the failed mail, the audit once, the 403 audited) and the two audit events in the enum test; the count is the difference of the two full runs.

## Found while building
- Re-registering a second factor (US-TEN09-005) is already done by the reset flow of R40 and R41, so no code was added; the story is marked covered in the release note.
- A cancel has to delete the links first, because they point at the account.

Result: no test lost. Go.
