# S93 test summary (2026-12-08)

| Suite | Baseline (R46 gate) | Closing S93 |
|---|---|---|
| Backend pytest | 3121 passed, 0 skipped, 3 xfailed | 3129 passed, 0 skipped, 3 xfailed (8 new) |
| Vitest | 688 | 688 (no screen changed in this sprint) |
| Playwright | 138 passed, 2 known failures, 1 skipped | same |
| PostgreSQL gate | 37 passed | 37 passed (the journey also makes, lists and revokes a key, checks the hash and the audit, and the platform refusal) |

Gates: static rules (libs, apps, scripts), secrets scan, structure, bandit (0 issues of medium or higher), ruff (I, F) — all pass.

## New tests (8)
Eight route tests for list, make and revoke (the whole key once, only a hash kept, bad names and scopes, a viewer or platform person refused, another tenant's key and an unknown key give the same 403, a second revoke is 409, the cache entry dropped, the audit order); the count is the difference of the two full runs.

## Found while building
- `AuthComposition` had no public `cache`; a property was added so the key console and the sign-in side share one cache store.
- The error body carries a fresh request id each time, so "same refusal" is compared on the error part.

Result: no test lost. Go.
