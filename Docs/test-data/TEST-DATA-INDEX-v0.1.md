# FDAPI test data index (v0.1)

Version 0.1 · 5 Dec 2026 · built by `backend/tests/data/seed_test_data.py` from `datasets.json`. Every test case names its data set in a `Data:` line. Test cases are not written yet (steps S20 to S24 of the pipeline), so the "Used by" column is empty; a set that no case uses is removed at the review after those steps.

## Status of the scripts

The data and the guard are ready; the write step is not wired yet because it needs the console API and the tables. Today `seed_test_data.py <set|all> --dry-run` checks the guard and prints the counts. `reset_test_data.py` refuses to run until the tables exist.

## Rules kept

1. Test data goes only to the `test` and `staging` environments (the script checks `ENVIRONMENT` first).
2. Passwords and second-factor seeds are test-only values in `datasets.json`; they are never used anywhere else.
3. A run is repeatable (create or update by key); reset returns to empty.
4. Names are made up; no real person. Pictures of employees are supplied later and are synthetic or licensed.
5. Each set has an owner and the list of cases that use it.
6. After a seed the script prints the counts.

## Data sets

| Id | Name | Purpose | Counts (dry run) | Used by | Owner | Build |
|---|---|---|---|---|---|---|
| DS-01 | accounts | One account per role of the console, both sides | 5 accounts | - | QA lead | `seed_test_data.py accounts` |
| DS-02 | tenants | Five tenants in every status (active, suspended, offboarded, near allowance); two active for isolation tests | 5 tenants | - | QA lead | `seed_test_data.py tenants` |
| DS-03 | states | Locked user, user invited and not yet signed in, user with second factor pending, administrator of a suspended tenant | 4 accounts | - | QA lead | `seed_test_data.py states` |
| DS-04 | masters | Groups and API keys (active and revoked) | 4 groups, 4 keys | - | QA lead | `seed_test_data.py masters` |
| DS-05 | employees | Employees of two tenants, one deactivated, one deleted | 14 employees | - | QA lead | `seed_test_data.py employees` |
| DS-06 | check-log | 60 checks of today with matched, not matched, refused and spoof outcomes, for the dashboards and the log viewer | 60 rows | - | QA lead | `seed_test_data.py check-log` |
| DS-07 | evaluations | A current and a stale (older than 90 days) evaluation run for the accuracy dashboard; the figures are illustrative | 2 runs | - | QA lead | `seed_test_data.py evaluations` |
| DS-08 | volumes | 200 employees and 50,000 check rows for list, search, paging and speed cases; built only when asked | 200 employees, 50,000 rows | - | QA lead | `seed_test_data.py volumes --yes` |

## Accounts (test-only)

| Id | Person | Role | Tenant | State |
|---|---|---|---|---|
| ACC-P1 | Asha Rao | Platform Super Administrator | none | active |
| ACC-P2 | Vikram Shah | Platform View-only Support | none | active |
| ACC-T1 | Meena Iyer | Tenant Administrator | ABC01 | active |
| ACC-T2 | Sunil Kapoor | Tenant Viewer | ABC01 | active |
| ACC-T3 | Rahul Nair | Tenant Administrator | DMO02 | active |
| ACC-S1 | Lata Menon | Tenant Administrator | ABC01 | locked |
| ACC-S2 | Dev Patil | Tenant Viewer | ABC01 | invited, not yet signed in |
| ACC-S3 | Nita Rao | Tenant Viewer | ABC01 | password set, second factor pending |
| ACC-S4 | Omar Khan | Tenant Administrator | SUS03 (suspended) | active |

Passwords and second-factor seeds are in `datasets.json`, test only.

## Open points

- Employee pictures: the sets name employees but no pictures yet. They are needed for the enrolment and recognition cases; the source is the same question as CQ-07 (who supplies labelled test pictures).
- The roles above follow the requirements (Super Administrator and View-only Support; Administrator and Viewer). What a Viewer or Support user may open is still undecided (questions T-D9 and P-D7 in the HF reviews); the accounts do not depend on it.
- The check-log figures and the evaluation figures are illustrative placeholders, not measurements.
