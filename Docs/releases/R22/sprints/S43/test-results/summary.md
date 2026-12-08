# Summary R22 / S43 - EPIC-API-01: biometrics tables and face template repository (7 December 2026)

| Task | Result |
|---|---|
| 1 Baseline | 2119 passed, 4 xfailed (closing of S42) |
| 2-3 MlFactory, ModelSettings | done, 4 tests |
| 4 FaceTemplateModel (and EmployeeModel) | done |
| 5-7 FaceTemplateRepository contract, database class, door | done, 8 tests |
| 8 Migration 0011 | done: SQLite up/down/up; PostgreSQL gate up/down/up and 14 tests pass |
| 9 Closing regression | 2135 passed, 3 xfailed, 0 failed |

The expected failure `TC-API02-004-S01` (row-level security on faces) is now a real test on PostgreSQL and passes.
Expected failures (3): incident-plan walk-through, threat-note review (owner rows), list-route row.
