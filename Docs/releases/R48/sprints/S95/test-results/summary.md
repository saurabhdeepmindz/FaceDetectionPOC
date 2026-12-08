# S95 test summary (2026-12-08)

| Suite | Baseline (R47 gate) | Closing S95 |
|---|---|---|
| Backend pytest | 3129 passed, 0 skipped, 3 xfailed | 3172 passed, 0 skipped, 3 xfailed (43 new) |
| Vitest | 756 | 756 (no screen changed in this sprint) |
| Playwright | 144 passed, 2 known failures, 1 skipped | same |
| PostgreSQL gate | 37 passed | 37 passed (migration 0020 applied; the journey adds, lists with an employee count, renames, deactivates and activates an entry and checks the audit and the platform refusal) |

Gates: static rules (libs, apps, scripts), secrets scan, structure, bandit (0 issues of medium or higher), ruff (I, F) — all pass.

## New tests (43)
Route tests for add, list, rename and change of state (identifier made by the server, same key twice, no key, bad names, other fields, duplicate by case or spaces, the same name in another tenant, the limit of 100, viewer, platform and no sign-in refused, a failed audit leaves no entry, the state filter, empty list, same state again is 409, another tenant's entry and an unknown one give the same 403, malformed identifiers); the count is the difference of the two full runs.

## Found while building
- Terminals already send group ids as text on employees; those groups have no entry in the new table. They are not listed (see the PRD, out of scope).
- The employee count is one grouped read of the employees table, so the sites library does not import the employees library.

Result: no test lost. Go.
