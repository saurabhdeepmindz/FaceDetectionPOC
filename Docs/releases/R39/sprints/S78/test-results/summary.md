# S78 test summary (2026-12-07)

| Suite | Baseline (closing S77) | Closing S78 |
|---|---|---|
| Backend pytest | 2935 passed, 2 skipped, 3 xfailed | 2968 passed, 0 skipped, 3 xfailed (the 2 skipped route cases now run; 33 new) |
| Vitest | 428 | 437 (9 new: API rewrite) |
| Playwright | 95 passed, 2 known failures, 1 skipped | same (no screen changed) |
| PostgreSQL gate | 35 passed | 36 passed (new whole-stack journey) |

Gates: lint, structure, typecheck, npm audit (0), static rules, secrets scan, bandit, ruff (I, F) — all pass.

## Defects found by running the whole stack (each fixed in this sprint)
1. An invited account never became active after the password was set, so every first administrator and the seeded super administrator would have been refused (401) on every call: `UserDatabaseRepository.set_password` now turns an invited account active.
2. `IdempotencyKeyDatabaseRepository.insert_if_absent` judged the insert by a row count the driver does not give for an insert, so create-tenant always answered 409: it now uses RETURNING.
3. The platform role could not free an idempotency key after a failed create: migration 0017 grants DELETE.
4. A tenant read after its session closed failed (the display number is given by the database): `insert` refreshes the row.
5. A fresh database had nobody who could sign in: `seed_platform_admin.py` (and the seed util) added.
6. The seed script alone did not know the tenants table: import added.
7. `/me` and the tenant routes carried no guard mark for the route inventory; the inventory test now builds the full app, and the real credential paths are on the written public list.
8. The RLS test on PostgreSQL dropped the real `audit_log` table for the tests that run after it: it now sets the migrated table aside and puts it back.
9. A flaky unit test (a time stamp could contain the text `0.1`): the probe value is now longer.

Result: no test lost. Go.
