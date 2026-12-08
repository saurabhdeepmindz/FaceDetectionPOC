# S97 test summary (2026-12-08)

| Suite | Baseline (R48 gate) | Closing S97 |
|---|---|---|
| Backend pytest | 3172 passed, 0 skipped, 3 xfailed | 3212 passed, 0 skipped, 3 xfailed (40 new) |
| Vitest | 828 | 828 (no screen changed in this sprint) |
| Playwright | 152 passed, 2 known failures, 1 skipped | same |
| PostgreSQL gate | 37 passed | 37 passed (the journey lists with the group name and the face-data mark, searches, edits with the version, refuses a stale save and a bad group, deactivates and reactivates with the face data kept, and checks the audit and the platform refusal) |

Gates: static rules (libs, apps, scripts), secrets scan, structure, bandit (0 issues of medium or higher), ruff (I, F) — all pass.

## New tests (40)
Route tests for list (own tenant only, no face data in any item, search by ID, name and group name, wildcards as plain characters, state, group, sort and order, paging with an opaque cursor, bad parameters, page-size limits, platform and no sign-in refused), edit (the audit holds field names only, a stale version is 409, bad values, other fields refused, the group rule, the same ID in the new group, a failed audit leaves the old values, the same 404 for another tenant's person and an unknown one, viewer and platform refused, malformed path) and state change (face data kept, audited, the same state again is 409, a bad state, viewer and platform refused); the count is the difference of the two full runs.

## Found while building
- The employee ID is unique only inside a group, so the path uses the internal id.
- The version of a row is its change time; it is compared on the locked row so two administrators cannot both win.

Result: no test lost. Go.
