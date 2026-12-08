# S85 test summary (2026-12-08)

| Suite | Baseline (R42 gate) | Closing S85 |
|---|---|---|
| Backend pytest | 3074 passed, 0 skipped, 3 xfailed | 3084 passed, 0 skipped, 3 xfailed (10 new) |
| Vitest | 594 | 594 (no screen changed in this sprint) |
| Playwright | 126 passed, 2 known failures, 1 skipped | same |
| PostgreSQL gate | 37 passed | 37 passed (the journey also covers the user list, the unlock from it and the sessions ended by a suspend) |

Gates: static rules (libs, apps, scripts), secrets scan, structure, bandit (0 issues of medium or higher), ruff (I, F) — all pass.

## New tests (10)
User list and unlock from it (7), sessions ended on suspend and offboard (2), the lock mark of the reset list (1); the count is the difference of the two full runs.

## Defect found while building (fixed)
The R41 reset list marked a person locked only when the status said locked. The sign-in lock sets the lock time and leaves the status active, so no one was ever marked locked on the Reset Requests page. The list now reads the lock time as well (test `TestLockedMark`). The R41 tests had used a status value that real data never has.

## Found while running
On PostgreSQL the sessions of the tenant administrator ended with the suspend, so a later call with the old cookie answered 401; the journey was re-ordered so the earlier checks that need that session ran first.

Result: no test lost. Go.
